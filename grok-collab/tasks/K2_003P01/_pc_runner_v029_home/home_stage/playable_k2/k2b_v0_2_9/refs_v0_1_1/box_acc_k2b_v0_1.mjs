// K2_003P01_K2B v0.1 box acceptance (2026-10-28 UTC+8, Web). Real chain to first cash via debug.moveTo; upgrades paid with debug.grantCash (test-only cash, noted in STATUS).
import { launch, open, staticScan, domTexts, mk, cycleToRoast, sellAndPick, deepDiff, baseConfig } from './lib.mjs';
import fs from 'fs'; import { createHash } from 'crypto';
const FILE = process.argv[2]; const SHOTS = process.argv[3]; const CFG_TS = process.argv[4]; fs.mkdirSync(SHOTS, { recursive: true });
const OUT = SHOTS + '/_acc'; fs.mkdirSync(OUT, { recursive: true });
const log = []; const L = (...a) => { const s = a.map(x => typeof x === 'string' ? x : JSON.stringify(x)).join(' '); log.push(s); console.log(s); };
const R = {}; const ok = (k, pass, d) => { R[k] = { pass: !!pass, d }; L(pass ? 'PASS' : 'FAIL', k, d ?? ''); };
const base = JSON.parse(fs.readFileSync(new URL('./base_texts.json', import.meta.url)));
const sc = staticScan(FILE); const cfgSha = createHash('sha256').update(fs.readFileSync(CFG_TS)).digest('hex');
ok('S1 size<=2MiB & version K2_003P01_K2B v0.1', sc.bytes <= 2097152 && sc.ver === 'K2_003P01_K2B v0.1', { bytes: sc.bytes, ver: sc.ver, title: sc.title });
ok('S2 CONFIG SHA = sha256(src/config.ts), != v1.2.10', sc.meta === cfgSha && cfgSha !== '4f8969caa1fc34acae5d4e33d2a24de3bc5eafbb23829519e93bf97707738db3', { meta: sc.meta, cfgSha });
const b = await launch(); const errors = [], requests = [];
// ---- opening t=1s / t=3s (fresh page, real time) ----
{ const p = await open(b, FILE, errors, requests); const T0 = Date.now();
  await new Promise(r => setTimeout(r, Math.max(0, 1000 - (Date.now() - T0)))); const t1 = await domTexts(p); await p.screenshot({ path: SHOTS + '/K2B_01_open_t1s.png' });
  await new Promise(r => setTimeout(r, Math.max(0, 3000 - (Date.now() - T0)))); const t3 = await domTexts(p); await p.screenshot({ path: SHOTS + '/K2B_01b_open_t3s.png' });
  const s = await p.evaluate(() => window.__WOS1.state());
  ok('O1 first 3s = v1.2.10 opening, no new text', JSON.stringify(t1) === JSON.stringify(base.t1) && JSON.stringify(t3) === JSON.stringify(base.t3) && s.stage === 'S0' && !Object.values(s.stickers).some(x => x.shown), { t1, t3, stage: s.stage });
  await p.close(); }
const p = await open(b, FILE, errors, requests); await new Promise(r => setTimeout(r, 2000));
const TS = { v: 4 }; await p.evaluate(ts => window.__WOS1.debug.setTimeScale(ts), 4); const h = mk(p, TS);
const C = await p.evaluate(() => window.__WOS1.config.v12);
const BASECFG = await baseConfig(b); const NEWCFG = await p.evaluate(() => JSON.parse(JSON.stringify(window.__WOS1.config))); R.configDiff = deepDiff(BASECFG, NEWCFG); L('configDiff', R.configDiff.map(d => d.key));
{ const allowed = /^v12\.(stickers\.(firstCashReveal|u_cutter|u_grill|u_counter|d1\.shownAtStartOfS2|d5\.shownAtStartOfS2|d2\.appearOn)|milestones)$/; ok('C0 CONFIG diff only approved keys', R.configDiff.length > 0 && R.configDiff.every(d => allowed.test(d.key)), R.configDiff.map(d => d.key)); }
// ---- CONFIG key-by-key vs spec ----
{ const S = C.stickers; const eq = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  const want = { firstCashReveal: ['u_cutter', 'u_grill', 'u_counter'],
    u_cutter: { pos: [16.8, 2.8], building: 'cutter_qierouji', levels: [{ cost: 200, legsPerRaw: 2, timeMul: 0.70 }, { cost: 350, legsPerRaw: 2, timeMul: 0.50 }, { cost: 550, legsPerRaw: 1, timeMul: 0.35 }] },
    u_grill: { pos: [24.5, 11.2], building: 'grill_kaorouji', levels: [{ cost: 300, roastMul: 0.75 }, { cost: 450, roastMul: 0.55 }, { cost: 650, roastMul: 0.40 }] },
    u_counter: { pos: [24.0, 0.7], building: 'counter_shoumaizhuo', levels: [{ cost: 200, revenueMul: 1.25 }, { cost: 400, revenueMul: 1.50 }, { cost: 600, revenueMul: 2.00 }] },
    milestones: { cumSpend: [200, 300, 600], effects: ['heroToYouJin', 'bothBelts', 'revealSettle'] } };
  const got = { firstCashReveal: S.firstCashReveal, u_cutter: S.u_cutter, u_grill: S.u_grill, u_counter: S.u_counter, milestones: C.milestones };
  const per = Object.fromEntries(Object.keys(want).map(k => [k, eq(got[k], want[k])]));
  ok('C1 CONFIG new keys = spec §6', Object.values(per).every(Boolean), per);
  ok('C2 d1/d5 shownAtStartOfS2=false, d2 settle/600 appearOn milestone, payStep 5', S.d1.shownAtStartOfS2 === false && S.d5.shownAtStartOfS2 === false && S.d2.effect === 'settle' && S.d2.cost === 600 && S.d2.appearOn === 'milestone' && S.payStep === 5, { d1: S.d1, d5: S.d5, d2: S.d2 }); }
// ---- real chain to first cash ----
let s; const tc = Date.now();
for (let c = 0; c < 8; c++) { await cycleToRoast(h, C); s = await sellAndPick(h, C, true); if (h.has(s, 'cashPickup')) break; }
L('firstCash wall', (Date.now() - tc) / 1000, s.cash);
{ const ev = s.events; const tCash = (ev.find(e => e.name === 'cashPickup') || {}).t; const shownT = ['u_cutter', 'u_grill', 'u_counter'].map(k => (ev.find(e => e.name === 'stickerShown:' + k) || {}).t);
  await p.evaluate(() => window.__WOS1.debug.setTimeScale(1)); await h.mv(21.0, 4.0); await new Promise(r => setTimeout(r, 900)); await p.screenshot({ path: SHOTS + '/K2B_02_firstcash_3stickers.png' }); await p.evaluate(() => window.__WOS1.debug.setTimeScale(4));
  const k = s.stickers;
  ok('K1 first cash -> u_cutter/u_grill/u_counter same frame; d1/d5/d2 hidden', tCash != null && shownT.every(t => t === tCash) && k.u_cutter.shown && k.u_grill.shown && k.u_counter.shown && !k.d1.shown && !k.d5.shown && !k.d2.shown, { tCash, shownT, d1: k.d1.shown, d5: k.d5.shown, d2: k.d2.shown });
  // sticker layer vs facility: sticker on ground with depthTest (facility drawn over it), XZ overlap info, price centre not hidden behind facility on screen
  const ov = await p.evaluate(() => { const T = window.__WOS1.debug.three, C = window.__WOS1.config.v12.stickers, cam = T.camera; cam.updateMatrixWorld(); const out = {};
    const scr = (v) => { const q = v.clone().project(cam); return [(q.x * .5 + .5) * innerWidth, (-q.y * .5 + .5) * innerHeight]; };
    for (const id of ['u_cutter', 'u_grill', 'u_counter']) { let st = null; T.scene.traverse(o => { if (!st && o.isMesh && o.visible && Math.hypot(o.position.x - C[id].pos[0], o.position.z - C[id].pos[1]) < .05 && o.position.y < .5) st = o; });
      const g = T.scene.getObjectByName(C[id].building); const a = st ? new THREE.Box3().setFromObject(st) : null, bb = new THREE.Box3().setFromObject(g);
      const ix = a ? Math.max(0, Math.min(a.max.x, bb.max.x) - Math.max(a.min.x, bb.min.x)) : null, iz = a ? Math.max(0, Math.min(a.max.z, bb.max.z) - Math.max(a.min.z, bb.min.z)) : null;
      // building screen rect from its 8 bbox corners
      const cs = []; for (const x of [bb.min.x, bb.max.x]) for (const y of [bb.min.y, bb.max.y]) for (const z of [bb.min.z, bb.max.z]) cs.push(scr(new THREE.Vector3(x, y, z)));
      const rect = [Math.min(...cs.map(c => c[0])), Math.min(...cs.map(c => c[1])), Math.max(...cs.map(c => c[0])), Math.max(...cs.map(c => c[1]))];
      const pc = scr(new THREE.Vector3(C[id].pos[0], .14, C[id].pos[1]));
      // raycast from camera through sticker centre: first hit = sticker (visible) or a facility mesh (hidden)
      const rc = new THREE.Raycaster(); const nd = new THREE.Vector3(C[id].pos[0], .14, C[id].pos[1]).project(cam); rc.setFromCamera(new THREE.Vector2(nd.x, nd.y), cam);
      const anc = (o) => { for (let q = o; q; q = q.parent) { if (/^(hero|carryStack|transitItem)/.test(q.name || '')) return true; if (!q.visible) return true; } return false; }; const hits = rc.intersectObjects(T.scene.children, true).filter(hh => hh.object.visible && hh.object.isMesh && !anc(hh.object)); let first = null; for (const hh of hits) { let o = hh.object, nm = o.name; while (o && !nm) { o = o.parent; nm = o?.name; } first = { name: nm || '(anon)', isSticker: hh.object === st }; break; }
      out[id] = { y: st ? +st.position.y.toFixed(2) : null, depthTest: st ? st.material.depthTest !== false : null, renderOrder: st?.renderOrder, sticker: a ? [a.min.x, a.min.z, a.max.x, a.max.z].map(v => +v.toFixed(2)) : null, building: [bb.min.x, bb.min.z, bb.max.x, bb.max.z].map(v => +v.toFixed(2)), xzOverlapArea: a ? +(ix * iz).toFixed(2) : null, stickerArea: a ? +((a.max.x - a.min.x) * (a.max.z - a.min.z)).toFixed(2) : null, priceCentreFirstHit: first }; } return out; });
  R.overlap = ov;
  ok('K2a upgrade stickers on ground layer, facility drawn over (sticker never covers facility)', Object.values(ov).every(o => o.y != null && o.y < .3 && o.depthTest), ov);
  ok('K2b sticker price centre not hidden by facility (camera ray hits sticker first, hero/carry ignored)', Object.values(ov).every(o => o.priceCentreFirstHit && o.priceCentreFirstHit.isSticker), Object.fromEntries(Object.entries(ov).map(([k, o]) => [k, o.priceCentreFirstHit]))); }
// ---- baseline effect measurements (Lv0) ----
const meas = () => p.evaluate(async () => {
  const W = window.__WOS1; const ev = () => W.state().events; const wt = () => W.debug.stats().worldTime; const sleep = ms => new Promise(r => setTimeout(r, ms));
  // cutter: put 6 legs straight on the table, count rawOut within 7 s game
  const idle = async () => { for (let k = 0; k < 400; k++) { if (V12Table.leg === 0 && !V12ProcJobs.length && !V12TransitItems.length) break; await sleep(25); } }; await idle(); V12CutterLegs = 0; const n0 = ev().filter(e => e.name === 'rawOut').length; V12Table.leg += 6; const t0 = wt(); while (wt() - t0 < 7) await sleep(30); const raw = ev().filter(e => e.name === 'rawOut').length - n0;
  // grill: one piece, world time to roastOut
  await idle(); const r0 = ev().filter(e => e.name === 'roastOut').length; const g0 = wt(); v12GrillIn(); let gdt = null; while (wt() - g0 < 3) { if (ev().filter(e => e.name === 'roastOut').length > r0) { gdt = ev().filter(e => e.name === 'roastOut').slice(-1)[0].t - g0; break; } await sleep(10); }
  // counter: bills added for one paying customer
  const keep = V12Table.bills; V12Table.bills = 0; v12SpawnCashDrop(); const bills = V12Table.bills; V12Table.bills = keep; v12SyncBillPile();
  return { rawOutFor6Legs: raw, grillDelay: gdt == null ? null : +gdt.toFixed(3), billsPerCustomer: bills };
});
await p.evaluate(() => window.__WOS1.debug.setTimeScale(1));
R.eff = { L0: await meas() }; L('eff L0', R.eff.L0);
// ---- upgrades with test cash ----
await p.evaluate(() => window.__WOS1.debug.grantCash(5000)); await p.evaluate(() => window.__WOS1.debug.setTimeScale(4));
const order = [['u_cutter', 'cutter'], ['u_grill', 'grill'], ['u_counter', 'counter']]; const lvShots = {};
const ms = {};
for (const [id, key] of order) { const pos = C.stickers[id].pos; lvShots[key] = [];
  for (let lv = 1; lv <= 3; lv++) { await h.mv(pos[0], pos[1]); const tw = Date.now(); let u;
    while (Date.now() - tw < 30000) { u = await p.evaluate(() => window.__WOS1.debug.upgrades()); if (u.levels[key] >= lv) break; await new Promise(r => setTimeout(r, 40)); }
    const s2 = await h.st(); if (u.milestones.includes(200) && ms[200] == null) ms[200] = { form: s2.heroForm }; if (u.milestones.includes(300) && ms[300] == null) ms[300] = { belts: s2.belts }; if (u.milestones.includes(600) && ms[600] == null) ms[600] = { d2: s2.stickers.d2.shown };
    // step off to shoot the building (camera follows hero)
    await p.evaluate(() => window.__WOS1.debug.setTimeScale(1)); const spot = { cutter: [13.5, 6.5], grill: [27.5, 7.6], counter: [28.6, -1.6] }[key]; await h.mv(spot[0], spot[1]); await new Promise(r => setTimeout(r, 900));
    const f = `${SHOTS}/_acc/K2B_${key}_Lv${lv}.png`; await p.screenshot({ path: f }); lvShots[key].push(f);
    const vis = await p.evaluate((nm) => { const g = window.__WOS1.debug.three.scene.getObjectByName(nm); return { scale: +g.scale.x.toFixed(3), lvl: g.userData.upgradeLevel ?? null }; }, C.stickers[id].building);
    const scrB = await p.evaluate((nm) => { const T = window.__WOS1.debug.three, cam = T.camera; cam.updateMatrixWorld(); const bb = new THREE.Box3().setFromObject(T.scene.getObjectByName(nm)); const cs = []; for (const x of [bb.min.x, bb.max.x]) for (const y of [bb.min.y, bb.max.y + 1.5]) for (const z of [bb.min.z, bb.max.z]) { const q = new THREE.Vector3(x, y, z).project(cam); cs.push([(q.x * .5 + .5) * innerWidth, (-q.y * .5 + .5) * innerHeight]); } return [Math.min(...cs.map(c => c[0])), Math.min(...cs.map(c => c[1])), Math.max(...cs.map(c => c[0])), Math.max(...cs.map(c => c[1]))]; }, C.stickers[id].building);
    if (key === 'counter') { await h.mv(28.6, -3.5); await h.mv(18, -3.5); } await h.mv(12, -0.4); const u2 = await p.evaluate(() => window.__WOS1.debug.upgrades());
    R.eff[key + 'L' + lv] = { level: u2.levels[key], cum: u2.cumSpend, vis, rect: scrB, ...(await meas()) }; L('lvl', key, lv, R.eff[key + 'L' + lv]);
    await p.evaluate(() => window.__WOS1.debug.setTimeScale(4)); } }
const U = await p.evaluate(() => window.__WOS1.debug.upgrades()); R.upgrades = U;
const ev = (await h.st()).events.map(e => e.name);
ok('K3 three buildings Lv3 via payStep 5 sticker pay, events upgrade:*:1..3', U.levels.cutter === 3 && U.levels.grill === 3 && U.levels.counter === 3 && U.cumSpend === 200 + 350 + 550 + 300 + 450 + 650 + 200 + 400 + 600 && [1, 2, 3].every(n => ['cutter', 'grill', 'counter'].every(k => ev.includes(`upgrade:${k}:${n}`))), { levels: U.levels, cum: U.cumSpend });
const E = R.eff; const g = k => E[k];
ok('K4 cutter legsPerRaw 3->2->2->1 (rawOut per 6 legs 2,3,3,6)', E.L0.rawOutFor6Legs === 2 && g('cutterL1').rawOutFor6Legs === 3 && g('cutterL2').rawOutFor6Legs === 3 && g('cutterL3').rawOutFor6Legs === 6, [E.L0.rawOutFor6Legs, g('cutterL1').rawOutFor6Legs, g('cutterL2').rawOutFor6Legs, g('cutterL3').rawOutFor6Legs]);
const gd = [E.L0.grillDelay, g('grillL1').grillDelay, g('grillL2').grillDelay, g('grillL3').grillDelay]; const gw = [1, .75, .55, .40].map(m => .9333 * m);
ok('K5 grill roast time x1/.75/.55/.40 (±0.06s)', gd.every((d, i) => d != null && Math.abs(d - gw[i]) <= .06), { got: gd, want: gw.map(v => +v.toFixed(3)) });
const bl = [E.L0.billsPerCustomer, g('counterL1').billsPerCustomer, g('counterL2').billsPerCustomer, g('counterL3').billsPerCustomer];
ok('K6 counter bills per customer 4->5->6->8 (x1.25/1.5/2.0)', JSON.stringify(bl) === '[4,5,6,8]', bl);
ok('K7 milestones 200 youjin / 300 belts / 600 d2 (auto, no d1/d5 pay)', ms[200]?.form === 'youjin' && ms[300]?.belts?.belt1 && ms[300]?.belts?.belt2 && ms[600]?.d2 === true && !ev.includes('stickerDone:d1') && !ev.includes('stickerDone:d5') && ev.includes('milestone:200') && ev.includes('milestone:300') && ev.includes('milestone:600'), ms);
const vs = ['cutter', 'grill', 'counter'].map(k => [1, 2, 3].map(n => g(k + 'L' + n).vis.scale));
ok('K8 building visual changes per level (scale strictly up Lv1<Lv2<Lv3)', vs.every(a => a[0] > 1 && a[0] < a[1] && a[1] < a[2]), vs);
// ---- d2 -> settle -> CTA ----
await p.evaluate(() => window.__WOS1.debug.setTimeScale(1)); await h.mv(...C.stickers.d2.pos, 15000); let f;
{ const tw = Date.now(); while (Date.now() - tw < 15000) { f = await h.st(); if (f.cta) break; await new Promise(r => setTimeout(r, 50)); } }
await new Promise(r => setTimeout(r, 500)); await p.screenshot({ path: SHOTS + '/K2B_03_settle_cta.png' });
const cta = await p.evaluate(() => window.__ctaCount);
ok('K9 d2 step -> settle (d3/d4 display) -> CTA once', f.cta && f.stage === 'S5' && f.events.some(e => e.name === 'settleStart') && f.stickers.d3.shown && f.stickers.d4.shown && f.stickers.d3.paid === 0 && cta === 1, { stage: f.stage, cta, d3: f.stickers.d3.shown });
ok('S3 no external links (static+runtime)', sc.staticExt.length === 0 && sc.appHttp === 0 && !sc.appNet && requests.length === 0, { ...sc, requests: requests.slice(0, 5) });
ok('S4 boot/run 0 pageerror/console.error', errors.length === 0, errors.slice(0, 5));
R.summary = Object.fromEntries(Object.entries(R).filter(([k, v]) => v && typeof v === 'object' && 'pass' in v).map(([k, v]) => [k, v.pass]));
R.lvShots = lvShots; fs.writeFileSync(OUT + '/acc_k2b.json', JSON.stringify(R, null, 1)); fs.writeFileSync(OUT + '/acc_k2b.log', log.join('\n'));
const n = Object.values(R.summary); L('DONE', n.filter(Boolean).length + '/' + n.length, R.summary);
await b.close();
