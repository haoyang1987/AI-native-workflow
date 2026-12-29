import { bounds } from "../data/solids.ts";
import { driveGrip, tuple, vector } from "./createWorld.ts";

const GRID = 0.28;
const NAV_STEPS = [[0, -1], [-1, 0], [1, 0], [0, 1], [-1, -1], [1, -1], [-1, 1], [1, 1]];

function move(s, record, x, z) {
  const controller = s.controller;
  const collider = record.colliders[0].collider;
  controller.computeColliderMovement(collider, { x, y: 0, z },
    s.rapier.QueryFilterFlags.EXCLUDE_SENSORS, collider.collisionGroups(),
    other => s.owner.get(other.handle) !== "floor");
  const delta = controller.computedMovement();
  const at = record.body.translation();
  record.body.setNextKinematicTranslation({ x: at.x + delta.x, y: at.y, z: at.z + delta.z });
  record.speed = Math.hypot(delta.x, delta.z) / s.config.fixed_dt_seconds;
  return [at.x + delta.x, at.y, at.z + delta.z];
}

function obstacles(s, radius) {
  const key = s.pathRevision + "/" + s.warehouseRevision + "/" + radius;
  if (s.nav.key === key) return s.nav;
  const x0 = s.layout.world.x[0], z0 = s.layout.world.z[0];
  const width = Math.ceil((s.layout.world.x[1] - x0) / GRID);
  const height = Math.ceil((s.layout.world.z[1] - z0) / GRID);
  const blocked = new Uint8Array(width * height);
  const geometry = [...s.registry.values()].filter(record => record.active && record.instance?.shapes
    && ["boundary", "break-wall", "gate", "warehouse", "table", "pillar"].includes(record.role));
  for (const record of geometry) {
    const envelopes = ["gate", "warehouse"].includes(record.role)
      ? record.instance.shapes.map(shape => bounds([shape])).filter(b => b.min[1] < 1.20)
      : [bounds(record.instance.shapes)];
    for (const { min, max } of envelopes) {
      const x1 = Math.max(0, Math.floor((min[0] - radius - x0) / GRID));
      const x2 = Math.min(width - 1, Math.floor((max[0] + radius - x0) / GRID));
      const z1 = Math.max(0, Math.floor((min[2] - radius - z0) / GRID));
      const z2 = Math.min(height - 1, Math.floor((max[2] + radius - z0) / GRID));
      for (let z = z1; z <= z2; z++) for (let x = x1; x <= x2; x++) blocked[x + z * width] = 1;
    }
  }
  s.nav = { key, x0, z0, width, height, blocked };
  return s.nav;
}

function findCell(map, point) {
  const mx = Math.floor((point.x - map.x0) / GRID);
  const mz = Math.floor((point.z - map.z0) / GRID);
  for (let ring = 0; ring < 4; ring++) {
    for (let dz = -ring; dz <= ring; dz++) {
      for (let dx = -ring; dx <= ring; dx++) {
        if (Math.max(Math.abs(dx), Math.abs(dz)) !== ring) continue;
        const x = mx + dx, z = mz + dz, index = x + z * map.width;
        if (x >= 0 && x < map.width && z >= 0 && z < map.height && !map.blocked[index]) return index;
      }
    }
  }
  return -1;
}

function shortestRoute(map, start, end) {
  const from = findCell(map, start), to = findCell(map, end);
  if (from === -1 || to === -1) return [];
  const previous = new Int32Array(map.blocked.length).fill(-1);
  const queue = [from];
  previous[from] = from;
  for (let read = 0; read < queue.length && previous[to] < 0; read++) {
    const at = queue[read];
    const x = at % map.width, z = Math.floor(at / map.width);
    for (const [dx, dz] of NAV_STEPS) {
      const nx = x + dx, nz = z + dz;
      if (nx < 0 || nx >= map.width || nz < 0 || nz >= map.height) continue;
      const next = nx + nz * map.width;
      if (previous[next] !== -1 || map.blocked[next]) continue;
      if (dx && dz && (map.blocked[at + dx] || map.blocked[at + dz * map.width])) continue;
      previous[next] = at;
      queue.push(next);
    }
  }
  if (previous[to] < 0) return [];
  const result = [];
  for (let index = to; index !== from; index = previous[index]) {
    result.push({
      x: map.x0 + (index % map.width + 0.5) * GRID,
      z: map.z0 + (Math.floor(index / map.width) + 0.5) * GRID
    });
  }
  return result.reverse().concat(end);
}

export function movementRoute(s, from, to, radius) {
  return shortestRoute(obstacles(s, radius), from, to);
}

export function reachable(s, from, to, radius) {
  return movementRoute(s, from, to, radius).length > 0;
}

function direct(s, npc, from, to) {
  const collider = npc.colliders[0].collider;
  const distance = { x: to.x - from.x, y: 0, z: to.z - from.z };
  return !s.world.castShape(collider.translation(), collider.rotation(), distance, collider.shape,
    0, 1, false, s.rapier.QueryFilterFlags.ONLY_FIXED, collider.collisionGroups(), collider, npc.body,
    other => s.owner.get(other.handle) !== "floor");
}

function go(s, npc, target, speed, route = false) {
  const at = npc.body.translation();
  let gap = Math.hypot(at.x - target.x, at.z - target.z);
  if (gap < 0.074) { npc.speed = 0; return; }
  if (route && !direct(s, npc, at, target)) {
    const path = movementRoute(s, at, target, s.physics.npc[npc.role].radius);
    if (!path.length) { npc.speed = 0; return; }
    target = path.slice(0, 6).reverse().find(point => direct(s, npc, at, point)) ?? path[0];
    gap = Math.hypot(at.x - target.x, at.z - target.z);
  }
  if (gap <= 1e-6) { npc.speed = 0; return; }
  const heading = [(target.x - at.x) / gap, (target.z - at.z) / gap];
  const step = Math.min(gap, speed * s.config.fixed_dt_seconds);
  npc.heading = heading;
  move(s, npc, heading[0] * step, heading[1] * step);
}

export function drive(s, input) {
  const slide = s.config.base_old_values.hero_speed_mps * s.config.fixed_dt_seconds;
  const headingLength = Math.hypot(input.x, input.z);
  if (headingLength > 0) s.hero.heading = [input.x / headingLength, input.z / headingLength];
  const next = move(s, s.hero, input.x * slide, input.z * slide);
  driveGrip(s, next, input.swing);
  for (const npc of s.npcs) {
    if (!npc.active) continue;
    const firstShot = npc.id === "A-skeleton-1" || npc.id === "A-refugee";
    if (firstShot && s.tick <= 180 && s.registry.get("A-front").active) continue;
    if (npc.role === "skeleton") {
      if (!s.registry.get(npc.room + "-front").active) {
        npc.mode = "patrol";
        const [x, y, z] = npc.instance.origin;
        const phase = s.tick * 0.018 + (npc.id.endsWith("1") ? 0.9 : 2.65);
        go(s, npc, { x: x + 0.38 * Math.sin(phase), y,
          z: z - 0.22 + 0.19 * Math.cos(phase) }, s.physics.npc.patrolSpeed);
      }
    }
    if (npc.mode === "following") {
      const player = s.hero.body.translation(), follower = npc.body.translation();
      const dx = player.x - follower.x, dz = player.z - follower.z;
      const gap = Math.hypot(dx, dz);
      const separation = s.config.follower_distance_m;
      const { returnX, returnZ } = s.layout.base;
      const inBase = player.x >= returnX[0] && player.x <= returnX[1]
        && player.z >= returnZ[0] && player.z <= returnZ[1];
      const entering = inBase && follower.z < returnZ[0] && player.z - returnZ[0] < separation + 0.15;
      if (gap > separation + 0.005 || entering) {
        const left = entering ? 0.03 : separation;
        go(s, npc, { x: player.x - dx * left / gap, z: player.z - dz * left / gap },
          s.physics.npc.followSpeed, true);
      } else {
        npc.speed = 0;
      }
    }
    if (npc.mode === "returned") {
      const index = s.layout.rooms.findIndex(room => room.id === npc.room);
      go(s, npc, vector(s.layout.base.rally[index]), s.physics.npc.followSpeed, true);
    }
  }
  return tuple(s.hero.body.translation());
}
