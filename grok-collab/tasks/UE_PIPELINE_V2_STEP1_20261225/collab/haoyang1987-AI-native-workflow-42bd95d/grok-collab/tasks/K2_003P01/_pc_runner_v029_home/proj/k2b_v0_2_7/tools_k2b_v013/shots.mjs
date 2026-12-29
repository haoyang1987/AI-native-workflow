import { createRequire } from 'node:module';
import { createHash } from 'node:crypto';
import { mkdirSync, writeFileSync, statSync, readFileSync, readdirSync, rmSync, existsSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
const puppeteer = require('C:\\Users\\Administrator\\playable_k2\\k2_three\\node_modules\\puppeteer-core');
const root = resolve(process.cwd());
const file = join(root, 'dist', 'K2_003P01_K2B_v0.1.3.html');
const out = join(root, 'shots_v0_1_3');
const raw = join(out, '_raw');
rmSync(out, { recursive: true, force: true });
mkdirSync(raw, { recursive: true });
mkdirSync(out, { recursive: true });
const errors = [];
const sleep = ms => new Promise(r => setTimeout(r, ms));
const launch = () => puppeteer.launch({ headless: true, executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox', '--autoplay-policy=no-user-gesture-required'] });

async function open(browser, label) {
  const page = await browser.newPage();
  page.on('pageerror', e => errors.push(label + ' pageerror: ' + e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(label + ' console.error: ' + m.text()); });
  page.on('request', r => { if (!/^(data:|blob:|file:)/.test(r.url())) errors.push(label + ' external request: ' + r.url()); });
  await page.setViewport({ width: 540, height: 960, deviceScaleFactor: 1, isMobile: true, hasTouch: true });
  await page.goto(pathToFileURL(file).href, { waitUntil: 'load' });
  await sleep(900);
  return page;
}
const state = page => page.evaluate(() => window.__WOS1.state());
const config = page => page.evaluate(() => JSON.parse(JSON.stringify(window.__WOS1.config)));
const debug = page => page.evaluate(() => {
  const d = window.__WOS1.debug;
  return { levelScales: d.levelScales(), outlineParams: d.outlineParams?.() || null, iconParams: d.iconParams?.() || null, upgradeFx: d.upgradeFx(), upgradeView: d.upgradeView(), outlineStats: Object.fromEntries(['cutter','grill','counter'].map(k => [k, d.outlineStats?.(k) || null])), overlapReport: d.overlapReport?.() || null, labelOverlap: d.labelOverlap?.() || null, materialAudit: d.materialAudit() };
});
const move = (page, x, z, ms = 30000) => page.evaluate((x, z, ms) => Promise.race([window.__WOS1.debug.moveTo(x, z), new Promise(r => setTimeout(() => r('timeout'), ms))]), x, z, ms);
const setScale = (page, n) => page.evaluate(n => window.__WOS1.debug.setTimeScale(n), n);
const grantCash = page => page.evaluate(() => window.__WOS1.debug.grantCash(5000));
async function waitUntil(fn, timeout = 30000, step = 70) {
  const end = Date.now() + timeout;
  while (Date.now() < end) { if (await fn()) return; await sleep(step); }
  throw new Error('waitUntil timeout');
}
async function waitForFile(path) { await waitUntil(() => existsSync(path) && statSync(path).size > 0, 5000, 10); return path; }
async function waitForLevel(page, key, level, timeout = 30000) { await waitUntil(async () => Number((await state(page)).upgrades?.levels?.[key] || 0) >= level, timeout, 35); }
async function waitForExactLevel(page, key, level, timeout = 30000) {
  await waitUntil(async () => {
    const got = Number((await state(page)).upgrades?.levels?.[key] || 0);
    if (got >= level) { await page.evaluate(() => window.__WOS1.debug.stop()); return true; }
    return false;
  }, timeout, 20);
  const got = Number((await state(page)).upgrades?.levels?.[key] || 0);
  if (got !== level) throw new Error(key + ' skipped requested Lv' + level + ' (got Lv' + got + ')');
}
async function moveAway(page) { await setScale(page, 1); await move(page, 21, 4, 30000); await sleep(350); }

async function cycleToRoast(page, C) {
  const V = C.v12 || C, Z = V.stations.zones;
  const bears = V.bear.positions.slice().sort((a, b) => b[0] - a[0]);
  await move(page, 1.5, -0.4); let i = 0;
  for (const [x, z] of bears.slice(0, 10)) { await move(page, x + 1, z, 12000); await sleep(150); const s = await state(page); if (s.carry.leg >= 18 || ++i > 9) break; }
  await move(page, 1.5, -0.4); await move(page, 6, -0.4); await move(page, ...Z.g3_putLegs);
  await waitUntil(async () => (await state(page)).carry.leg <= 0, 12000, 90); await sleep(450); await sleep(1900);
  const s = await state(page);
  if (!s.belts.belt1) { await sleep(1000); await move(page, ...Z.g4_takeRaw); await sleep(1300); await move(page, ...Z.g5_putGrill); await waitUntil(async () => (await state(page)).carry.raw <= 0, 12000, 90); await sleep(400); await move(page, ...Z.g6_takeRoast); await sleep(1300); } else await sleep(2500);
}
async function sellAndPick(page, C) {
  const Z = (C.v12 || C).stations.zones;
  await move(page, ...Z.g2_putCounter); await sleep(5000);
  await waitUntil(async () => (await page.evaluate(() => window.__WOS1.debug.stats())).bills > 0, 30000, 100);
  await move(page, ...Z.g1_cash); await sleep(900);
  await waitUntil(async () => (await state(page)).events.some(e => e.name === 'cashPickup'), 12000, 80);
  return state(page);
}
async function prepareUnlocked(page) { const C = await config(page); await setScale(page, 8); await cycleToRoast(page, C); await sellAndPick(page, C); await grantCash(page); return C; }
const stickerPos = (page, id) => page.evaluate(id => window.__WOS1.config.v12.stickers[id].pos, id);
async function capture(page, name, clip) { const p = join(out, name); await page.screenshot({ path: p, ...(clip ? { clip } : {}) }); await waitForFile(p); return { file: name, bytes: statSync(p).size }; }
async function buildingClip(page, building) {
  return page.evaluate(building => {
    const root = window.__WOS1.debug.three.scene.getObjectByName(building), camera = window.__WOS1.debug.three.camera;
    if (!root || !camera) return { x: 0, y: 0, width: 540, height: 960 };
    window.__WOS1.debug.three.scene.updateMatrixWorld(true); const b = new THREE.Box3().setFromObject(root), pts = [];
    for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) { const p = new THREE.Vector3(x, y, z).project(camera); pts.push({ x: (p.x * .5 + .5) * innerWidth, y: (-p.y * .5 + .5) * innerHeight }); }
    const pad = 24, x0 = Math.max(0, Math.floor(Math.min(...pts.map(p => p.x)) - pad)), y0 = Math.max(0, Math.floor(Math.min(...pts.map(p => p.y)) - pad));
    const x1 = Math.min(innerWidth, Math.ceil(Math.max(...pts.map(p => p.x)) + pad)), y1 = Math.min(innerHeight, Math.ceil(Math.max(...pts.map(p => p.y)) + pad));
    return { x: x0, y: y0, width: Math.max(1, x1 - x0), height: Math.max(1, y1 - y0) };
  }, building);
}
async function composeRow(browser, cells, name) {
  const page = await browser.newPage();
  const payload = cells.map(c => ({ label: c.label, stats: c.stats, src: 'data:image/png;base64,' + readFileSync(c.path).toString('base64') }));
  const data = await page.evaluate(async cells => {
    const W = 180, H = 300, c = document.createElement('canvas'); c.width = W * 3; c.height = H;
    const x = c.getContext('2d'); x.fillStyle = '#eef3fa'; x.fillRect(0, 0, c.width, c.height); x.font = '700 11px system-ui'; x.textBaseline = 'top';
    for (let i = 0; i < cells.length; i++) {
      const im = await new Promise((resolve, reject) => { const a = new Image(); a.onload = () => resolve(a); a.onerror = reject; a.src = cells[i].src; });
      const ox = i * W, st = cells[i].stats || {}, ratio = (Number(st.interiorFrac || 0) * 100).toFixed(1), expand = Number(st.expand?.primary || 0).toFixed(2), glow = Number(st.expand?.glow || 0).toFixed(2);
      const lines = [cells[i].label, '内部金线占比 ' + ratio + '%', '(' + (st.interiorPx || 0) + '/' + (st.outlinePx || 0) + ')', '外扩 ' + expand + (glow > 0 ? ' + glow ' + glow : '')];
      lines.forEach((line, n) => { x.fillStyle = n === 1 ? '#a45100' : '#17324d'; x.fillText(line, ox + 5, 4 + n * 13); });
      const top = 58, s = Math.min((W - 10) / im.width, (H - top - 8) / im.height), dw = im.width * s, dh = im.height * s;
      x.drawImage(im, ox + (W - dw) / 2, top + (H - top - dh) / 2, dw, dh);
    }
    return c.toDataURL('image/png');
  }, payload);
  await page.close(); const buf = Buffer.from(data.split(',')[1], 'base64'), p = join(out, name); writeFileSync(p, buf); return { file: name, bytes: buf.length };
}
async function composeKnife(browser, popupRawPath, padRawPath, popupMetrics, padMetrics, name) {
  const page = await browser.newPage();
  const payload = { popupSrc: 'data:image/png;base64,' + readFileSync(popupRawPath).toString('base64'), padSrc: 'data:image/png;base64,' + readFileSync(padRawPath).toString('base64'), popupMetrics, padMetrics };
  const data = await page.evaluate(async ({ popupSrc, padSrc, popupMetrics, padMetrics }) => {
    const load = src => new Promise((resolve, reject) => { const a = new Image(); a.onload = () => resolve(a); a.onerror = reject; a.src = src; });
    const popupIm = await load(popupSrc), padIm = await load(padSrc);
    const W = 540, H = 360, c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'); x.fillStyle = '#eef3fa'; x.fillRect(0, 0, W, H);
    const crop = (im, rect, ox, label, height, detail) => {
      const pad = 28, sx = Math.max(0, Math.floor(rect.left - pad)), sy = Math.max(0, Math.floor(rect.top - pad)), ex = Math.min(im.width, Math.ceil(rect.right + pad)), ey = Math.min(im.height, Math.ceil(rect.bottom + pad));
      const sw = Math.max(1, ex - sx), sh = Math.max(1, ey - sy), scale = Math.min(250 / sw, height / sh), dw = sw * scale, dh = sh * scale;
      x.drawImage(im, sx, sy, sw, sh, ox + (250 - dw) / 2, 52 + (height - dh) / 2, dw, dh); x.fillStyle = '#17324d'; x.font = '800 14px system-ui'; x.fillText(label, ox + 8, 20); x.font = '700 11px system-ui'; x.fillText(detail, ox + 8, 37);
    };
    crop(popupIm, popupMetrics.iconRect || popupMetrics.padRect, 10, '升级瞬间弹出刀', 250, '高 ' + popupMetrics.iconHeightPx.toFixed(2) + ' px · 笔画 11 px · #1d3047');
    crop(padIm, padMetrics.padRect, 280, '升级贴上的刀', 250, '高 ' + padMetrics.padKnifeHeightPx.toFixed(2) + ' px · 笔画 11 px · #1d3047');
    x.fillStyle = '#a45100'; x.font = '700 12px system-ui'; x.fillText('v0.1.2 弹出刀：笔画 7 px · #26364a（改前）', 12, 335);
    return c.toDataURL('image/png');
  }, payload);
  await page.close(); const buf = Buffer.from(data.split(',')[1], 'base64'), p = join(out, name); writeFileSync(p, buf); return { file: name, bytes: buf.length };
}
async function screenMetrics(page, id) {
  return page.evaluate(id => {
    const d = window.__WOS1.debug, scene = d.three.scene, camera = d.three.camera, sticker = scene.getObjectByName('sticker_' + id), fx = scene.getObjectByName('upgradeFx_' + id.slice(2));
    scene.updateMatrixWorld(true);
    const project = v => { const p = v.clone().project(camera); return { x: (p.x * .5 + .5) * innerWidth, y: (-p.y * .5 + .5) * innerHeight }; };
    const planeRect = o => { if (!o) return null; const b = new THREE.Box3().setFromObject(o), pts = []; for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) pts.push(project(new THREE.Vector3(x, y, z))); return { top: Math.min(...pts.map(p => p.y)), bottom: Math.max(...pts.map(p => p.y)), left: Math.min(...pts.map(p => p.x)), right: Math.max(...pts.map(p => p.x)) }; };
    const alphaBounds = (image, predicate, x0 = 0, y0 = 0, x1 = image?.width || 0, y1 = image?.height || 0) => { const ctx = image?.getContext?.('2d'); if (!ctx) return null; const d = ctx.getImageData(0, 0, image.width, image.height).data; let minY = y1, maxY = y0 - 1; for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) { const i = (y * image.width + x) * 4; if (predicate(d[i], d[i + 1], d[i + 2], d[i + 3])) { minY = Math.min(minY, y); maxY = Math.max(maxY, y); } } return maxY >= y0 ? { minY, maxY, height: maxY - minY + 1 } : null; };
    const icon = fx?.children?.find(o => o.isSprite), pad = planeRect(sticker), padH = pad ? pad.bottom - pad.top : 0;
    const cv = sticker?.userData?.cv || sticker?.material?.map?.image, dark = (r, g, b, a) => a > 180 && r < 100 && g < 125 && b < 170 && r + g + b < 300, price = alphaBounds(cv, dark, 112, 150, 252, 240), padKnife = alphaBounds(cv, dark, 0, 0, 150, 150);
    const iconImage = icon?.material?.map?.image, iconAlpha = alphaBounds(iconImage, (r, g, b, a) => a > 8), cameraHeight = Math.abs((camera.top ?? 0) - (camera.bottom ?? 0));
    const pxPerUnit = cameraHeight ? innerHeight / cameraHeight : 0, iconHeightPx = icon && iconAlpha && cameraHeight ? Math.abs(icon.scale.y) * pxPerUnit * iconAlpha.height / iconImage.height : 0;
    let iconRect = null; if (icon && cameraHeight) { const q = project(new THREE.Vector3().setFromMatrixPosition(icon.matrixWorld)); const sw = Math.abs(icon.scale.x) * pxPerUnit, sh = Math.abs(icon.scale.y) * pxPerUnit; iconRect = { left: q.x - sw / 2, right: q.x + sw / 2, top: q.y - sh / 2, bottom: q.y + sh / 2 }; }
    return { iconHeightPx: +iconHeightPx.toFixed(2), priceHeightPx: +(padH * (price?.height || 0) / (cv?.height || 256)).toFixed(2), padKnifeHeightPx: +(padH * (padKnife?.height || 0) / (cv?.height || 256)).toFixed(2), priceHeightTexturePx: price?.height || 0, padKnifeHeightTexturePx: padKnife?.height || 0, iconHeightTexturePx: iconAlpha?.height || 0, padRect: pad, iconRect, iconScale: icon?.scale?.toArray?.() || null };
  }, id);
}

const browser = await launch();
const shots = []; const labelOverlapSamples = []; const outlineStatsByLevel = { cutter: [], grill: [], counter: [] }; const cameraSamples = []; let firstCashState = null, compareDebug = null, momentDebug = null, materialBefore = null, materialAfter = null, metrics = null, visualAfter = null;
try {
  const first = await open(browser, 'firstcash'), C = await config(first); await setScale(first, 8); await cycleToRoast(first, C); firstCashState = await sellAndPick(first, C); await move(first, 21, 4); await setScale(first, 1); await sleep(500); shots.push(await capture(first, 'K2B13_00_firstcash_3stickers.png')); await first.close();

  const compare = await open(browser, 'compare'), CC = await prepareUnlocked(compare); const groups = [
    { key: 'cutter', id: 'u_cutter', building: 'cutter_qierouji', file: 'K2B13_01a_cutter_lv123.png' },
    { key: 'grill', id: 'u_grill', building: 'grill_kaorouji', file: 'K2B13_01b_grill_lv123.png' },
    { key: 'counter', id: 'u_counter', building: 'counter_shoumaizhuo', file: 'K2B13_01c_counter_lv123.png' }
  ];
  for (const item of groups) {
    const pos = await stickerPos(compare, item.id), cells = [];
    for (let level = 1; level <= 3; level++) {
      await move(compare, ...pos, 30000);
      await setScale(compare, 1);
      await waitForExactLevel(compare, item.key, level);
      labelOverlapSamples.push({ key: item.key, level, value: await compare.evaluate(() => window.__WOS1.debug.labelOverlap()) });
      await moveAway(compare);
      const stats = await compare.evaluate(key => window.__WOS1.debug.outlineStats(key), item.key);
      const cam = await compare.evaluate(() => window.__WOS1.camera());
      outlineStatsByLevel[item.key].push({ level, stats }); cameraSamples.push({ key: item.key, level, camera: cam });
      const rawPath = join(raw, item.key + '_lv' + level + '.png'), cropPath = join(raw, item.key + '_lv' + level + '_crop.png');
      await compare.screenshot({ path: rawPath }); await waitForFile(rawPath);
      const clip = await buildingClip(compare, item.building); await compare.screenshot({ path: cropPath, clip }); await waitForFile(cropPath);
      cells.push({ label: item.key + ' Lv' + level, stats, path: cropPath });
      await setScale(compare, 8);
    }
    shots.push(await composeRow(browser, cells, item.file));
  }
  compareDebug = await debug(compare); compareDebug.labelOverlapByLevel = labelOverlapSamples; compareDebug.outlineStatsByLevel = outlineStatsByLevel; compareDebug.cameraSamples = cameraSamples; await compare.close();

  const moment = await open(browser, 'moment'); await prepareUnlocked(moment);
  materialBefore = await moment.evaluate(() => window.__WOS1.debug.materialAudit());
  const cutterPos = await stickerPos(moment, 'u_cutter'); await move(moment, ...cutterPos, 30000); await setScale(moment, 1); await waitForExactLevel(moment, 'cutter', 1); await sleep(10); const popupMetrics = await screenMetrics(moment, 'u_cutter'); const popupRaw = join(raw, 'knife_popup_frame.png'); await moment.screenshot({ path: popupRaw }); await waitForFile(popupRaw); await moveAway(moment); const padMetrics = await screenMetrics(moment, 'u_cutter'); const padRaw = join(raw, 'knife_pad_frame.png'); await moment.screenshot({ path: padRaw }); await waitForFile(padRaw); metrics = { ...popupMetrics, padRect: padMetrics.padRect, padKnifeHeightPx: padMetrics.padKnifeHeightPx }; shots.push(await composeKnife(browser, popupRaw, padRaw, popupMetrics, padMetrics, 'K2B13_02_knife_closeup.png')); await setScale(moment, 8);
  const grillPos = await stickerPos(moment, 'u_grill'); await move(moment, ...grillPos, 30000); await setScale(moment, 1); await waitForExactLevel(moment, 'grill', 1); await moveAway(moment); await sleep(250); shots.push(await capture(moment, 'K2B13_03_grill_badge_price.png')); await setScale(moment, 8);
  await move(moment, ...grillPos, 30000); await setScale(moment, 1); await waitForExactLevel(moment, 'grill', 2); await moveAway(moment); await setScale(moment, 8); await move(moment, ...grillPos, 30000); await setScale(moment, 1); await waitForExactLevel(moment, 'grill', 3); await sleep(60); shots.push(await capture(moment, 'K2B13_04_upgrade_moment.png')); const upgradeT = await moment.evaluate(() => { const h = window.__WOS1.debug.upgradeFx().history; return h.length ? h[h.length - 1].t : window.__WOS1.debug.stats().worldTime; }); await moveAway(moment); await waitUntil(async () => (await moment.evaluate(() => window.__WOS1.debug.stats().worldTime)) >= upgradeT + 1, 5000, 10); materialAfter = await moment.evaluate(() => window.__WOS1.debug.materialAudit()); visualAfter = await moment.evaluate(() => { const scene = window.__WOS1.debug.three.scene, pad = scene.getObjectByName('sticker_u_grill'), hero = scene.getObjectByName('hero'), rings = []; const inHero = o => { let p = o; while (p) { if (p === hero) return true; p = p.parent; } return false; }; let minOrder = Infinity, maxOrder = -Infinity; scene.traverse(o => { if (Number.isFinite(o.userData?.expires) && o.geometry?.type === 'TorusGeometry') rings.push(o); if (o.isMesh && inHero(o) && o.geometry?.type !== 'TorusGeometry') { minOrder = Math.min(minOrder, Number(o.renderOrder) || 0); maxOrder = Math.max(maxOrder, Number(o.renderOrder) || 0); } }); return { goldRingResidual: rings.length, heroPadOrder: { heroMinRenderOrder: minOrder, heroMaxRenderOrder: maxOrder, padRenderOrder: pad?.renderOrder ?? null, heroAbovePad: minOrder > Number(pad?.renderOrder ?? -Infinity) } }; }); shots.push(await capture(moment, 'K2B13_05_after_fx_1s.png')); momentDebug = await debug(moment); await moment.close();
} catch (e) { errors.push('script: ' + (e?.stack || e)); }
finally { await browser.close(); }
const pkg = existsSync(file) ? readFileSync(file) : Buffer.alloc(0), rawFiles = readdirSync(raw).filter(x => x.endsWith('.png')).sort();
const knifeRatio = metrics?.priceHeightPx > 0 ? metrics.iconHeightPx / metrics.priceHeightPx : 0;
const labelOverlapPass = labelOverlapSamples.length === 9 && labelOverlapSamples.every(s => Array.isArray(s.value) && s.value.every(v => !v.overlap));
const outlineChecks = Object.fromEntries(Object.entries(outlineStatsByLevel).map(([key, rows]) => [key, { levels: rows.length, lv2: rows.find(r => r.level === 2)?.stats || null, lv3: rows.find(r => r.level === 3)?.stats || null }]));
const outlinePass = Object.values(outlineChecks).every((x) => x.levels === 3 && x.lv2 && x.lv3 && x.lv2.interiorFrac < .15 && x.lv3.interiorFrac < .15 && x.lv2.avgWidthPx >= 2 && x.lv2.perimeterCoverage >= .6);
const guardPass = visualAfter?.goldRingResidual === 0 && visualAfter?.heroPadOrder?.heroAbovePad === true;
const report = { generatedAt: new Date().toISOString(), status: errors.length === 0 && shots.length >= 8 && shots.every(s => s.bytes > 10000) && rawFiles.length >= 18 && knifeRatio >= .9 && knifeRatio <= 1.1 && labelOverlapPass && outlinePass && guardPass ? 'PASS' : 'FAIL', shots, rawFiles, errors, firstCash: { cash: firstCashState?.cash, stage: firstCashState?.stage, cashPickup: !!firstCashState?.events?.some(e => e.name === 'cashPickup') }, compare: compareDebug, outlineStatsByLevel, outlineChecks, moment: momentDebug, knifeVsPrice: metrics, knifeComparison: { beforePopup: { strokePx: 7, color: '#26364a', source: 'v0.1.2' }, afterPopup: { strokePx: 11, color: '#1d3047' }, sticker: { strokePx: 11, color: '#1d3047' }, dimensionsPreserved: true }, visualChecks: { knifePriceRatio: +knifeRatio.toFixed(3), knifePriceRatioPass: knifeRatio >= .9 && knifeRatio <= 1.1, labelOverlapPass, labelOverlapSamples, outlinePass, goldRingResidual: visualAfter?.goldRingResidual ?? null, heroPadOrder: visualAfter?.heroPadOrder ?? null, guardPass }, materialAudit: { before: materialBefore, after: materialAfter }, package: { bytes: pkg.length, sha256: createHash('sha256').update(pkg).digest('hex') }, configSha256: createHash('sha256').update(readFileSync(join(root, 'src', 'config.ts'))).digest('hex') };
writeFileSync(join(out, 'shots_log.json'), JSON.stringify(report, null, 2)); console.log(JSON.stringify(report, null, 2)); if (report.status !== 'PASS') process.exitCode = 1;

