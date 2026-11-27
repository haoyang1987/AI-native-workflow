// Run from any directory: node /path/to/out/tests/physics.mjs [report-path]
import { createHash } from 'node:crypto';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createSimulation, DT } from '../src/sim.js';
import { AutoBot } from '../src/bot.js';

const SEED = 606;
const ROOT = fileURLToPath(new URL('../', import.meta.url));
const REPORT = resolve(process.argv[2] || resolve(ROOT, '../evidence/physics.json'));
const sha = bytes => createHash('sha256').update(bytes).digest('hex');
const rounded = n => Math.round(n * 1e6) / 1e6;
const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z);
const spread = ({ ball, hand }) => Math.hypot(ball.x - hand.x, ball.z - hand.z);
const checks = [];
const idle = { x: 0, z: 0, swing: false };
const walk = { x: 0, z: -1, swing: false };
const combat = { x: 0, z: -1, swing: true };

function check(name, pass) {
  checks.push({ check: name, pass: Boolean(pass) });
}

function compactInputs(inputs) {
  const result = [];
  for (const [tick, input] of inputs.entries()) {
    const previous = result.at(-1);
    if (!previous || previous.x !== input.x || previous.z !== input.z || previous.swing !== input.swing) {
      result.push({ tick, ...input });
    }
  }
  return result;
}

const pose = s => [s.hero, s.hand, ...s.links, s.ball];
const observable = s => ({
  hero: { x: rounded(s.hero.x), z: rounded(s.hero.z) },
  ball: { x: rounded(s.ball.x), y: rounded(s.ball.y), z: rounded(s.ball.z), speed: rounded(s.ball.speed) },
  horizontalSpread: rounded(spread(s)),
  verticalDrop: rounded(s.hand.y - s.ball.y),
  wallCount: s.wallCount, cabinetBroken: s.cabinetBroken, rescued: s.survivor.rescued
});

async function run(input, limit, { stopAtRescue = false, keepTrace = false, marks = [] } = {}) {
  const simulation = await createSimulation(SEED);
  const inputs = [], trace = [], samples = {}, temporalErrors = [];
  let maxSpread = 0, maxBallSpeed = 0, lagExample, lagTicks = 0;
  let state = simulation.getState();
  const ids = new Set(state.entities.filter(e => e.kind !== 'debris').map(e => e.id));
  let processed = 0;
  try {
    while (state.tick < limit) {
      const cmd = input(state.tick, state);
      inputs.push({ x: cmd.x || 0, z: cmd.z || 0, swing: Boolean(cmd.swing) });
      simulation.applyInput(cmd);
      simulation.step(DT);
      state = simulation.getState();
      if (keepTrace) trace.push(pose(state));
      if (marks.includes(state.tick)) samples[state.tick] = observable(state);
      maxSpread = Math.max(maxSpread, spread(state));
      maxBallSpeed = Math.max(maxBallSpeed, state.ball.speed);
      if (cmd.swing) {
        const hx = state.hand.x - state.hero.x, hz = state.hand.z - state.hero.z;
        const bx = state.ball.x - state.hero.x, bz = state.ball.z - state.hero.z;
        const lag = Math.atan2(hx * bz - hz * bx, hx * bx + hz * bz) * 180 / Math.PI;
        if (lag > 30 && lag < 150 && spread(state) > 0.65) {
          lagTicks++;
          lagExample ??= { tick: state.tick, degrees: rounded(lag), ...observable(state) };
        }
      }
      for (const e of state.events.slice(processed)) {
        if (e.type === 'rescue') continue;
        if (!ids.has(e.id) || e.tick !== state.tick || e.impulse < e.threshold || e.speed < e.minSpeed) {
          temporalErrors.push({ tick: state.tick, id: e.id, issue: '碰撞门或事件顺序不匹配' });
        }
        ids.delete(e.id);
      }
      processed = state.events.length;
      const intact = state.entities.filter(e => e.kind !== 'debris');
      if (intact.length !== ids.size || intact.some(entity => !ids.has(entity.id))) {
        temporalErrors.push({ tick: state.tick, issue: '可破坏实体数量发生了事件以外的变化' });
      }
      if (stopAtRescue && state.survivor.rescued) break;
    }
    return { inputs, trace, summary: {
      ticks: state.tick, final: observable(state), events: state.events, samples,
      maxSpread: rounded(maxSpread), maxBallSpeed: rounded(maxBallSpeed), lagTicks, lagExample,
      unexplainedChanges: temporalErrors
    }};
  } finally {
    simulation.dispose();
  }
}

function eventSummary(events) {
  return events.map(e => ({ tick: e.tick, type: e.type, id: e.id }));
}

async function verifyReplay(original) {
  const repeat = await run(t => original.inputs[t], original.inputs.length, { keepTrace: true });
  const first = original.summary.events, second = repeat.summary.events;
  const orderEqual = first.length === second.length && first.every((e, i) =>
    second[i].type === e.type && second[i].id === e.id);
  let maxPoseDrift = 0;
  original.trace.forEach((sample, t) => sample.forEach((point, n) => {
    maxPoseDrift = Math.max(maxPoseDrift, dist(point, repeat.trace[t][n]));
  }));
  const tickDelta = orderEqual ? Math.max(0, ...first.map((e, i) => Math.abs(e.tick - second[i].tick))) : null;
  return { ticks: repeat.summary.ticks, eventOrderEqual: orderEqual, maxEventTickDrift: tickDelta,
    maxPoseDistanceMetres: maxPoseDrift, events: eventSummary(second),
    identicalEventDetails: JSON.stringify(first) === JSON.stringify(second),
    unexplainedChanges: repeat.summary.unexplainedChanges };
}

const stationary = await run(() => idle, 600);
const forward = await run(() => walk, 600);
const release = await run(t => t < 60 || t >= 240 ? idle : { ...idle, swing: true }, 660,
  { marks: [60, 180, 240, 300, 360, 420, 540, 600, 660] });
const manual = await run(() => combat, 720, { stopAtRescue: true });
const auto = new AutoBot();
const script = await run((t, state) => auto.sample(state), 900,
  { stopAtRescue: true, keepTrace: true, marks: [65, 120, 200] });

const switchTick = 210;
const takeoverBot = new AutoBot();
const takeover = await run((t, state) => {
  if (t < switchTick) return takeoverBot.sample(state);
  if (t < switchTick + 18) return { x: 0, z: 1, swing: false };
  return combat;
}, 1080, { keepTrace: true, stopAtRescue: true, marks: [switchTick, switchTick + 18] });

const replayAuto = await verifyReplay(script);
const replayTakeover = await verifyReplay(takeover);
const actions = [stationary, forward, release, manual, script, takeover];
const initialState = release.summary.samples[60];
check('空闲10秒无破坏，铁球在握把下方自然垂落', !stationary.summary.events.length &&
  initialState.horizontalSpread < 0.02 && initialState.verticalDrop > 1.02);
check('原地甩球存在落后于握把的弧段，全程没有远程破坏', release.summary.lagTicks > 10 &&
  release.summary.maxSpread > 0.8 && release.summary.events.length === 0);
check('松开时保留惯性，七秒内回垂', release.summary.samples[300].ball.speed > 0.2 &&
  release.summary.samples[660].horizontalSpread < 0.10 && release.summary.samples[660].ball.speed < 0.2);
check('只按前进被墙体挡住，没有达到破坏门槛', !forward.summary.events.length &&
  forward.summary.final.hero.z > 0.47 && forward.summary.final.hero.z < 0.53);
check('同种子只增加甩球输入即可通过完整救援', manual.summary.final.rescued && manual.summary.final.cabinetBroken &&
  manual.summary.events[0].type === 'wall' && manual.summary.events.at(-1).type === 'rescue');
check('AutoBot 从原地观察跑到救援', script.summary.final.rescued && script.summary.events.at(-1).type === 'rescue');
check('逐步核对墙砖与木柜状态，仅对应球碰撞事件且速度与冲量均过门', actions.every(r =>
  r.summary.unexplainedChanges.length === 0));
const before = takeover.summary.samples[switchTick], after = takeover.summary.samples[switchTick + 18];
check('模拟中途更换输入源，保留已有破坏，反向位移后继续完成救援', before.wallCount > 0 &&
  after.wallCount >= before.wallCount && after.hero.z > before.hero.z + 0.20 && takeover.summary.final.rescued);
for (const [name, replay] of [['脚本', replayAuto], ['接管', replayTakeover]]) {
  check(name + '输入原样重置重播，事件身份/顺序、tick、姿态和碰撞值一致', replay.eventOrderEqual &&
    replay.maxEventTickDrift === 0 && replay.maxPoseDistanceMetres === 0 && replay.identicalEventDetails);
}

const report = {
  result: checks.every(c => c.pass) ? 'PASS' : 'FAIL',
  scope: 'Node.js 直接运行与试玩包共用的 Rapier WASM、AutoBot、applyInput 与 step。手动与接管为模拟输入指令。浏览器控件派发、ReplayPlayer、渲染和录屏另见浏览器证据。',
  testedAt: new Date().toISOString(), environment: { node: process.version, os: process.platform, arch: process.arch },
  seed: SEED, fixedStepSeconds: DT, simSha256: sha(await readFile(resolve(ROOT, 'src/sim.js'))),
  botSha256: sha(await readFile(resolve(ROOT, 'src/bot.js'))),
  parameters: { rapier: '0.19.3', gravityY: -12, links: 4, linkLengthMetres: 0.27,
    sphericalJoints: 5, ballRadiusMetres: 0.34, ballMassKg: 2.80, speedGateMps: 4,
    wallImpulseGateNs: 1.15, furnitureImpulseGateNs: 1.40, rescueDistanceMetres: 1.10 },
  driftBoundary: '仅观察同一 Mac、Node 进程、WASM 构建、种子与输入流。逐 tick 比较角色、手、四链节和铁球的坐标，另核对全部破坏/获救事件的 tick、目标与冲击记录。跨浏览器/平台、可变步长、渲染帧与视频像素未纳入本物理验证。',
  checks, scenarios: { idle: stationary.summary, forward: forward.summary, swingThenRelease: release.summary,
    manualCommands: manual.summary, autoBot: script.summary, takeover: { switchTick, ...takeover.summary } },
  commands: { encoding: '零起始 tick，保持上一条指令直至下一条，结束 tick 见各场景 ticks',
    autoBot: compactInputs(script.inputs), takeover: compactInputs(takeover.inputs) },
  replay: { autoBot: replayAuto, takeover: replayTakeover }
};
await mkdir(dirname(REPORT), { recursive: true });
await writeFile(REPORT, JSON.stringify(report, null, 2) + '\n', 'utf8');
console.log(report.result, REPORT);
for (const failed of checks.filter(c => !c.pass)) console.error(failed.check);
if (report.result !== 'PASS') process.exitCode = 1;
