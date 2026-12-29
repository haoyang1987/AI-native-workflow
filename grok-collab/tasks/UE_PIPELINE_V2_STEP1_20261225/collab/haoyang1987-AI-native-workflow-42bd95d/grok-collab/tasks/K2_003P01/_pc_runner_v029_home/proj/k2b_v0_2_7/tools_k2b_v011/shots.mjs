import { createRequire } from 'node:module';
import { createHash } from 'node:crypto';
import { mkdirSync, writeFileSync, statSync, readFileSync, readdirSync, rmSync, existsSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
const puppeteer = require('C:\\Users\\Administrator\\playable_k2\\k2_three\\node_modules\\puppeteer-core');
const root = resolve(process.cwd());
const file = join(root, 'dist', 'K2_003P01_K2B_v0.1.1.html');
const out = join(root, 'shots_v0_1_1');
const raw = join(out, '_raw');
rmSync(raw, { recursive: true, force: true });
mkdirSync(raw, { recursive: true });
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
const debug = page => page.evaluate(() => ({ levelScales: window.__WOS1.debug.levelScales(), upgradeFx: window.__WOS1.debug.upgradeFx(), upgradeView: window.__WOS1.debug.upgradeView(), overlapReport: window.__WOS1.debug.overlapReport(), materialAudit: window.__WOS1.debug.materialAudit() }));
const move = (page, x, z, ms = 30000) => page.evaluate((x, z, ms) => Promise.race([window.__WOS1.debug.moveTo(x, z), new Promise(r => setTimeout(() => r('timeout'), ms))]), x, z, ms);
const setScale = (page, n) => page.evaluate(n => window.__WOS1.debug.setTimeScale(n), n);
async function waitUntil(fn, timeout = 30000, step = 70) {
  const end = Date.now() + timeout;
  while (Date.now() < end) { if (await fn()) return; await sleep(step); }
  throw new Error('waitUntil timeout');
}
async function waitForFile(path) { await waitUntil(() => existsSync(path) && statSync(path).size > 0, 5000, 10); return path; }
async function waitForLevel(page, key, level, timeout = 30000) {
  await waitUntil(async () => Number((await state(page)).upgrades?.levels?.[key] || 0) >= level, timeout, 35);
}
async function cycleToRoast(page, C) {
  const V = C.v12 || C, Z = V.stations.zones;
  const bears = V.bear.positions.slice().sort((a, b) => b[0] - a[0]);
  await move(page, 1.5, -0.4); let i = 0;
  for (const [x, z] of bears.slice(0, 10)) { await move(page, x + 1, z, 12000); await sleep(150); const s = await state(page); if (s.carry.leg >= 18 || ++i > 9) break; }
  await move(page, 1.5, -0.4); await move(page, 6, -0.4); await move(page, ...Z.g3_putLegs);
  await waitUntil(async () => (await state(page)).carry.leg <= 0, 12000, 90); await sleep(450);
  await sleep(1900);
  const s = await state(page);
  if (!s.belts.belt1) {
    await sleep(1000); await move(page, ...Z.g4_takeRaw); await sleep(1300); await move(page, ...Z.g5_putGrill);
    await waitUntil(async () => (await state(page)).carry.raw <= 0, 12000, 90); await sleep(400); await move(page, ...Z.g6_takeRoast); await sleep(1300);
  } else await sleep(2500);
}
async function sellAndPick(page, C) {
  const Z = (C.v12 || C).stations.zones;
  await move(page, ...Z.g2_putCounter); await sleep(5000);
  await waitUntil(async () => (await page.evaluate(() => window.__WOS1.debug.stats())).bills > 0, 30000, 100);
  await move(page, ...Z.g1_cash); await sleep(900);
  await waitUntil(async () => (await state(page)).events.some(e => e.name === 'cashPickup'), 12000, 80);
  return state(page);
}
async function prepareUnlocked(page) {
  const C = await config(page);
  await setScale(page, 8); await cycleToRoast(page, C); await sellAndPick(page, C);
  await page.evaluate(() => window.__WOS1.debug.grantCash(5000));
  return C;
}
async function stickerPos(page, id) {
  return page.evaluate(id => window.__WOS1.config.v12.stickers[id].pos, id);
}
async function capture(page, name, clip) {
  const p = join(out, name); await page.screenshot({ path: p, ...(clip ? { clip } : {}) }); await waitForFile(p);
  return { file: name, bytes: statSync(p).size };
}
async function buildingClip(page, building) {
  return page.evaluate(building => {
    const root = window.__WOS1.debug.three.scene.getObjectByName(building), camera = window.__WOS1.debug.three.camera;
    if (!root || !camera) return { x: 0, y: 0, width: 540, height: 960 };
    window.__WOS1.debug.three.scene.updateMatrixWorld(true);
    const b = new THREE.Box3().setFromObject(root), pts = [];
    for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) {
      const p = new THREE.Vector3(x, y, z).project(camera); pts.push({ x: (p.x * .5 + .5) * innerWidth, y: (-p.y * .5 + .5) * innerHeight });
    }
    const pad = 22, x0 = Math.max(0, Math.floor(Math.min(...pts.map(p => p.x)) - pad)), y0 = Math.max(0, Math.floor(Math.min(...pts.map(p => p.y)) - pad));
    const x1 = Math.min(innerWidth, Math.ceil(Math.max(...pts.map(p => p.x)) + pad)), y1 = Math.min(innerHeight, Math.ceil(Math.max(...pts.map(p => p.y)) + pad));
    return { x: x0, y: y0, width: Math.max(1, x1 - x0), height: Math.max(1, y1 - y0) };
  }, building);
}
async function composeGrid(browser, cells) {
  const page = await browser.newPage();
  const payload = cells.map(c => ({ label: c.label, src: 'data:image/png;base64,' + readFileSync(c.path).toString('base64') }));
  const data = await page.evaluate(async cells => {
    const W = 180, H = 180, c = document.createElement('canvas'); c.width = W * 3; c.height = H * 3;
    const x = c.getContext('2d'); x.fillStyle = '#eef3fa'; x.fillRect(0, 0, c.width, c.height); x.font = '700 13px system-ui'; x.textBaseline = 'top';
    for (let i = 0; i < cells.length; i++) {
      const im = await new Promise((resolve, reject) => { const a = new Image(); a.onload = () => resolve(a); a.onerror = reject; a.src = cells[i].src; });
      const ox = (i % 3) * W, oy = Math.floor(i / 3) * H, s = Math.min((W - 10) / im.width, (H - 28) / im.height), dw = im.width * s, dh = im.height * s;
      x.drawImage(im, ox + (W - dw) / 2, oy + 22 + (H - 22 - dh) / 2, dw, dh); x.fillStyle = '#17324d'; x.fillText(cells[i].label, ox + 6, oy + 5);
    }
    return c.toDataURL('image/png');
  }, payload);
  await page.close();
  const buf = Buffer.from(data.split(',')[1], 'base64'), p = join(out, 'K2B11_02_lv123_compare.png');
  writeFileSync(p, buf); return { file: 'K2B11_02_lv123_compare.png', bytes: buf.length };
}

const browser = await launch();
const shots = [];
let firstCashState = null, compareDebug = null, momentDebug = null, momentVisual = null, materialBefore = null, materialAfter = null;
try {
  const first = await open(browser, 'firstcash'), C = await config(first);
  await setScale(first, 8); await cycleToRoast(first, C); firstCashState = await sellAndPick(first, C);
  await move(first, 30, -4); await move(first, 30, 4); await move(first, 21, 4); await setScale(first, 1); await sleep(500); shots.push(await capture(first, 'K2B11_01_firstcash_3stickers.png')); await first.close();

  const compare = await open(browser, 'compare'), CC = await prepareUnlocked(compare);
  const cells = [];
  const ids = [{ key: 'cutter', id: 'u_cutter', building: 'cutter_qierouji' }, { key: 'grill', id: 'u_grill', building: 'grill_kaorouji' }, { key: 'counter', id: 'u_counter', building: 'counter_shoumaizhuo' }];
  for (const item of ids) {
    const pos = await stickerPos(compare, item.id);
    for (let level = 1; level <= 3; level++) {
      await move(compare, ...pos, 30000); await waitForLevel(compare, item.key, level);
      await move(compare, 21, 4, 30000); await setScale(compare, 1); await sleep(700);
      const rawPath = join(raw, item.key + '_lv' + level + '.png'), cropPath = join(raw, item.key + '_lv' + level + '_crop.png');
      await compare.screenshot({ path: rawPath }); await waitForFile(rawPath); const clip = await buildingClip(compare, item.building); await compare.screenshot({ path: cropPath, clip }); await waitForFile(cropPath);
      cells.push({ label: item.key + ' Lv' + level, path: cropPath });
    }
  }
  compareDebug = await debug(compare); shots.push(await composeGrid(browser, cells)); await compare.close();

  const moment = await open(browser, 'moment'); await prepareUnlocked(moment);
  await move(moment, 30, -4); await move(moment, 30, 4); await move(moment, 19.4, 4.4);
  materialBefore = await moment.evaluate(() => window.__WOS1.debug.materialAudit());
  const cutterPos = await stickerPos(moment, 'u_cutter');
  await setScale(moment, 1); await move(moment, 18.6, 4.0, 30000);
  await waitUntil(async () => { const s = await state(moment); const fx = await moment.evaluate(() => window.__WOS1.debug.upgradeFx()); return Number(s.upgrades?.levels?.cutter || 0) >= 1 && fx.active > 0; }, 30000, 5);
  momentVisual = await moment.evaluate(() => { const fx = window.__WOS1.debug.upgradeFx(), scene = window.__WOS1.debug.three.scene, camera = window.__WOS1.debug.three.camera, root = scene.getObjectByName('upgradeFx_cutter'), flashes = []; scene.traverse(o => { if (o.userData?.upgradeFlash) flashes.push({ visible: o.visible, renderOrder: o.renderOrder, transparent: o.material?.transparent, depthTest: o.material?.depthTest, color: o.material?.color?.getHexString?.(), screen: (() => { const p = o.getWorldPosition(new THREE.Vector3()).project(camera); return [(p.x * .5 + .5) * innerWidth, (-p.y * .5 + .5) * innerHeight]; })() }); }); const screen = o => { const p = o.getWorldPosition(new THREE.Vector3()).project(camera); return [(p.x * .5 + .5) * innerWidth, (-p.y * .5 + .5) * innerHeight]; }; const alpha = o => { const cv = o.material?.map?.image, ctx = cv?.getContext?.('2d'); if (!ctx) return null; const d = ctx.getImageData(0, 0, cv.width, cv.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 8) n++; return n; }; return { active: fx.active, timeScale: window.__WOS1.debug.stats().timeScale, flashes, root: root ? { visible: root.visible, position: root.position.toArray(), world: root.getWorldPosition(new THREE.Vector3()).toArray(), children: root.children.map(o => ({ type: o.type, visible: o.visible, frustumCulled: o.frustumCulled, opacity: o.material?.opacity, alpha: alpha(o), position: o.position.toArray(), screen: screen(o), scale: o.scale.toArray() })) } : null }; });
  await moment.evaluate(() => { void window.__WOS1.debug.moveTo(21, 4); });
  await sleep(70); shots.push(await capture(moment, 'K2B11_03_upgrade_moment.png'));
  const upgradeT = await moment.evaluate(() => { const h = window.__WOS1.debug.upgradeFx().history; return h.length ? h[h.length - 1].t : window.__WOS1.debug.stats().worldTime; });
  await move(moment, 20.5, 4.0, 30000); await waitUntil(async () => (await moment.evaluate(() => window.__WOS1.debug.stats().worldTime)) >= upgradeT + 1, 5000, 10);
  materialAfter = await moment.evaluate(() => window.__WOS1.debug.materialAudit()); shots.push(await capture(moment, 'K2B11_04_after_fx_1s.png')); momentDebug = await debug(moment); await moment.close();
} catch (e) { errors.push('script: ' + (e?.stack || e)); }
finally { await browser.close(); }
const pkg = readFileSync(file), rawFiles = readdirSync(raw).filter(x => x.endsWith('.png')).sort();
const report = {
  status: errors.length === 0 && shots.length === 4 && shots.every(s => s.bytes > 10000) && rawFiles.length === 18 && materialAfter?.changed?.length === 0 ? 'PASS' : 'FAIL',
  shots, rawFiles, errors,
  firstCash: { cash: firstCashState?.cash, stage: firstCashState?.stage, cashPickup: !!firstCashState?.events?.some(e => e.name === 'cashPickup') },
  compare: compareDebug, moment: momentDebug, momentVisual, materialAudit: { before: materialBefore, after: materialAfter },
  package: { bytes: pkg.length, sha256: createHash('sha256').update(pkg).digest('hex') },
  configSha256: createHash('sha256').update(readFileSync(join(root, 'src', 'config.ts'))).digest('hex')
};
writeFileSync(join(out, 'shots_log.json'), JSON.stringify(report, null, 2)); console.log(JSON.stringify(report, null, 2));
if (report.status !== 'PASS') process.exitCode = 1;
