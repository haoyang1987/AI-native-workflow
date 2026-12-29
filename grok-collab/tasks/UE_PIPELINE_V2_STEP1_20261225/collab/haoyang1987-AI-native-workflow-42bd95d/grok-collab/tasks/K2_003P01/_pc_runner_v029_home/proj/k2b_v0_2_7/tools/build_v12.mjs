// K2_003P01_K2B v0.2.7 (2026-10-30 UTC+8, Web: output/version -> v0.2.7; CONFIG LOCKED = v0.2.2 1C83BC65… zero diff). Display-layer only. Owned by Web (box). Codex must NOT edit this file (watchdog checks its SHA).
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync, rmSync, existsSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { threeInline } from './three_inline.mjs';
const root = resolve(process.cwd());
const out = join(root, '.build-v1.2');
rmSync(out, { recursive: true, force: true });
execFileSync(process.execPath, [join(root, 'node_modules', 'typescript', 'bin', 'tsc'), '-p', join(root, 'tsconfig.v12.json')], { stdio: 'inherit' });
const config = readFileSync(join(root, 'src', 'config.ts'));
const sha = createHash('sha256').update(config).digest('hex');
const order = JSON.parse(readFileSync(join(root, 'src', 'v12', 'modules.json'), 'utf8'));
if (!Array.isArray(order) || !order.length) throw new Error('src/v12/modules.json must list compiled module paths in load order');
const files = ['config.js', 'smoud-three.js', ...order.map((m) => join('v12', m.replace(/\.ts$/, '.js')))];
const strip = (x) => x
  .replace(/^\s*import\s[^;]*;\s*$/gm, '')
  .replace(/^\s*export\s*\{[^}]*\};?\s*$/gm, '')
  .replace(/\bexport\s+default\s+/g, '')
  .replace(/\bexport\s+(?=(const|let|var|class|function|async)\b)/g, '');
let app = 'globalThis.__WOS1_CONFIG_SHA=' + JSON.stringify(sha) + ';';
for (const f of files) {
  const p = join(out, f);
  if (!existsSync(p)) throw new Error('missing compiled module ' + f);
  app += '\n/* ' + f.replace(/\\/g, '/') + ' */\n' + strip(readFileSync(p, 'utf8'));
}
const three = threeInline(root);
const cssPath = join(root, 'src', 'v12', 'styles.css');
const css = readFileSync(existsSync(cssPath) ? cssPath : join(root, 'src', 'styles.css'), 'utf8');
const html = '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover"><meta name="generator" content="K2_003P01_K2B v0.2.7"><meta name="k2-version" content="K2_003P01_K2B v0.2.7"><meta name="wos1-config-sha" content="' + sha + '"><title>K2_003P01_K2B v0.2.7</title><style>' + css + '</style></head><body><main id="app" data-engine="Three.js" data-smoud="smoud-three" data-config-sha="' + sha + '"></main><script>' + three + '</script><script>' + app + '</script></body></html>';
const dist = join(root, 'dist');
mkdirSync(dist, { recursive: true });
const output = join(dist, 'K2_003P01_K2B_v0.2.7.html');
writeFileSync(output, html, 'utf8');
const buf = readFileSync(output);
console.log(JSON.stringify({ bytes: buf.length, distSha: createHash('sha256').update(buf).digest('hex'), configSha: sha, output, box: '(not copied)' }, null, 2));
