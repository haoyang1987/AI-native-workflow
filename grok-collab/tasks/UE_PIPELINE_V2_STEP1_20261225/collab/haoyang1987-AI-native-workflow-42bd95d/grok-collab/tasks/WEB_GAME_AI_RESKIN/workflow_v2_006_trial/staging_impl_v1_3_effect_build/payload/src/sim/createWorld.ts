import RAPIER from "@dimforge/rapier3d-compat";
import { box } from "../data/solids.ts";
import { expect } from "../boot.ts";

export const vector = ([x, y, z]) => ({ x, y, z });
export const tuple = ({ x, y, z }) => [x, y, z];
export const orientation = { x: 0, y: 0, z: 0, w: 1 };
export const ZERO = { x: 0, y: 0, z: 0 };

export function addCollider(s, record, descriptor, shapeRef) {
  const collider = s.world.createCollider(descriptor, record.body);
  record.colliders.push({ collider, shapeRef });
  s.owner.set(collider.handle, record.id);
  return collider;
}

export function removeColliders(s, record) {
  for (const { collider } of record.colliders) {
    s.owner.delete(collider.handle);
    s.world.removeCollider(collider, false);
  }
  record.colliders.length = 0;
}

export function removeBody(s, record) {
  if (!record.active) return;
  for (const { collider } of record.colliders) s.owner.delete(collider.handle);
  s.world.removeRigidBody(record.body);
  record.colliders.length = 0;
  record.active = false;
}

export function bodyRecord(s, id, role, origin, descriptor, instance = null) {
  expect("world.id." + id, !s.registry.has(id), "unique", id);
  const body = s.world.createRigidBody(descriptor.setTranslation(...origin));
  const record = { id, role, body, colliders: [], instance, active: true };
  s.registry.set(id, record);
  return record;
}

function staticCollider(s, record, shape) {
  const origin = record.instance.origin;
  let desc;
  if (shape.kind === "box") {
    desc = RAPIER.ColliderDesc.cuboid(...shape.size.map(d => d / 2));
    desc.setTranslation(...shape.center.map((x, k) => x - origin[k]));
  } else {
    const local = new Float32Array(shape.vertices.flatMap(point => point.map((x, k) => x - origin[k])));
    desc = RAPIER.ColliderDesc.convexHull(local);
    expect(shape.id, !!desc, "valid Rapier convex hull", shape.vertices);
  }
  desc.setCollisionGroups(s.physics.group.world)
    .setFriction(s.physics.contact.floorFriction)
    .setRestitution(s.physics.contact.wallRestitution);
  return addCollider(s, record, desc, shape.id);
}

export function addStructure(s, instance) {
  const rec = bodyRecord(s, instance.id, instance.role, instance.origin,
    RAPIER.RigidBodyDesc.fixed(), instance);
  for (const shape of instance.shapes) staticCollider(s, rec, shape);
  if (rec.role === "break-wall") rec.hits = 0;
  return rec;
}

export function updateWarehouse(s) {
  const rec = s.registry.get("warehouse");
  const tier = s.layout.warehouse.tiers[s.warehouseTier];
  removeColliders(s, rec);
  const shapes = [...tier.shapes];
  for (const brick of s.bricks.values()) {
    if (brick.location !== "stored" && brick.location !== "pledged") continue;
    const slot = tier.slots[brick.slot];
    shapes.push(box(slot.id + "/" + brick.id, slot.center, s.scale.wall.brick, "stored-brick"));
  }
  rec.instance = { ...tier, shapes };
  for (const shape of shapes) staticCollider(s, rec, shape);
  s.warehouseRevision++;
}

function addCharacter(s, instance) {
  const { role, id, origin } = instance;
  const spec = role === "hero" ? s.physics.player : s.physics.npc[role];
  const record = bodyRecord(s, id, role, origin, RAPIER.RigidBodyDesc.kinematicPositionBased(), instance);
  const halfSegment = spec.height / 2 - spec.radius;
  addCollider(s, record, RAPIER.ColliderDesc.capsule(halfSegment, spec.radius)
    .setTranslation(0, spec.height / 2, 0)
    .setCollisionGroups(s.physics.group[role === "hero" ? "hero" : "npc"])
    .setActiveCollisionTypes(RAPIER.ActiveCollisionTypes.ALL),
  id + "/capsule");
  record.heading = [0, role === "hero" ? -1 : 1];
  record.speed = 0;
  if (role !== "hero") {
    record.room = instance.room;
    record.mode = role === "skeleton" ? "idle" : "waiting";
  }
  return record;
}

function gripPoint(s, origin, yaw, extension) {
  const [x, y, z] = origin;
  const dx = Math.sin(yaw), dz = Math.cos(yaw);
  const { neutral, extended } = s.physics.grip;
  const blend = extension * extension * (3 - 2 * extension);
  const [side, height, forward] = neutral.map((n, i) => n + (extended[i] - n) * blend);
  return [x - dz * side + dx * forward, y + height, z + dx * side + dz * forward];
}

const clamp = (n, low, high) => Math.min(high, Math.max(low, n));
const wrapped = angle => Math.atan2(Math.sin(angle), Math.cos(angle));
const approach = (from, to, step) => from + clamp(to - from, -step, step);

export function driveGrip(s, origin, held) {
  const spin = s.swingDrive, g = s.physics.grip, dt = s.config.fixed_dt_seconds;
  if (held) {
    const at = s.hero.body.translation();
    const ball = s.ball.body.translation(), velocity = s.ball.body.linvel();
    const dx = ball.x - at.x, dz = ball.z - at.z;
    const distance = Math.hypot(dx, dz);
    let desired = g.spinSpeed;
    if (distance > g.syncDistance[0]) {
      const player = s.hero.body.linvel();
      const bearingRate = (dz * (velocity.x - player.x) - dx * (velocity.z - player.z)) / (distance * distance);
      const bearing = Math.atan2(dx, dz);
      const lead = spin.yaw - Math.atan2(g.extended[0], g.extended[2]) - bearing;
      const error = wrapped(g.lead - lead);
      // While the ball is traveling, stay ahead of its tangent. After a stop or
      // bounce, finish the rotation and bring the chain back under tension.
      const [near, far] = g.syncDistance;
      const phaseWeight = Math.max(0, Math.cos(error));
      const sync = clamp((distance - near) / (far - near), 0, 1)
        * clamp(bearingRate / g.syncMinRate, 0, 1) * phaseWeight;
      const paced = clamp(bearingRate + error * g.leadGain, g.minSyncSpeed, g.spinSpeed);
      desired += (paced - desired) * sync;
    }
    spin.speed = approach(spin.speed, desired, g.acceleration * dt);
    spin.yaw += spin.speed * dt;
    spin.extension = approach(spin.extension, 1, g.reachOutRate * dt);
  } else {
    spin.speed = approach(spin.speed, 0, g.braking * dt);
    spin.extension = approach(spin.extension, 0, g.recoverRate * dt);
    const facing = Math.atan2(s.hero.heading[0], s.hero.heading[1]);
    const recovery = 1 - spin.extension;
    spin.yaw += spin.speed * dt + clamp(wrapped(facing - spin.yaw), -g.turnRate * dt, g.turnRate * dt) * recovery;
  }
  spin.held = held;
  s.hand.body.setNextKinematicTranslation(vector(gripPoint(s, origin, spin.yaw, spin.extension)));
}

function chainDirection(length, yDrop) {
  return [0, -yDrop / length, -Math.sqrt(1 - (yDrop / length) ** 2)];
}

function attach(s, a, b, onA, onB) {
  const joint = s.world.createImpulseJoint(RAPIER.JointData.spherical(vector(onA), vector(onB)), a.body, b.body, true);
  joint.setContactsEnabled(false);
  s.joints.push({ joint, a: a.id, b: b.id, onA, onB });
}

function addWeapon(s) {
  const cfg = s.physics.chain;
  const grip = gripPoint(s, s.layout.heroStart, s.swingDrive.yaw, s.swingDrive.extension);
  const hand = bodyRecord(s, "hand", "grip", grip, RAPIER.RigidBodyDesc.kinematicPositionBased());
  const radius = s.config.ball_radii_m[0];
  const dir = chainDirection(s.config.effective_chain_length_m, grip[1] - radius - 0.002);
  const angle = -Math.acos(dir[1]);
  const rotation = { x: Math.sin(angle / 2), y: 0, z: 0, w: Math.cos(angle / 2) };
  const along = distance => grip.map((n, i) => n + dir[i] * distance);
  const half = cfg.linkLength / 2;
  let anchor = hand;
  for (let i = 0; i < cfg.linkCount; i++) {
    const link = bodyRecord(s, "chain/" + (i + 1), "chain", along(half + i * cfg.linkLength),
      RAPIER.RigidBodyDesc.dynamic().setRotation(rotation).setLinearDamping(cfg.linkLinearDrag)
        .setAngularDamping(cfg.linkAngularDrag).setSoftCcdPrediction(cfg.softCcdDistance).setCanSleep(false));
    addCollider(s, link, RAPIER.ColliderDesc.capsule(half, cfg.radius)
      .setCollisionGroups(s.physics.group.link).setMass(cfg.linkMass).setFriction(cfg.linkFriction)
      .setFrictionCombineRule(RAPIER.CoefficientCombineRule.Min), link.id + "/capsule");
    attach(s, anchor, link, i === 0 ? [0, 0, 0] : [0, half, 0], [0, -half, 0]);
    s.links.push(link);
    anchor = link;
  }
  const ball = bodyRecord(s, "ball", "ball", along(s.config.effective_chain_length_m),
    RAPIER.RigidBodyDesc.dynamic().setCcdEnabled(s.config.base_old_values.ball_ccd)
      .setLinearDamping(cfg.ballLinearDrag).setAngularDamping(cfg.ballAngularDrag).setCanSleep(false));
  addCollider(s, ball, RAPIER.ColliderDesc.ball(radius).setCollisionGroups(s.physics.group.ball)
    .setFriction(s.physics.contact.ballFriction).setRestitution(s.physics.contact.ballRestitution)
    .setMass(s.config.ball_mass_kg_per_level[0]), "ball/sphere");
  attach(s, anchor, ball, [0, half, 0], [0, 0, 0]);
  // Limit accumulated endpoint error without bypassing the eight collision-bearing links.
  const lengthLimit = RAPIER.JointData.rope(cfg.endpointLimit, ZERO, ZERO);
  s.endLimit = s.world.createImpulseJoint(lengthLimit, hand.body, ball.body, true);
  s.endLimit.setContactsEnabled(false);
  return { hand, ball };
}

function registerPad(s, pad) {
  const rec = bodyRecord(s, pad.id, "sensor", pad.center, RAPIER.RigidBodyDesc.fixed(), pad);
  addCollider(s, rec, RAPIER.ColliderDesc.cylinder(0.08, pad.radius).setTranslation(0, 0.08, 0)
    .setSensor(true).setActiveCollisionTypes(RAPIER.ActiveCollisionTypes.ALL)
    .setCollisionGroups(s.physics.group.heroSensor), pad.id + "/circle");
  s.padState.set(pad.id, { inside: false, steadyTicks: 0, committed: false, feedback: "" });
}

export function samplePoses(s) {
  const poses = {};
  for (const [id, rec] of s.registry) {
    if (!rec.active) continue;
    const { x, y, z, w } = rec.body.rotation();
    poses[id] = { position: tuple(rec.body.translation()), rotation: [x, y, z, w],
      heading: rec.heading, speed: rec.speed, mode: rec.mode };
  }
  return { tick: s.tick, targetZ: s.cameraTargetZ, poses, swingDrive: { ...s.swingDrive } };
}

export async function createWorld(basis) {
  await RAPIER.init();
  expect("Rapier.version", RAPIER.version() === "0.19.3", "0.19.3", RAPIER.version());
  const { layout, physics, runtime: config, scale } = basis;
  const old = config.base_old_values;
  const world = new RAPIER.World({ x: 0, y: old.gravity_y, z: 0 });
  world.timestep = config.fixed_dt_seconds;
  world.numSolverIterations = old.solver_iterations;
  world.maxCcdSubsteps = old.max_ccd_substeps;
  expect("Rapier.timestep", world.timestep === Math.fround(config.fixed_dt_seconds),
    Math.fround(config.fixed_dt_seconds), world.timestep);
  const controller = world.createCharacterController(physics.player.correctionGap);
  controller.setApplyImpulsesToDynamicBodies(false);
  const s = {
    world, controller, config, scale, layout, physics, rapier: RAPIER, registry: new Map(), owner: new Map(),
    bricks: new Map(), coins: new Map(), coinsCollected: 0, coinsSpent: 0,
    warehouseTier: 0, warehouseRevision: 0, ballLevel: 1, padState: new Map(), events: [],
    activeContacts: new Map(), npcs: [], links: [], joints: [], tick: 0, updateCalls: 0,
    swingDrive: { yaw: Math.PI, speed: 0, extension: 0, held: false },
    cameraTargetZ: layout.heroStart[2] - layout.camera.targetOffset,
    random: physics.seed >>> 0, heroSensorIds: [], pathRevision: 0, nav: new Map()
  };
  const floor = box("floor/slab", [0, -0.16, -7.25], [42, 0.32, 66], "floor");
  s.floor = addStructure(s, { id: "floor", role: "floor", origin: [0, 0, 0], shapes: [floor] });
  for (const instance of layout.static) addStructure(s, instance);
  addStructure(s, layout.warehouse.tiers[0]);
  for (const pad of layout.pads) registerPad(s, pad);
  s.hero = addCharacter(s, { id: "hero", role: "hero", origin: layout.heroStart });
  for (const instance of layout.npcs) s.npcs.push(addCharacter(s, instance));
  Object.assign(s, addWeapon(s));
  s.previous = s.current = samplePoses(s);
  return s;
}
