import { createHash } from 'node:crypto';
import { cp, mkdir, readFile, readdir, rm, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DIST = path.join(ROOT, 'dist');
const SITE = path.join(DIST, 'site');
const SINGLE = path.join(DIST, 'ECHO_MERGE_S3_v0.1.html');

const SCENE_FILES = [
  'content/scenes/interview_v3.json',
  'content/scenes/study_v3.json',
  'content/scenes/meeting_v3.json',
];
const READING_FILE = 'content/readings.s3.json';

const SCENE_ASSETS = [
  'content/scenes/scene_interview_v3.jpg',
  'content/scenes/scene_study_v3.svg',
  'content/scenes/scene_meeting_v3.svg',
];

const text = (value) => String(value).replace(/<\/script/gi, '<\\/script');
const jsonForHtml = (value) => text(JSON.stringify(value));

async function readText(relativePath) {
  return readFile(path.join(ROOT, relativePath), 'utf8');
}

async function writeText(relativePath, value) {
  const target = path.join(ROOT, relativePath);
  await mkdir(path.dirname(target), { recursive: true });
  await writeFile(target, value, 'utf8');
}

async function copyFile(from, to) {
  const target = path.join(ROOT, to);
  await mkdir(path.dirname(target), { recursive: true });
  await cp(path.join(ROOT, from), target);
}

async function walk(directory) {
  const result = [];
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const full = path.join(directory, entry.name);
    if (entry.isDirectory()) result.push(...await walk(full));
    else result.push(full);
  }
  return result;
}

function sha256(chunks) {
  const hash = createHash('sha256');
  for (const [name, value] of chunks) {
    hash.update(name);
    hash.update('\0');
    hash.update(value);
    hash.update('\0');
  }
  return hash.digest('hex');
}

function mimeTypeFor(file) {
  const ext = path.extname(file).toLowerCase();
  if (ext === '.svg') return 'image/svg+xml';
  if (ext === '.png') return 'image/png';
  return 'image/jpeg';
}

function stripVendorDocUrls(source) {
  return source.replace(/https?:\/\/[^\s*]+/g, '[vendor documentation link omitted in offline build]');
}

function transformStaticApp(source) {
  return source
    .replaceAll("'../core/", "'./core/")
    .replaceAll('"../core/', '"./core/')
    .replaceAll("'../../content/", "'./content/")
    .replaceAll('"../../content/', '"./content/');
}

function transformStaticRender(source) {
  return source
    .replaceAll("'../../core/", "'../core/")
    .replaceAll('"../../core/', '"../core/')
    .replaceAll("'../../content/", "'./content/")
    .replaceAll('"../../content/', '"./content/');
}

const MODULE_FILES = {
  vendor: 'src/vendor/ts-fsrs-5.3.1.mjs',
  scheduler: 'src/core/scheduler.mjs',
  bank: 'src/core/bank.mjs',
  storage: 'src/core/storage.mjs',
  queue: 'src/core/queue.mjs',
  render: 'src/app/views/render.mjs',
  app: 'src/app/app.mjs',
};

function normalizeImportTarget(moduleId, specifier) {
  const file = MODULE_FILES[moduleId];
  if (!file || !specifier.startsWith('.')) return null;
  const resolved = path.normalize(path.resolve(ROOT, path.dirname(file), specifier));
  for (const [id, candidate] of Object.entries(MODULE_FILES)) {
    if (path.normalize(path.resolve(ROOT, candidate)) === resolved) return id;
  }
  return null;
}

function inlineModuleSource(moduleId, source) {
  return source.replace(/(\bfrom\s+)(['"])([^'"]+)(['"])/g, (match, prefix, quote, specifier, closing) => {
    const target = normalizeImportTarget(moduleId, specifier);
    return target ? `${prefix}${quote}__ECHO_BLOB_URL_${target}__${closing}` : match;
  });
}

async function main() {
  const inputFiles = [
    'src/app/index.html',
    'src/app/app.mjs',
    'src/app/views/render.mjs',
    'src/app/styles.css',
    'src/core/bank.mjs',
    'src/core/migrate.mjs',
    'src/core/queue.mjs',
    'src/core/scheduler.mjs',
    'src/core/storage.mjs',
    'src/vendor/ts-fsrs-5.3.1.mjs',
    'content/bank.v2.json',
    READING_FILE,
    ...SCENE_FILES,
    ...SCENE_ASSETS,
  ];
  const inputChunks = [];
  for (const relativePath of inputFiles) inputChunks.push([relativePath, await readFile(path.join(ROOT, relativePath))]);
  const buildSha = sha256(inputChunks);
  const bank = JSON.parse(await readText('content/bank.v2.json'));
  const readings = JSON.parse(await readText(READING_FILE));
  const scenes = await Promise.all(SCENE_FILES.map(async (file) => JSON.parse(await readText(file))));
  const sceneAssets = new Map();
  for (const file of SCENE_ASSETS) sceneAssets.set(path.basename(file), await readFile(path.join(ROOT, file)));

  await rm(SITE, { recursive: true, force: true });
  await mkdir(SITE, { recursive: true });

  const sourceIndex = await readText('src/app/index.html');
  const index = sourceIndex.replace(
    '<script type="module" src="./app.mjs"></script>',
    `<script>globalThis.__ECHO_BUILD_SHA__=${JSON.stringify(buildSha)};</script><script type="module" src="./app.mjs"></script>`,
  );
  await writeFile(path.join(SITE, 'index.html'), index, 'utf8');
  await writeFile(path.join(SITE, 'app.mjs'), transformStaticApp(await readText('src/app/app.mjs')), 'utf8');
  await mkdir(path.join(SITE, 'views'), { recursive: true });
  await writeFile(path.join(SITE, 'views/render.mjs'), transformStaticRender(await readText('src/app/views/render.mjs')), 'utf8');
  await writeFile(path.join(SITE, 'styles.css'), await readText('src/app/styles.css'), 'utf8');

  for (const file of await readdir(path.join(ROOT, 'src/core'))) {
    if (file.endsWith('.mjs')) await copyFile(`src/core/${file}`, `dist/site/core/${file}`);
  }
  await mkdir(path.join(SITE, 'vendor'), { recursive: true });
  await writeFile(path.join(SITE, 'vendor/ts-fsrs-5.3.1.mjs'), stripVendorDocUrls(await readText('src/vendor/ts-fsrs-5.3.1.mjs')), 'utf8');
  await copyFile('src/vendor/LICENSE', 'dist/site/vendor/LICENSE');

  await writeText('dist/site/content/bank.v2.json', `${JSON.stringify(bank, null, 2)}\n`);
  await writeText('dist/site/content/readings.s3.json', `${JSON.stringify(readings, null, 2)}\n`);
  for (const [index, scene] of scenes.entries()) {
    const siteScene = { ...scene, image: `./content/scenes/${path.basename(scene.image)}` };
    await writeText(`dist/site/content/scenes/${path.basename(SCENE_FILES[index])}`, `${JSON.stringify(siteScene, null, 2)}\n`);
  }
  for (const file of SCENE_ASSETS) await copyFile(file, `dist/site/content/scenes/${path.basename(file)}`);

  const icon = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 192 192"><rect width="192" height="192" rx="44" fill="#526df6"/><path d="M48 66h96v18H48zm0 34h70v18H48zm0 34h46v18H48z" fill="#fff"/><circle cx="141" cy="143" r="15" fill="#9bb0ff"/></svg>\n';
  await writeFile(path.join(SITE, 'icon.svg'), icon, 'utf8');
  const manifest = {
    name: 'Echo Merge 复习工作台',
    short_name: 'Echo Merge',
    start_url: './index.html#/today',
    display: 'standalone',
    background_color: '#f4f6fb',
    theme_color: '#f4f6fb',
    icons: [{ src: './icon.svg', sizes: '192x192', type: 'image/svg+xml', purpose: 'any maskable' }],
  };
  await writeFile(path.join(SITE, 'manifest.webmanifest'), `${JSON.stringify(manifest, null, 2)}\n`, 'utf8');
  await writeFile(path.join(SITE, 'build.sha256'), `${buildSha}\n`, 'utf8');

  const siteFilesBeforeSw = (await walk(SITE)).map((file) => path.relative(SITE, file).replaceAll(path.sep, '/')).sort();
  const core = ['./', ...siteFilesBeforeSw.map((file) => `./${file}`), './sw.js'];
  const sw = `const BUILD_SHA = ${JSON.stringify(buildSha)};\nconst CACHE_NAME = \`echo-merge-s3-\${BUILD_SHA}\`;\nconst CORE = ${JSON.stringify(core, null, 2)};\n\nself.addEventListener('install', (event) => {\n  event.waitUntil(caches.open(CACHE_NAME).then((cache) => cache.addAll(CORE)).then(() => self.skipWaiting()));\n});\n\nself.addEventListener('activate', (event) => {\n  event.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))).then(() => self.clients.claim())));\n});\n\nself.addEventListener('fetch', (event) => {\n  if (event.request.method !== 'GET') return;\n  event.respondWith(caches.match(event.request).then((cached) => {\n    if (cached) return cached;\n    return fetch(event.request).then((response) => {\n      const copy = response.clone();\n      caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));\n      return response;\n    }).catch(() => event.request.mode === 'navigate' ? caches.match('./index.html') : Response.error());\n  }));\n});\n`;
  await writeFile(path.join(SITE, 'sw.js'), sw, 'utf8');

  const moduleSources = {};
  for (const [id, relativePath] of Object.entries(MODULE_FILES)) {
    let source = await readText(relativePath);
    if (id === 'vendor') source = stripVendorDocUrls(source);
    moduleSources[id] = inlineModuleSource(id, source);
  }
  const singleScenes = scenes.map((scene) => {
    const asset = sceneAssets.get(path.basename(scene.image));
    return { ...scene, image: `data:${mimeTypeFor(scene.image)};base64,${asset.toString('base64')}` };
  });
  const singleScript = `globalThis.__ECHO_BUILD_SHA__=${JSON.stringify(buildSha)};\nglobalThis.__ECHO_SINGLE__=true;\nglobalThis.__ECHO_BANK__=${jsonForHtml(bank)};\nglobalThis.__ECHO_SCENES__=${jsonForHtml(singleScenes)};\nglobalThis.__ECHO_READINGS__=${jsonForHtml(readings)};\nconst __echoSources=${jsonForHtml(moduleSources)};\nconst __echoUrls={};\nfor (const [name, source] of Object.entries(__echoSources)) {\n  let resolved=source;\n  for (const [dep, url] of Object.entries(__echoUrls)) resolved=resolved.replaceAll('__ECHO_BLOB_URL_'+dep+'__', url);\n  __echoUrls[name]=URL.createObjectURL(new Blob([resolved], {type:'text/javascript'}));\n}\nimport(__echoUrls.app).catch((error)=>{document.querySelector('#app').innerHTML='<section class="empty-state"><h2>本地模块加载失败</h2><p>'+String(error)+'</p></section>';});`;
  const single = `<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"/><meta name="theme-color" content="#f4f6fb"/><title>Echo Merge · S3 精读样张</title><style>${text(await readText('src/app/styles.css'))}</style></head><body><div id="app"><div class="loading">正在加载本地题库…</div></div><script type="module">${singleScript}</script></body></html>\n`;
  await writeFile(SINGLE, single, 'utf8');

  const output = {
    buildSha,
    site: path.relative(ROOT, SITE).replaceAll(path.sep, '/'),
    single: path.relative(ROOT, SINGLE).replaceAll(path.sep, '/'),
    cachedFiles: core,
    sceneCount: scenes.length,
    singleImageBytes: [...sceneAssets.values()].reduce((total, value) => total + value.length, 0),
  };
  console.log(JSON.stringify(output, null, 2));
}

main().catch((error) => {
  console.error(error.stack || error);
  process.exitCode = 1;
});
