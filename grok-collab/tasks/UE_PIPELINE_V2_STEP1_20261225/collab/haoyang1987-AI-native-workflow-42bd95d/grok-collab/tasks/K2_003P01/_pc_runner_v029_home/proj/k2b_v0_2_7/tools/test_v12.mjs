// WOS1 v1.2 static gate (npm test). K2B v0.2.6 (2026-10-30 UTC+8, Web): dist/K2_003P01_K2B_v0.2.6.html; CONFIG LOCKED exact SHA 1c83bc65… (= v0.2.2; relative 460b7249 only payDwell:0.4). Owned by Web. Codex must NOT edit.
import { createHash } from 'node:crypto';
import { readFileSync, existsSync } from 'node:fs';
import { join, resolve } from 'node:path';
const root = resolve(process.cwd());
const LOCK_V023 = '1c83bc65c1cff0c0f12242ed44a93bd0848d9c499a4b04c449b50df524d582aa';
const BASE_V02 = '460b7249e8f8c934ee2871a2db659287a5afe971be6c266e557fdbfc8380a560';
const fails = []; const checks = [];
const t = (name, ok, detail = '') => { checks.push({ name, ok: !!ok, detail }); if (!ok) fails.push(name + (detail ? ': ' + detail : '')); };
const cfgPath = join(root, 'src', 'config.ts');
const cfg = readFileSync(cfgPath);
const cfgText = cfg.toString('utf8');
const cfgSha = createHash('sha256').update(cfg).digest('hex');
function withoutPayDwell(s) {
  return s.replace(/\r\n/g, '\n')
    .replace(/^[ \t]*payDwell\s*:\s*0\.4\s*,?[ \t]*\n/gm, '')
    .replace(/,[ \t]*payDwell\s*:\s*0\.4\b/g, '')
    .replace(/payDwell\s*:\s*0\.4\s*,?/g, '');
}
const lockPath = join(root, 'tools_k2b_v025', 'cfg_lock_1C83BC65.ts');
const basePath = join(root, 'tools_k2b_v025', 'cfg_base_460B7249.ts');
const lockText = existsSync(lockPath) ? readFileSync(lockPath, 'utf8') : '';
const baseText = existsSync(basePath) ? readFileSync(basePath, 'utf8') : '';
const lockSha = lockText ? createHash('sha256').update(Buffer.from(lockText)).digest('hex') : LOCK_V023;
const strippedSha = createHash('sha256').update(Buffer.from(withoutPayDwell(cfgText), 'utf8')).digest('hex');
const baseStrippedSha = createHash('sha256').update(Buffer.from(withoutPayDwell(baseText || ''), 'utf8')).digest('hex');
t('config.ts SHA exact lock 1c83bc65 (v0.2.2 zero diff)', cfgSha === LOCK_V023 || cfgSha === lockSha, cfgSha);
t('lock file cfg_lock_1C83BC65 matches expected', lockSha === LOCK_V023, lockSha);
t('config contains payDwell: 0.4', /\bpayDwell\s*:\s*0\.4\b/.test(cfgText));
t('only payDwell differs from baseline 460b7249', strippedSha === (baseText ? baseStrippedSha : BASE_V02) || strippedSha === BASE_V02, 'stripped=' + strippedSha);
t('prices unchanged u_guard.cost 150', /u_guard:\s*Object\.freeze\(\{[^}]*cost:\s*150\b/.test(cfgText) || /cost:\s*150,\s*effect:\s*'campfireDog'/.test(cfgText));
t('prices unchanged u_cutter 150/200', /cost:\s*150,\s*legsPerRaw:\s*2/.test(cfgText) && /cost:\s*200,\s*legsPerRaw:\s*1/.test(cfgText));
t('milestones cumSpend [300,300]', /cumSpend:\s*Object\.freeze\(\[300,\s*300\]\)/.test(cfgText));
const out = join(root, 'dist', 'K2_003P01_K2B_v0.2.6.html');
t('dist exists', existsSync(out));
if (existsSync(out)) {
  const buf = readFileSync(out); const html = buf.toString('utf8');
  t('size <= 2 MiB', buf.length <= 2 * 1024 * 1024, String(buf.length));
  t('config sha embedded', html.includes('content="' + cfgSha + '"') && html.includes('__WOS1_CONFIG_SHA="' + cfgSha + '"'));
  t('package tag K2_003P01_K2B v0.2.6', html.includes('content="K2_003P01_K2B v0.2.6"') && html.includes('<title>K2_003P01_K2B v0.2.6</title>'));
  t('size <= 2,000,000 B', buf.length <= 2000000, String(buf.length));
  t('no external tags', !/<script[^>]+src\s*=|<link\b|<iframe\b|<img[^>]+src\s*=\s*["']?https?:/i.test(html));
  t('no css url(http)', !/url\(\s*["']?https?:/i.test(html));
  const scripts = html.split('<script>'); const app = scripts[scripts.length - 1];
  t('app code has no http(s) literal', !/https?:\/\//i.test(app), (app.match(/https?:\/\/[^'"\s]{0,60}/i) || [''])[0]);
  t('app code no fetch/XHR/import()', !/\bfetch\s*\(|XMLHttpRequest|\bimport\s*\(/.test(app));
  t('no U+FFFD / GBK mojibake', !/\uFFFD|鍔|鎹|鐑|琛ョ/.test(html));
  t('OrthographicCamera used', /new THREE\.OrthographicCamera\(/.test(app));
  t('no PerspectiveCamera in app', !/PerspectiveCamera/.test(app));
  t('reads camera values from CONFIG.v12.camera', /CONFIG\.v12\.camera/.test(app));
  t('debug hook __WOS1', /__WOS1\s*=/.test(app) && /camera\s*[:(]/.test(app) && /moveTo/.test(app) && /setTimeScale/.test(app) && /state\s*[:(]/.test(app));
  t('CTA via smoud shell', /\.cta\(\)/.test(app) && /SmoudThreeShell/.test(app));
  t('no hard-coded bear list (must use CONFIG.v12.bear.positions)', /CONFIG\.v12\.bear\.positions/.test(app));
  for (const k of ['S0', 'S1', 'S2', 'S3a', 'S3b', 'S4', 'S5']) t('state ' + k + ' present', app.includes("'" + k + "'") || app.includes('"' + k + '"'));
  t('app reads stickers.payDwell', /stickers\.payDwell|payDwell/.test(app));
}
console.log(JSON.stringify({ status: fails.length ? 'FAIL' : 'PASS', failures: fails.length, fails, configSha: cfgSha, checks }, null, 2));
process.exit(fails.length ? 1 : 0);
