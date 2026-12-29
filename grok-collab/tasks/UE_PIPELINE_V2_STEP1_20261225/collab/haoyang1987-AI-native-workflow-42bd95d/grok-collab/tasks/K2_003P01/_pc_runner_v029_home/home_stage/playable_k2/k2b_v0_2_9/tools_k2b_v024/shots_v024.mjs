import { createRequire } from 'node:module';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { mkdirSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';

const require = createRequire(import.meta.url);
const puppeteer = require('C:/Users/Administrator/playable_k2/k2_three/node_modules/puppeteer-core');
const root = resolve(process.cwd());
const out = join(root, 'shots_v0_2_4');
mkdirSync(out, { recursive: true });
const html = join(root, 'dist', 'K2_003P01_K2B_v0.2.4.html');
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const logs = [], errors = [];
const browser = await puppeteer.launch({ headless: true, executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required'] });
const page = await browser.newPage();
await page.setViewport({ width: 540, height: 960, deviceScaleFactor: 1, isMobile: true, hasTouch: true });
page.on('pageerror', (e) => errors.push('page: ' + e.message));
page.on('console', (m) => { if (m.type() === 'error') errors.push('console: ' + m.text()); });
await page.goto(pathToFileURL(html).href, { waitUntil: 'load' });
await wait(800);
const state = () => page.evaluate(() => window.__WOS1?.debug?.state?.() || {});
const move = async (x, z, settle = 100) => { await Promise.race([page.evaluate(([x, z]) => window.__WOS1.debug.moveTo(x, z), [x, z]), wait(9000)]); await wait(settle); };
const moveFast = async (x, z, settle = 25) => { await Promise.race([page.evaluate(([x, z]) => window.__WOS1.debug.moveTo(x, z), [x, z]), wait(9000)]); await wait(settle); };
const visual = () => page.evaluate(() => {
  const w = window.__WOS1, scene = w?.debug?.three?.scene;
  const group = scene?.getObjectByName('campfireDog');
  const node = (name) => scene?.getObjectByName(name);
  const wolves = scene ? scene.children.filter((g) => g?.name === 'thiefWolf') : [];
  const uv = w?.debug?.upgradeView?.() || {};
  return {
    guardDog: !!(group?.visible && node('guardDog')?.visible),
    guardCampfire: !!(group?.visible && node('guardCampfire')?.visible),
    guardWarmCircle: !!(group?.visible && node('guardWarmCircle')?.visible),
    guardCircle: !!(group?.visible && node('guardCircle')?.visible),
    u_guard: { icon: 'guard', price: Number(w?.config?.v12?.stickers?.u_guard?.cost || 0), view: uv.u_guard || null },
    u_cutter: { icon: 'knife', price: Number(w?.config?.v12?.stickers?.u_cutter?.levels?.[0]?.cost || 0), view: uv.u_cutter || null },
    heroShoo: { feedback: !!node('heroShooFeedback')?.visible, bubble: !!node('heroRoarBubble')?.visible, ripple: !!node('heroShooRipple')?.visible },
    wolf: (() => { const g = wolves.slice().sort((a, b) => Number(b?.userData?.shooFeedbackAt || -1) - Number(a?.userData?.shooFeedbackAt || -1))[0] || wolves[0]; return { visible: !!g, meatCount: g?.userData?.meatMeshes?.length || 0, exclaim: !!g?.getObjectByName('wolfExclaim')?.visible, tailTucked: !!g?.userData?.tailTucked, fleeVisual: !!g?.userData?.fleeVisual, jump: !!g?.userData?.shooJumpUntil && Number(w?.debug?.state?.()?.events?.at(-1)?.t || 0) < Number(g?.userData?.shooJumpUntil || 0) }; })()
  };
});
const C = await page.evaluate(() => window.__WOS1.config.v12);
const P = { yard: [1.5, -.4], g2: C.stations.zones.g2_putCounter, g1: C.stations.zones.g1_cash, g3: C.stations.zones.g3_putLegs, raw: C.stations.zones.g4_takeRaw, grill: C.stations.zones.g5_putGrill, roast: C.stations.zones.g6_takeRoast, steal: C.thief.route.steal, wolfView: [24, -4], wolfShove: [27, 1], guard: C.stickers.u_guard.pos, cutter: C.stickers.u_cutter.pos, d2: C.stickers.d2.pos };
const near = C.bear.positions.slice().sort((a, b) => b[0] - a[0]).slice(0, 8);
await page.evaluate(() => window.__WOS1.debug.setTimeScale(8));
async function hunt() { await move(...P.yard); for (const q of near) { if ((await state()).carry.leg >= 12) break; await move(q[0] + 1, q[1]); await wait(80); } await move(...P.yard); }
async function processLoop() { await move(...P.g3); await wait(450); let s = await state(); if (!s.belts?.belt1) { await move(...P.raw); await wait(350); await move(...P.grill); await wait(600); await move(...P.roast); await wait(600); } await move(...P.g2); await wait(800); }
async function earnRound() { await hunt(); await processLoop(); await move(...P.g1); await wait(900); await move(...P.yard); }
async function shot(name, label) { const s = await state(); const v = await visual(); const wolvesState = s.thieves?.wolves || []; const wolf = wolvesState.find((q) => Number(q.carry || 0) > 0 || q.state === 'shoo') || wolvesState[0]; const distanceHeroWolf = wolf ? Math.hypot(Number(s.hero?.x || 0) - Number(wolf.x || 0), Number(s.hero?.z || 0) - Number(wolf.z || 0)) : null; const events = (s.events || []).slice(-20); const roar = [...events].reverse().find((e) => e.name === 'heroRoar'); const shoo = [...events].reverse().find((e) => e.name === 'wolfShooed'); await page.screenshot({ path: join(out, name) }); logs.push({ name, label, gameSec: events.at(-1)?.t ?? null, distanceHeroWolf, sameFrameShooRoar: !!roar && !!shoo && roar.t === shoo.t, state: { stage: s.stage, hero: s.hero, cash: s.cash, spent: s.spent, table: s.table, stickers: s.stickers, upgrades: s.upgrades, thieves: s.thieves, events }, visual: v }); }

for (let i = 0; i < 14; i++) await earnRound();
await move(...P.wolfView);
let enterReady = false;
for (let i = 0; i < 140; i++) { const s = await state(); const w = s.thieves?.wolves || []; if (w.some((q) => q.state === 'in' || q.state === 'steal')) { enterReady = true; break; } await wait(100); }
await shot('K2B024_01a_steal_enter.png', '狼进场：灰白低模、英雄体型级轮廓');
await page.evaluate(() => window.__WOS1.debug.setTimeScale(8));
let s05 = await state(); let w05 = (s05.thieves?.wolves || []).find((q) => q.state === 'in' || q.state === 'steal') || s05.thieves?.wolves?.[0];
if (w05) {
  const dx = Number(s05.hero?.x || 0) - Number(w05.x || 0), dz = Number(s05.hero?.z || 0) - Number(w05.z || 0), d = Math.hypot(dx, dz) || 1;
  const edge = Number(C.thief.pace.shooRadius || 4) + .45;
  await moveFast(Number(w05.x) + dx / d * edge, Number(w05.z) + dz / d * edge, 20);
}
await page.evaluate(() => window.__WOS1.debug.setTimeScale(1));
for (let i = 0; i < 120; i++) { const s = await state(); if ((s.thieves?.wolves || []).some((q) => Number(q.carry || 0) > 0)) break; await wait(50); }
await shot('K2B024_01b_steal_bite.png', '狼叼肉：肉块放大并带红色感叹号');
await wait(20);
await shot('K2B024_05a_approach.png', '驱赶前：英雄停在 4 格半径外侧，狼仍叼肉');
await page.evaluate(() => window.__WOS1.debug.setTimeScale(1));
s05 = await state(); w05 = (s05.thieves?.wolves || []).filter((q) => Number(q.carry || 0) > 0).sort((a, b) => Math.hypot(Number(s05.hero?.x || 0) - Number(a.x || 0), Number(s05.hero?.z || 0) - Number(a.z || 0)) - Math.hypot(Number(s05.hero?.x || 0) - Number(b.x || 0), Number(s05.hero?.z || 0) - Number(b.z || 0)))[0] || s05.thieves?.wolves?.[0];
if (w05) {
  const dx = Number(s05.hero?.x || 0) - Number(w05.x || 0), dz = Number(s05.hero?.z || 0) - Number(w05.z || 0), d = Math.hypot(dx, dz) || 1;
  const inside = Math.max(.6, Number(C.thief.pace.shooRadius || 4) - .35);
  await moveFast(Number(w05.x) + dx / d * inside, Number(w05.z) + dz / d * inside, 20);
}
await wait(25);
await shot('K2B024_05b_roar.png', '驱赶同帧：英雄吼叫/波纹、狼感叹号后跳、肉开始回桌');
for (let i = 0; i < 30; i++) { const q = await state(); const ev = q.events || []; if (ev.some((e) => e.name === 'meatRecovered')) break; await wait(80); }
await wait(80);
await shot('K2B024_05c_wolf_flee.png', '驱赶完成：狼夹尾背离英雄，肉已回桌');
await page.evaluate(() => window.__WOS1.debug.setTimeScale(8));
await move(...P.wolfShove); await wait(700);
await shot('K2B024_01c_steal_escape.png', '靠近护店范围后狼逃离/回收');

for (let i = 0; i < 24; i++) { const s = await state(); if (s.stickers?.u_guard?.shown && s.stickers?.u_cutter?.shown) break; await earnRound(); }
await move(...P.g1); await wait(900);
await shot('K2B024_03_choice_two_pads.png', '两贴同帧：犬头 vs 刀，价格可读');

let guardBought = false;
for (let i = 0; i < 24 && !guardBought; i++) {
  let s = await state();
  if (!(s.stickers?.u_guard?.shown)) { await earnRound(); continue; }
  if (Number(s.cash || 0) < 150) { await earnRound(); continue; }
  await move(...P.guard); await wait(5000); s = await state(); guardBought = Number(s.upgrades?.levels?.guard || 0) > 0;
  if (!guardBought) await earnRound();
}
await shot('K2B024_02_guard_bought.png', '已买护店：雪橇犬、篝火、暖橙圈可见');

let cookBought = false;
for (let i = 0; i < 28 && !cookBought; i++) {
  let s = await state();
  if (!(s.stickers?.u_cutter?.shown)) { await earnRound(); continue; }
  if (Number(s.cash || 0) < 150) { await earnRound(); continue; }
  await move(...P.cutter); await wait(5000); s = await state(); cookBought = Number(s.upgrades?.levels?.cutter || 0) > 0;
  if (!cookBought) await earnRound();
}
await shot('K2B024_02_cook_bought.png', '已买提速：同构图对照');
const py = "from PIL import Image\nimport sys\na=Image.open(sys.argv[1]).convert('RGB').resize((270,960));b=Image.open(sys.argv[2]).convert('RGB').resize((270,960));o=Image.new('RGB',(540,960));o.paste(a,(0,0));o.paste(b,(270,0));o.save(sys.argv[3])";
execFileSync('python', ['-c', py, join(out, 'K2B024_02_guard_bought.png'), join(out, 'K2B024_02_cook_bought.png'), join(out, 'K2B024_02_guard_vs_cook.png')]);
logs.push({ name: 'K2B024_02_guard_vs_cook.png', label: '守/做同构图对照（左右拼接）', composedFrom: ['K2B024_02_guard_bought.png', 'K2B024_02_cook_bought.png'] });

for (let i = 0; i < 42; i++) {
  let s = await state();
  if (s.stickers?.d2?.shown) break;
  if (s.table?.bills > 0 && Number(s.cash || 0) < 200) { await move(...P.g1); await wait(700); await move(...P.yard); }
  if (s.stickers?.u_guard?.shown && Number(s.cash || 0) >= 5 && Number(s.upgrades?.levels?.guard || 0) < 1) { await move(...P.guard); await wait(3000); }
  if (s.stickers?.u_cutter?.shown && Number(s.cash || 0) >= 5 && Number(s.upgrades?.levels?.cutter || 0) < 2) { await move(...P.cutter); await wait(3000); }
  await earnRound();
}
let s = await state(); if (s.stickers?.d2?.shown) await move(...P.d2); await wait(800);
await shot('K2B024_04_d2_lit.png', 'D2 贴纸点亮后的真实流程画面');
await page.evaluate(() => window.__WOS1.debug.stop?.());
await browser.close();
writeFileSync(join(out, 'shots_log.json'), JSON.stringify({ viewport: { width: 540, height: 960 }, enterReady, guardBought, cookBought, shots: logs, errors }, null, 2), 'utf8');
console.log(JSON.stringify({ shots: logs.map((x) => x.name), enterReady, guardBought, cookBought, errors }));
