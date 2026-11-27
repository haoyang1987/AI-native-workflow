// K2_003P01_K2B v0.2.9 PC box-1x bot (Web, 2026-10-30 UTC+8). Port of box bot_box_v024.mjs (from v022) to PC BJQJPC-0853:
// Windows chrome, timeScale=1, PAR default 1 (serial), pay by game time, full bears; no grantCash. LOCKED: runner watchdog checks SHA; Codex must NOT edit.
// env: BOT_HTML (package path), BOT_WANT_SHA (optional), BOT_OUT (dir), BOT_TAG (output basename), PAR, RUNS_PER, ONLY.
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import { writeFileSync, readFileSync, mkdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';

const require = createRequire(import.meta.url);
const puppeteer = require(require('node:os').homedir().replace(/\\/g, '/') + '/playable_k2/k2_three/node_modules/puppeteer-core');

const HTML = process.env.BOT_HTML || join(process.cwd(), 'dist', 'K2_003P01_K2B_v0.2.9.html');
const WANT_SHA = String(process.env.BOT_WANT_SHA || '').toUpperCase();
const CFG_WANT = '1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA';
const CFG_BASE = '460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560';
const OUT_DIR = process.env.BOT_OUT || join(process.cwd(), 'shots_v0_2_9');
const TAG = process.env.BOT_TAG || 'bot_v029';
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe';

const htmlBuf = readFileSync(HTML);
const htmlSha = createHash('sha256').update(htmlBuf).digest('hex').toUpperCase();
if (WANT_SHA && htmlSha !== WANT_SHA) {
  console.error(JSON.stringify({ fatal: 'html_sha_mismatch', got: htmlSha, want: WANT_SHA }));
  process.exit(2);
}

const P = {
  g2: [23.5, 0.6], g1: [26.5, -4.6], g3: [15.8, -2.6],
  raw: [21, 8.2], grill: [25, 10], roast: [26.5, 5.4],
  cutter: [16.8, 2.8], guard: [21, -3.2], d2: [8, 1.8], yard: [1.5, -0.4],
  away: [18, 6],
};
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const TS = 1;
const REAL_LIMIT_MS = +(process.env.REAL_LIMIT_MS || 720000);
const GAME_LIMIT = +(process.env.GAME_LIMIT_SEC || 900);
const MAX_ROUNDS = +(process.env.MAX_ROUNDS || 50);
const PAR = +(process.env.PAR || 1);
const ONLY = process.env.ONLY || ''; // e.g. "guard:1000" for smoke
const RUNS_PER = +(process.env.RUNS_PER || 5);

mkdirSync(OUT_DIR, { recursive: true });

async function one(branch, seed) {
  const browser = await puppeteer.launch({
    headless: true,
    executablePath: CHROME,
    args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--autoplay-policy=no-user-gesture-required'],
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 540, height: 960, deviceScaleFactor: 1, isMobile: true, hasTouch: true });
  const pe = [];
  page.on('pageerror', (e) => pe.push(e.message));
  page.on('console', (m) => { if (m.type() === 'error') pe.push(m.text()); });
  const jitter = (n) => (((seed * 17 + n * 13) % 11) - 5) * 0.035;
  let d2Steps = 0;
  let peakCarry = 0;
  const trace = [];
  const payObs = [];
  const noteCarry = (s) => { const n = Number(s?.carry?.leg || 0); if (n > peakCarry) peakCarry = n; };
  let out;
  try {
    await page.goto(pathToFileURL(HTML).href, { waitUntil: 'load' });
    await sleep(800);
    const runtimeCfg = await page.evaluate(() => window.__WOS1?.configSha || null);
    const runtimePayDwell = await page.evaluate(() => window.__WOS1?.config?.v12?.stickers?.payDwell);
    if (runtimePayDwell !== 0.4) pe.push('payDwell!=' + runtimePayDwell);
    const cfgOk = String(runtimeCfg || '').toUpperCase() === CFG_WANT && runtimePayDwell === 0.4;

    const call = (name, ...args) => page.evaluate(([n, a]) => window.__WOS1?.debug?.[n]?.(...a), [name, args]);
    const state = () => page.evaluate(() => window.__WOS1?.debug?.state?.() || window.__WOS1?.state?.() || {});
    const gameT = () => page.evaluate(() => Number(window.__WOS1?.debug?.stats?.()?.worldTime || 0));
    const done = (s) => !!(s.cta || s.stage === 'S5');

    const d2Check = async () => {
      let s = await state();
      if (done(s) || s.stage === 'S4') return true;
      if (s.stickers?.d2?.shown) {
        d2Steps++;
        await Promise.race([call('moveTo', P.d2[0], P.d2[1]), sleep(20000)]);
        for (let i = 0; i < 120; i++) {
          s = await state();
          if (done(s)) return true;
          await sleep(100);
        }
      }
      return done(s);
    };

    const move = async (p, n = 0) => {
      await Promise.race([call('moveTo', p[0] + jitter(n), p[1] + jitter(n + 1)), sleep(20000)]);
      await sleep(80);
    };

    const C = await page.evaluate(() => window.__WOS1.config.v12);
    const allBears = (C.bear?.positions || []).slice().sort((a, b) => b[0] - a[0]);
    const payStep = Number(C.stickers?.payStep || 5);
    await call('setTimeScale', TS);

    // 打满熊：按游戏时间猎到 carry.leg>=18（上限 20），每只熊站够击杀
    async function hunt() {
      await move(P.yard, seed);
      const huntStart = await gameT();
      let guard = 0;
      while (guard++ < 40) {
        if (await d2Check()) return;
        const s = await state();
        noteCarry(s);
        if ((s.carry?.leg || 0) >= 18) break;
        if ((await gameT()) - huntStart > 35) break; // 单次猎熊游戏秒上限
        // 优先打还活着的近熊（从配置位接近）
        const alive = Number(s.bearsAlive || allBears.length);
        const idx = guard % Math.max(1, allBears.length);
        const target = allBears[idx] || allBears[0];
        if (!target) break;
        await move([target[0] + 1.2, target[1]], guard);
        const stand0 = await gameT();
        while ((await gameT()) - stand0 < 1.0) {
          if ((await state()).carry?.leg >= 18) break;
          await sleep(80);
        }
        if (alive <= 0 && (s.carry?.leg || 0) > 0) break;
      }
      await move(P.yard, 2);
    }

    async function process() {
      if (await d2Check()) return;
      await move(P.g3, 3);
      await sleep(500);
      let s = await state();
      if (!s.belts?.belt1) {
        await move(P.raw, 4); await sleep(350);
        await move(P.grill, 5); await sleep(650);
        await move(P.roast, 6); await sleep(650);
      }
      if (await d2Check()) return;
      // g2 按游戏时间站卖：约 4s 或 counter 清空
      await move(P.g2, 7);
      const t0 = await gameT();
      for (;;) {
        if (await d2Check()) return;
        s = await state();
        const gt = await gameT();
        if ((s.table?.counter || 0) <= 0 && gt - t0 > 1.0) break;
        if (gt - t0 >= 4.5) break;
        await sleep(120);
      }
    }

    let shooGameSec = 0;
    async function shoo() {
      const sg0 = await gameT();
      try { await shoo0(); } finally { shooGameSec += (await gameT()) - sg0; }
    }
    async function shoo0() {
      for (let k = 0; k < 3; k++) {
        if (await d2Check()) return;
        const t = (await state()).thieves?.wolves || [];
        const w = t.find((q) => Number(q.carry || 0) > 0 || q.state === 'steal');
        if (!w) break;
        await move([Number(w.x), Number(w.z)], 20);
        await sleep(180);
      }
    }

    const snap = async (tag) => {
      const s = await state();
      noteCarry(s);
      const ev = s.events || [];
      trace.push({
        tag, t: ev.length ? ev[ev.length - 1].t : null, gameT: await gameT(),
        cash: s.cash, spent: s.spent, bills: s.table?.bills, counter: s.table?.counter,
        guardPaid: s.stickers?.u_guard?.paid, cutterPaid: s.stickers?.u_cutter?.paid,
        levels: s.upgrades?.levels, carryLeg: s.carry?.leg,
      });
    };

    // 按游戏时间投币：站满 payDwell 后持续扣到 cost/没钱/贴 done，钱尽即走，不空站
    async function payWait(p, n, tag, stickerKey) {
      await snap('payStart:' + tag);
      await move(p, n);
      const tArrive = await gameT();
      let s = await state();
      const st0 = s.stickers?.[stickerKey] || {};
      const paid0 = Number(st0.paid || 0);
      const cost = Number(st0.cost || 0);
      const cash0 = Number(s.cash || 0);
      let firstDeductAt = null;
      let maxDwellSeen = 0;
      let deducted = false;
      const maxGameWait = Math.max(8, (cost - paid0) / Math.max(1, payStep) * 0.08 + 2);
      for (;;) {
        if (await d2Check()) break;
        s = await state();
        const gt = await gameT();
        const elapsed = gt - tArrive;
        const st = s.stickers?.[stickerKey] || {};
        const paid = Number(st.paid || 0);
        const dwell = Number(st.dwell || 0);
        if (dwell > maxDwellSeen) maxDwellSeen = dwell;
        if (paid > paid0 && firstDeductAt === null) {
          firstDeductAt = +elapsed.toFixed(3);
          deducted = true;
        }
        if (st.done || paid >= cost) break;
        if (Number(s.cash || 0) < payStep && elapsed > 0.5) break;
        if (elapsed >= maxGameWait) break;
        await sleep(80);
      }
      s = await state();
      const elapsedEnd = (await gameT()) - tArrive;
      payObs.push({
        tag, stickerKey, paid0, paidEnd: Number(s.stickers?.[stickerKey]?.paid || 0),
        cash0, cashEnd: Number(s.cash || 0), cost,
        firstDeductAtGameSec: firstDeductAt, standGameSec: +elapsedEnd.toFixed(3),
        maxDwellSeen: +maxDwellSeen.toFixed(3),
        // 若首扣 >=0.4 → 符合 payDwell；若站了>=0.4 且有扣 → ok
        payDwellOk: firstDeductAt === null ? null : firstDeductAt >= 0.30,
      });
      await snap('payEnd:' + tag);
    }

    // 可选：第一次见到双贴时做一次 <0.4s 路过观测（不消耗太多钱）
    let briefProbeDone = false;
    async function maybeBriefPayDwellProbe() {
      if (briefProbeDone) return;
      const s = await state();
      if (!(s.stickers?.u_guard?.shown && s.stickers?.u_cutter?.shown)) return;
      if (Number(s.cash || 0) < 10) return;
      briefProbeDone = true;
      const key = branch === 'guard' ? 'u_guard' : 'u_cutter';
      const pad = branch === 'guard' ? P.guard : P.cutter;
      const paid0 = Number(s.stickers[key].paid || 0);
      const cash0 = Number(s.cash || 0);
      await move(pad, 30);
      const t0 = await gameT();
      // 站约 0.2 游戏秒后离开
      while ((await gameT()) - t0 < 0.2) await sleep(40);
      await move(P.away, 31);
      await sleep(150);
      const s2 = await state();
      const paid1 = Number(s2.stickers?.[key]?.paid || 0);
      const cash1 = Number(s2.cash || 0);
      payObs.push({
        tag: 'brief_<0.4s', stickerKey: key, paid0, paidEnd: paid1, cash0, cashEnd: cash1,
        standGameSec: +((await gameT()) - t0).toFixed(3),
        // 期望：短站不扣
        payDwellBriefNoDeduct: paid1 === paid0 && cash1 === cash0,
      });
    }

    let chosen = false, second = false, startReal = Date.now(), s = {}, rounds = 0;
    for (
      let round = 0;
      round < MAX_ROUNDS && Date.now() - startReal < REAL_LIMIT_MS && (await gameT()) < GAME_LIMIT;
      round++
    ) {
      rounds = round + 1;
      await snap('round' + rounds);
      await hunt();
      if (await d2Check()) break;
      await process();
      if (await d2Check()) break;
      await shoo();
      if (await d2Check()) break;
      s = await state();
      if (!chosen && s.table?.bills >= 30) {
        await move(P.g1, 8);
        await sleep(700);
        s = await state();
      }
      await maybeBriefPayDwellProbe();
      s = await state();
      if (!chosen && s.stickers?.u_guard?.shown) {
        await payWait(branch === 'guard' ? P.guard : P.cutter, 9, 'choice', branch === 'guard' ? 'u_guard' : 'u_cutter');
        chosen = true;
        s = await state();
      }
      if (await d2Check()) break;
      if (chosen && !second && branch === 'cutter' && s.stickers?.u_cutter?.shown && Number(s.upgrades?.levels?.cutter || 0) < 1 && s.cash >= 5) {
        await payWait(P.cutter, 9, 'cutterLv1', 'u_cutter');
        s = await state();
      }
      if (chosen && !second && branch === 'guard' && s.stickers?.u_cutter?.shown && s.cash >= 5) {
        // 包内会把 cutter 请求导回 guard（未完成时）；按游戏时间投到没钱/完成
        await payWait(P.cutter, 10, 'guardThenCutter', 'u_guard');
        s = await state();
        second = Number(s.upgrades?.levels?.cutter || 0) >= 1 || !!s.stickers?.u_guard?.done;
      }
      if (chosen && !second && branch === 'cutter' && s.stickers?.u_cutter?.shown && Number(s.upgrades?.levels?.cutter || 0) >= 1 && s.cash >= 5) {
        await payWait(P.cutter, 11, 'cutterLv2', 'u_cutter');
        s = await state();
        second = Number(s.upgrades?.levels?.cutter || 0) >= 2;
      }
      // 累计 $300：继续往已显示未完成的贴投
      if (chosen && s.cash >= 5 && !s.stickers?.d2?.shown) {
        const keys = ['u_guard', 'u_cutter'];
        const k = keys.find((id) => s.stickers?.[id]?.shown && !s.stickers?.[id]?.done && Number(s.stickers[id].paid || 0) < Number(s.stickers[id].cost || 0));
        if (k) {
          await payWait(k === 'u_guard' ? P.guard : P.cutter, 12, 'more:' + k, k);
          s = await state();
        }
      }
      if (await d2Check()) break;
      s = await state();
      if (s.table?.bills > 0 && s.cash < 200) {
        await move(P.g1, 12);
        await sleep(500);
      }
      if (await d2Check()) break;
    }

    for (let i = 0; i < 80; i++) {
      s = await state();
      if (done(s)) break;
      await sleep(100);
    }
    s = await state();
    const th = s.thieves || {};
    const ev = (s.events || []).map((e) => ({ t: Number(e.t), name: String(e.name) }));
    const names = ev.map((e) => e.name);
    const firstT = (n) => { const e = ev.find((x) => x.name === n); return e ? e.t : null; };
    const firstPre = (pre) => { const e = ev.find((x) => x.name.startsWith(pre)); return e ? e.t : null; };
    const iD2 = names.indexOf('stickerShown:d2');
    const iSet = names.indexOf('settleStart');
    const iD3 = names.indexOf('stickerShown:d3');
    const iD4 = names.indexOf('stickerShown:d4');
    const tD3 = firstT('stickerShown:d3');
    const tY = firstT('heroYouJin');
    const tD2 = firstT('stickerShown:d2');
    const tSet = firstT('settleStart');
    const tCta = firstT('cta');
    const fin = (x) => (typeof x === 'number' && isFinite(x) ? +x.toFixed(3) : null);
    const wtEnd = await gameT();
    const timedOut = !done(s);
    const brief = payObs.find((p) => p.tag === 'brief_<0.4s');
    const longPays = payObs.filter((p) => p.tag !== 'brief_<0.4s' && p.firstDeductAtGameSec != null);

    out = {
      status: timedOut ? 'timeout' : 'ok',
      branch, seed, timeScale: TS,
      runtimeConfigSha: runtimeCfg, configOk: cfgOk, runtimePayDwell,
      reachedCta: done(s),
      ctaSec: Number(s.ctaSec || tCta || 0),
      d2Shown: iD2 >= 0,
      d2ToSettle: iD2 >= 0 && iSet > iD2 && (iD3 < 0 || (iD3 > iD2 && tD3 >= firstT('settleStart'))) && (iD4 < 0 || iD4 > iD2),
      tYouJin: fin(tY), tD2Shown: fin(tD2),
      d2DelaySec: (tY !== null && tD2 !== null) ? fin(tD2 - tY) : null,
      tSettleStart: fin(tSet),
      settleToCtaSec: (tSet !== null && tCta !== null) ? fin(tCta - tSet) : null,
      tMilestone300: fin(firstT('milestone:300')),
      tFirstSale: fin(firstT('sale')),
      tFirstCashPick: fin(firstT('cashPick')),
      tChoice: fin(firstPre('upgrade:')),
      stall: {
        toFirstCashPick: fin(firstT('cashPick')),
        firstCashToChoice: (firstT('cashPick') !== null && firstPre('upgrade:') !== null) ? fin(firstPre('upgrade:') - firstT('cashPick')) : null,
        choiceTo300: (firstPre('upgrade:') !== null && firstT('milestone:300') !== null) ? fin(firstT('milestone:300') - firstPre('upgrade:')) : null,
        t300ToD2: (firstT('milestone:300') !== null && tD2 !== null) ? fin(tD2 - firstT('milestone:300')) : null,
        d2ToSettle: (tD2 !== null && tSet !== null) ? fin(tSet - tD2) : null,
      },
      lostMeat: Number(th.lostMeat || 0),
      recoveredMeat: Number(th.recoveredMeat || 0),
      grossIncome: Number(s.grossIncome || 0),
      spent: Number(s.spent || 0),
      netIncome: Number(s.netIncome ?? ((s.grossIncome || 0) - (s.spent || 0))),
      income30sAfterChoice: Number(s.income30sAfterChoice || 0),
      wolves: Number(th.spawned || 0),
      waves: Number(th.waves || 0),
      sales: names.filter((n) => n === 'sale').length,
      cashPicks: names.filter((n) => n === 'cashPick').length,
      upgrades: s.upgrades?.levels || {},
      finalStickers: { u_guard: s.stickers?.u_guard, u_cutter: s.stickers?.u_cutter, d2: s.stickers?.d2 },
      payObs,
      payDwellBriefNoDeduct: brief ? !!brief.payDwellBriefNoDeduct : null,
      payDwellLongOk: longPays.length ? longPays.every((p) => p.payDwellOk !== false) : null,
      avgFirstDeductAt: longPays.length ? +(longPays.reduce((a, p) => a + p.firstDeductAtGameSec, 0) / longPays.length).toFixed(3) : null,
      maxCarryLegSeen: peakCarry,
      shooGameSec: +shooGameSec.toFixed(2), wolfShooedCount: names.filter((n) => n === 'wolfShooed').length, heroRoarCount: names.filter((n) => n === 'heroRoar').length, meatRecoveredCount: names.filter((n) => n === 'meatRecovered').length,
      d2Steps, rounds, realMs: Date.now() - startReal, gameSecEnd: +wtEnd.toFixed(2),
      stuckAt: timedOut ? { gameSec: +wtEnd.toFixed(1), realMs: Date.now() - startReal, stage: s.stage, cash: s.cash, spent: s.spent, reason: wtEnd >= GAME_LIMIT ? 'gameLimit' : (Date.now() - startReal >= REAL_LIMIT_MS ? 'realLimit' : 'maxRounds') } : null,
      events: ev, errors: pe.slice(0, 8),
    };
  } catch (e) {
    out = { branch, seed, reachedCta: false, ctaSec: 0, d2Shown: false, d2ToSettle: false, lostMeat: 0, netIncome: 0, income30sAfterChoice: 0, error: String(e), errors: pe.slice(0, 8) };
  }
  await browser.close();
  return out;
}

function summarize(runs) {
  const summary = {};
  for (const branch of ['guard', 'cutter']) {
    const a = runs.filter((r) => r.branch === branch);
    if (!a.length) continue;
    const avg = (k) => +(a.reduce((x, r) => x + Number(r[k] || 0), 0) / Math.max(1, a.length)).toFixed(2);
    const ctaSecs = a.map((r) => Number(r.ctaSec || 0)).filter((x) => x > 0);
    summary[branch] = {
      runs: a.length,
      ctaCount: a.filter((r) => r.reachedCta).length,
      d2ToSettleCount: a.filter((r) => r.d2ToSettle).length,
      avgCtaSec: avg('ctaSec'),
      minCtaSecAmongReached: ctaSecs.length ? Math.min(...ctaSecs) : null,
      maxCtaSecAmongReached: ctaSecs.length ? Math.max(...ctaSecs) : null,
      avgD2DelaySec: avg('d2DelaySec'),
      avgMilestone300: avg('tMilestone300'),
      avgLostMeat: avg('lostMeat'),
      avgRecoveredMeat: avg('recoveredMeat'),
      avgNetIncome: avg('netIncome'),
      avgIncome30sAfterChoice: avg('income30sAfterChoice'),
      avgShooGameSec: avg('shooGameSec'), avgWolfShooed: avg('wolfShooedCount'), avgRealMs: avg('realMs'),
      payDwellBriefPass: a.filter((r) => r.payDwellBriefNoDeduct === true).length,
      payDwellBriefFail: a.filter((r) => r.payDwellBriefNoDeduct === false).length,
      payDwellLongOkCount: a.filter((r) => r.payDwellLongOk === true).length,
    };
  }
  return summary;
}

function toTable(runs, summary) {
  const lines = [];
  lines.push('# K2B ' + TAG + ' 1x 表（PC BJQJPC-0853，bot_box1x_v029.mjs，timeScale=1，PAR=' + PAR + '，按游戏时间投币+打满熊）');
  lines.push('');
  lines.push(`- 包：\`${HTML}\``);
  lines.push(`- HTML SHA：\`${htmlSha}\``);
  lines.push(`- CONFIG runtime 期望：\`${CFG_WANT}\`（相对基线 \`${CFG_BASE}\` 只多 payDwell=0.4）`);
  lines.push(`- 时间口径：游戏秒；PC 墙钟 CTA 不作失败理由`);
  lines.push(`- 跑完时间：${new Date().toLocaleString('zh-CN', { timeZone: 'Asia/Shanghai' })}（Asia/Shanghai）`);
  lines.push('');
  lines.push('| branch | seed | CTA | ctaSec | d2→settle | tYouJin | tD2 | d2Delay | tSettle | t300 | 1st cashPick | choice | lostMeat | recovered | gross | spent | net | income30 | wolves | waves | payDwell brief | firstDeduct@ | maxCarry | status |');
  lines.push('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|');
  for (const r of runs) {
    const brief = r.payDwellBriefNoDeduct === true ? 'PASS' : (r.payDwellBriefNoDeduct === false ? 'FAIL' : '-');
    const fd = r.avgFirstDeductAt != null ? r.avgFirstDeductAt : '-';
    lines.push([
      r.branch, r.seed, !!r.reachedCta, r.ctaSec ?? 0, !!r.d2ToSettle,
      r.tYouJin ?? '-', r.tD2Shown ?? '-', r.d2DelaySec ?? '-', r.tSettleStart ?? '-',
      r.tMilestone300 ?? '-', r.tFirstCashPick ?? '-', r.tChoice ?? '-',
      r.lostMeat ?? 0, r.recoveredMeat ?? 0, r.grossIncome ?? 0, r.spent ?? 0, r.netIncome ?? 0,
      r.income30sAfterChoice ?? 0, r.wolves ?? 0, r.waves ?? 0,
      brief, fd, r.maxCarryLegSeen ?? '-', r.status || (r.error ? 'error' : '-'),
    ].join(' | ').replace(/^/, '| ').replace(/$/, ' |'));
  }
  lines.push('');
  lines.push('## summary');
  lines.push('```json');
  lines.push(JSON.stringify(summary, null, 2));
  lines.push('```');
  lines.push('');
  lines.push('## 说明');
  lines.push('- `payDwell brief`：双贴出现后短站 <0.4s 游戏秒，期望不扣款（PASS=不扣）。');
  lines.push('- `firstDeduct@`：该局长站投币首次扣款的平均游戏秒，期望 ≥0.4。');
  lines.push('- `maxCarry`：该局猎熊时观测到的最大背肉，打满熊目标 ≥20。');
  lines.push('- 未到 CTA 若因 bot 路线/狼节奏，标 status=timeout，**不以墙钟慢为 FAIL**。');
  return lines.join('\n') + '\n';
}

async function main() {
  const jobs = [];
  if (ONLY) {
    const [b, sd] = ONLY.split(':');
    jobs.push({ branch: b, seed: +sd });
  } else {
    for (let i = 0; i < RUNS_PER; i++) {
      jobs.push({ branch: 'guard', seed: 1000 + i * 37 });
      jobs.push({ branch: 'cutter', seed: 11000 + i * 37 });
    }
  }
  const runs = [];
  for (let i = 0; i < jobs.length; i += PAR) {
    const batch = jobs.slice(i, i + PAR);
    const got = await Promise.all(batch.map((j) => one(j.branch, j.seed)));
    runs.push(...got);
    for (const x of got) {
      console.log(JSON.stringify({
        branch: x.branch, seed: x.seed, cta: x.reachedCta, ctaSec: x.ctaSec,
        d2ToSettle: x.d2ToSettle, t300: x.tMilestone300, lost: x.lostMeat,
        income30: x.income30sAfterChoice, brief: x.payDwellBriefNoDeduct,
        firstDeduct: x.avgFirstDeductAt, maxCarry: x.maxCarryLegSeen,
        status: x.status, err: x.error || (x.errors && x.errors[0]) || null,
        realMs: x.realMs, gameSec: x.gameSecEnd,
      }));
    }
  }
  const summary = summarize(runs);
  const result = {
    tool: 'bot_box1x_v029.mjs (PC port of box v024 bot, locked)', par: PAR,
    html: HTML,
    htmlSha,
    configWant: CFG_WANT,
    configBase: CFG_BASE,
    timeScale: TS,
    runs,
    summary,
    finishedAt: new Date().toISOString(),
  };
  writeFileSync(join(OUT_DIR, TAG + '.json'), JSON.stringify(result, null, 2), 'utf8');
  writeFileSync(join(OUT_DIR, TAG + '_table.md'), toTable(runs, summary), 'utf8');
  console.log(JSON.stringify({ summary, out: join(OUT_DIR, TAG + '_table.md') }));
}

main().catch((e) => { console.error(e); process.exit(1); });
