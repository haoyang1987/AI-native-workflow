import { createRequire } from 'node:module';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
export const puppeteer = require('C:\\Users\\Administrator\\playable_k2\\k2_three\\node_modules\\puppeteer-core');
export const root = resolve(process.cwd());
export const V014 = join(root, 'dist', 'K2_003P01_K2B_v0.1.4.html');
export const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));

export async function launch() {
  return puppeteer.launch({
    headless: true,
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox', '--autoplay-policy=no-user-gesture-required']
  });
}

export async function openGame(browser, file = V014, label = 'game', errors = [], requests = []) {
  const page = await browser.newPage();
  page.on('pageerror', error => errors.push(label + ' pageerror: ' + error.message));
  page.on('console', message => { if (message.type() === 'error') errors.push(label + ' console.error: ' + message.text()); });
  page.on('request', request => { if (!/^(data:|blob:|file:)/.test(request.url())) requests.push(label + ' external request: ' + request.url()); });
  await page.setViewport({ width: 540, height: 960, deviceScaleFactor: 1, isMobile: true, hasTouch: true });
  await page.goto(pathToFileURL(file).href, { waitUntil: 'load' });
  await sleep(900);
  return page;
}

export const state = page => page.evaluate(() => window.__WOS1.state());
export const config = page => page.evaluate(() => JSON.parse(JSON.stringify(window.__WOS1.config.v12)));
export const moveTo = (page, x, z, timeout = 30000) => page.evaluate((x, z, timeout) => Promise.race([
  window.__WOS1.debug.moveTo(x, z),
  new Promise(resolve => setTimeout(() => resolve('timeout'), timeout))
]), x, z, timeout);
export const stop = page => page.evaluate(() => window.__WOS1.debug.stop());
export const setTimeScale = (page, scale) => page.evaluate(scale => window.__WOS1.debug.setTimeScale(scale), scale);
export const grantCash = page => page.evaluate(() => window.__WOS1.debug.grantCash(5000));

export async function waitUntil(predicate, timeout = 30000, step = 60) {
  const end = Date.now() + timeout;
  while (Date.now() < end) {
    if (await predicate()) return;
    await sleep(step);
  }
  throw new Error('waitUntil timeout');
}

export async function waitLevel(page, key, level, timeout = 30000) {
  await waitUntil(async () => Number((await state(page)).upgrades?.levels?.[key] || 0) >= level, timeout, 35);
}

export async function waitExactLevel(page, key, level, timeout = 30000) {
  await waitLevel(page, key, level, timeout);
  await stop(page);
  const got = Number((await state(page)).upgrades?.levels?.[key] || 0);
  if (got !== level) throw new Error(key + ' skipped requested Lv' + level + ' (got Lv' + got + ')');
}

export async function cycleToRoast(page, C) {
  const Z = C.stations.zones;
  const bears = C.bear.positions.slice().sort((a, b) => b[0] - a[0]);
  await moveTo(page, 1.5, -0.4);
  let i = 0;
  for (const [x, z] of bears.slice(0, 10)) {
    await moveTo(page, x + 1, z, 12000);
    await sleep(150);
    const current = await state(page);
    if (current.carry.leg >= 18 || ++i > 9) break;
  }
  await moveTo(page, 1.5, -0.4);
  await moveTo(page, 6, -0.4);
  await moveTo(page, ...Z.g3_putLegs);
  await waitUntil(async () => (await state(page)).carry.leg <= 0, 12000, 90);
  await sleep(2350);
  const current = await state(page);
  if (!current.belts.belt1) {
    await sleep(850);
    await moveTo(page, ...Z.g4_takeRaw);
    await sleep(1250);
    await moveTo(page, ...Z.g5_putGrill);
    await waitUntil(async () => (await state(page)).carry.raw <= 0, 12000, 90);
    await sleep(350);
    await moveTo(page, ...Z.g6_takeRoast);
    await sleep(1250);
  } else {
    await sleep(2300);
  }
}

export async function sellAndPick(page, C) {
  const Z = C.stations.zones;
  await moveTo(page, ...Z.g2_putCounter);
  await waitUntil(async () => (await state(page)).table.bills > 0 || (await state(page)).events.some(e => e.name === 'sale'), 30000, 100);
  await sleep(2500);
  await moveTo(page, ...Z.g1_cash);
  await waitUntil(async () => (await state(page)).events.some(e => e.name === 'cashPickup'), 15000, 80);
  return state(page);
}

export async function prepareUnlocked(page) {
  const C = await config(page);
  await setTimeScale(page, 8);
  await cycleToRoast(page, C);
  await sellAndPick(page, C);
  await grantCash(page);
  return C;
}

export async function upgradeExact(page, C, key, level) {
  const pos = C.stickers['u_' + key].pos;
  for (let n = 1; n <= level; n++) {
    const current = Number((await state(page)).upgrades.levels[key] || 0);
    if (current >= n) continue;
    await setTimeScale(page, 1);
    await moveTo(page, ...pos, 30000);
    await waitExactLevel(page, key, n, 30000);
    await sleep(35);
    await setTimeScale(page, 8);
  }
}

export async function moveAway(page, point = [21, 4]) {
  await setTimeScale(page, 1);
  await moveTo(page, ...point, 30000);
  await stop(page);
  await sleep(350);
}

export async function screenClip(page, name, includeExtras = false) {
  return page.evaluate(({ name, includeExtras }) => {
    const T = window.__WOS1.debug.three;
    const root = T.scene.getObjectByName(name);
    const camera = T.camera;
    if (!root || !camera) return { x: 0, y: 0, width: 540, height: 960 };
    T.scene.updateMatrixWorld(true);
    const b = new THREE.Box3().setFromObject(root);
    if (includeExtras && name === 'counter_shoumaizhuo') {
      const pile = T.scene.getObjectByName('counterPile');
      if (pile) b.union(new THREE.Box3().setFromObject(pile));
    }
    const points = [];
    for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) {
      const p = new THREE.Vector3(x, y, z).project(camera);
      points.push({ x: (p.x * .5 + .5) * innerWidth, y: (-p.y * .5 + .5) * innerHeight });
    }
    const pad = 32;
    const left = Math.max(0, Math.floor(Math.min(...points.map(p => p.x)) - pad));
    const top = Math.max(0, Math.floor(Math.min(...points.map(p => p.y)) - pad));
    const right = Math.min(innerWidth, Math.ceil(Math.max(...points.map(p => p.x)) + pad));
    const bottom = Math.min(innerHeight, Math.ceil(Math.max(...points.map(p => p.y)) + pad));
    return { x: left, y: top, width: Math.max(1, right - left), height: Math.max(1, bottom - top) };
  }, { name, includeExtras });
}

export async function capture(page, path, clip = null) {
  await page.screenshot({ path, ...(clip ? { clip } : {}) });
  return path;
}

export function staticScan(file) {
  const fs = require('node:fs');
  const { createHash } = require('node:crypto');
  const html = fs.readFileSync(file, 'utf8');
  const app = html.split('<script>').slice(2).join('');
  return {
    bytes: fs.statSync(file).size,
    sha256: createHash('sha256').update(fs.readFileSync(file)).digest('hex'),
    version: (html.match(/name="k2-version" content="([^"]+)"/) || [])[1] || null,
    title: (html.match(/<title>([^<]*)/) || [])[1] || null,
    configMeta: (html.match(/name="wos1-config-sha" content="([0-9a-f]+)"/) || [])[1] || null,
    staticExternal: [
      /<script[^>]+src\s*=/i, /<link\b/i, /<iframe\b/i, /<img[^>]+src\s*=\s*["']?https?:/i,
      /url\(\s*["']?https?:/i
    ].filter(re => re.test(html)).map(String),
    appHttp: (app.match(/https?:\/\//ig) || []).length,
    appNetwork: /\bfetch\s*\(|XMLHttpRequest|\bimport\s*\(/.test(app),
    app
  };
}
