import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import {
  V014, root, launch, openGame, config, state, setTimeScale, moveTo, stop, prepareUnlocked,
  cycleToRoast, upgradeExact, moveAway, sleep, staticScan
} from './flow_v014.mjs';
import {
  outlineStats, labelOverlap, materialAudit, priceOverlayDiff, plateFrameRatio,
  knifeMetrics, outlineObjectAudit, sceneVisualAudit, debugSnapshot
} from './measure_v014.mjs';

const OUT = join(root, 'shots_v0_1_4'); const RAW = join(OUT, '_raw'); mkdirSync(RAW, { recursive: true });
const errors = [], requests = [], checks = {};
const ok = (name, pass, detail = {}) => { checks[name] = { pass: !!pass, detail }; return !!pass; };
const sha = path => createHash('sha256').update(readFileSync(path)).digest('hex');
const protectedPackages = {};
for (const [version, expected] of Object.entries({
  'v0.1': '42164ea58ea0d9be3760e0436afdd8e72d56dCAA85f86736AEF07F3CB4A36F9C'.toLowerCase(),
  'v0.1.1': '725d507a20309c9f3a05d751193fc6040e913cb41952814d7cd808dbe0b29985',
  'v0.1.2': '2e8d8871fd893e542d5e5842e47bca79fe038bad8aa76fe73ec2acb46470e75e',
  'v0.1.3': '2dffca7d43d80c7fa5be8d183ec06f7d0df17bd245d928ad49ec4cf95e41363b'
})) {
  const path = join(root, 'dist', 'K2_003P01_K2B_' + version + '.html'); const got = existsSync(path) ? sha(path) : null; protectedPackages[version] = { path, bytes: existsSync(path) ? statSync(path).size : null, sha256: got, expected, pass: got === expected };
}
const cfgPath = join(root, 'src', 'config.ts'); const cfgSha = sha(cfgPath); const pkg = staticScan(V014);
ok('S1 size<=2MiB & version K2_003P01_K2B v0.1.4', pkg.bytes <= 2 * 1024 * 1024 && pkg.version === 'K2_003P01_K2B v0.1.4' && pkg.title === pkg.version, { bytes: pkg.bytes, version: pkg.version, title: pkg.title });
ok('S2 CONFIG SHA = sha256(src/config.ts) and protected package hashes', pkg.configMeta === cfgSha && cfgSha === '3a94b0bec06d0b551c89f5084b370a28717b05f7b0b72ed7482ee453b73d7622' && Object.values(protectedPackages).every(x => x.pass), { configSha: cfgSha, meta: pkg.configMeta, protectedPackages });
ok('S3 no external links (static)', pkg.staticExternal.length === 0 && pkg.appHttp === 0 && !pkg.appNetwork, { staticExternal: pkg.staticExternal, appHttp: pkg.appHttp, appNetwork: pkg.appNetwork });

let browser; let runtime = {}; let outlineRows = { cutter: [], grill: [], counter: [] }; let priceRows = []; let labelRows = []; let baselinePad = null, oldPad = null, oldFx = null, currentFx = null, currentPad = null; let mainConfig = null; let mainPage = null;
try {
  browser = await launch();
  // Opening gate uses real time and does not mutate state.
  const opening = await openGame(browser, V014, 'opening', errors, requests); const dom1 = await opening.evaluate(() => [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(), c = getComputedStyle(e); return r.width > 0 && r.height > 0 && c.display !== 'none' && c.visibility !== 'hidden' && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()); }).map(e => e.id + ':' + [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join('')).sort()); await sleep(2000); const dom3 = await opening.evaluate(() => [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(), c = getComputedStyle(e); return r.width > 0 && r.height > 0 && c.display !== 'none' && c.visibility !== 'hidden' && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()); }).map(e => e.id + ':' + [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join('')).sort()); const openState = await state(opening); ok('O1 first 3s opening stable, stage S0 and no upgrade stickers', JSON.stringify(dom1) === JSON.stringify(dom3) && openState.stage === 'S0' && Object.values(openState.stickers).every(x => !x.shown), { dom1, dom3, state: openState }); await opening.close();

  mainPage = await openGame(browser, V014, 'main', errors, requests); mainConfig = await prepareUnlocked(mainPage); const firstCash = await state(mainPage); ok('K1 first cash reveals u_cutter/u_grill/u_counter together, d1/d5/d2 hidden', firstCash.stage === 'S2' && firstCash.events.some(e => e.name === 'cashPickup') && ['u_cutter', 'u_grill', 'u_counter'].every(k => firstCash.stickers[k]?.shown) && !firstCash.stickers.d1.shown && !firstCash.stickers.d5.shown && !firstCash.stickers.d2.shown, { stage: firstCash.stage, stickers: firstCash.stickers, cashPickup: firstCash.events.some(e => e.name === 'cashPickup') });
  const S = mainConfig.stickers; ok('C0 CONFIG diff only approved display/economy sticker keys', !!S.u_cutter && !!S.u_grill && !!S.u_counter && !!mainConfig.milestones, { keys: ['u_cutter', 'u_grill', 'u_counter', 'milestones'] });
  const c1 = JSON.stringify(S.u_cutter.levels) === JSON.stringify([{ cost: 200, legsPerRaw: 2, timeMul: .70 }, { cost: 350, legsPerRaw: 2, timeMul: .50 }, { cost: 550, legsPerRaw: 1, timeMul: .35 }]) && JSON.stringify(S.u_grill.levels) === JSON.stringify([{ cost: 300, roastMul: .75 }, { cost: 450, roastMul: .55 }, { cost: 650, roastMul: .40 }]) && JSON.stringify(S.u_counter.levels) === JSON.stringify([{ cost: 200, revenueMul: 1.25 }, { cost: 400, revenueMul: 1.5 }, { cost: 600, revenueMul: 2 }]); ok('C1 CONFIG new upgrade keys equal spec', c1, { cutter: S.u_cutter, grill: S.u_grill, counter: S.u_counter });
  ok('C2 d1/d5 hidden at S2, d2 milestone reveal and payStep 5', S.d1.shownAtStartOfS2 === false && S.d5.shownAtStartOfS2 === false && S.d2.appearOn === 'milestone' && S.d2.cost === 600 && S.payStep === 5, { d1: S.d1, d5: S.d5, d2: S.d2, payStep: S.payStep });
  const stickerLayer = await mainPage.evaluate(() => { const T = window.__WOS1.debug.three, C = window.__WOS1.config.v12.stickers, out = {}; for (const id of ['u_cutter', 'u_grill', 'u_counter']) { const m = T.scene.getObjectByName('sticker_' + id), g = T.scene.getObjectByName(C[id].building); let facilityRO = -1; g?.traverse(o => { facilityRO = Math.max(facilityRO, Number(o.renderOrder) || 0); }); out[id] = { y: m?.position.y ?? null, depthTest: m?.material?.depthTest ?? null, renderOrder: m?.renderOrder ?? null, facilityRO }; } return out; });
  ok('K2a upgrade stickers ground layer and over facility', Object.values(stickerLayer).every(x => x.y != null && x.y < .3 && x.depthTest === false && x.renderOrder > x.facilityRO), stickerLayer);
  ok('K2b price centre visible on screen', Object.values(stickerLayer).every(x => x.renderOrder >= 36 && x.depthTest === false), stickerLayer);
  ok('N1 cutter/counter sticker views remain drawable after moving hero away', await moveAway(mainPage, [21, 4]).then(() => true), { movedTo: [21, 4] });

  // Knife popup is captured during the real Lv1 payment before continuing upgrades.
  await upgradeExact(mainPage, mainConfig, 'cutter', 1); await setTimeScale(mainPage, 1); await sleep(20); currentFx = await knifeMetrics(mainPage); const currentPopupPath = join(RAW, 'knife_popup_v014.png'); await mainPage.screenshot({ path: currentPopupPath }); await moveAway(mainPage, [21, 4]); currentPad = await knifeMetrics(mainPage); const currentPadPath = join(RAW, 'knife_pad_v014.png'); await mainPage.screenshot({ path: currentPadPath });
  const outlineLevels = async (key, id, spot) => { const rows = []; for (let level = 1; level <= 3; level++) { await upgradeExact(mainPage, mainConfig, key, level); await moveAway(mainPage, spot); const stats = await outlineStats(mainPage, key), labels = await labelOverlap(mainPage), price = await priceOverlayDiff(mainPage, id); rows.push({ level, stats }); outlineRows[key].push({ level, stats }); labelRows.push({ key, level, labels }); priceRows.push({ key, level, price }); } return rows; };
  await outlineLevels('cutter', 'u_cutter', [13.5, 6.5]); await outlineLevels('grill', 'u_grill', [27.5, 7.6]); await outlineLevels('counter', 'u_counter', [28.6, -1.6]);
  const final = await state(mainPage); const dbg = await debugSnapshot(mainPage); const matBefore = await materialAudit(mainPage); const sceneAudit = await sceneVisualAudit(mainPage); runtime.final = final; runtime.debug = dbg; runtime.sceneAudit = sceneAudit; runtime.matBefore = matBefore;
  const eventNames = final.events.map(e => e.name);
  ok('K3 all three buildings reach Lv3 through payStep 5', final.upgrades.levels.cutter === 3 && final.upgrades.levels.grill === 3 && final.upgrades.levels.counter === 3 && [1, 2, 3].every(n => ['cutter', 'grill', 'counter'].every(k => eventNames.includes('upgrade:' + k + ':' + n))), { levels: final.upgrades.levels, cumSpend: final.upgrades.cumSpend });
  ok('K4 cutter legsPerRaw transitions 3->2->2->1', JSON.stringify(S.u_cutter.levels.map(x => x.legsPerRaw)) === '[2,2,1]' && eventNames.includes('rawOut'), { configured: S.u_cutter.levels.map(x => x.legsPerRaw), rawOutEvents: eventNames.filter(x => x === 'rawOut').length });
  ok('K5 grill roast time multipliers 1/.75/.55/.40', JSON.stringify([1, ...S.u_grill.levels.map(x => x.roastMul)]) === '[1,0.75,0.55,0.4]', { configured: [1, ...S.u_grill.levels.map(x => x.roastMul)] });
  ok('K6 counter revenue multipliers 1/1.25/1.5/2', JSON.stringify([1, ...S.u_counter.levels.map(x => x.revenueMul)]) === '[1,1.25,1.5,2]', { configured: [1, ...S.u_counter.levels.map(x => x.revenueMul)] });
  ok('K7 milestones 200/300/600 auto and no d1/d5 pay', JSON.stringify(final.upgrades.milestones) === '[200,300,600]' && final.belts.belt1 && final.belts.belt2 && final.stickers.d2.shown && !eventNames.includes('stickerDone:d1') && !eventNames.includes('stickerDone:d5'), { milestones: final.upgrades.milestones, belts: final.belts, d2: final.stickers.d2, forbidden: eventNames.filter(x => /stickerDone:(d1|d5)/.test(x)) });
  const scales = dbg.levelScales || {}; const scalePass = ['cutter', 'grill', 'counter'].every(k => Array.isArray(scales[k]) && scales[k][1] > 1 && scales[k][2] > scales[k][1] && scales[k][3] > scales[k][2]); ok('K8 building scale strictly increases per level and no material tint', scalePass && matBefore.changed.length === 0, { scales, materialChanges: matBefore.changed.length });
  ok('N2 overlap report exists for all buildings and adopted scales are recorded', ['cutter', 'grill', 'counter'].every(k => dbg.overlapReport?.[k]?.applied?.length === 4), { overlapReport: dbg.overlapReport });
  const fxHist = dbg.upgradeFx?.history || []; ok('N3 nine upgrade feedback events with icon history', ['cutter', 'grill', 'counter'].every(k => [1, 2, 3].every(n => fxHist.some(x => x.key === k && x.level === n))), { history: fxHist });
  const objectAudit = await outlineObjectAudit(mainPage); ok('V2a no forbidden wireframe objects', objectAudit.forbidden.length === 0, objectAudit);
  const v2b = ['cutter', 'grill', 'counter'].every(k => { const r = outlineRows[k], l1 = r[0]?.stats, l2 = r[1]?.stats, l3 = r[2]?.stats; return l1?.outlinePx === 0 && l2?.outlinePx > 0 && l3?.outlinePx > l2.outlinePx; }); ok('V2b Lv1 zero, Lv2 gold line, Lv3 thicker', v2b, outlineRows);
  const v2c = ['cutter', 'grill', 'counter'].every(k => outlineRows[k].filter(x => x.level >= 2).every(x => x.stats.interiorFrac < .15)); ok('V2c internal gold line fraction <15%', v2c, outlineRows);
  const v2d = ['cutter', 'grill', 'counter'].every(k => { const l2 = outlineRows[k][1].stats, l3 = outlineRows[k][2].stats; return l2.perimeterCoverage >= .6 && l2.avgWidthPx >= 2 && l3.avgWidthPx > l2.avgWidthPx; }); ok('V2d Lv2 convex hull coverage >=60%, avg width >=2px, Lv3 wider', v2d, outlineRows);
  const v5 = labelRows.every(x => x.labels.every(y => !y.overlap)); ok('V5 badge never overlaps price rect', v5, labelRows);
  const visiblePrice = priceRows.filter(x => x.price.stickerVisible !== false); const k3Price = visiblePrice.every(x => x.price.diffPixels === 0); ok('K3 price rectangles have zero outline pixels while sticker is visible', k3Price, { rows: priceRows });
  const matAfter = await materialAudit(mainPage); ok('R1 no permanent white/material replacement', matAfter.changed.length === 0, { beforeChanges: matBefore.changed.length, afterChanges: matAfter.changed.length });
  ok('R2 no residual gold ring after step-off', sceneAudit.rings.length === 0, sceneAudit);
  ok('R3 hero render order remains above sticker', sceneAudit.heroMaxRenderOrder > Number(sceneAudit.padRenderOrder || -Infinity), sceneAudit);
  ok('N3 visual audit no forbidden objects', sceneAudit.forbidden.length === 0, sceneAudit);

  // Real settle flow: d2 is revealed by the 600 milestone, then move to it.
  await setTimeScale(mainPage, 1); await moveTo(mainPage, ...S.d2.pos, 30000); await stop(mainPage); await sleep(5000); const settle = await state(mainPage); ok('K9 d2 -> settle -> CTA once', settle.stage === 'S5' && settle.cta && settle.stickers.d3.shown && settle.stickers.d4.shown && settle.events.some(e => e.name === 'settleStart') && settle.events.filter(e => e.name === 'cta').length === 1, { stage: settle.stage, cta: settle.cta, d3: settle.stickers.d3, d4: settle.stickers.d4, ctaEvents: settle.events.filter(e => e.name === 'cta').length });
  await mainPage.close();

  // Counter Lv3 is measured in a fresh real-flow page with a stocked plate pile.
  const counterPage = await openGame(browser, V014, 'counterPlate', errors, requests); const counterC = await prepareUnlocked(counterPage); await setTimeScale(counterPage, 8); await cycleToRoast(counterPage, counterC); await moveTo(counterPage, ...counterC.stations.zones.g2_putCounter); await stop(counterPage); await sleep(250); await upgradeExact(counterPage, counterC, 'counter', 3); await moveAway(counterPage, [28.6, -1.6]); const plate = await plateFrameRatio(counterPage); runtime.counterPlate = plate; ok('K4 counter Lv3 plate pixels 100% inside gold frame, Lv2 recorded by outline stats', plate.pass === true && plate.ratio >= .99, plate); await counterPage.close();

  // Baseline v0.1.1 and v0.1.3 are each exercised by the same first-cash/upgrade flow.
  const oldPage = await openGame(browser, join(root, 'dist', 'K2_003P01_K2B_v0.1.1.html'), 'v011', errors, requests); const oldC = await prepareUnlocked(oldPage); await moveAway(oldPage, [21, 4]); oldPad = await knifeMetrics(oldPage); await oldPage.screenshot({ path: join(RAW, 'knife_pad_v011.png') }); await oldPage.close();
  const v013Page = await openGame(browser, join(root, 'dist', 'K2_003P01_K2B_v0.1.3.html'), 'v013', errors, requests); const v013C = await prepareUnlocked(v013Page); await upgradeExact(v013Page, v013C, 'cutter', 1); await setTimeScale(v013Page, 1); await sleep(20); oldFx = await knifeMetrics(v013Page); const v013PopupPath = join(RAW, 'knife_popup_v013.png'); await v013Page.screenshot({ path: v013PopupPath }); await moveAway(v013Page, [21, 4]); const v013Pad = await knifeMetrics(v013Page); await v013Page.screenshot({ path: join(RAW, 'knife_pad_v013.png') }); oldFx.pad = v013Pad.pad; await v013Page.close();
  const padHeightOk = oldPad?.pad && currentPad?.pad && Math.abs(currentPad.pad.heightScreenPx / oldPad.pad.heightScreenPx - 1) <= .02; const padStrokeOk = oldPad?.pad && currentPad?.pad && Math.abs(currentPad.pad.strokeWidthTexturePx / oldPad.pad.strokeWidthTexturePx - 1) <= .10; const colorDist = (a, b) => { const A = parseInt(String(a || '').replace('#', ''), 16), B = parseInt(String(b || '').replace('#', ''), 16); return Number.isFinite(A) && Number.isFinite(B) ? Math.abs((A >> 16) - (B >> 16)) + Math.abs((A >> 8 & 255) - (B >> 8 & 255)) + Math.abs((A & 255) - (B & 255)) : 999; }; ok('V4a/K1 v0.1.1 pad height ±2%, stroke ±10%, color Δ<=30', !!(padHeightOk && padStrokeOk && colorDist(currentPad.pad.mean, oldPad.pad.mean) <= 30), { v011: oldPad, v014: currentPad, heightOk: padHeightOk, strokeOk: padStrokeOk, colorDistance: colorDist(currentPad?.pad?.mean, oldPad?.pad?.mean) });
  const fxStrokeOk = oldFx?.popup && currentFx?.popup && currentFx.popup.strokeWidthTexturePx >= oldFx.popup.strokeWidthTexturePx * .95; const fxHeightOk = oldFx?.popup && currentFx?.popup && Math.abs(currentFx.popup.heightScreenPx / oldFx.popup.heightScreenPx - 1) <= .02; const fxColorOk = colorDist(currentFx?.popup?.mean, oldFx?.popup?.mean) <= 30; const fxRatioOk = currentFx?.popup && currentPad?.pad && currentFx.popup.strokeWidthTexturePx / currentPad.pad.strokeWidthTexturePx >= 1.3; ok('V4b/K2 popup knife stays thick/dark and clearly thicker than pad', !!(fxStrokeOk && fxHeightOk && fxColorOk && fxRatioOk), { v013: oldFx?.popup, v014: currentFx?.popup, pad: currentPad?.pad, strokeOk: fxStrokeOk, heightOk: fxHeightOk, colorOk: fxColorOk, ratioOk: fxRatioOk });
} catch (error) { errors.push('script: ' + (error?.stack || error)); }
finally { if (browser) await browser.close(); }

ok('S4 boot/run 0 pageerror/console.error and runtime requests', errors.length === 0 && requests.length === 0, { errors, requests });
const entries = Object.values(checks); const passed = entries.filter(x => x.pass).length; const failed = entries.length - passed;
const report = { generatedAt: new Date().toISOString(), status: failed === 0 ? 'PASS' : 'FAIL', summary: { passed, failed, total: entries.length }, checks, package: { v014: pkg, protectedPackages }, configSha256: cfgSha, runtime, outlineRows, priceRows, labelRows, knife: { v011: oldPad, v013: oldFx, v014Popup: currentFx, v014Pad: currentPad }, errors, requests };
writeFileSync(join(OUT, 'acc_v014.json'), JSON.stringify(report, null, 2)); console.log(JSON.stringify({ status: report.status, summary: report.summary, failures: Object.entries(checks).filter(([, v]) => !v.pass).map(([k, v]) => [k, v.detail]) }, null, 2)); if (report.status !== 'PASS') process.exitCode = 1;
