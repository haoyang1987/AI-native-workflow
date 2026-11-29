import { createWorld } from "../src/sim/createWorld.ts";
import { NEUTRAL, quantize } from "../src/sim/controls.ts";
import { counters } from "../src/sim/rules.ts";
import { update } from "../src/sim/update.ts";
import { movementRoute } from "../src/sim/movement.ts";
import { RUNTIME_CONFIG as runtime } from "../src/data/config.ts";
import { SCALE_SPEC as scale } from "../src/data/scale.ts";
import { LEVEL_LAYOUT as layout } from "../src/data/level.ts";
import { PHYSICS_SPEC as physics } from "../src/data/physics.ts";

const dist = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
const pad = kind => layout.pads.find(p => p.kind === kind).center;
const inCarry = s => [...s.bricks.values()].filter(b => b.location === "carried").length;
const vault = s => [...s.bricks.values()].filter(b => b.location === "stored" || b.location === "pledged").length;
const walls = s => [...s.registry.values()].filter(r => r.role === "break-wall");
const stepDistance = runtime.fixed_dt_seconds * runtime.base_old_values.hero_speed_mps;

function drivePoint(s, tick, x, z, { tolerance = 0.032, limit = 720, swing = false, speed = 1 } = {}) {
  let still = 0;
  let best = Infinity;
  for (let i = 0; i < limit; i++) {
    const at = s.hero.body.translation();
    const distance = dist(at, { x, z });
    if (distance <= tolerance) return true;
    const demand = Math.min(distance / stepDistance, speed);
    tick(quantize((x - at.x) / distance * demand, (z - at.z) / distance * demand, swing));
    if (distance < best - 0.004) { best = distance; still = 0; }
    else if (++still > 27) break;
  }
  return false;
}

function worldAnchor(body, local) {
  const q = body.rotation(), p = body.translation();
  const [x, y, z] = local;
  const ux = q.y * z - q.z * y, uy = q.z * x - q.x * z, uz = q.x * y - q.y * x;
  return [p.x + x + 2 * (q.w * ux + q.y * uz - q.z * uy),
    p.y + y + 2 * (q.w * uy + q.z * ux - q.x * uz),
    p.z + z + 2 * (q.w * uz + q.x * uy - q.y * ux)];
}

export async function buildTrajectory(log = () => {}) {
  const sim = await createWorld({ runtime, scale, physics, layout });
  const inputs = [], events = [], checkpoints = [];
  const groundSamples = new Map();
  const stats = { max_ball_speed: 0, max_chain_extension: 0, max_joint_error: 0,
    speed_over_18_ticks: 0, joint_gap_over_35mm_ticks: 0 };
  const dynamicContacts = new Map();
  const order = [];
  let loadedPass = null;
  let lastGateSign = 1;
  let maxPass = null;
  let maxChainCleared = null;
  const supportPasses = [];
  let failed = false;
  const hero = () => sim.hero.body.translation();
  const exists = id => sim.registry.get(id).active;
  const ball = () => sim.ball.body.translation();

  function sampleWeapon(before) {
    for (const part of [sim.ball, ...sim.links]) {
      const own = part.colliders[0].collider;
      sim.world.contactPairsWith(own, collider => {
        const id = sim.owner.get(collider.handle);
        const obstacle = id && sim.registry.get(id);
        if (!obstacle || !["gate", "warehouse", "table", "pillar", "boundary", "break-wall"].includes(obstacle.role)) return;
        let impulse = 0;
        let normal;
        sim.world.contactPair(own, collider, manifold => {
          for (let i = 0; i < manifold.numContacts(); i++) {
            impulse += Math.max(0, manifold.contactImpulse(i));
          }
          if (manifold.numContacts()) normal = manifold.normal();
        });
        if (impulse <= 0.001) return;
        const group = (part.role === "ball" ? "ball" : "chain") + "/" + id;
        const prior = dynamicContacts.get(group);
        if (!prior || impulse > prior.impulse) dynamicContacts.set(group, {
          tick: sim.tick, id: part.id, obstacle: id, impulse, normal,
          p: part.body.translation(), before: part.role === "ball" ? before : null, after: part.body.linvel(),
          contact_frames: 1 + (prior?.contact_frames ?? 0)
        });
        else prior.contact_frames++;
      });
    }
  }

  function sampleBricks() {
    for (const brick of sim.bricks.values()) {
      if (sim.tick - brick.started !== 36) continue;
      const r = sim.registry.get(brick.id);
      if (!r.active) continue;
      const p = r.body.translation(), v = r.body.linvel();
      groundSamples.set(brick.id, { tick: sim.tick, displacement: Math.hypot(p.x - brick.born[0], p.z - brick.born[2]),
        speed: Math.hypot(v.x, v.y, v.z), y: p.y, origin: brick.born, at: [p.x, p.y, p.z] });
    }
  }

  function tick(row = NEUTRAL) {
    const before = sim.ball.body.linvel();
    inputs.push(row);
    const emitted = update(sim, row);
    for (const e of emitted) {
      if (e.kind === "wall-broken") order.push(e.target_id);
      if (e.kind === "ball-trade" && e.detail.status === "upgraded") {
        supportPasses.push({ event: e, at: ball(), velocity: sim.ball.body.linvel(), measured_mass: sim.ball.body.mass(),
          actual_radius: sim.ball.colliders[0].collider.shape.radius });
      }
      if (["wall-broken", "ball-trade", "warehouse-trade", "refugee-returned", "skeleton-defeated"].includes(e.kind)) {
        log(e.tick + " " + e.kind + " " + e.target_id + " " + (e.detail.status ?? ""));
      }
    }
    events.push(...emitted);
    const b = ball(), h = hero(), v = sim.ball.body.linvel();
    const ballSpeed = Math.hypot(v.x, v.y, v.z);
    if (ballSpeed > stats.max_ball_speed) {
      stats.max_ball_speed = ballSpeed;
      stats.max_speed_at = { tick: sim.tick, p: b, before, after: v };
    }
    if (ballSpeed > 18) stats.speed_over_18_ticks++;
    const hand = sim.hand.body.translation();
    stats.max_chain_extension = Math.max(stats.max_chain_extension, Math.hypot(b.x - hand.x, b.y - hand.y, b.z - hand.z));
    let jointError = 0;
    for (const joint of sim.joints) {
      const a = worldAnchor(sim.registry.get(joint.a).body, joint.onA);
      const b = worldAnchor(sim.registry.get(joint.b).body, joint.onB);
      jointError = Math.max(jointError, Math.hypot(...a.map((p, i) => p - b[i])));
    }
    if (jointError > stats.max_joint_error) {
      stats.max_joint_error = jointError;
      stats.max_joint_error_at = sim.tick;
    }
    if (jointError > 0.035) stats.joint_gap_over_35mm_ticks++;
    sampleWeapon(before);
    const sign = Math.sign(h.z);
    if (sign !== lastGateSign && Math.abs(h.x) < 1.5) {
      const info = { tick: sim.tick, at: [h.x, h.y, h.z], ball: [b.x, b.y, b.z], carry: inCarry(sim),
        ball_level: sim.ballLevel, heading: sim.hero.heading };
      if (info.carry >= 6 && !loadedPass) loadedPass = info;
      if (sim.ballLevel === 3 && !maxPass) maxPass = info;
    }
    if (maxPass && !maxChainCleared && h.z > -3.2 && h.z < -0.81 && Math.abs(h.x) < 1.2
      && b.z < -0.81 && Math.abs(b.x) < 1.25) {
      const links = sim.links.map(link => ({ id: link.id, at: link.body.translation() }));
      if (links.every(link => link.at.z < -0.43)) {
        maxChainCleared = { tick: sim.tick, hero: h, ball: b, links };
      }
    }
    lastGateSign = sign;
    sampleBricks();
    return emitted;
  }

  function hold(num, row = NEUTRAL) {
    for (let i = 0; i < num; i++) tick(row);
  }

  const walk = (x, z, options) => drivePoint(sim, tick, x, z, options);

  function around(x, z) {
    const route = movementRoute(sim, hero(), { x, z }, physics.player.radius + 0.016);
    if (!route.length) return false;
    for (const point of route) {
      if (!walk(point.x, point.z, { tolerance: 0.063, limit: 58 })) return false;
    }
    return dist(hero(), { x, z }) < 0.07;
  }

  function requireWalk(x, z, options = {}) {
    if (walk(x, z, options) || around(x, z)) return;
    throw new Error("route stuck at " + JSON.stringify(hero()) + " heading to " + [x, z]);
  }

  function axisRoute(x, z) {
    const h = hero();
    if (Math.abs(h.z - z) > 0.30) {
      if (!walk(0, h.z) && Math.abs(hero().x) > 0.30) {
        const toward = Math.sign(z - h.z) || -1;
        for (const offset of [toward * 0.72, -toward * 0.78, toward * 1.21, -toward * 1.26]) {
          walk(hero().x, h.z + offset, { limit: 82 });
          if (walk(0, hero().z, { limit: 220 })) break;
        }
      }
      if (Math.abs(hero().x) > 0.20 && !around(0, hero().z)) {
        if (around(x, z)) return;
        throw new Error("axis blocked at " + JSON.stringify(hero()));
      }
      requireWalk(0, z);
    }
    if (walk(x, z)) return;
    if (Math.abs(x) > 0.25) {
      for (const sign of [1, -1]) {
        const sideZ = z + sign * 0.58;
        if (walk(hero().x, sideZ, { limit: 60 }) && walk(x, sideZ, { limit: 200 }) && walk(x, z)) return;
      }
    }
    requireWalk(x, z);
  }

  function collectBricks(ids) {
    let pending = ids.map(id => sim.bricks.get(id)).filter(b => b?.location === "ground");
    if (!pending.length) return;
    const ready = Math.max(...pending.map(b => b.started + 38));
    if (sim.tick < ready) hold(ready - sim.tick);
    pending = pending.filter(b => b.location === "ground");
    let tries = 0;
    while (pending.length && inCarry(sim) < runtime.brick_capacities[sim.warehouseTier] && ++tries <= 15) {
      const h = hero();
      pending.sort((a, b) => dist(sim.registry.get(a.id).body.translation(), h) - dist(sim.registry.get(b.id).body.translation(), h));
      const brick = pending.shift(), rec = sim.registry.get(brick.id);
      if (!rec.active) continue;
      const p = rec.body.translation();
      if (!walk(p.x, p.z, { tolerance: 0.35, limit: 260 }) && rec.active) {
        for (const offset of [0.76, -0.78, 1.04, -1.08]) {
          if (!rec.active) break;
          const laneZ = p.z + offset;
          if (walk(hero().x, laneZ, { tolerance: 0.09, limit: 70 })
            && walk(p.x, laneZ, { tolerance: 0.13, limit: 155 })) {
            walk(p.x, p.z, { tolerance: 0.32, limit: 90 });
          }
        }
      }
      pending = ids.map(id => sim.bricks.get(id)).filter(b => b?.location === "ground");
    }
  }

  function soonImpact(id, attempts = 150) {
    const input = quantize(0, 0, 1);
    for (let i = 0; i < attempts && exists(id); i++) tick(input);
    hold(2);
    return !exists(id);
  }

  function front(id, z) {
    for (const [x, offset] of [[0, 0], [0.38, 0], [-0.39, 0.10], [0, -0.32], [0.46, -0.32], [-0.46, 0.36], [0, 0.38]]) {
      if (!exists(id)) return;
      axisRoute(x, z + offset);
      tick(quantize(0, -1, 0));
      if (soonImpact(id, 245)) return;
    }
    throw new Error("no wall strike for " + id + " at " + JSON.stringify(hero()));
  }

  function side(id, x, z, sign) {
    for (const [xx, zz] of [[x, z], [x + sign * 0.25, z + 0.22],
      [x - sign * 0.27, z - 0.40], [x, z - 0.7], [x, z + 0.74], [x + sign * 0.45, z]]) {
      if (!exists(id)) return;
      axisRoute(xx, zz);
      tick(quantize(sign, 0, 0));
      if (soonImpact(id, 245)) return;
    }
    const traces = events.filter(e => e.kind === "weapon-contact" && e.target_id === id).slice(-15)
      .map(e => [e.tick, +e.detail.relative_speed.toFixed(2), +e.detail.impulse_Ns.toFixed(2)]);
    throw new Error("no side strike for " + id + " at " + JSON.stringify({ hero: hero(), traces }));
  }

  function monster(id) {
    for (let i = 0; i < 18 && exists(id); i++) {
      const npc = sim.registry.get(id);
      const p = npc.body.translation();
      const me = hero();
      const yaw = Math.atan2(p.z - me.z, p.x - me.x);
      const d = dist(p, me);
      if (d > 1.0) {
        const a = yaw + (i % 3 === 1 ? 0.61 : i % 3 === 2 ? -0.61 : 0);
        const length = Math.max(0.0, d - 0.95);
        walk(me.x + Math.cos(a) * length, me.z + Math.sin(a) * length, { limit: 180, tolerance: 0.09 });
      } else if (i > 0) {
        const a = yaw + (i % 2 ? 1.2 : -1.3);
        walk(me.x + Math.cos(a) * 0.78, me.z + Math.sin(a) * 0.78, { limit: 75, tolerance: 0.08 });
      }
      if (!exists(id)) break;
      const target = npc.body.translation(), current = hero();
      const angle = Math.atan2(target.z - current.z, target.x - current.x) + (i % 4 - 1) * 0.20;
      tick(quantize(Math.cos(angle), Math.sin(angle), 0));
      if (soonImpact(id, i === 0 ? 100 : 87)) break;
    }
    if (exists(id)) {
      const target = sim.registry.get(id).body.translation();
      const traces = events.filter(e => e.kind === "weapon-contact" && e.target_id === id).slice(-10)
        .map(e => [e.tick, e.detail.relative_speed, e.detail.impulse_Ns]);
      throw new Error("no NPC strike for " + id + " at " + JSON.stringify({ hero: hero(), target, traces }));
    }
    const coins = [...sim.coins.values()].filter(c => c.id.startsWith(id + "/coin/"));
    for (const coin of coins) {
      if (!coin.taken) walk(coin.at[0], coin.at[2], { tolerance: 0.29, limit: 200 });
    }
  }

  const stage = label => checkpoints.push({ label, tick: sim.tick, hero: hero(), ball: ball(), ...counters(sim) });
  const allIDs = () => [...sim.bricks.keys()];
  const backInCamp = () => axisRoute(0, 3.60);
  const collectWall = id => collectBricks(allIDs().filter(b => b.startsWith(id + "/brick/")));
  function bank(allowUpgrade = true) {
    backInCamp();
    const [, , uz] = pad("unload");
    requireWalk(-1.10, uz);
    hold(2);
    if (allowUpgrade && sim.warehouseTier < 2 && vault(sim)) {
      requireWalk(0, uz);
      const [x, , z] = pad("warehouse");
      axisRoute(x, z);
      hold(46);
      requireWalk(0, z);
      axisRoute(0, uz);
    }
  }

  function purchase() {
    if (sim.ballLevel === 3 || sim.coinsCollected - sim.coinsSpent < runtime.ball_upgrade_coin_costs[sim.ballLevel - 1]) return;
    const old = sim.ballLevel;
    const [x, , z] = pad("ball");
    const strategies = [[x, z, 0.80, 0], [x, z - 0.20, 0, 0.84], [x - 0.12, z, 0, -0.96],
      [x + 0.20, z + 0.17, -0.75, -0.12]];
    for (const [px, pz, dx, dz] of strategies) {
      axisRoute(0, pz - dz);
      axisRoute(px - dx, pz - dz);
      if (!walk(px, pz)) { axisRoute(0, 3.6); continue; }
      hold(46);
      if (sim.ballLevel !== old) { axisRoute(0, 3.60); return; }
      requireWalk(px - 0.94, pz);
    }
    for (const dz of [-1.02, 1.04]) {
      axisRoute(x, z + dz);
      hold(80);
      if (!walk(x, z, { speed: 0.33 })) { axisRoute(0, 3.6); continue; }
      hold(46);
      if (sim.ballLevel !== old) { axisRoute(0, 3.60); return; }
      axisRoute(0, 3.6);
    }
    throw new Error("failed sufficient coin transaction at " + sim.tick);
  }

  function refuge(id) {
    const rec = sim.registry.get(id);
    const p = rec.body.translation();
    if (rec.mode === "waiting") {
      if (!walk(p.x, p.z, { tolerance: 0.76 })) {
        requireWalk(0, p.z, { tolerance: 0.20 });
        hold(8);
      }
    }
    if (rec.mode !== "following" && rec.mode !== "returned") throw new Error("refugee would not follow " + id);
  }

  try {
    hold(180);
    stage("opening");
    hold(91, quantize(0, -1, 0));
    if (!soonImpact("A-front", 270)) front("A-front", 0.99);
    stage("A-front broken");
    collectWall("A-front");
    monster("A-skeleton-1");
    axisRoute(0, -3.18);
    monster("A-skeleton-2");
    side("A-left", -2.29, -3.33, -1);
    collectWall("A-left");
    side("A-right", 2.22, -4.08, 1);
    collectWall("A-right");
    refuge("A-refugee");
    bank();
    hold(120);
    if (sim.registry.get("A-refugee").mode !== "returned") throw new Error("A refuge did not return");
    purchase();
    if (inCarry(sim)) bank(false);
    stage("A supplies");

    axisRoute(0, -4.2);
    collectWall("A-right");
    collectWall("A-left");
    front("A-back", -5.68);
    collectWall("A-back");
    if (inCarry(sim) > 0) bank();

    for (const id of ["B", "C"]) {
      const room = layout.rooms.find(r => r.id === id);
      front(id + "-front", room.front + 1.13);
      collectWall(id + "-front");
      axisRoute(0, room.front - 0.76);
      monster(id + "-skeleton-1");
      monster(id + "-skeleton-2");
      side(id + "-left", -2.27, room.front - 1.53, -1);
      collectWall(id + "-left");
      side(id + "-right", 2.24, room.front - 3.16, 1);
      collectWall(id + "-right");
      refuge(id + "-refugee");
      bank();
      hold(125);
      if (sim.registry.get(id + "-refugee").mode !== "returned") throw new Error(id + " refugee did not return");
      if (id === "B") stage("B ready for ball");
      purchase();
      if (inCarry(sim)) bank(false);
      if (sim.warehouseTier < 2 && vault(sim) >= runtime.warehouse_upgrade_brick_costs[sim.warehouseTier]) bank();
      stage(id + " supplies");

      axisRoute(0, room.front - 2.15);
      collectWall(id + "-right");
      collectWall(id + "-left");
      front(id + "-back", room.back + 1.22);
      collectWall(id + "-back");
      bank();
    }
    bank();
    purchase();
    for (let pass = 0; pass < 5 && [...sim.bricks.values()].some(b => b.location === "ground"); pass++) {
      for (const wall of walls(sim)) {
        const res = allIDs().filter(id => id.startsWith(wall.id + "/brick/") && sim.bricks.get(id).location === "ground");
        if (!res.length) continue;
        const p = sim.registry.get(res[0]).body.translation();
        const z = p.z;
        axisRoute(0, z);
        collectBricks(res);
        if (inCarry(sim) >= runtime.brick_capacities[sim.warehouseTier]) bank();
      }
      bank();
    }
    for (const kind of ["warehouse", "ball"]) {
      const [x, , z] = pad(kind);
      const edge = x + Math.sign(x) * 0.86;
      axisRoute(0, z);
      requireWalk(edge, z);
      requireWalk(0, z);
    }
    axisRoute(0, 4.30);
    hold(60);
    stage("settlement");
    return {
      inputs, events, counters: counters(sim), checkpoints, stats, order, loadedPass, maxPass, maxChainCleared,
      groundSamples: Object.fromEntries(groundSamples), supportPasses,
      dynamicContacts: [...dynamicContacts.values()],
      remainingGround: [...sim.bricks.values()].filter(brick => brick.location === "ground").map(brick => ({
        id: brick.id, at: sim.registry.get(brick.id).body.translation()
      }))
    };
  } catch (error) {
    failed = true;
    throw new Error(String(error) + " | tick " + sim.tick + " | " + JSON.stringify(counters(sim))
      + " | walls " + order.join(",") + " | " + JSON.stringify(stats), { cause: error });
  } finally {
    try { sim.world.free(); } catch (error) { if (!failed) throw error; }
  }
}

export async function findNarrowRejection(prefix, log = () => {}) {
  const [, , padZ] = pad("ball");
  const attempts = [
    ...[0, 9, 18, 27].flatMap(wait => [true, false].map(travelSwing => ({
      entryX: 3.728, entryZ: padZ, wait, fromWest: true, travelSwing, dwellSwing: true
    }))),
    ...[18, 44, 71, 102].flatMap(wait => [true, false].map(dwellSwing => ({
      outerZ: 6.39, entryX: 3.728, entryZ: padZ + 0.026, wait, fromSouth: true, dwellSwing
    }))),
    { outerZ: 6.30, entryX: 3.63, entryZ: 4.0, wait: 62 },
    { outerZ: 6.58, entryX: 3.58, entryZ: 3.93, wait: 92 },
    { outerZ: 2.02, entryX: 3.64, entryZ: 4.06, wait: 50 },
    { outerZ: 1.96, entryX: 3.65, entryZ: 4.00, wait: 106 },
    { outerZ: 6.68, entryX: 3.68, entryZ: 4.03, wait: 116 }
  ];
  for (const attempt of attempts) {
    const s = await createWorld({ runtime, scale, physics, layout });
    const rows = [...prefix], events = [];
    try {
      for (const input of prefix) update(s, input);
      const start = counters(s);
      if (start.ball_level !== 2 || start.coins_balance < runtime.ball_upgrade_coin_costs[1]) {
        throw new Error("narrow probe requires the funded second upgrade stage");
      }
      const tick = row => { rows.push(row); events.push(...update(s, row)); };
      const walk = (x, z, swing = false) => drivePoint(s, tick, x, z, { limit: 540, swing });
      if (attempt.fromWest) {
        if (!walk(0, padZ) || !walk(2.08, padZ)) continue;
      } else {
        const armZ = attempt.fromSouth ? padZ + 0.99 : padZ;
        if (!walk(0, attempt.outerZ) || !walk(4.38, attempt.outerZ) || !walk(4.38, armZ)) continue;
        if (attempt.fromSouth && !walk(attempt.entryX, armZ)) continue;
      }
      const waitInput = attempt.fromWest ? quantize(0, 0, 1) : NEUTRAL;
      for (let i = 0; i < attempt.wait; i++) tick(waitInput);
      if (!walk(attempt.entryX, attempt.entryZ, attempt.travelSwing)) continue;
      const dwell = quantize(0, 0, attempt.dwellSwing);
      for (let i = 0; i < 46; i++) tick(dwell);
      const trades = events.filter(e => e.kind === "ball-trade");
      log({ attempt, trades, ball: s.ball.body.translation(), hero: s.hero.body.translation() });
      const trade = trades.find(e => e.detail.status === "no-space"
        && e.detail.clearance?.blocker?.startsWith("outer-east"));
      if (trade && trade.detail.before === trade.detail.after) {
        return { inputs: rows, prefix_ticks: prefix.length, trade };
      }
    } finally {
      s.world.free();
    }
  }
  return null;
}

if (typeof process !== "undefined" && process.argv[1]) {
  const { pathToFileURL } = await import("node:url");
  if (pathToFileURL(process.argv[1]).href === import.meta.url) {
    try {
      const data = await buildTrajectory(console.log);
      console.log(JSON.stringify({ ticks: data.inputs.length, counters: data.counters, checkpoints: data.checkpoints,
        loadedPass: data.loadedPass, maxPass: data.maxPass, stats: data.stats, remaining: data.remainingGround }));
    } catch (error) {
      console.error(error.message, error.cause?.stack ?? error.cause ?? "");
      process.exitCode = 1;
    }
  }
}
