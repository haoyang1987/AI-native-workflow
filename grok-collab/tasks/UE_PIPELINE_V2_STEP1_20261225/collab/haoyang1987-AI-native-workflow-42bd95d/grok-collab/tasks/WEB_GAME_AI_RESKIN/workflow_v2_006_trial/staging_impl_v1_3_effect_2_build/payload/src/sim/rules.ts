import { addCollider, bodyRecord, orientation, removeBody, tuple, updateWarehouse, vector } from "./createWorld.ts";
import { reachable } from "./movement.ts";

const distance = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
const ordered = iterable => [...iterable].sort((a, b) => a.id.localeCompare(b.id, "en"));

export function event(s, kind, subject_id, target_id, detail) {
  s.events.push({ tick: s.tick, kind, subject_id, target_id, detail });
}

function random(s) {
  let n = s.random;
  n ^= n << 13;
  n ^= n >>> 17;
  n ^= n << 5;
  s.random = n >>> 0;
  return s.random / 4294967296;
}

function pickupSensor(s, record) {
  addCollider(s, record, s.rapier.ColliderDesc.ball(s.config.pickup_radius_m).setSensor(true).setDensity(0)
    .setActiveCollisionTypes(s.rapier.ActiveCollisionTypes.ALL)
    .setCollisionGroups(s.physics.group.heroSensor), record.id + "/pickup-sensor");
}

function brickDrops(s, wall, contact) {
  const p = contact.ballCenter;
  const player = s.hero.body.translation();
  const isHorizontal = wall.instance.axis === "x";
  const sideAxis = isHorizontal ? 0 : 2, normalAxis = isHorizontal ? 2 : 0;
  const sign = Math.sign(tuple(player)[normalAxis] - wall.instance.fixed) || 1;
  const [w, h, d] = s.scale.wall.brick;
  const pos = Math.min(wall.instance.end - 0.93, Math.max(wall.instance.start + 0.93, p[sideAxis]));
  const ids = [];
  for (let i = 0; i < s.config.brick_per_wall_unit; i++) {
    const id = wall.id + "/brick/" + (i + 1);
    const location = [0, 0.36 + i * 0.035, 0];
    location[sideAxis] = pos + (i - 1) * (isHorizontal ? w + 0.055 : d + 0.11);
    location[normalAxis] = wall.instance.fixed + sign * (s.scale.wall.brick[2] / 2 + (isHorizontal ? d : w) / 2 + 0.025);
    const desc = s.rapier.RigidBodyDesc.dynamic().setLinearDamping(0.60).setAngularDamping(0.9)
      .setCcdEnabled(true);
    const rec = bodyRecord(s, id, "brick", location, desc);
    addCollider(s, rec, s.rapier.ColliderDesc.cuboid(w / 2, h / 2, d / 2)
      .setCollisionGroups(s.physics.group.brick).setFriction(0.78).setRestitution(0.11).setMass(0.65), id + "/brick");
    pickupSensor(s, rec);
    const velocity = [(random(s) - 0.5) * 0.24, 0.62 + random(s) * 0.35, (random(s) - 0.5) * 0.24];
    velocity[normalAxis] = sign * (0.90 + random(s) * 0.28);
    rec.body.setLinvel(vector(velocity), true);
    s.bricks.set(id, { id, location: "ground", started: s.tick, born: location, slot: -1 });
    ids.push(id);
  }
  return ids;
}

function breakWall(s, wall, contact) {
  removeBody(s, wall);
  s.pathRevision++;
  const ids = brickDrops(s, wall, contact);
  event(s, "wall-broken", "ball", wall.id, { position: contact.position, brick_ids: ids, hits: wall.hits });
}

function defeat(s, npc, contact) {
  const position = tuple(npc.body.translation());
  npc.mode = "defeated";
  removeBody(s, npc);
  const ids = [];
  for (let i = 0; i < s.config.coin_per_skeleton; i++) {
    const id = npc.id + "/coin/" + (i + 1);
    const angle = 2 * Math.PI * i / s.config.coin_per_skeleton;
    const p = [position[0] + 0.27 * Math.cos(angle), 0.13, position[2] + 0.27 * Math.sin(angle)];
    const rec = bodyRecord(s, id, "coin", p, s.rapier.RigidBodyDesc.fixed());
    pickupSensor(s, rec);
    s.coins.set(id, { id, at: p, started: s.tick, taken: false });
    ids.push(id);
  }
  event(s, "skeleton-defeated", "ball", npc.id, { position, relative_speed: contact.speed, coin_ids: ids });
}

export function weaponImpact(s, before, beforeNPC) {
  const ball = s.ball.colliders[0].collider;
  const aggregate = new Map();
  const currentPosition = tuple(s.ball.body.translation());
  s.world.contactPairsWith(ball, other => {
    const id = s.owner.get(other.handle);
    if (!id) return;
    const target = s.registry.get(id);
    let impulse = 0, touches = false, strongest = -Infinity, position = null;
    s.world.contactPair(ball, other, manifold => {
      for (let i = 0; i < manifold.numContacts(); i++) {
        const impulseAtPoint = manifold.contactImpulse(i);
        if (manifold.contactDist(i) <= 0.001 || impulseAtPoint > 0) {
          touches = true;
          impulse += Math.max(0, impulseAtPoint);
        }
      }
      for (let i = 0; i < manifold.numSolverContacts(); i++) {
        const tightness = -manifold.solverContactDist(i);
        if (tightness <= strongest) continue;
        strongest = tightness;
        position = tuple(manifold.solverContactPoint(i));
      }
    });
    if (!touches) return;
    const velocity = beforeNPC.get(target.id) ?? { x: 0, y: 0, z: 0 };
    const speed = Math.hypot(before.x - velocity.x, before.y - velocity.y, before.z - velocity.z);
    const last = aggregate.get(id);
    const best = position && (!last?.position || impulse > last.positionImpulse);
    aggregate.set(id, { speed, impulse: (last?.impulse ?? 0) + impulse, ballCenter: currentPosition,
      position: best ? position : last?.position, positionImpulse: best ? impulse : last?.positionImpulse,
      tags: [...(last?.tags ?? []), target.colliders.find(c => c.collider.handle === other.handle)?.shapeRef].filter(Boolean) });
  });

  const next = new Map();
  for (const id of [...aggregate.keys()].sort()) {
    const hit = aggregate.get(id);
    next.set(id, s.tick);
    const target = s.registry.get(id);
    const destructible = target.role === "break-wall" || target.role === "skeleton";
    if (s.activeContacts.has(id) || !destructible) continue;
    const { ball_speed_gate_mps, old_wall_impulse_gate_Ns } = s.config.base_old_values;
    const hard = hit.speed >= ball_speed_gate_mps && hit.impulse >= old_wall_impulse_gate_Ns;
    hit.position ??= hit.ballCenter;
    event(s, "weapon-contact", "ball", id, {
      relative_speed: hit.speed, impulse_Ns: hit.impulse, usable: hard, position: hit.position,
      ball_center: hit.ballCenter, shapes: hit.tags
    });
    if (!hard) continue;
    if (target.role === "break-wall") {
      target.hits++;
      const needed = s.physics.contact.wallHits[s.ballLevel - 1];
      if (target.hits >= needed) breakWall(s, target, hit);
      else event(s, "wall-cracked", "ball", id, { hits: target.hits, position: hit.position });
    } else {
      target.hits = (target.hits ?? 0) + 1;
      if (target.hits >= s.physics.contact.skeletonHits) defeat(s, target, hit);
    }
  }
  s.activeContacts = next;
}

function inventory(s, location) {
  return ordered(s.bricks.values()).filter(brick => brick.location === location);
}

function pickup(s, hero, sensors) {
  let available = s.config.brick_capacities[s.warehouseTier] - inventory(s, "carried").length;
  const radius = s.config.pickup_radius_m;
  for (const brick of inventory(s, "ground")) {
    if (!available) break;
    const rec = s.registry.get(brick.id);
    const p = rec.body.translation();
    if (!sensors.has(brick.id) || s.tick - brick.started < Math.round(s.config.debris_pickable_after_seconds / s.config.fixed_dt_seconds)
      || distance(hero, p) > radius) continue;
    removeBody(s, rec);
    brick.location = "carried";
    available--;
    event(s, "brick-picked", "hero", brick.id, { from: tuple(p), to: tuple(hero) });
  }
  for (const coin of ordered(s.coins.values())) {
    if (coin.taken || !sensors.has(coin.id) || coin.started === s.tick || distance(hero, vector(coin.at)) > radius) continue;
    coin.taken = true;
    s.coinsCollected++;
    removeBody(s, s.registry.get(coin.id));
    event(s, "coin-picked", "hero", coin.id, { from: coin.at, to: tuple(hero), coins_collected: s.coinsCollected });
  }
}

function unload(s, hero, sensors) {
  const pad = s.layout.pads.find(p => p.kind === "unload");
  if (!sensors.has(pad.id) || distance(hero, vector(pad.center)) > pad.radius) return false;
  const slotCount = s.config.brick_capacities[s.warehouseTier];
  const used = new Set([...inventory(s, "stored"), ...inventory(s, "pledged")].map(brick => brick.slot));
  let changed = false, slot = 0;
  for (const brick of inventory(s, "carried")) {
    while (used.has(slot)) slot++;
    if (slot >= slotCount) break;
    brick.slot = slot;
    brick.location = "stored";
    used.add(slot);
    changed = true;
    event(s, "brick-unloaded", "hero", brick.id, { from: tuple(hero),
      to: s.layout.warehouse.tiers[s.warehouseTier].slots[slot].center, slot });
  }
  return changed;
}

function sphereClearance(s, radius, candidate, currentRadius) {
  const col = s.ball.colliders[0].collider;
  const R = s.rapier;
  const filter = R.QueryFilterFlags.EXCLUDE_SENSORS;
  const group = col.collisionGroups();
  const current = s.ball.body.translation();
  const castSupport = predicate => s.world.castShape(current, orientation, { x: 0, y: -1, z: 0 },
    new R.Ball(currentRadius), 0, s.physics.contact.floorMeasureTolerance, true, filter, group, col, s.ball.body, predicate);
  const closest = castSupport();
  const support = closest?.normal1.y > 0.55 ? closest
    : castSupport(other => s.owner.get(other.handle) === s.floor.id);
  let supportCollider;
  if (support) {
    const n = support.normal1;
    if (n.y > 0.55) {
      supportCollider = support.collider;
      candidate.x += n.x * (radius - currentRadius);
      candidate.y += n.y * (radius - currentRadius);
      candidate.z += n.z * (radius - currentRadius);
    }
  }
  const blocking = s.world.intersectionWithShape(candidate, orientation, new R.Ball(radius),
    filter, group, col, s.ball.body, obstacle => obstacle.handle !== supportCollider?.handle);
  // With either a fixed center or a displacement equal to the growth, each earlier sphere
  // is contained in the last one. The supporting collider must separately permit tangency.
  const contactDepth = (shapeRadius, at) => supportCollider?.contactShape(new R.Ball(shapeRadius), at, orientation,
    s.physics.contact.floorMeasureTolerance)?.distance ?? 0;
  const supportPenetration = supportCollider
    && contactDepth(radius, candidate) < Math.min(0, contactDepth(currentRadius, current)) - 0.00005;
  const grip = s.hand.body.translation();
  const delta = Math.hypot(grip.x - candidate.x, grip.y - candidate.y, grip.z - candidate.z);
  const obstacle = blocking ?? (supportPenetration ? supportCollider : null);
  return {
    status: obstacle ? "no-space" : delta > s.config.effective_chain_length_m + 1e-6 ? "chain-range" : "clear",
    from: tuple(current), candidate: tuple(candidate), reach: delta,
    support: supportCollider ? s.owner.get(supportCollider.handle) : null,
    blocker: obstacle ? s.owner.get(obstacle.handle) : null
  };
}

function buyBall(s) {
  const before = s.coinsCollected - s.coinsSpent;
  if (s.ballLevel === s.config.ball_radii_m.length) return { status: "max", before, after: before };
  const cost = s.config.ball_upgrade_coin_costs[s.ballLevel - 1];
  if (before < cost) return { status: "short", before, after: before, cost };
  const current = s.ball.body.translation();
  const candidate = { ...current };
  const radius = s.config.ball_radii_m[s.ballLevel];
  const clearance = sphereClearance(s, radius, candidate, s.config.ball_radii_m[s.ballLevel - 1]);
  if (clearance.status !== "clear") return { status: clearance.status, before, after: before, cost, clearance };
  const collider = s.ball.colliders[0].collider;
  s.ball.body.setTranslation(candidate, true);
  collider.setShape(new s.rapier.Ball(radius));
  const mass = s.config.ball_mass_kg_per_level[s.ballLevel];
  collider.setMass(mass);
  s.ball.body.recomputeMassPropertiesFromColliders();
  s.ballLevel++;
  s.coinsSpent += cost;
  return { status: "upgraded", cost, before, after: before - cost, level: s.ballLevel, radius,
    mass: s.ball.body.mass(), position: tuple(candidate), clearance };
}

function pledge(s) {
  if (s.warehouseTier === s.config.warehouse_upgrade_brick_costs.length) {
    return { status: "max", pledged: 0, before: 0, after: 0 };
  }
  const cost = s.config.warehouse_upgrade_brick_costs[s.warehouseTier];
  const pledged = inventory(s, "pledged");
  const before = pledged.length;
  const source = inventory(s, "stored").slice(0, cost - before);
  for (const brick of source) brick.location = "pledged";
  const ids = source.map(brick => brick.id);
  if (pledged.length + source.length < cost) {
    return { status: source.length ? "partial" : "short", cost, before, after: before + ids.length, ids };
  }
  for (const brick of [...pledged, ...source]) {
    brick.location = "spent";
    brick.slot = -1;
  }
  s.warehouseTier++;
  return { status: "upgraded", before, after: 0, cost, ids, tier: s.warehouseTier,
    consumed_ids: [...pledged, ...source].map(brick => brick.id) };
}

function trade(s, input, hero, sensors, warehouseChanged) {
  const ticks = Math.round(s.config.pad_confirmation_seconds / s.config.fixed_dt_seconds);
  for (const pad of s.layout.pads.filter(p => p.kind !== "unload").sort((a, b) => a.id.localeCompare(b.id, "en"))) {
    const progress = s.padState.get(pad.id);
    const inside = sensors.has(pad.id) && distance(hero, vector(pad.center)) <= pad.radius;
    if (progress.inside !== inside) {
      progress.inside = inside;
      progress.steadyTicks = 0;
      progress.committed = false;
      progress.feedback = "";
      event(s, inside ? "pad-enter" : "pad-leave", "hero", pad.id, {});
    }
    if (!inside || progress.committed) continue;
    if (input.x !== 0 || input.z !== 0 || s.hero.speed > s.physics.contact.restSpeed) {
      progress.steadyTicks = 0;
      continue;
    }
    progress.steadyTicks++;
    if (progress.steadyTicks < ticks) continue;
    progress.committed = true;
    const result = pad.kind === "ball" ? buyBall(s) : pledge(s);
    progress.feedback = result.status;
    event(s, pad.kind === "ball" ? "ball-trade" : "warehouse-trade", "hero", pad.id,
      { ...result, at: pad.center });
    if (pad.kind === "warehouse" && result.status === "upgraded") warehouseChanged = true;
  }
  if (warehouseChanged) updateWarehouse(s);
}

function rescues(s, hero) {
  const radius = s.config.rescue_trigger_radius_m;
  const { returnX, returnZ } = s.layout.base;
  for (const npc of ordered(s.npcs.filter(n => n.role === "refugee" && n.active))) {
    const at = npc.body.translation();
    if (npc.mode === "waiting" && distance(hero, at) <= radius
      && s.npcs.every(n => n.room !== npc.room || n.role !== "skeleton" || !n.active)
      && reachable(s, hero, at, s.physics.npc.refugee.radius)) {
      npc.mode = "following";
      event(s, "refugee-follows", npc.id, "hero", { position: tuple(at) });
    }
    if (npc.mode === "following" && at.x >= returnX[0] && at.x <= returnX[1] && at.z >= returnZ[0] && at.z <= returnZ[1]) {
      npc.mode = "returned";
      npc.speed = 0;
      event(s, "refugee-returned", npc.id, "base", { position: tuple(at) });
    }
  }
}

export function settleTick(s, input, sensors) {
  const hero = s.hero.body.translation();
  pickup(s, hero, sensors);
  const changed = unload(s, hero, sensors);
  trade(s, input, hero, sensors, changed);
  rescues(s, hero);
}

export function counters(s) {
  return {
    walls_broken: [...s.registry.values()].filter(rec => rec.role === "break-wall" && !rec.active).length,
    skeletons_defeated: s.npcs.filter(npc => npc.role === "skeleton" && !npc.active).length,
    rescued_at_base: s.npcs.filter(npc => npc.role === "refugee" && npc.mode === "returned").length,
    ball_level: s.ballLevel,
    warehouse_tier: s.warehouseTier,
    coins_collected: s.coinsCollected,
    coins_spent: s.coinsSpent,
    coins_balance: s.coinsCollected - s.coinsSpent,
    bricks_ground: inventory(s, "ground").length,
    bricks_carried: inventory(s, "carried").length,
    bricks_stored: inventory(s, "stored").length,
    bricks_pledged: inventory(s, "pledged").length,
    bricks_spent: inventory(s, "spent").length
  };
}
