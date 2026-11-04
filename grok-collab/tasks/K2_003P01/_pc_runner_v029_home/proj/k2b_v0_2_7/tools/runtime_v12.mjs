// WOS1 v1.2 runtime gate (headless Chrome). Owned by Web. Do not edit.
// v1.2.4: cash visit follows the 48-bill prompt (see chain()).
// v1.2.1 (2026-10-20 UTC+8, Web): first cash needs >=48 bills on the counter (CONFIG.v12.cash) -> loop hunt+chain until first pickup; checks first pickup >= 240.
// usage: node tools/runtime_v12.mjs [--full]   -> prints JSON, exit 1 on failure. Shots in shots_v12/.
import { createRequire } from 'node:module';
import { resolve, join } from 'node:path';
import { mkdirSync, writeFileSync } from 'node:fs';
const require = createRequire(import.meta.url);
const puppeteer = require('C:\\Users\\Administrator\\playable_k2\\k2_three\\node_modules\\puppeteer-core');
const root = resolve(process.cwd()); const FULL = process.argv.includes('--full');
const out = join(root, 'shots_v12'); mkdirSync(out, { recursive: true });
const browser = await puppeteer.launch({ headless: true, executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required'] });
const fails = []; const t = (n, ok, d = '') => { if (!ok) fails.push(n + (d ? ': ' + d : '')); };
const errors = [], requests = [];
const page = await browser.newPage();
await page.setViewport({ width: 540, height: 1170, deviceScaleFactor: 1, isMobile: true, hasTouch: true });
page.on('pageerror', (e) => errors.push('page: ' + e.message));
page.on('console', (m) => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
page.on('request', (r) => { if (!/^(data:|blob:|file:)/.test(r.url())) requests.push(r.url()); });
await page.goto('file:///' + join(root, 'dist', 'wos1_three_v1.2.html').replace(/\\/g, '/'), { waitUntil: 'load' });
await new Promise((r) => setTimeout(r, 2500));
const rb = await page.evaluate(() => {
  const T = window.__WOS1?.debug?.three; if (!T || !T.camera || !T.scene || !T.renderer) return { missing: true };
  const c = T.camera; c.updateMatrixWorld(); const d = new THREE.Vector3(); c.getWorldDirection(d);
  const pitch = Math.asin(-d.y) * 180 / Math.PI, yaw = Math.atan2(-d.x, -d.z) * 180 / Math.PI;
  const s = window.__WOS1.state(); const hp = new THREE.Vector3(s.hero.x, 1.4, s.hero.z).project(c);
  const ray = (nx, ny) => { const o = new THREE.Vector3(nx, ny, -1).unproject(c), e = new THREE.Vector3(nx, ny, 1).unproject(c); const k = o.y / (o.y - e.y); return o.clone().lerp(e, k); };
  const tl = ray(-1, 1), br = ray(1, -1), bl = ray(-1, -1);
  let draws = T.renderer.info.render.calls, tris = T.renderer.info.render.triangles;
  return { type: c.type, isOrtho: !!c.isOrthographicCamera, halfH: (c.top - c.bottom) / 2 / c.zoom, halfW: (c.right - c.left) / 2 / c.zoom, pitch, yaw,
    heroNdc: [hp.x, hp.y], groundW: Math.abs(bl.z - br.z), groundD: Math.abs(tl.x - bl.x), draws, tris, reported: window.__WOS1.camera() };
});
t('debug.three exposed', !rb.missing);
if (!rb.missing) {
  t('ortho', rb.isOrtho); t('halfH 18', Math.abs(rb.halfH - 18) < 0.05, rb.halfH); t('pitch 45', Math.abs(rb.pitch - 45) < 0.2, rb.pitch);
  t('looks -x', Math.abs(rb.yaw - 90) < 0.5 || Math.abs(rb.yaw + 270) < 0.5, rb.yaw);
  t('hero on screen', Math.abs(rb.heroNdc[0]) < 0.9 && Math.abs(rb.heroNdc[1]) < 0.9, JSON.stringify(rb.heroNdc));
  t('ground 16.6 wide', Math.abs(rb.groundW - 16.61) < 0.15, rb.groundW); t('ground 50.9 deep', Math.abs(rb.groundD - 50.91) < 0.3, rb.groundD);
  t('scene drawn (>60 draw calls)', rb.draws > 60, rb.draws);
  t('reported camera matches real', Math.abs(rb.reported.pitchDeg - rb.pitch) < 0.2 && Math.abs(rb.reported.orthoHeight - rb.halfH) < 0.05);
}
await page.screenshot({ path: join(out, 't0s.png') });
const st = () => page.evaluate(() => window.__WOS1.state());
const ev = (s) => (s.events || []).map((e) => e.name);
const mv = (x, z) => page.evaluate((x, z) => Promise.race([window.__WOS1.debug.moveTo(x, z), new Promise((r) => setTimeout(() => r('timeout'), 15000))]), x, z);
const TS = 4; await page.evaluate((k) => window.__WOS1.debug.setTimeScale(k), TS);
const W = (s) => new Promise((r) => setTimeout(r, s * 1000 / TS));
const C = await page.evaluate(() => window.__WOS1.config.v12); const Z = C.stations.zones;
let s; const near = C.bear.positions.slice().sort((a, b) => b[0] - a[0]).slice(0, 8);
async function hunt() { await mv(1.5, -0.4); for (const [x, z] of near) { await mv(x + 1, z); await W(1); s = await st(); if (s.carry.leg >= 12) break; } await mv(1.5, -0.4); await mv(8, -0.4); }
async function chain(manual) {
  await mv(...Z.g3_putLegs); await W(3);
  if (manual) { await mv(...Z.g4_takeRaw); await W(2); await mv(...Z.g5_putGrill); await W(2); await mv(...Z.g6_takeRoast); await W(2); }
  await mv(...Z.g2_putCounter); for (let k = 0; k < 100; k++) { const b = await page.evaluate(() => ({ b: window.__WOS1.debug.stats().bills, p: window.__WOS1.state().events.some((e) => e.name === 'cashPickup') })); if (!b.p && b.b >= 48) break; await W(.1); }
  // v1.2.4 (2026-10-20 UTC+8, Web): pickup is no longer gated (original DoGreenOver); go to cash like a player following the 48-bill guide prompt
  const q = await page.evaluate(() => ({ b: window.__WOS1.debug.stats().bills, e: window.__WOS1.state().events.map((e) => e.name) })); if (q.e.includes('cashPickup') || q.b >= 48) { await mv(...Z.g1_cash); await W(3); }
}
await hunt(); s = await st(); await page.screenshot({ path: join(out, 'hunt.png') });
t('firstHit', ev(s).includes('firstHit')); t('legPickup', ev(s).includes('legPickup')); t('hp > 0 after hunt', s.hp > 0, s.hp);
t('hero back inside', s.hero.x > 3.7, JSON.stringify(s.hero));
for (let i = 0; i < 12; i++) { await chain(true); s = await st(); if (ev(s).includes('cashPickup')) break; await hunt(); }
await page.screenshot({ path: join(out, 'chain.png') });
const fx1 = await page.evaluate(() => window.__WOS1.debug.stats ? window.__WOS1.debug.stats() : {});
t('first pickup reads 240 (48 bills)', fx1.firstPickupCash >= 240 && fx1.firstPickupCash <= 260, fx1.firstPickupCash);
for (const e of ['legToTable', 'rawOut', 'rawPicked', 'grillIn', 'roastOut', 'counterPut', 'sale', 'cashPickup']) t('event ' + e, ev(s).includes(e));
t('first cash reveals d1+d5', s.stickers.d1.shown && s.stickers.d5.shown && !s.stickers.d2.shown && !s.stickers.d3.shown, JSON.stringify(s.stickers));
let res = { readback: rb, firstPickup: { cash: fx1.firstPickupCash, bills: fx1.firstPickupBills }, afterChain: { stage: s.stage, cash: s.cash, stickers: s.stickers, events: ev(s) } };
if (FULL) {
  const t0 = Date.now();
  while (Date.now() - t0 < 900000) {
    s = await st(); if (s.stage === 'S4' || s.stage === 'S5') break;
    for (const k of ['d5', 'd1', 'd2']) { const d = s.stickers[k]; if (d.shown && !d.done && s.cash >= 5) { await mv(...C.stickers[k].pos); await W(4); s = await st(); } }
    if (s.stage === 'S4') break;
    await hunt(); await chain(!s.belts.belt1);
  }
  await page.evaluate(() => window.__WOS1.debug.setTimeScale(1)); await new Promise((r) => setTimeout(r, 6000)); s = await st();
  t('reached S5', s.stage === 'S5' && s.cta, s.stage); t('lingNai', s.heroForm === 'lingNai'); t('d3/d4 shown', s.stickers.d3.shown && s.stickers.d4.shown);
  for (const e of ['beltsDropped', 'heroYouJin', 'settleStart', 'camera1', 'woof', 'camera2', 'cameraBack', 'heroLingNai', 'cta']) t('event ' + e, ev(s).includes(e));
  await page.screenshot({ path: join(out, 'end.png') }); res.full = { stage: s.stage, events: ev(s) };
}
t('no page/console errors', errors.length === 0, errors.slice(0, 5).join(' | '));
t('no network requests', requests.length === 0, requests.slice(0, 3).join(' '));
await browser.close();
const report = { status: fails.length ? 'FAIL' : 'PASS', failures: fails.length, fails, errors: errors.slice(0, 10), ...res };
writeFileSync(join(out, 'runtime.json'), JSON.stringify(report, null, 1));
console.log(JSON.stringify(report, null, 1)); process.exit(fails.length ? 1 : 0);
