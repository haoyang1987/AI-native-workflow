// K2_003P01_K2B v0.1.3 box 自测（复制自 acc_k2b_v012；V2c 门槛 <15%、加 V2d Lv2 可见性、V4 改为刀尺寸与 v0.1.2 一致+弹出刀笔画/颜色与贴上刀一致；2026-10-29 Asia/Shanghai 收尾执行端）。原注：K2_003P01_K2B v0.1.2 box acceptance (copy of acc_k2b_v012.mjs; +V2 outline / V4 knife / V5 badge / R1-R3 no-regression) — orig header: K2_003P01_K2B v0.1.2 box acceptance (copy of acc_k2b.mjs v0.1; K2a/K2b/K8 updated, N1-N3 added) (2026-10-28 UTC+8, Web). Real chain to first cash via debug.moveTo; upgrades paid with debug.grantCash (test-only cash, noted in STATUS).
import { launch, open, staticScan, domTexts, mk, cycleToRoast, sellAndPick, deepDiff, baseConfig } from './lib.mjs';
import { occlusion, overlap, matSnap } from './viz_v011.mjs';
import { outlineProbe, knifeMetrics, labelOverlap, snap, diffSnap, heroProbe } from './viz_v012.mjs';
import { outlineCover, knifeStroke } from './viz_v013.mjs';
const VER = process.env.K2B_VER || 'K2_003P01_K2B v0.1.3';
import fs from 'fs'; import { createHash } from 'crypto';
const FILE = process.argv[2]; const SHOTS = process.argv[3]; const CFG_TS = process.argv[4]; fs.mkdirSync(SHOTS, { recursive: true });
const OUT = SHOTS + '/_acc'; fs.mkdirSync(OUT, { recursive: true });
const log = []; const L = (...a) => { const s = a.map(x => typeof x === 'string' ? x : JSON.stringify(x)).join(' '); log.push(s); console.log(s); };
const R = {}; const ok = (k, pass, d) => { R[k] = { pass: !!pass, d }; L(pass ? 'PASS' : 'FAIL', k, d ?? ''); };
const base = JSON.parse(fs.readFileSync(new URL('./base_texts.json', import.meta.url)));
const sc = staticScan(FILE); const cfgSha = createHash('sha256').update(fs.readFileSync(CFG_TS)).digest('hex');
ok('S1 size<=2MiB & version ' + VER, sc.bytes <= 2097152 && sc.ver === VER && sc.title === VER, { bytes: sc.bytes, ver: sc.ver, title: sc.title });
ok('S2 CONFIG SHA = sha256(src/config.ts), != v1.2.10', sc.meta === cfgSha && cfgSha !== '4f8969caa1fc34acae5d4e33d2a24de3bc5eafbb23829519e93bf97707738db3', { meta: sc.meta, cfgSha });
const b = await launch(); const errors = [], requests = [];
// ---- opening t=1s / t=3s (fresh page, real time) ----
{ const p = await open(b, FILE, errors, requests); const T0 = Date.now();
  await new Promise(r => setTimeout(r, Math.max(0, 1000 - (Date.now() - T0)))); const t1 = await domTexts(p); await p.screenshot({ path: SHOTS + '/K2B13box_01_open_t1s.png' });
  await new Promise(r => setTimeout(r, Math.max(0, 3000 - (Date.now() - T0)))); const t3 = await domTexts(p); await p.screenshot({ path: SHOTS + '/K2B13box_01b_open_t3s.png' });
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
  await p.evaluate(() => window.__WOS1.debug.setTimeScale(1)); await h.mv(21.0, 4.0); await new Promise(r => setTimeout(r, 900)); await p.screenshot({ path: SHOTS + '/K2B13box_02_firstcash_3stickers.png' }); await p.evaluate(() => window.__WOS1.debug.setTimeScale(4));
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
  const OC = await occlusion(p, ['u_cutter', 'u_grill', 'u_counter']); R.occlusion = OC; L('occlusion', OC);
  // N1 extra views: hero off the stickers so u_cutter / u_counter are fully on screen; keep per sticker the view with most occluded grid points
  const OCV = { at_21_4: OC }; for (const [nm, xz] of [['at_12_6', [12, 6]], ['at_20_-3', [20, -3]], ['at_28_4', [28, 4]]]) { await h.mv(xz[0], xz[1]); await new Promise(r => setTimeout(r, 600)); OCV[nm] = await occlusion(p, ['u_cutter', 'u_grill', 'u_counter']); await p.screenshot({ path: SHOTS + '/_acc/K2B13box_N1_view_' + nm + '.png' }); } R.occlusionViews = OCV; L('occlusionViews', OCV);
  const best = Object.fromEntries(['u_cutter', 'u_grill', 'u_counter'].map(id => { let bv = null, bn = null; for (const [nm, o] of Object.entries(OCV)) if (!o[id].error && (!bv || o[id].nOcc > bv.nOcc)) { bv = o[id]; bn = nm; } return [id, { view: bn, ...bv }]; })); R.occBest = best;
  await h.mv(21.0, 4.0); await new Promise(r => setTimeout(r, 600));
  const bro = await p.evaluate(() => { const T = window.__WOS1.debug.three, C = window.__WOS1.config.v12.stickers; const o = {}; for (const id of ['u_cutter', 'u_grill', 'u_counter']) { let m = -1e9; T.scene.getObjectByName(C[id].building).traverse(q => { if (q.isMesh) m = Math.max(m, q.renderOrder); }); o[id] = m; } return o; });
  ok('K2a upgrade stickers on ground layer (y<0.3), drawn over facility (depthTest off, transparent, renderOrder > facility)', Object.entries(ov).every(([id, o]) => o.y != null && o.y < .3 && OC[id].depthTest === false && OC[id].renderOrder > bro[id]), { y: Object.fromEntries(Object.entries(ov).map(([k, o]) => [k, o.y])), OC: Object.fromEntries(Object.entries(OC).map(([k, o]) => [k, { ro: o.renderOrder, dt: o.depthTest }])), facilityRO: bro });
  ok('K2b price centre visible on screen (pixel toggle at sticker grid: >=90% points change, all 3 stickers)', Object.values(OC).every(o => o.nAll > 20 && o.nAllVis / o.nAll >= .9), Object.fromEntries(Object.entries(OC).map(([k, o]) => [k, o.nAllVis + '/' + o.nAll])));
  ok('N1 u_cutter/u_counter no longer occluded (7x7 grid: where camera ray hits the facility first, sticker still shows: pixel changes when sticker hidden, or unchanged when facility hidden)', Object.values(OCV).every(v => Object.values(v).every(o => o.error || o.nOccVis === o.nOcc)) && ['u_cutter', 'u_counter'].every(id => best[id].nOcc > 0), Object.fromEntries(Object.entries(best).map(([k, o]) => [k, { view: o.view, occludedPts: o.nOcc, visibleOfThose: o.nOccVis, by: o.occBy, bad: o.hiddenOccluded }])));
  await p.screenshot({ path: SHOTS + '/_acc/K2B13box_N1_occlusion_view.png' }); }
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
const bmat = () => p.evaluate(() => { const sc = window.__WOS1.debug.three.scene, o = {}; for (const nm of ['cutter_qierouji', 'grill_kaorouji', 'counter_shoumaizhuo']) sc.getObjectByName(nm).traverse(q => { if (q.isMesh) { const m = Array.isArray(q.material) ? q.material[0] : q.material; o[nm + '/' + (q.name || q.uuid)] = { u: m.uuid, c: m.color?.getHexString(), e: m.emissive?.getHexString() }; } }); return o; });
const hexL = h => { if (!h) return 0; const n = parseInt(h, 16); return (Math.max(n >> 16 & 255, n >> 8 & 255, n & 255) + Math.min(n >> 16 & 255, n >> 8 & 255, n & 255)) / 510; };
const bmatDiff = (a, b2) => { const swap = [], col = [], white = []; for (const k of Object.keys(a)) { if (!b2[k]) continue; if (a[k].u !== b2[k].u) swap.push(k); if (a[k].c !== b2[k].c) { col.push([k, a[k].c, b2[k].c]); if (hexL(b2[k].c) - hexL(a[k].c) > .15 || (b2[k].c === 'ffffff' && a[k].c !== 'ffffff')) white.push(k); } if (a[k].e !== b2[k].e && hexL(b2[k].e) > .3) white.push(k + ':emissive'); } return { swap, col, white }; };
const MAT0 = await matSnap(p); R.fxSeen = {}; R.outline = {}; R.knife = {}; R.badge = {}; R.hero = {}; R.ring = {}; const S0 = await snap(p); const BM0 = await bmat();
const order = [['u_cutter', 'cutter'], ['u_grill', 'grill'], ['u_counter', 'counter']]; const lvShots = {};
const ms = {};
for (const [id, key] of order) { const pos = C.stickers[id].pos; lvShots[key] = [];
  for (let lv = 1; lv <= 3; lv++) { if (key === 'cutter') await p.evaluate(() => window.__WOS1.debug.setTimeScale(1)); await h.mv(pos[0], pos[1]); const tw = Date.now(); let u;
    while (Date.now() - tw < 30000) { u = await p.evaluate(() => window.__WOS1.debug.upgrades()); if (u.levels[key] >= lv) break; await new Promise(r => setTimeout(r, 15)); }
    { const fx = await p.evaluate(() => { const d = window.__WOS1.debug; return d.upgradeFx ? d.upgradeFx() : null; }); R.fxSeen[key + lv] = { active: fx?.active ?? null, wall: Date.now() - tw }; if (key === 'grill' && lv === 2) await p.screenshot({ path: SHOTS + '/_acc/K2B13box_N3_upgrade_moment_grill_Lv2.png' }); }
    if (key === 'cutter') { const km = await knifeMetrics(p, id); const { padPng, iconPng, ...rest } = km; R.knife['cutter' + lv] = rest; R.stroke = R.stroke || {}; R.stroke['cutter' + lv] = await knifeStroke(p, id); if (padPng) fs.writeFileSync(`${OUT}/pad_u_cutter_Lv${lv}.png`, Buffer.from(padPng.split(',')[1], 'base64')); if (iconPng) fs.writeFileSync(`${OUT}/fxicon_knife_Lv${lv}.png`, Buffer.from(iconPng.split(',')[1], 'base64')); await p.screenshot({ path: `${SHOTS}/K2B13box_knife_moment_Lv${lv}.png` }); }
    if (key === 'grill') { R.badge['moment_grill' + lv] = await labelOverlap(p); await p.screenshot({ path: `${SHOTS}/K2B13box_grill_badge_Lv${lv}.png` }); }
    if (lv < 3) R.hero[key + lv] = await heroProbe(p, id);
    const s2 = await h.st(); if (u.milestones.includes(200) && ms[200] == null) ms[200] = { form: s2.heroForm }; if (u.milestones.includes(300) && ms[300] == null) ms[300] = { belts: s2.belts }; if (u.milestones.includes(600) && ms[600] == null) ms[600] = { d2: s2.stickers.d2.shown };
    // step off to shoot the building (camera follows hero)
    await p.evaluate(() => window.__WOS1.debug.setTimeScale(1)); const spot = { cutter: [13.5, 6.5], grill: [27.5, 7.6], counter: [28.6, -1.6] }[key]; await h.mv(spot[0], spot[1]); await new Promise(r => setTimeout(r, 900));
    const f = `${SHOTS}/_acc/K2B13box_${key}_Lv${lv}.png`; await p.screenshot({ path: f }); lvShots[key].push(f);
    { const rr = await p.evaluate((nm) => { const T = window.__WOS1.debug.three, cam = T.camera; cam.updateMatrixWorld(); const bb = new THREE.Box3().setFromObject(T.scene.getObjectByName(nm)); const cs = []; for (const x of [bb.min.x, bb.max.x]) for (const y of [bb.min.y, bb.max.y]) for (const z of [bb.min.z, bb.max.z]) { const q = new THREE.Vector3(x, y, z).project(cam); cs.push([(q.x * .5 + .5) * innerWidth, (-q.y * .5 + .5) * innerHeight]); } return [Math.min(...cs.map(c => c[0])), Math.min(...cs.map(c => c[1])), Math.max(...cs.map(c => c[0])), Math.max(...cs.map(c => c[1]))]; }, C.stickers[id].building);
      R.outline[key + lv] = { rect: rr.map(Math.round), ...(await outlineProbe(p, key, C.stickers[id].building, rr)) }; R.cover = R.cover || {}; R.cover[key + lv] = await outlineCover(p, key, C.stickers[id].building, rr); L('outline', key, lv, R.outline[key + lv], R.cover[key + lv]);
      R.badge['spot_' + key + lv] = await labelOverlap(p); const S1 = await snap(p); const BM1 = await bmat(); R.ring[key + lv] = { rings: S1.rings, bmat: bmatDiff(BM0, BM1), fx: (await p.evaluate(() => window.__WOS1.debug.upgradeFx?.()))?.active }; }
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
const LS = await p.evaluate(() => window.__WOS1.debug.levelScales ? window.__WOS1.debug.levelScales() : null); R.levelScales = LS;
const NEWS = [1.10, 1.22, 1.35], OLDS = [1.08, 1.16, 1.25]; const near = (a, b) => a.every((v, i) => Math.abs(v - b[i]) < 1e-3);
const OV = await overlap(p, { cutter: NEWS, grill: NEWS, counter: NEWS }); const OVA = await overlap(p, Object.fromEntries(['cutter', 'grill', 'counter'].map(k => [k, vs[['cutter', 'grill', 'counter'].indexOf(k)]]))); R.overlapNew = OV; R.overlapAdopted = OVA; L('overlap@1.10/1.22/1.35', OV); L('overlap@adopted', OVA);
const hsl = (hex) => { const n = parseInt(hex, 16), r = (n >> 16 & 255) / 255, g = (n >> 8 & 255) / 255, b = (n & 255) / 255, mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, d = mx - mn; if (d < 1e-6) return [0, 0, l]; const s = d / (1 - Math.abs(2 * l - 1)); let h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h /= 6; if (h < 0) h += 1; return [h, s, l]; };
const hueSame = (a, b) => { const A = hsl(a), B = hsl(b); if (A[1] < .08 && B[1] < .08) return true; if ((A[1] < .08) !== (B[1] < .08)) return false; const d = Math.abs(A[0] - B[0]); return Math.min(d, 1 - d) < .03; };
const colorKept = (c0, c1) => { if (c0 === c1) return true; const A = hsl(c0), B = hsl(c1); return hueSame(c0, c1) && Math.abs(A[1] - B[1]) < .15 && B[2] - A[2] <= .15 && B[2] >= A[2] - .02; };
const MAT3 = await matSnap(p); const tint = {}; for (const id of Object.keys(MAT3)) for (const [u, m] of Object.entries(MAT3[id])) { const m0 = MAT0[id][u]; if (m0 && m0.e !== m.e && m.e && !m.e.startsWith('000000') && !hueSame(m.e.split('@')[0], m.c || m0.c)) (tint[id] = tint[id] || []).push([m.name, m0.e, m.e, m.c]); } R.tint = tint;
const want = ['cutter', 'grill', 'counter'].map(k => OV[k].levels.some(l => l.press) ? OLDS : NEWS);
ok('K8 building scale per level = 1.10/1.22/1.35 (fallback 1.08/1.16/1.25 only where pressed), strictly up, no emissive tint vs Lv0', vs.every((a, i) => near(a, want[i]) && a[0] > 1 && a[0] < a[1] && a[1] < a[2]) && Object.keys(tint).length === 0, { measured: vs, want, levelScalesApi: LS, tint });
{ const rule = ['cutter', 'grill', 'counter'].map((k, i) => { const pressedNew = OV[k].levels.some(l => l.press); const adopted = vs[i]; const residual = OVA[k].levels.filter(l => l.press).map(l => [l.s, l.inc, l.per]); return { k, pressedNew, adopted, followsRule: near(adopted, pressedNew ? OLDS : NEWS), residualAtAdopted: residual }; }); R.N2 = rule;
  ok('N2 enlarged buildings vs neighbours (XZ bbox overlap increase vs Lv0 > 0.05 m2 = pressed): new 1.10/1.22/1.35 kept only where not pressed, pressed building fell back to 1.08/1.16/1.25', rule.every(r => r.followsRule), rule); }
{ const FX = await p.evaluate(() => window.__WOS1.debug.upgradeFx ? window.__WOS1.debug.upgradeFx() : null); R.upgradeFx = FX; const icon = { cutter: 'knife', grill: 'flame', counter: 'coin' };
  const hist = FX?.history || []; const per = Object.fromEntries(['cutter', 'grill', 'counter'].flatMap(k => [1, 2, 3].map(n => { const e = hist.find(x => x.key === k && x.level === n); return [k + n, !!(e && e.flash && e.arrows > 0 && e.icon === icon[k])]; })));
  const seen = Object.values(R.fxSeen).filter(x => x.active > 0).length;
  const colorDiff = []; for (const id of Object.keys(MAT3)) for (const [u, m] of Object.entries(MAT3[id])) { const m0 = MAT0[id][u]; if (m0 && m0.c && m.c !== m0.c) colorDiff.push([id, m.name, m0.c, m.c]); } R.colorDiff = colorDiff;
  const colorBack = Object.keys(MAT3).every(id => Object.entries(MAT3[id]).every(([u, m]) => !MAT0[id][u] || !MAT0[id][u].c || colorKept(MAT0[id][u].c, m.c)));
  ok('N3 upgrade feedback fired on all 9 upgrades (flash + arrow particles + per-building icon), live fx objects seen right after upgrade, flash colour restored', Object.values(per).every(Boolean) && seen >= 7 && (FX?.active ?? 1) === 0 && colorBack, { per, seenActive: R.fxSeen, activeAtEnd: FX?.active, colorBack, colorDiff: colorDiff.slice(0, 12), colorDiffCount: colorDiff.length }); }
// ---- v0.1.2 checks ----
{ const O = R.outline; const ks = ['cutter', 'grill', 'counter'];
  ok('V2a no LineSegments/EdgesGeometry/BoxHelper/Line in scene at any level (no wireframe)', Object.values(O).every(o => o.lines === 0 && o.edgeLines === 0 && o.boxHelpers === 0) && Object.values(O).every(o => o.shells.side.every(sd => sd === 1)), Object.fromEntries(Object.entries(O).map(([k, o]) => [k, [o.lines, o.edgeLines, o.boxHelpers, o.shells.side]])));
  ok('V2b Lv1 outline 0 px & group hidden; Lv2 gold outline px>0 (primary only); Lv3 thicker (px > Lv2) + glow shells visible', ks.every(k => O[k + 1].outlinePx === 0 && !O[k + 1].groupVisible && O[k + 2].groupVisible && O[k + 2].outlinePx > 0 && O[k + 2].shells.glowVis === 0 && O[k + 2].shells.primaryVis > 0 && O[k + 3].outlinePx > O[k + 2].outlinePx && O[k + 3].shells.glowVis > 0), Object.fromEntries(ks.map(k => [k, [1, 2, 3].map(n => ({ px: O[k + n].outlinePx, gold: O[k + n].goldPx, vis: O[k + n].groupVisible, glow: O[k + n].shells.glowVis, expand: O[k + n].shells.expand }))])));
  ok('V2c 内部金线占比 <15%（3px 腐蚀剪影内描边像素/描边像素，三栋 Lv2/Lv3）', ks.every(k => [2, 3].every(n => O[k + n].interiorFrac < .15)), Object.fromEntries(ks.map(k => [k, [2, 3].map(n => O[k + n].interiorFrac + ' (' + O[k + n].interiorPx + '/' + O[k + n].outlinePx + ')')])));
  { const CV = R.cover; ok('V2d Lv2 一眼可见：三栋 Lv2 外轮廓覆盖率 >=60% 且平均宽 >=2px（box 外边界口径）；Lv3 宽 > Lv2', ks.every(k => CV[k + 2].coverage >= .60 && CV[k + 2].avgWidthPx >= 2 && CV[k + 3].avgWidthPx > CV[k + 2].avgWidthPx), Object.fromEntries(ks.map(k => [k, [2, 3].map(n => ({ cov: CV[k + n].coverage, w: CV[k + n].avgWidthPx, codex: CV[k + n].codexOutlineStats && { interior: CV[k + n].codexOutlineStats.interiorFrac ?? CV[k + n].codexOutlineStats.interiorRatio, cov: CV[k + n].codexOutlineStats.perimeterCoverage, w: CV[k + n].codexOutlineStats.avgWidthPx } }))]))); }
  const allB = Object.entries(R.badge).flatMap(([k, arr]) => (arr || []).map(x => ({ at: k, ...x }))); const bad = allB.filter(x => x.overlap || (x.level > 0 && x.badgeRect && x.priceRect && !(x.badgeRect.right <= x.priceRect.left || x.priceRect.right <= x.badgeRect.left || x.badgeRect.bottom <= x.priceRect.top || x.priceRect.bottom <= x.badgeRect.top)));
  const grillB = allB.filter(x => x.id === 'u_grill' && x.level > 0);
  ok('V5 Lv badge never overlaps price rect (labelOverlap() + own rect test, all samples; grill Lv1-3 sampled)', allB.length > 0 && bad.length === 0 && [1, 2, 3].every(n => grillB.some(x => x.level === n)), { samples: allB.length, bad: bad.slice(0, 4), grill: grillB.filter((x, i, a) => a.findIndex(y => y.level === x.level) === i).map(x => ({ lv: x.level, badge: [x.badgeRect.left, x.badgeRect.top, x.badgeRect.right, x.badgeRect.bottom], price: [x.priceRect.left, x.priceRect.top, x.priceRect.right, x.priceRect.bottom] })) });
  { const km = Object.values(R.knife).map(k => k.meas); const B12 = { cutter1: { fx: 14.89, pad: 16.1 }, cutter2: { fx: 14.89, pad: 16.31 }, cutter3: { fx: 14.88, pad: 16.3 } }; // v0.1.2 box run_v012.log 同法实测
    const sz = Object.fromEntries(Object.entries(R.knife).map(([k, x]) => [k, { fx: x.meas.fxKnifePx, pad: x.meas.padKnifePx, fx12: B12[k].fx, pad12: B12[k].pad, okFx: Math.abs(x.meas.fxKnifePx / B12[k].fx - 1) <= .03, okPad: Math.abs(x.meas.padKnifePx / B12[k].pad - 1) <= .03 }]));
    ok('V4a 刀尺寸与 v0.1.2 一致（弹出刀/贴上刀屏幕高度 ±3%）', km.length === 3 && R.knife.cutter1.fxAlive && Object.values(sz).every(x => x.okFx && x.okPad), sz);
    const st = R.stroke; const hexD = (a, b) => { const A = parseInt(a.slice(1), 16), B = parseInt(b.slice(1), 16); return Math.abs((A >> 16) - (B >> 16)) + Math.abs((A >> 8 & 255) - (B >> 8 & 255)) + Math.abs((A & 255) - (B & 255)); };
    const sv = Object.fromEntries(Object.entries(st).map(([k, x]) => [k, { alive: x.alive, iconStrokePx: x.iconStrokePx, padStrokePx: x.padStrokePx, ratio: x.strokeRatio, iconMean: x.icon?.mean, padMean: x.pad?.mean, colorDist: x.icon && x.pad ? hexD(x.icon.mean, x.pad.mean) : null, iconParams: x.iconParams }]));
    ok('V4b 弹出刀笔画粗细与贴上刀一致（屏幕 px 比 0.8–1.25）且深色均值色差 <=45', Object.values(sv).length === 3 && Object.values(sv).every(x => x.ratio >= .8 && x.ratio <= 1.25 && x.colorDist != null && x.colorDist <= 45), sv); }
  const hv = Object.values(R.hero); ok('R3 hero drawn over upgrade sticker (hero px changed when sticker hidden <=5% = edge AA; v0.1.1 r2 baseline 1-5px)', hv.length >= 6 && hv.every(x => !x.err && x.changedWhenStickerHidden <= Math.max(2, .05 * x.heroPtsOverSticker)) && hv.some(x => x.heroPtsOverSticker > 0), R.hero);
  const rg = Object.values(R.ring); ok('R2 no residual gold ring after upgrade (no new Ring/Torus mesh at step-off frames vs first cash)', rg.every(x => x.rings.length <= S0.rings.length), { base: S0.rings, per: Object.fromEntries(Object.entries(R.ring).map(([k, x]) => [k, x.rings.length])) });
  ok('R1 no permanent white: building meshes keep material objects (no swap), no colour brightened >0.15 L / to white, no emissive glow (step-off frames >=1s after each upgrade)', rg.every(x => x.bmat.swap.length === 0 && x.bmat.white.length === 0), Object.fromEntries(Object.entries(R.ring).map(([k, x]) => [k, { swap: x.bmat.swap.length, white: x.bmat.white, colChanged: x.bmat.col }]))); }
// ---- d2 -> settle -> CTA ----
await p.evaluate(() => window.__WOS1.debug.setTimeScale(1)); await h.mv(...C.stickers.d2.pos, 15000); let f;
{ const tw = Date.now(); while (Date.now() - tw < 15000) { f = await h.st(); if (f.cta) break; await new Promise(r => setTimeout(r, 50)); } }
await new Promise(r => setTimeout(r, 500)); await p.screenshot({ path: SHOTS + '/K2B13box_03_settle_cta.png' });
const cta = await p.evaluate(() => window.__ctaCount);
ok('K9 d2 step -> settle (d3/d4 display) -> CTA once', f.cta && f.stage === 'S5' && f.events.some(e => e.name === 'settleStart') && f.stickers.d3.shown && f.stickers.d4.shown && f.stickers.d3.paid === 0 && cta === 1, { stage: f.stage, cta, d3: f.stickers.d3.shown });
ok('S3 no external links (static+runtime)', sc.staticExt.length === 0 && sc.appHttp === 0 && !sc.appNet && requests.length === 0, { ...sc, requests: requests.slice(0, 5) });
ok('S4 boot/run 0 pageerror/console.error', errors.length === 0, errors.slice(0, 5));
R.summary = Object.fromEntries(Object.entries(R).filter(([k, v]) => v && typeof v === 'object' && 'pass' in v).map(([k, v]) => [k, v.pass]));
R.lvShots = lvShots; fs.writeFileSync(OUT + '/acc_k2b_v013.json', JSON.stringify(R, null, 1)); fs.writeFileSync(OUT + '/acc_k2b_v013.log', log.join('\n'));
const n = Object.values(R.summary); L('DONE', n.filter(Boolean).length + '/' + n.length, R.summary);
await b.close();
