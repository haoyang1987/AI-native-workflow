import { createWorld, orientation, tuple } from "../src/sim/createWorld.ts";
import { NEUTRAL, quantize } from "../src/sim/controls.ts";
import { update } from "../src/sim/update.ts";
import { RUNTIME_CONFIG as runtime } from "../src/data/config.ts";
import { SCALE_SPEC as scale } from "../src/data/scale.ts";
import { PHYSICS_SPEC as physics } from "../src/data/physics.ts";
import { LEVEL_LAYOUT as layout } from "../src/data/level.ts";

const identity = { runtime, scale, physics, layout };
const vector = ([x, y, z]) => ({ x, y, z });

function shapeBounds(record) {
  const min = [Infinity, Infinity, Infinity], max = [-Infinity, -Infinity, -Infinity];
  for (const { collider } of record.colliders) {
    const shape = collider.shape;
    const p = tuple(collider.translation());
    if (shape.halfExtents) {
      for (const [k, interval] of tuple(shape.halfExtents).entries()) {
        min[k] = Math.min(min[k], p[k] - interval);
        max[k] = Math.max(max[k], p[k] + interval);
      }
    } else if (shape.vertices) {
      const verts = shape.vertices;
      for (let i = 0; i < verts.length; i++) {
        const k = i % 3, position = verts[i] + p[k];
        min[k] = Math.min(min[k], position);
        max[k] = Math.max(max[k], position);
      }
    } else {
      throw new Error("unexpected geometry for " + record.id);
    }
  }
  return { min, max };
}

function cast(sim, id, shape, origin, travel, rotation = orientation) {
  const hit = sim.world.castShape(vector(origin), rotation, vector(travel), shape, 0, 1, true,
    sim.rapier.QueryFilterFlags.ONLY_FIXED, undefined, undefined, undefined,
    other => sim.owner.get(other.handle) === id);
  return hit ? { hit: sim.owner.get(hit.collider.handle), distanceFraction: hit.time_of_impact,
    normal: tuple(hit.normal1) } : null;
}

function qBetween(s, x, q, target, dir) {
  const rise = s.layout.aperture.rise;
  const z = dir === -1 ? 0.28 : -1.25;
  const start = { x, y: q + rise * z, z };
  const ray = new s.rapier.Ray(start, { x: 0, y: dir * rise, z: dir });
  const hit = s.world.castRay(ray, 1.75, true, s.rapier.QueryFilterFlags.ONLY_FIXED,
    undefined, undefined, undefined, other => s.owner.get(other.handle) === target);
  return hit ? { id: s.owner.get(hit.collider.handle), fraction: hit.timeOfImpact } : null;
}

export async function verifyGeometryPhysics() {
  const s = await createWorld(identity);
  const { rapier: R } = s;
  const reports = [];
  const row = (case_id, body_id, obstacle_id, expected, observed) =>
    reports.push({ tick: s.tick, case_id, body_id, obstacle_id, expected, observed });
  try {
    update(s, NEUTRAL);
    const fixed = [...s.registry.values()].filter(r => r.instance?.shapes && r.role !== "floor")
      .map(r => ({ id: r.id, role: r.role, collision: shapeBounds(r), collider_count: r.colliders.length,
        wall_layout: r.role === "break-wall" ? { span: r.instance.span, courses: r.instance.courses,
          stones_per_course: r.instance.stonesPerCourse } : null }));
    const gate = s.registry.get("gate");
    const pad = layout.pads.find(p => p.kind === "warehouse");
    const west = pad.center[0] - pad.radius, east = pad.center[0] + pad.radius;
    const lowGateParts = gate.colliders.map(part => ({ id: part.shapeRef, ...shapeBounds({ id: part.shapeRef, colliders: [part] }) }))
      .filter(part => part.min[1] < scale.gate.clearHeight - 1e-6 && part.max[0] > west && part.min[0] < east);
    row("gate-pad-physical-clearance", "warehouse-pad", "gate", "gate north > -0.27 and projected low parts south <= +0.55", {
      collision: shapeBounds(gate), low_parts: lowGateParts, pad_x: [west, east],
      low_south: Math.max(...lowGateParts.map(part => part.max[2]))
    });
    const front = s.registry.get("A-front");
    const gap = front.instance.ties.gap, period = front.instance.ties.period;
    for (const dir of [-1, 1]) {
      const open = qBetween(s, period / 2, 1.65, front.id, dir);
      const rod = qBetween(s, 0, 1.65, front.id, dir);
      row("aperture-ray/" + dir, "point-ray", front.id, { gap: null, center_rod: "A-front" },
        { gap: open, center_rod: rod, clear_width: gap });
    }
    const axes = [0, Math.PI / 4, Math.PI / 2].map(angle => ({
      x: Math.sin(angle / 2), y: 0, z: 0, w: Math.cos(angle / 2)
    }));
    const objects = [
      { id: "hero", shape: s.hero.colliders[0].collider.shape, rotations: [orientation] },
      { id: "A-skeleton-1", shape: s.registry.get("A-skeleton-1").colliders[0].collider.shape, rotations: [orientation] },
      { id: "A-refugee", shape: s.registry.get("A-refugee").colliders[0].collider.shape, rotations: [orientation] },
      ...runtime.ball_radii_m.map((r, i) => ({ id: "ball/tier-" + (i + 1), shape: new R.Ball(r), rotations: [orientation] })),
      { id: "chain/4", shape: s.registry.get("chain/4").colliders[0].collider.shape, rotations: axes }
    ];
    for (const { id, shape, rotations } of objects) {
      let count = 0;
      const misses = [];
      for (const x of [-1.305, -1.247, -1.158, -0.82, -0.205, 0, 0.381, 0.785, 1.184, 1.277]) {
        for (const q of [1.12, 1.21, 1.42, 1.72, 1.96, 2.058]) {
          for (const direction of [-1, 1]) {
            for (const rotation of rotations) {
              const rise = s.layout.aperture.rise;
              const z = direction === -1 ? 0.601 : -1.61;
              const flight = 2.211 * direction;
              const where = cast(s, front.id, shape, [x, q + rise * z, z], [0, rise * flight, flight], rotation);
              count++;
              if (!where) misses.push({ x, q, direction, rotation });
            }
          }
        }
      }
      row("aperture-solid-sweeps", id, front.id, "each swept volume is blocked", { samples: count, misses });
    }
    const interactions = [
      { id: "gate", center: [1.63, 0.55, 1.70], travel: [0, 0, -2.60], shape: new R.Ball(0.34) },
      { id: "gate", center: [0, 0.512, 1.70], travel: [0, 0, -2.60], shape: new R.Ball(0.51), clear: true },
      { id: "warehouse", center: [-1.34, 0.65, 2.15], travel: [-2.3, 0, 0], shape: new R.Ball(0.34) },
      { id: "warehouse", center: [-3.24, 3.30, 3.60], travel: [0, -1.25, 0], shape: new R.Ball(0.34) },
      { id: "A-table", center: [-2.1, 0.73, -4.10], travel: [0, 0, -2.70], shape: new R.Ball(0.34) },
      { id: "A-pillar", center: [2.3, 0.40, -2.25], travel: [0, 0, -2.10], shape: new R.Ball(0.34) },
      { id: "B-front", center: [0, 0.65, -7.80], travel: [0, 0, -2.30], shape: new R.Ball(0.34) },
      { id: "outer-east-3", center: [3.55, 0.65, 1], travel: [2.30, 0, 0], shape: new R.Ball(0.34) }
    ];
    for (const c of interactions) {
      row("ball-shape-sweep", "ball", c.id, c.clear ? null : c.id,
        cast(s, c.id, c.shape, c.center, c.travel));
      if (!c.clear) {
        row("link-shape-sweep", "chain/4", c.id, c.id,
          cast(s, c.id, s.links[3].colliders[0].collider.shape, c.center, c.travel, axes[1]));
      }
    }
    const start = tuple(s.hero.body.translation());
    for (let i = 0; i < 45; i++) update(s, quantize(1, 0, 0));
    for (let i = 0; i < 128; i++) update(s, quantize(0, -1, 0));
    row("player-walks-into-pier", "hero", "gate", "stopped south of pier", {
      from: start, at: tuple(s.hero.body.translation()), speed: s.hero.speed });
    for (let i = 0; i < 44; i++) update(s, quantize(-1, 0, 0));
    for (let i = 0; i < 60; i++) update(s, quantize(0, -1, 0));
    row("player-before-break", "hero", "A-front", "stopped south of A-front", {
      at: tuple(s.hero.body.translation()), speed: s.hero.speed, wall_active: front.active });
    const dimensions = {
      fixed_world: fixed,
      aperture: { outline: layout.aperture.outline, surfaces: [layout.aperture.north, layout.aperture.south], ties: front.instance.ties },
      chain: {
        segments: s.links.map((link, k) => {
          const shape = link.colliders[0].collider.shape;
          const frontJoint = s.joints[k].joint.anchor2(), backJoint = s.joints[k + 1].joint.anchor1();
          return { id: link.id, radius: shape.radius, axial_distance: Math.hypot(
            frontJoint.x - backJoint.x, frontJoint.y - backJoint.y, frontJoint.z - backJoint.z
          ), ccd: link.body.isCcdEnabled(), soft_ccd_distance: link.body.softCcdPrediction() };
        }),
        endpoint_limit: physics.chain.endpointLimit
      },
      ball: { radius: s.ball.colliders[0].collider.shape.radius, mass: s.ball.body.mass(), ccd: s.ball.body.isCcdEnabled() },
      hero: { collision_height: physics.player.height, radius: s.hero.colliders[0].collider.shape.radius }
    };
    dimensions.chain.axial_total = dimensions.chain.segments.reduce((n, part) => n + part.axial_distance, 0);
    return { reports, dimensions };
  } finally {
    s.world.free();
  }
}
