import RAPIER from '@dimforge/rapier3d-compat';

export const DT = 1 / 60;
const READY = RAPIER.init();
const BALL_RADIUS = 0.34;
const LINK_LENGTH = 0.27;
const LINK_COUNT = 4;
const SPEED = 2.25;
const GRAVITY = -12;
const MIN_SPEED = 4.0;
const IMPACT = { wall: 1.15, furniture: 1.40 };
const GROUP = { ground: 1, target: 2, ball: 4, cable: 8, shard: 16 };
const identity = { x: 0, y: 0, z: 0, w: 1 };
const vec = (x, y, z) => ({ x, y, z });
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const mix = (a, b, t) => a + (b - a) * t;
const groups = (membership, filter) => (membership << 16) | filter;
const plain = p => vec(p.x, p.y, p.z);
const rounded = n => Math.round(n * 10000) / 10000;

function seeded(seed) {
  let state = seed >>> 0;
  return () => {
    state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
    return state / 4294967296;
  };
}

function makeHand(hero, yaw, power) {
  const reach = mix(0.46, 0.72, power);
  return vec(hero.x - Math.cos(yaw) * reach + Math.sin(yaw) * 0.12,
    mix(1.50, 1.36 + 0.46 * Math.sin(yaw * 0.25), power), hero.z + Math.sin(yaw) * reach + Math.cos(yaw) * 0.12);
}

export async function createSimulation(seed = 606) {
  await READY;
  const world = new RAPIER.World(vec(0, GRAVITY, 0));
  const queue = new RAPIER.EventQueue(true);
  world.timestep = DT;
  world.numSolverIterations = 8;
  world.integrationParameters.maxCcdSubsteps = 2;
  const rng = seeded(seed);
  const targets = new Map();
  const fragments = new Map();
  const events = [];
  let tick = 0;
  let cmd = { x: 0, z: 0, swing: false };
  let yaw = Math.PI, facing = yaw, angularSpeed = 0;
  let hero = vec(-0.35, 0, 3.85);
  const captive = { x: 0, y: 0, z: -3.38, rescued: false };
  let cabinetBroken = false, wallCount = 0, cached = null;
  let speedX = 0, speedZ = 0;
  let gripPowered = null;

  const floor = world.createRigidBody(RAPIER.RigidBodyDesc.fixed().setTranslation(0, -0.30, 0));
  world.createCollider(RAPIER.ColliderDesc.cuboid(9, 0.30, 10)
    .setCollisionGroups(groups(GROUP.ground, GROUP.ball | GROUP.cable | GROUP.shard)), floor);

  function addTarget(id, kind, center, size, detail) {
    const body = world.createRigidBody(RAPIER.RigidBodyDesc.fixed().setTranslation(center.x, center.y, center.z));
    const shape = RAPIER.ColliderDesc.cuboid(size[0] / 2, size[1] / 2, size[2] / 2)
      .setFriction(0.52).setCollisionGroups(groups(GROUP.target, GROUP.ball | GROUP.cable | GROUP.shard));
    const collider = world.createCollider(shape, body);
    const visual = { id, kind, ...center, q: identity, size, ...detail };
    targets.set(collider.handle, { visual, body, collider });
  }

  // Both courses use separate fixed bodies. Even unsupported bricks stay intact until struck.
  function wall(name, start, length, count, alongX) {
    const width = length / count;
    for (let row = 0; row < 2; row++) {
      let at = 0;
      const units = row === 0 ? Array(count).fill(1) : [0.5, ...Array(count - 1).fill(1), 0.5];
      units.forEach((unit, col) => {
        const span = unit * width;
        const center = vec(start.x + (alongX ? at + span / 2 : 0), 0.45 + row * 0.90,
          start.z + (alongX ? 0 : at + span / 2));
        const size = alongX ? [span - 0.012, 0.89, 0.36] : [0.36, 0.89, span - 0.012];
        addTarget(`${name}-${row}-${col}`, 'brick', center, size, { wall: name, row, col });
        at += span;
      });
    }
  }
  wall('front', vec(-2.7, 0, 0), 5.4, 6, true);
  wall('back', vec(-2.7, 0, -4.3), 5.4, 6, true);
  wall('left', vec(-2.70, 0, -4.12), 3.94, 5, false);
  wall('right', vec(2.70, 0, -4.12), 3.94, 5, false);
  addTarget('cabinet', 'furniture', vec(0, 0.75, -1.85), [1.70, 1.50, 0.80], { subtype: 'cabinet' });

  const heroBody = world.createRigidBody(RAPIER.RigidBodyDesc.kinematicPositionBased()
    .setTranslation(hero.x, 0.80, hero.z));
  const heroCollider = world.createCollider(RAPIER.ColliderDesc.capsule(0.49, 0.30).setCollisionGroups(0), heroBody);
  const controller = world.createCharacterController(0.012);
  controller.setSlideEnabled(true);

  let hand = makeHand(hero, yaw, 0);
  const handBody = world.createRigidBody(RAPIER.RigidBodyDesc.kinematicPositionBased()
    .setTranslation(hand.x, hand.y, hand.z));
  const links = [];
  let previous = handBody;
  // Four massive, articulated rods, with spherical joints at both ends. All motor work
  // comes from the moving hand. The pendulum and ball have no target position.
  for (let i = 0; i < LINK_COUNT; i++) {
    const body = world.createRigidBody(RAPIER.RigidBodyDesc.dynamic()
      .setTranslation(hand.x, hand.y - (i + 0.5) * LINK_LENGTH, hand.z)
      .setLinearDamping(0.10).setAngularDamping(0.16).setCanSleep(false));
    world.createCollider(RAPIER.ColliderDesc.capsule(LINK_LENGTH / 2 - 0.046, 0.046)
      .setMass(0.62).setFriction(0.25)
      .setCollisionGroups(groups(GROUP.cable, GROUP.ground | GROUP.target)), body);
    world.createImpulseJoint(RAPIER.JointData.spherical(
      vec(0, i === 0 ? 0 : -LINK_LENGTH / 2, 0), vec(0, LINK_LENGTH / 2, 0)), previous, body, true);
    previous = body;
    links.push(body);
  }
  const ballBody = world.createRigidBody(RAPIER.RigidBodyDesc.dynamic()
    .setTranslation(hand.x, hand.y - LINK_COUNT * LINK_LENGTH, hand.z)
    .setLinearDamping(0.09).setAngularDamping(0.14).setCanSleep(false).setCcdEnabled(true));
  const ballCollider = world.createCollider(RAPIER.ColliderDesc.ball(BALL_RADIUS)
    .setMass(2.80).setRestitution(0.17).setFriction(0.43)
    .setCollisionGroups(groups(GROUP.ball, GROUP.ground | GROUP.target))
    .setActiveEvents(RAPIER.ActiveEvents.CONTACT_FORCE_EVENTS).setContactForceEventThreshold(0), ballBody);
  world.createImpulseJoint(RAPIER.JointData.spherical(vec(0, -LINK_LENGTH / 2, 0), vec(0, 0, 0)),
    previous, ballBody, true);

  function applyInput(input) {
    const x = Number.isFinite(input?.x) ? clamp(input.x, -1, 1) : 0;
    const z = Number.isFinite(input?.z) ? clamp(input.z, -1, 1) : 0;
    const norm = Math.max(1, Math.hypot(x, z));
    cmd = { x: x / norm, z: z / norm, swing: Boolean(input?.swing) };
  }

  function moveHero(dt) {
    speedX = mix(speedX, cmd.x * SPEED, 0.27);
    speedZ = mix(speedZ, cmd.z * SPEED, 0.27);
    const nextZ = clamp(hero.z + speedZ * dt, -4.30, 4.25);
    // Follow the visible street curb at the two near/far corners of the fixed camera.
    const left = -3.34 + 0.59 * clamp((nextZ - 2.25) / 2.0, 0, 1);
    const right = 3.34 - 0.59 * clamp((-nextZ - 2.30) / 2.0, 0, 1);
    const dx = clamp(hero.x + speedX * dt, left, right) - hero.x;
    const dz = nextZ - hero.z;
    if (Math.hypot(dx, dz) > 0.000001) {
      controller.computeColliderMovement(heroCollider, vec(dx, 0, dz), undefined, undefined,
        collider => targets.has(collider.handle));
      const movement = controller.computedMovement();
      hero = vec(hero.x + movement.x, 0, hero.z + movement.z);
      heroBody.setNextKinematicTranslation(vec(hero.x, 0.80, hero.z));
    }
    if (Math.hypot(cmd.x, cmd.z) > 0.1) facing = Math.atan2(cmd.x, cmd.z);
    if (cmd.swing) {
      angularSpeed = Math.min(7.6, angularSpeed + 12 * dt);
      yaw += angularSpeed * dt;
    } else {
      angularSpeed = Math.max(0, angularSpeed - 16 * dt);
      const difference = Math.atan2(Math.sin(facing - yaw), Math.cos(facing - yaw));
      yaw += angularSpeed * dt + difference * Math.min(1, 4.2 * dt) * (1 - angularSpeed / 7.6);
    }
    hand = makeHand(hero, yaw, angularSpeed / 7.6);
    handBody.setNextKinematicTranslation(hand);
  }

  function makeShard(target, index, size, offset, hitVelocity) {
    const p = target.visual;
    const source = p.kind === 'brick' ? 'wall' : 'furniture';
    const boost = 0.22 + rng() * 0.16;
    const body = world.createRigidBody(RAPIER.RigidBodyDesc.dynamic()
      .setTranslation(p.x + offset[0], p.y + offset[1], p.z + offset[2])
      .setLinvel(hitVelocity.x * boost + (rng() - 0.50) * 2.6,
        Math.max(0.8, hitVelocity.y * 0.18 + 1.4 + rng() * 1.8),
        hitVelocity.z * boost + (rng() - 0.50) * 2.6)
      .setAngvel(vec((rng() - 0.5) * 12, (rng() - 0.5) * 11, (rng() - 0.5) * 12))
      .setLinearDamping(0.48).setAngularDamping(0.66));
    world.createCollider(RAPIER.ColliderDesc.cuboid(size[0] / 2, size[1] / 2, size[2] / 2)
      .setDensity(source === 'wall' ? 1.3 : 0.75).setFriction(0.83).setRestitution(0.14)
      .setCollisionGroups(groups(GROUP.shard, GROUP.ground | GROUP.target | GROUP.shard)), body);
    const id = `${p.id}/${index}`;
    fragments.set(id, { id, kind: 'debris', source, parent: p.id, wall: p.wall, size, body });
  }

  function fracture(hit) {
    const target = targets.get(hit.handle);
    if (!target) return;
    const p = target.visual;
    const isWall = p.kind === 'brick';
    const type = isWall ? 'wall' : 'furniture';
    events.push({ tick, type, id: p.id, x: rounded(hit.point.x), y: rounded(hit.point.y), z: rounded(hit.point.z),
      speed: rounded(hit.speed), minSpeed: MIN_SPEED, impulse: rounded(hit.impulse), threshold: IMPACT[type] });
    targets.delete(hit.handle);
    world.removeRigidBody(target.body);
    if (isWall) {
      wallCount++;
      const [w, h, d] = p.size;
      const alongX = w > d;
      for (let i = 0; i < 4; i++) {
        const side = (i % 2 - 0.5) / 2, up = (Math.floor(i / 2) - 0.5) / 2;
        makeShard(target, i, [w * (alongX ? 0.47 : 0.92), h * 0.46, d * (alongX ? 0.92 : 0.47)],
          [alongX ? w * side : 0, h * up, alongX ? 0 : d * side], hit.velocity);
      }
    } else {
      cabinetBroken = true;
      // Side boards, top, shelf, door panels and a short rear brace.
      [
        [[0.12, 1.36, 0.73], [-0.77, 0, 0]], [[0.12, 1.36, 0.73], [0.77, 0, 0]],
        [[1.58, 0.13, 0.75], [0, 0.68, 0]], [[1.50, 0.12, 0.66], [0, -0.25, 0]],
        [[0.71, 1.10, 0.11], [-0.39, 0, 0.32]], [[0.71, 1.10, 0.11], [0.39, 0, 0.32]],
        [[1.52, 0.20, 0.11], [0, 0.39, -0.32]]
      ].forEach(([size, pos], i) => makeShard(target, i, size, pos, hit.velocity));
    }
  }

  function step(dt = DT) {
    if (Math.abs(dt - DT) > 1e-8 || !Number.isFinite(dt)) throw new RangeError('物理步长必须为 1/60 秒');
    tick++;
    cached = null;
    if (gripPowered !== cmd.swing) {
      gripPowered = cmd.swing;
      // The braced grip damps the released cable. Velocities stay continuous;
      // gravity and the articulated constraints return it to a hanging pose.
      for (const link of links) link.setLinearDamping(gripPowered ? 0.10 : 1.50);
      ballBody.setLinearDamping(gripPowered ? 0.09 : 1.50);
    }
    moveHero(dt);
    const velocity = plain(ballBody.linvel());
    const speed = Math.hypot(velocity.x, velocity.y, velocity.z);
    world.step(queue);
    // Drain before removing any collider. Summed Rapier contact force times fixed dt
    // is the normal-contact impulse criterion; a held button is never a hit condition.
    const hits = new Map();
    queue.drainContactForceEvents(event => {
      const a = event.collider1(), b = event.collider2();
      const other = a === ballCollider.handle ? b : b === ballCollider.handle ? a : undefined;
      const target = targets.get(other);
      if (!target || speed < MIN_SPEED) return;
      const type = target.visual.kind === 'brick' ? 'wall' : 'furniture';
      const impulse = event.totalForceMagnitude() * dt;
      if (impulse < IMPACT[type]) return;
      let point = null;
      world.contactPair(ballCollider, target.collider, manifold => {
        if (!point && manifold.numSolverContacts()) point = plain(manifold.solverContactPoint(0));
      });
      if (!point) {
        // CCD can end a substep with no live manifold. Use the closest point on the
        // struck box for the cosmetic burst; the contact event above is still mandatory.
        const b = ballBody.translation(), p = target.visual;
        point = vec(clamp(b.x, p.x - p.size[0] / 2, p.x + p.size[0] / 2),
          clamp(b.y, p.y - p.size[1] / 2, p.y + p.size[1] / 2),
          clamp(b.z, p.z - p.size[2] / 2, p.z + p.size[2] / 2));
      }
      const strongest = hits.get(other);
      if (!strongest || impulse > strongest.impulse) hits.set(other, { handle: other, velocity, speed, impulse, point });
    });
    [...hits.values()].sort((a, b) => a.handle - b.handle).forEach(fracture);

    if (!captive.rescued && wallCount > 0 && cabinetBroken &&
        Math.hypot(hero.x - captive.x, hero.z - captive.z) < 1.10) {
      captive.rescued = true;
      events.push({ tick, type: 'rescue', id: 'survivor', x: captive.x, y: captive.y, z: captive.z });
    }
    if (captive.rescued) {
      const dx = hero.x - captive.x, dz = hero.z - captive.z;
      const d = Math.hypot(dx, dz);
      if (d > 0.83) {
        const increment = Math.min(d - 0.83, 1.9 * dt);
        captive.x += dx / d * increment;
        captive.z += dz / d * increment;
      }
    }
  }

  function getState() {
    if (cached) return cached;
    const entities = [...targets.values()].map(t => t.visual);
    for (const f of fragments.values()) {
      const p = f.body.translation(), q = f.body.rotation();
      entities.push({ id: f.id, kind: f.kind, source: f.source, parent: f.parent, wall: f.wall,
        x: p.x, y: p.y, z: p.z, q: { x: q.x, y: q.y, z: q.z, w: q.w }, size: f.size });
    }
    const ball = ballBody.translation(), velocity = ballBody.linvel();
    cached = { seed, tick, hero: { ...hero, yaw, moving: Math.hypot(speedX, speedZ), swing: cmd.swing },
      hand: plain(handBody.translation()), links: links.map(b => plain(b.translation())),
      ball: { ...plain(ball), radius: BALL_RADIUS, speed: Math.hypot(velocity.x, velocity.y, velocity.z) },
      entities, survivor: { ...captive }, events: events.slice(), wallCount, cabinetBroken };
    return cached;
  }

  function dispose() {
    queue.free();
    world.free();
  }
  return { applyInput, step, getState, dispose };
}
