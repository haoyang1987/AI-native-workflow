import { mkdir, readFile, readdir, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DIST = path.join(ROOT, 'dist');
const REPORT = path.join(ROOT, 'shots', 'links.json');
const TEXT_EXTENSIONS = new Set(['.html', '.mjs', '.js', '.css', '.json', '.webmanifest', '.svg', '.txt', '.sha256']);
const ALLOWLIST = new Set(['http://www.w3.org/2000/svg']);

async function walk(directory) {
  const files = [];
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const full = path.join(directory, entry.name);
    if (entry.isDirectory()) files.push(...await walk(full));
    else files.push(full);
  }
  return files;
}

function normalizeUrl(value) {
  return value.replace(/[),.;]+$/g, '');
}

async function main() {
  const violations = [];
  const scanned = [];
  for (const file of (await walk(DIST)).sort()) {
    if (!TEXT_EXTENSIONS.has(path.extname(file).toLowerCase())) continue;
    const relative = path.relative(ROOT, file).replaceAll(path.sep, '/');
    const source = await readFile(file, 'utf8');
    scanned.push(relative);
    const matches = source.match(/https?:\/\/[^\s"'`<>]+/g) || [];
    for (const raw of matches) {
      const url = normalizeUrl(raw);
      if (!ALLOWLIST.has(url)) violations.push({ file: relative, url });
    }
  }
  await mkdir(path.dirname(REPORT), { recursive: true });
  const result = {
    passed: violations.length === 0,
    scanned,
    allowlist: [...ALLOWLIST],
    violations,
    checkedAt: new Date().toISOString(),
  };
  await writeFile(REPORT, `${JSON.stringify(result, null, 2)}\n`, 'utf8');
  console.log(JSON.stringify(result, null, 2));
  if (violations.length) process.exitCode = 1;
}

main().catch((error) => {
  console.error(error.stack || error);
  process.exitCode = 1;
});
