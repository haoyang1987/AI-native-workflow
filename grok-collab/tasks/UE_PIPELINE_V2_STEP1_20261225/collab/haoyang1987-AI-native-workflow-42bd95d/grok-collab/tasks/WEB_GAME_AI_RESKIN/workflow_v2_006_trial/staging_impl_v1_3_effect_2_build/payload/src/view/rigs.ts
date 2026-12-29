import * as THREE from "three";
import { k2Hero, k2Survivor } from "./k2.ts";

const sphere = new THREE.IcosahedronGeometry(1, 2);
const cube = new THREE.BoxGeometry(1, 1, 1);
const cylinder = new THREE.CylinderGeometry(0.85, 1, 1, 9);
const vertical = new THREE.Vector3(0, 1, 0);
const point = list => new THREE.Vector3(...list);

function material(color, soft = false) {
  return new THREE.MeshStandardMaterial({
    color, roughness: 0.78,
    emissive: soft ? color : "#000000", emissiveIntensity: soft ? 0.16 : 0
  });
}

function piece(root, mat, xyz, dimensions, shape = sphere) {
  const object = new THREE.Mesh(shape, mat);
  object.position.set(...xyz);
  object.scale.set(...dimensions);
  object.castShadow = true;
  object.receiveShadow = true;
  root.add(object);
  return object;
}

function segment(root, mat, a, b, radius, shape = cylinder) {
  const object = piece(root, mat, [0, 0, 0], [radius, 1, radius], shape);
  setSegment(object, a, b, radius);
  return object;
}

function setSegment(object, a, b, radius) {
  const p = point(a), q = point(b), axis = q.clone().sub(p);
  object.position.copy(p.add(q).multiplyScalar(0.5));
  object.scale.set(radius, axis.length(), radius);
  if (axis.lengthSq() > 0) object.quaternion.setFromUnitVectors(vertical, axis.normalize());
}

function hero(scale, actor) {
  const root = new THREE.Group();
  const coat = material(actor.cloth), piping = material(actor.trim), leather = material(actor.leather);
  const skin = material(actor.skin), hair = material(actor.hair), black = material("#363337");
  const height = scale.hero.idleHeight;
  const torso = new THREE.Group();
  root.add(torso);
  piece(torso, coat, [0, 1.13, 0], [0.254, 0.38, 0.158]);
  piece(torso, coat, [0, 0.875, -0.013], [0.268, 0.20, 0.161]);
  const cape = piece(torso, coat, [0, 1.075, -0.149], [0.42, 0.615, 0.032], cube);
  cape.rotation.x = -0.105;
  segment(torso, piping, [-0.165, 1.38, -0.173], [0.19, 0.925, -0.179], 0.026);
  segment(torso, piping, [0.181, 1.37, -0.164], [-0.189, 0.945, -0.169], 0.018);
  const belt = piece(torso, leather, [0, 0.969, 0], [0.246, 0.095, 0.160], cylinder);
  belt.rotation.y = Math.PI / 6;
  piece(torso, piping, [0.015, 0.975, 0.156], [0.092, 0.072, 0.025], cube);
  piece(torso, leather, [-0.244, 0.89, -0.03], [0.082, 0.112, 0.08]);
  piece(torso, piping, [0, 1.425, 0.001], [0.177, 0.080, 0.145]);
  piece(torso, skin, [0, 1.626, 0.026], [0.149, 0.184, 0.118]);
  piece(torso, skin, [0.001, 1.631, 0.133], [0.036, 0.049, 0.031]);
  piece(torso, hair, [0, 1.745, -0.025], [0.156, 0.135, 0.142]);
  piece(torso, hair, [0, height - 0.102, -0.034], [0.090, 0.102, 0.084]);
  piece(torso, piping, [0, 1.80, -0.033], [0.083, 0.033, 0.075]);
  piece(torso, hair, [-0.107, 1.701, 0.046], [0.051, 0.126, 0.071]);
  piece(torso, hair, [0.109, 1.699, 0.042], [0.049, 0.127, 0.075]);
  for (const side of [-1, 1]) {
    piece(torso, skin, [side * 0.149, 1.639, 0.028], [0.031, 0.057, 0.035]);
    piece(torso, black, [side * 0.055, 1.664, 0.130], [0.021, 0.014, 0.014]);
  }
  const legs = [-1, 1].map(side => ({
    side,
    high: segment(root, leather, [0, 0, 0], [0, 1, 0], 0.086),
    low: segment(root, coat, [0, 0, 0], [0, 1, 0], 0.071),
    boot: piece(root, black, [0, 0, 0], [0.096, 0.096, 0.139])
  }));
  const arms = [-1, 1].map(side => ({
    side,
    shoulder: piece(torso, piping, [side * 0.242, 1.334, 0], [0.119, 0.139, 0.134]),
    upper: segment(root, coat, [0, 0, 0], [0, 1, 0], 0.082),
    lower: segment(root, leather, [0, 0, 0], [0, 1, 0], 0.068),
    hand: piece(root, skin, [0, 0, 0], [0.065, 0.079, 0.069])
  }));
  return {
    root,
    pose(phase, pose, grip, turn) {
      const walking = Math.min(1, pose.speed / 1.9);
      const sway = Math.sin(phase * 0.25) * walking;
      torso.position.y = -Math.abs(sway) * 0.034 - turn.extension * 0.04;
      torso.rotation.y = turn.extension * 0.19;
      root.updateMatrixWorld(true);
      for (const [index, leg] of legs.entries()) {
        const z = sway * leg.side;
        const hip = [leg.side * 0.138, 0.84 + torso.position.y, 0.0];
        const heel = new THREE.Vector3(leg.side * 0.144, 0.103 + Math.max(0, z) * 0.125, z * 0.268);
        if (turn.feet) heel.lerp(root.worldToLocal(point(turn.feet[index].position)), turn.footWeight);
        const knee = [hip[0], 0.42 + (heel.y - 0.1) * 0.6, heel.z * 0.59 + 0.031];
        setSegment(leg.high, hip, knee, 0.093);
        setSegment(leg.low, knee, heel.toArray(), 0.074);
        leg.boot.position.set(heel.x, heel.y - 0.008, heel.z + 0.046);
      }
      root.updateMatrixWorld(true);
      for (const arm of arms) {
        const a = [arm.side * 0.238, 1.319 + torso.position.y, 0];
        const b = arm.side === -1 && grip && turn.handIK
          ? root.worldToLocal(point(grip)).toArray()
          : [arm.side * 0.298, 0.915, 0.067 + sway * 0.128];
        const elbow = [a[0] * 0.5 + b[0] * 0.5 + arm.side * 0.11,
          a[1] * 0.49 + b[1] * 0.51 - 0.062,
          a[2] * 0.46 + b[2] * 0.54 - 0.081];
        setSegment(arm.upper, a, elbow, 0.082);
        setSegment(arm.lower, elbow, b, 0.066);
        arm.hand.position.set(...b);
      }
    }
  };
}

function skeleton(actor) {
  const root = new THREE.Group();
  const ivory = material(actor.bone, true), tint = material(actor.tint);
  const dark = material(actor.dark);
  const spine = new THREE.Group();
  root.add(spine);
  const hips = piece(spine, tint, [0, 0.568, 0.145], [0.143, 0.071, 0.103]);
  const sternum = piece(spine, ivory, [0, 0.749, 0.158], [0.052, 0.150, 0.071]);
  for (let row = 0; row < 3; row++) {
    const y = 0.687 + row * 0.067, width = 0.123 + row * 0.021;
    for (const sign of [-1, 1]) {
      segment(spine, ivory, [0, y - 0.019, 0.22], [sign * width * 0.62, y, 0.206], 0.023);
      segment(spine, ivory, [sign * width * 0.61, y, 0.205],
        [sign * width, y + 0.016, 0.165], 0.023);
    }
  }
  piece(spine, ivory, [0, 0.858, 0.174], [0.205, 0.035, 0.069]);
  const skull = new THREE.Group();
  skull.position.set(0.018, 1.022, 0.190);
  spine.add(skull);
  const face = piece(skull, ivory, [0, 0.023, 0], [0.113, 0.112, 0.085]);
  piece(skull, tint, [0, -0.061, 0.021], [0.082, 0.055, 0.064]);
  piece(skull, ivory, [0, -0.071, 0.073], [0.070, 0.026, 0.016]);
  for (const sign of [-1, 1]) {
    const eye = piece(skull, dark, [sign * 0.049, 0.010, 0.078], [0.035, 0.029, 0.013]);
    eye.rotation.z = sign * -0.17;
    piece(skull, ivory, [sign * 0.084, -0.035, 0.065], [0.036, 0.030, 0.023]);
  }
  piece(skull, dark, [0, -0.023, 0.092], [0.016, 0.020, 0.008]);
  const legs = [-1, 1].map(side => ({
    side, top: segment(root, tint, [0, 0, 0], [0, 1, 0], 0.043),
    lower: segment(root, ivory, [0, 0, 0], [0, 1, 0], 0.034),
    foot: piece(root, ivory, [side * 0.132, 0.049, 0.032], [0.065, 0.044, 0.102])
  }));
  const arms = [-1, 1].map(side => ({
    side,
    high: segment(spine, ivory, [0, 0, 0], [0, 1, 0], 0.039),
    lower: segment(spine, ivory, [0, 0, 0], [0, 1, 0], 0.033),
    hand: piece(spine, tint, [0, 0, 0], [0.051, 0.071, 0.033])
  }));
  return {
    root, parts: { head: face, torso: sternum, hips },
    pose(tick, pose) {
      const tilt = Math.sin(tick * 0.095) * 0.10;
      spine.position.x = tilt * 0.52;
      spine.rotation.z = -tilt * 0.48;
      skull.rotation.y = tilt * 1.9;
      for (const { side, top, lower, foot } of legs) {
        foot.position.z = 0.032 + Math.sin(tick * 0.29) * side * Math.min(0.085, pose.speed * 0.11);
        const knee = [side * 0.168, 0.302, 0.199 + foot.position.z * 0.15];
        setSegment(top, [side * 0.094 + spine.position.x, 0.565, 0.135], knee, 0.049);
        setSegment(lower, knee, [foot.position.x, 0.064, foot.position.z], 0.036);
      }
      for (const { side, high, lower, hand } of arms) {
        const bend = Math.sin(tick * 0.136 + side) * 0.046;
        const armEnd = [side * 0.137, 0.608 + bend, 0.22];
        const elbow = [side * 0.185, 0.715, 0.174];
        setSegment(high, [side * 0.172, 0.855, 0.164], elbow, 0.040);
        setSegment(lower, elbow, armEnd, 0.033);
        hand.position.set(...armEnd);
      }
    }
  };
}

function refugee(actor) {
  const root = new THREE.Group();
  const coat = material(actor.cloth, true), darkCloth = material(actor.trim, true);
  const skin = material(actor.skin, true), hair = material(actor.hair);
  const pants = material("#594b4a"), eye = material("#30262a");
  const waist = piece(root, darkCloth, [0, 0.582, 0.155], [0.178, 0.085, 0.084]);
  const torso = piece(root, coat, [0, 0.717, 0.153], [0.171, 0.181, 0.091]);
  piece(root, darkCloth, [0.027, 0.800, 0.221], [0.138, 0.062, 0.052]).rotation.z = -0.22;
  piece(root, skin, [0, 0.874, 0.160], [0.066, 0.105, 0.058]);
  const face = piece(root, skin, [-0.020, 0.991, 0.162], [0.104, 0.123, 0.100]);
  piece(root, hair, [-0.02, 1.047, 0.126], [0.108, 0.090, 0.111]);
  piece(root, hair, [0.015, 1.096, 0.072], [0.068, 0.048, 0.060]);
  piece(root, hair, [-0.102, 0.985, 0.169], [0.036, 0.112, 0.063]);
  piece(root, hair, [0.056, 1.010, 0.193], [0.046, 0.080, 0.054]);
  for (const sign of [-1, 1]) {
    piece(root, eye, [-0.020 + sign * 0.043, 1.003, 0.252], [0.013, 0.011, 0.010]);
    piece(root, skin, [sign * 0.110 - 0.02, 0.986, 0.178], [0.020, 0.037, 0.026]);
    segment(root, pants, [sign * 0.12, 0.605, 0.13], [sign * 0.166, 0.293, 0.202], 0.094);
    segment(root, darkCloth, [sign * 0.166, 0.293, 0.202], [sign * 0.142, 0.079, 0.023], 0.069);
    piece(root, pants, [sign * 0.142, 0.050, 0.038], [0.081, 0.046, 0.125]);
  }
  segment(root, coat, [-0.148, 0.802, 0.174], [-0.215, 0.683, 0.166], 0.080);
  segment(root, darkCloth, [-0.215, 0.683, 0.166], [-0.131, 0.622, 0.232], 0.063);
  piece(root, skin, [-0.114, 0.617, 0.228], [0.047, 0.051, 0.047]);
  const a = [0.140, 0.818, 0.171];
  const upper = segment(root, coat, a, a, 0.075);
  const forearm = segment(root, darkCloth, a, a, 0.060);
  const palm = piece(root, skin, a, [0.039, 0.044, 0.032]);
  const fingers = [0, 1, 2].map(i => piece(root, skin, a, [0.010, 0.023 - i * 0.004, 0.014]));
  return {
    root, parts: { head: face, torso, hips: waist, hand: palm, fingers },
    pose(tick, pose) {
      const lift = (1 - Math.cos(tick * Math.PI / 36)) / 2;
      const elbow = [0.208 + lift * 0.052, 0.86 + lift * 0.075, 0.211 - lift * 0.066];
      const tip = [0.13 + lift * 0.30, 1.04 + lift * 0.15, 0.24 - lift * 0.13];
      const wrist = [tip[0] - 0.034, tip[1] - 0.055, tip[2] + 0.016];
      setSegment(upper, a, elbow, 0.070);
      setSegment(forearm, elbow, wrist, 0.051);
      palm.position.set(...wrist);
      for (const [i, finger] of fingers.entries()) {
        finger.position.set(tip[0] - i * 0.018, tip[1] - finger.scale.y - i * 0.011, tip[2] + i * 0.005);
      }
      if (pose.mode === "following") {
        torso.rotation.z = Math.sin(tick * 0.23) * 0.084;
      }
    }
  };
}

const actorFactories = {
  hero: { "caravan-guard": (actor, scale) => hero(scale, actor), "SKL-0052": (_actor, _scale, asset) => k2Hero(asset) },
  skeleton: { "rattle-bones": skeleton },
  refugee: { "silk-worker": refugee, "CHR-0074": (_actor, _scale, asset) => k2Survivor(asset) }
};

export function hasActor(role, name) {
  return !!actorFactories[role] && Object.hasOwn(actorFactories[role], name);
}

export function makeActor(role, skin, scale, asset) {
  const actor = skin.actors[role];
  if (!hasActor(role, actor?.model)) throw new Error("SKIN.actors." + role + ".model is missing: " + actor?.model);
  return actorFactories[role][actor.model](actor, scale, asset);
}
