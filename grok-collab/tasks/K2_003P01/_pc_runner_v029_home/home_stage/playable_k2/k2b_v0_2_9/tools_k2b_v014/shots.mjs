import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import {
  V014, root, launch, openGame, config, state, setTimeScale, moveTo, stop, prepareUnlocked, cycleToRoast,
  upgradeExact, moveAway, screenClip, sleep, staticScan
} from './flow_v014.mjs';
import {
  outlineStats, labelOverlap, materialAudit, priceOverlayDiff, plateFrameRatio, knifeMetrics,
  sceneVisualAudit, debugSnapshot
} from './measure_v014.mjs';

const OUT = join(root, 'shots_v0_1_4');
const RAW = join(OUT, '_raw');
const preserve = {};
for (const name of ['acc_v014.json']) {
  const p = join(OUT, name);
  if (existsSync(p)) preserve[name] = { dir: OUT, data: readFileSync(p) };
}
for (const name of ['knife_pad_v011.png', 'knife_pad_v013.png']) {
  const p = join(RAW, name);
  if (existsSync(p)) preserve[name] = { dir: RAW, data: readFileSync(p) };
}
rmSync(OUT, { recursive: true, force: true });
mkdirSync(RAW, { recursive: true });
for (const [name, value] of Object.entries(preserve)) writeFileSync(join(value.dir === OUT ? OUT : RAW, name), value.data);

const errors = [];
const requests = [];
const rawFiles = [];
const shots = [];
const outlineByLevel = { cutter: [], grill: [], counter: [] };
const labelsByLevel = [];
const priceChecks = [];
const materialAudits = [];
let plateValue = null, popupValue = null, padValue = null, visualAudit = null, gridDebug = null;
let browser;

const recordRaw = async (page, name) => {
  const path = join(RAW, name);
  await page.screenshot({ path });
  rawFiles.push({ file: name, bytes: statSync(path).size });
  return path;
};

async function imageData(path) { return 'data:image/png;base64,' + readFileSync(path).toString('base64'); }

async function composeGrid(cells, output) {
  const page = await browser.newPage();
  const payload = [];
  for (const cell of cells) payload.push({ ...cell, src: await imageData(cell.path) });
  const data = await page.evaluate(async cells => {
    const W = 180, H = 320, canvas = document.createElement('canvas'); canvas.width = W * 3; canvas.height = H * 3;
    const ctx = canvas.getContext('2d'); ctx.fillStyle = '#eef3fa'; ctx.fillRect(0, 0, canvas.width, canvas.height);
    for (const cell of cells) {
      const image = await new Promise((resolve, reject) => { const x = new Image(); x.onload = () => resolve(x); x.onerror = reject; x.src = cell.src; });
      const ox = cell.col * W, oy = cell.row * H, s = cell.stats || {};
      ctx.fillStyle = '#17324d'; ctx.font = '800 13px system-ui'; ctx.fillText(cell.label, ox + 6, oy + 7);
      ctx.font = '700 11px system-ui'; ctx.fillStyle = '#a45100'; ctx.fillText('凸包 ' + (Number(s.perimeterCoverage || 0) * 100).toFixed(1) + '%', ox + 6, oy + 25);
      ctx.fillText('宽 ' + Number(s.avgWidthPx || 0).toFixed(2) + ' px', ox + 6, oy + 40);
      ctx.fillStyle = '#17324d'; ctx.fillText('内部 ' + (Number(s.interiorFrac || 0) * 100).toFixed(2) + '%', ox + 6, oy + 55);
      const top = oy + 66, maxW = W - 10, maxH = H - 74, scale = Math.min(maxW / image.width, maxH / image.height), dw = image.width * scale, dh = image.height * scale;
      ctx.drawImage(image, ox + (W - dw) / 2, top + (maxH - dh) / 2, dw, dh);
    }
    return canvas.toDataURL('image/png');
  }, payload);
  await page.close(); const path = join(OUT, output); const buf = Buffer.from(data.split(',')[1], 'base64'); writeFileSync(path, buf); shots.push({ file: output, bytes: buf.length }); return path;
}

async function composeZoom(path, clip, metric, output, kind) {
  const page = await browser.newPage(); const src = await imageData(path);
  const data = await page.evaluate(async ({ src, clip, metric, kind }) => {
    const image = await new Promise((resolve, reject) => { const x = new Image(); x.onload = () => resolve(x); x.onerror = reject; x.src = src; });
    const canvas = document.createElement('canvas'); canvas.width = 540; canvas.height = 960; const ctx = canvas.getContext('2d'); ctx.fillStyle = '#eef3fa'; ctx.fillRect(0, 0, 540, 960);
    const r = metric?.rect || metric?.bbox || { left: clip.x, top: clip.y, right: clip.x + clip.width, bottom: clip.y + clip.height };
    const left = Math.max(0, Math.min(clip.x, r.left) - 26), top = Math.max(0, Math.min(clip.y, r.top) - 26), right = Math.min(image.width, Math.max(clip.x + clip.width, r.right) + 26), bottom = Math.min(image.height, Math.max(clip.y + clip.height, r.bottom) + 26);
    const sw = Math.max(1, right - left), sh = Math.max(1, bottom - top), scale = Math.min(520 / sw, 820 / sh), dw = sw * scale, dh = sh * scale, ox = (540 - dw) / 2, oy = 72 + (820 - dh) / 2;
    ctx.drawImage(image, left, top, sw, sh, ox, oy, dw, dh); const sx = p => ox + (p - left) * scale, sy = p => oy + (p - top) * scale;
    ctx.strokeStyle = '#d33b22'; ctx.lineWidth = 3;
    if (kind === 'price' && metric?.rect) ctx.strokeRect(sx(metric.rect.left), sy(metric.rect.top), (metric.rect.right - metric.rect.left) * scale, (metric.rect.bottom - metric.rect.top) * scale);
    if (kind === 'plate' && metric?.bbox) { ctx.strokeStyle = '#1a9c55'; ctx.strokeRect(sx(metric.bbox.left), sy(metric.bbox.top), (metric.bbox.right - metric.bbox.left) * scale, (metric.bbox.bottom - metric.bbox.top) * scale); if (metric.polygon?.length) { ctx.strokeStyle = '#d39a17'; ctx.beginPath(); metric.polygon.forEach((p, i) => i ? ctx.lineTo(sx(p.x), sy(p.y)) : ctx.moveTo(sx(p.x), sy(p.y))); ctx.closePath(); ctx.stroke(); } }
    ctx.fillStyle = '#17324d'; ctx.font = '800 18px system-ui'; ctx.fillText(kind === 'price' ? '烤炉 Lv2 价格贴' : '售卖桌 Lv3 盘子堆', 12, 28);
    ctx.font = '700 14px system-ui'; ctx.fillStyle = kind === 'price' && metric?.diffPixels === 0 ? '#137b3a' : '#a45100';
    if (kind === 'price') ctx.fillText('价格矩形内描边像素: ' + (metric?.diffPixels ?? 'n/a'), 12, 50);
    else ctx.fillText('盘子像素框内比例: ' + ((Number(metric?.ratio || 0) * 100).toFixed(2)) + '% (' + (metric?.insidePixels ?? 0) + '/' + (metric?.platePixels ?? 0) + ')', 12, 50);
    return canvas.toDataURL('image/png');
  }, { src, clip, metric, kind });
  await page.close(); const outputPath = join(OUT, output); const buf = Buffer.from(data.split(',')[1], 'base64'); writeFileSync(outputPath, buf); shots.push({ file: output, bytes: buf.length }); return outputPath;
}

async function composeKnife(popupPath, padPath, popup, pad, baseline011, baseline013, output) {
  const page = await browser.newPage();
  const payload = { popup: await imageData(popupPath), pad: await imageData(padPath), baseline011: baseline011 ? await imageData(baseline011) : null, baseline013: baseline013 ? await imageData(baseline013) : null, popupMetrics: popup, padMetrics: pad };
  const data = await page.evaluate(async payload => {
    const load = src => src ? new Promise((resolve, reject) => { const image = new Image(); image.onload = () => resolve(image); image.onerror = reject; image.src = src; }) : null;
    const [popupIm, padIm, base011, base013] = await Promise.all([load(payload.popup), load(payload.pad), load(payload.baseline011), load(payload.baseline013)]);
    const canvas = document.createElement('canvas'); canvas.width = 540; canvas.height = 960; const ctx = canvas.getContext('2d'); ctx.fillStyle = '#eef3fa'; ctx.fillRect(0, 0, 540, 960);
    const crop = (im, rect, ox, title, detail) => { if (!im || !rect) return; const pad = 26, x0 = Math.max(0, Math.floor(rect.left - pad)), y0 = Math.max(0, Math.floor(rect.top - pad)), x1 = Math.min(im.width, Math.ceil(rect.right + pad)), y1 = Math.min(im.height, Math.ceil(rect.bottom + pad)), sw = Math.max(1, x1 - x0), sh = Math.max(1, y1 - y0), scale = Math.min(250 / sw, 380 / sh), dw = sw * scale, dh = sh * scale; ctx.drawImage(im, x0, y0, sw, sh, ox + (250 - dw) / 2, 56 + (380 - dh) / 2, dw, dh); ctx.fillStyle = '#17324d'; ctx.font = '800 16px system-ui'; ctx.fillText(title, ox + 8, 24); ctx.font = '700 12px system-ui'; ctx.fillText(detail, ox + 8, 43); };
    const popupData = payload.popupMetrics?.popup || {}, padData = payload.padMetrics?.pad || {};
    crop(popupIm, payload.popupMetrics?.iconRect, 10, '升级瞬间弹出刀', '高 ' + Number(popupData.heightScreenPx || 0).toFixed(2) + ' px · 纹理笔画 ' + Number(popupData.strokeWidthTexturePx || 0).toFixed(2) + ' px · #1d3047');
    crop(padIm, payload.padMetrics?.padRect, 280, '升级贴上的刀', '高 ' + Number(padData.heightScreenPx || 0).toFixed(2) + ' px · 纹理笔画 ' + Number(padData.strokeWidthTexturePx || 0).toFixed(2) + ' px · #26364a');
    ctx.fillStyle = '#17324d'; ctx.font = '800 15px system-ui'; ctx.fillText('贴上刀基线对照（同尺寸纹理）', 10, 470);
    const drawRef = (im, x, title) => { if (!im) return; const scale = Math.min(250 / im.width, 380 / im.height), dw = im.width * scale, dh = im.height * scale; ctx.drawImage(im, x + (250 - dw) / 2, 500 + (380 - dh) / 2, dw, dh); ctx.fillStyle = '#17324d'; ctx.font = '800 14px system-ui'; ctx.fillText(title, x + 8, 493); };
    drawRef(base011, 10, 'v0.1.1 贴上刀'); drawRef(base013, 280, 'v0.1.3 贴上刀');
    return canvas.toDataURL('image/png');
  }, payload);
  await page.close(); const path = join(OUT, output); const buf = Buffer.from(data.split(',')[1], 'base64'); writeFileSync(path, buf); shots.push({ file: output, bytes: buf.length }); return path;
}

async function run() {
  const pkg = staticScan(V014); browser = await launch();
  try {
    const page = await openGame(browser, V014, 'grid', errors, requests); const C = await prepareUnlocked(page); const cells = [];
    const groups = [
      { key: 'cutter', id: 'u_cutter', building: 'cutter_qierouji', row: 0, spot: [13.5, 6.5] },
      { key: 'grill', id: 'u_grill', building: 'grill_kaorouji', row: 1, spot: [27.5, 7.6] },
      { key: 'counter', id: 'u_counter', building: 'counter_shoumaizhuo', row: 2, spot: [28.6, -1.6] }
    ];
    for (const item of groups) for (let level = 1; level <= 3; level++) {
      await upgradeExact(page, C, item.key, level); await moveAway(page, item.spot);
      const stats = await outlineStats(page, item.key), labels = await labelOverlap(page), price = await priceOverlayDiff(page, item.id);
      outlineByLevel[item.key].push({ level, stats }); labelsByLevel.push({ key: item.key, level, value: labels }); priceChecks.push({ key: item.key, level, value: price });
      const rawPath = await recordRaw(page, item.key + '_lv' + level + '.png'); const clip = await screenClip(page, item.building, item.key === 'counter');
      const cropPath = join(RAW, item.key + '_lv' + level + '_crop.png'); await page.screenshot({ path: cropPath, clip }); rawFiles.push({ file: item.key + '_lv' + level + '_crop.png', bytes: statSync(cropPath).size }); cells.push({ row: item.row, col: level - 1, label: item.key + ' Lv' + level, stats, path: cropPath, rawPath });
    }
    gridDebug = await debugSnapshot(page); materialAudits.push({ phase: 'grid', value: await materialAudit(page) }); await page.close(); await composeGrid(cells, 'K2B14_01_lv123_three_buildings.png');

    const grillPage = await openGame(browser, V014, 'grill', errors, requests); const grillC = await prepareUnlocked(grillPage); await upgradeExact(grillPage, grillC, 'grill', 2); await moveAway(grillPage, [27.5, 7.6]);
    const grillPrice = await priceOverlayDiff(grillPage, 'u_grill'), grillRaw = await recordRaw(grillPage, 'grill_lv2_price.png'), grillClip = await screenClip(grillPage, 'grill_kaorouji'); await composeZoom(grillRaw, grillClip, grillPrice, 'K2B14_02_grill_lv2_price_closeup.png', 'price'); await grillPage.close();

    const counterPage = await openGame(browser, V014, 'counter', errors, requests); const counterC = await prepareUnlocked(counterPage); await setTimeScale(counterPage, 8); await cycleToRoast(counterPage, counterC); await moveTo(counterPage, ...counterC.stations.zones.g2_putCounter); await stop(counterPage); await sleep(300); await upgradeExact(counterPage, counterC, 'counter', 3); await moveAway(counterPage, [28.6, -1.6]);
    plateValue = await plateFrameRatio(counterPage); const counterRaw = await recordRaw(counterPage, 'counter_lv3_plate.png'), counterClip = await screenClip(counterPage, 'counter_shoumaizhuo', true); await composeZoom(counterRaw, counterClip, plateValue, 'K2B14_03_counter_lv3_closeup.png', 'plate'); materialAudits.push({ phase: 'counterLv3', value: await materialAudit(counterPage) }); await counterPage.close();

    const knifePage = await openGame(browser, V014, 'knife', errors, requests); const knifeC = await prepareUnlocked(knifePage); await upgradeExact(knifePage, knifeC, 'cutter', 1); await setTimeScale(knifePage, 1); await sleep(25); popupValue = await knifeMetrics(knifePage); const popupRaw = await recordRaw(knifePage, 'knife_popup.png'); await moveAway(knifePage, [21, 4]); padValue = await knifeMetrics(knifePage); const padRaw = await recordRaw(knifePage, 'knife_pad.png');
    const ref013 = existsSync(join(root, 'refs_v0_1_4', 'pad_u_cutter_Lv1.png')) ? join(root, 'refs_v0_1_4', 'pad_u_cutter_Lv1.png') : null; const ref011 = existsSync(join(RAW, 'knife_pad_v011.png')) ? join(RAW, 'knife_pad_v011.png') : null; await composeKnife(popupRaw, padRaw, popupValue, padValue, ref011, ref013, 'K2B14_04_knife_pad_vs_fx.png'); await knifePage.close();

    const auditPage = await openGame(browser, V014, 'audit', errors, requests); const auditC = await prepareUnlocked(auditPage); await upgradeExact(auditPage, auditC, 'grill', 2); await moveAway(auditPage, [27.5, 7.6]); visualAudit = await sceneVisualAudit(auditPage); await auditPage.close();
  } catch (error) { errors.push('script: ' + (error?.stack || error)); }
  finally { await browser.close(); }
  const cfgSha = createHash('sha256').update(readFileSync(join(root, 'src', 'config.ts'))).digest('hex');
  const outlinePass = ['cutter', 'grill', 'counter'].every(key => { const rows = outlineByLevel[key], l1 = rows.find(r => r.level === 1)?.stats, l2 = rows.find(r => r.level === 2)?.stats, l3 = rows.find(r => r.level === 3)?.stats; return l1?.outlinePx === 0 && l2?.perimeterCoverage >= .6 && l2?.avgWidthPx >= 2 && l3?.avgWidthPx > l2.avgWidthPx && l2.interiorFrac < .15 && l3.interiorFrac < .15; });
  const pricePass = priceChecks.length >= 9 && priceChecks.every(x => x.value?.stickerVisible === false || x.value?.diffPixels === 0); const status = errors.length === 0 && requests.length === 0 && outlinePass && pricePass && plateValue?.pass === true && shots.length === 4 && shots.every(s => s.bytes > 10000) ? 'PASS' : 'FAIL';
  const report = { generatedAt: new Date().toISOString(), status, requiredChecks: { outlinePass, pricePass, counterPlatePass: plateValue?.pass === true }, package: pkg, configSha256: cfgSha, outlineByLevel, priceChecks, counterPlate: plateValue, knife: popupValue && padValue ? { popup: popupValue, pad: padValue } : null, labelsByLevel, materialAudits, visualAudit, debug: gridDebug, rawFiles, shots, errors, requests };
  writeFileSync(join(OUT, 'shots_log.json'), JSON.stringify(report, null, 2)); console.log(JSON.stringify(report, null, 2)); if (status !== 'PASS') process.exitCode = 1;
}

await run();
