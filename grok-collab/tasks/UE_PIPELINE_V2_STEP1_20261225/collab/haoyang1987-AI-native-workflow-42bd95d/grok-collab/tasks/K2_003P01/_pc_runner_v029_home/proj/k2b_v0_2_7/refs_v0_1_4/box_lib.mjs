// Shared box acceptance helpers for K2_003P01_K2B v0.1 / INC_B_P01 v0.1 (2026-10-28 UTC+8, Web)
import puppeteer from 'puppeteer-core';
import fs from 'fs';
export async function launch() {
  return puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox', '--enable-unsafe-swiftshader', '--use-angle=swiftshader', '--autoplay-policy=no-user-gesture-required'], defaultViewport: { width: 540, height: 960, deviceScaleFactor: 1, isMobile: true, hasTouch: true } });
}
export async function open(b, file, errors, requests) {
  const p = await b.newPage();
  p.on('pageerror', e => errors.push('pageerror: ' + e.message));
  p.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
  p.on('request', r => { const u = r.url(); if (!/^(data:|blob:|file:)/.test(u)) requests.push(u); });
  await p.evaluateOnNewDocument(() => { window.__ctaCount = 0; window.FbPlayableAd = { onCTAClick() { window.__ctaCount++; } }; });
  await p.goto('file://' + file, { waitUntil: 'load' });
  return p;
}
export function staticScan(file) {
  const html = fs.readFileSync(file, 'utf8'); const appCode = html.split('<script>').slice(2).join('');
  const staticExt = [/<script[^>]+src=/i, /<link[^>]+href=/i, /<iframe/i, /<img[^>]+src=["']?http/i, /url\(\s*["']?http/i].filter(r => r.test(html)).map(String);
  return { bytes: fs.statSync(file).size, staticExt, appHttp: (appCode.match(/https?:\/\//g) || []).length, appNet: /\bfetch\s*\(|XMLHttpRequest|\bimport\s*\(/.test(appCode),
    meta: (html.match(/name="wos1-config-sha" content="([0-9a-f]+)"/) || [])[1], ver: (html.match(/name="k2-version" content="([^"]+)"/) || [])[1], title: (html.match(/<title>([^<]*)/) || [])[1] };
}
// visible DOM texts (for "no new teaching text" check)
export const domTexts = p => p.evaluate(() => [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.display !== 'none' && cs.visibility !== 'hidden' && +cs.opacity > 0.05 && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()); }).map(e => e.id + ':' + [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join('')).sort());
export function mk(p, TS) {
  const st = () => p.evaluate(() => window.__WOS1.state());
  const mv = (x, z, ms = 20000) => p.evaluate((x, z, ms) => Promise.race([window.__WOS1.debug.moveTo(x, z), new Promise(r => setTimeout(() => r('timeout'), ms))]), x, z, ms);
  const wait = gs => new Promise(r => setTimeout(r, gs * 1000 / TS.v));
  const fx = () => p.evaluate(() => window.__WOS1.debug.stats());
  const has = (s, n) => (s.events || []).some(e => e.name === n);
  return { st, mv, wait, fx, has };
}
// one manual production cycle like acc124 (hunt -> legs -> raw -> grill -> roast). Returns after picking roast at g6 (hero carries roast) when belts off.
export async function cycleToRoast(h, C) {
  const Z = C.stations.zones; const bears = C.bear.positions.slice().sort((a, b) => b[0] - a[0]);
  await h.mv(1.5, -0.4); let i = 0;
  for (const [x, z] of bears.slice(0, 10)) { await h.mv(x + 1, z, 8000); await h.wait(1.2); const s = await h.st(); if (s.carry.leg >= 18 || ++i > 9) break; }
  await h.mv(1.5, -0.4); await h.mv(6, -0.4);
  await h.mv(...Z.g3_putLegs); { const te = Date.now() + 8000; while (Date.now() < te) { const q = await h.st(); if ((q.carry?.leg || 0) <= 0) break; await h.wait(.15); } await h.wait(.35); }
  await h.wait(1.9); const s = await h.st();
  if (!s.belts.belt1) { await h.wait(1); await h.mv(...Z.g4_takeRaw); await h.wait(1.5); await h.mv(...Z.g5_putGrill); { const te = Date.now() + 8000; while (Date.now() < te) { const q = await h.st(); if ((q.carry?.raw || 0) <= 0) break; await h.wait(.15); } await h.wait(.4); } await h.mv(...Z.g6_takeRoast); await h.wait(1.5); }
  else await h.wait(2.5);
}
// sell at g2 until >=48 bills then pick up at g1 (first cash). returns state after pickup
export async function sellAndPick(h, C, first) {
  const Z = C.stations.zones; await h.mv(...Z.g2_putCounter);
  if (first) { for (let k = 0; k < 120; k++) { if ((await h.fx()).bills >= 48) break; await h.wait(.1); } } else await h.wait(9);
  if (!first || (await h.fx()).bills >= 48) await h.mv(...Z.g1_cash); await h.wait(1); let s = await h.st();
  for (let k = 0; k < 30 && first && !h.has(s, 'cashPickup'); k++) { await h.wait(.5); s = await h.st(); }
  return s;
}
export function deepDiff(a, b, path = '', out = []) {
  if (JSON.stringify(a) === JSON.stringify(b)) return out;
  if (a && b && typeof a === 'object' && typeof b === 'object' && !Array.isArray(a) && !Array.isArray(b)) {
    for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) deepDiff(a[k], b[k], path ? path + '.' + k : k, out); return out; }
  out.push({ key: path, old: a === undefined ? '(无)' : a, new: b === undefined ? '(删除)' : b }); return out;
}
export async function baseConfig(b) { const p = await b.newPage(); await p.goto('file:///workspace/playable/wos1/K2_003P01_v1.2.10.html', { waitUntil: 'load' }); await new Promise(r => setTimeout(r, 800)); const c = await p.evaluate(() => JSON.parse(JSON.stringify(window.__WOS1.config))); await p.close(); return c; }
