import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { clone } from "three/addons/utils/SkeletonUtils.js";
import { expect, sha256 } from "../boot.ts";

const loadedAssets = new Map();
const up = new THREE.Vector3(0, 1, 0);
const vector = ([x, y, z]) => new THREE.Vector3(x, y, z);
const world = node => node.getWorldPosition(new THREE.Vector3());
const rotation = node => node.getWorldQuaternion(new THREE.Quaternion());
const about = (axis, angle) => new THREE.Quaternion().setFromAxisAngle(axis, angle);
const between = (a, b) => new THREE.Quaternion().setFromUnitVectors(a.normalize(), b.normalize());

export async function loadActorAssets(skin) {
  const entries = await Promise.all(Object.entries(skin.actors).map(async ([role, asset]) => {
    if (!asset.url) return [role, null];
    const id = asset.url + "/" + asset.sha256;
    if (!loadedAssets.has(id)) {
      loadedAssets.set(id, (async () => {
        const response = await fetch(asset.url);
        expect(asset.url, response.ok, "HTTP 200", response.status);
        const bytes = await response.arrayBuffer();
        const digest = await sha256(bytes);
        expect(asset.url + " SHA256", digest === asset.sha256, asset.sha256, digest);
        return new GLTFLoader().parseAsync(bytes, location.origin + "/assets/k2/");
      })());
    }
    return [role, await loadedAssets.get(id)];
  }));
  return Object.fromEntries(entries);
}

function actorRoot(model) {
  const root = new THREE.Group();
  model.traverse(object => {
    if (!object.isMesh) return;
    object.castShadow = object.receiveShadow = true;
    // An arm or leg may leave a static bind bounding box while turning.
    object.frustumCulled = false;
  });
  root.add(model);
  root.updateMatrixWorld(true);
  return root;
}

function applyWorldRotation(bone, quaternion) {
  bone.quaternion.copy(rotation(bone.parent).invert().multiply(quaternion));
  bone.updateWorldMatrix(false, true);
}

function rotateToward(bone, from, to) {
  if (from.lengthSq() < 1e-10 || to.lengthSq() < 1e-10) return;
  applyWorldRotation(bone, between(from, to).multiply(rotation(bone)));
}

// Analytic two-segment IK. Rotate source bones with their intervening twist
// bones intact, so the skinned lengths and the rig's proportions are fixed.
function solveLimb(limb, target, pole) {
  const [upper, lower, end] = limb;
  const a = world(upper), b = world(lower), c = world(end);
  const first = a.distanceTo(b), second = b.distanceTo(c);
  const direction = target.clone().sub(a);
  const distance = THREE.MathUtils.clamp(direction.length(), Math.abs(first - second) + 0.001, first + second - 0.001);
  direction.normalize();
  const along = (first * first + distance * distance - second * second) / (2 * distance);
  const bend = pole.clone().addScaledVector(direction, -pole.dot(direction));
  if (bend.lengthSq() < 1e-8) bend.crossVectors(new THREE.Vector3(0, 0, 1), direction);
  bend.normalize();
  const middle = a.clone().addScaledVector(direction, along)
    .addScaledVector(bend, Math.sqrt(Math.max(0, first * first - along * along)));
  rotateToward(upper, b.clone().sub(a), middle.clone().sub(a));
  const elbow = world(lower);
  const endPoint = a.clone().addScaledVector(direction, distance);
  rotateToward(lower, world(end).sub(elbow), endPoint.sub(elbow));
}

function requiredHipDrop(leg, target) {
  const [top, knee, ankle] = leg.limb.map(world);
  const reach = top.distanceTo(knee) + knee.distanceTo(ankle) - 0.011;
  const planar = (top.x - target.x) ** 2 + (top.z - target.z) ** 2;
  const vertical = Math.sqrt(Math.max(0, reach ** 2 - planar));
  return Math.max(0, top.y - target.y - vertical);
}

function named(model, name) {
  const part = model.getObjectByName(name);
  expect("K2 rig " + name, !!part, "registered mesh, bone or node", name);
  return part;
}

function sampleAction(mixer, actions, time, speed, turn) {
  const run = Math.min(1, speed / 2.25) * (1 - turn * 0.74);
  actions.idle.setEffectiveWeight(1 - run);
  actions.run.setEffectiveWeight(run);
  actions.idle.time = time % actions.idle.getClip().duration;
  actions.run.time = time % actions.run.getClip().duration;
  mixer.update(0);
}

export function k2Hero(asset) {
  const model = clone(asset.scene), root = actorRoot(model);
  // The original Idle mesh measures 1.966 m from sole to hair at scale 1.
  model.position.y = -0.01158659;
  root.updateMatrixWorld(true);
  const node = name => named(model, name);
  const pelvis = node("Root_M"), chest = node("Chest_M");
  const rightArm = ["Shoulder_R", "Elbow_R", "Wrist_R"].map(node);
  const leftArm = ["Shoulder_L", "Elbow_L", "Wrist_L"].map(node);
  const wrist = rightArm[2];
  const finger = node("MiddleFinger1_R");
  const palm = wrist.worldToLocal(world(wrist).lerp(world(finger), 0.56));
  const palmAxis = palm.clone().normalize();
  const legs = ["R", "L"].map(side => {
    const limb = ["Hip_", "Knee_", "Ankle_"].map(prefix => node(prefix + side));
    const toes = node("Toes_" + side);
    return { limb, ankle: limb[2], flat: rotation(limb[2]), toes, toeBind: toes.quaternion.clone() };
  });
  const mixer = new THREE.AnimationMixer(model);
  const actions = Object.fromEntries(["idle", "run"].map(name => {
    const clip = THREE.AnimationClip.findByName(asset.animations, name);
    expect("SKL-0052/" + name, !!clip, "ANM-0088/0089 clip", name);
    const action = mixer.clipAction(clip).play();
    action.paused = true;
    return [name, action];
  }));
  const handW = new THREE.Vector3();
  const footErrors = [0, 0];
  const adjusted = [pelvis, chest, ...rightArm, ...leftArm,
    ...legs.flatMap(leg => [...leg.limb, leg.toes])].map(bone => ({
    bone, quaternion: bone.quaternion.clone(), position: bone.position.clone()
  }));
  return {
    root,
    pose(tick, pose, grip, turn) {
      const strength = turn.extension;
      for (const part of adjusted) {
        part.bone.quaternion.copy(part.quaternion);
        part.bone.position.copy(part.position);
      }
      sampleAction(mixer, actions, tick / 60, pose.speed, strength);
      for (const part of adjusted) {
        part.quaternion.copy(part.bone.quaternion);
        part.position.copy(part.bone.position);
      }
      model.updateWorldMatrix(true, true);
      footErrors.fill(0);
      const yaw = about(up, turn.yaw);
      if (turn.feet) {
        const hips = world(pelvis);
        hips.y -= strength * 0.073;
        pelvis.position.copy(pelvis.parent.worldToLocal(hips));
        const roll = new THREE.Vector3(0, 0, 1).applyQuaternion(yaw);
        applyWorldRotation(pelvis, about(roll, (turn.feet[0].position[1] - turn.feet[1].position[1]) * 0.42)
          .multiply(rotation(pelvis)));
        applyWorldRotation(chest, about(up, strength * (0.19 + 0.09 * Math.sin(turn.yaw)))
          .multiply(rotation(chest)));
        const targets = legs.map((leg, i) => world(leg.ankle)
          .lerp(vector(turn.feet[i].position), turn.footWeight));
        hips.copy(world(pelvis));
        hips.y -= Math.max(...legs.map((leg, i) => requiredHipDrop(leg, targets[i])));
        pelvis.position.copy(pelvis.parent.worldToLocal(hips));
        pelvis.updateWorldMatrix(false, true);
        const knee = new THREE.Vector3(0, 0.08, 1).applyQuaternion(yaw);
        for (const [i, leg] of legs.entries()) {
          const step = turn.feet[i];
          const target = targets[i];
          solveLimb(leg.limb, target, knee);
          const plant = about(up, step.yaw).multiply(leg.flat);
          applyWorldRotation(leg.ankle, rotation(leg.ankle).slerp(plant, turn.footWeight));
          leg.toes.quaternion.slerp(leg.toeBind, turn.footWeight);
          footErrors[i] = world(leg.ankle).distanceTo(target);
        }
      }
      if (turn.handIK) {
        const aim = new THREE.Vector3(-0.28 - 0.46 * strength, -0.27 + 0.41 * strength, 0.72)
          .normalize().applyQuaternion(yaw);
        const original = rotation(wrist);
        const grasp = between(palmAxis.clone().applyQuaternion(original), aim).multiply(original);
        const offset = palm.clone().multiply(wrist.getWorldScale(new THREE.Vector3())).applyQuaternion(grasp);
        const gripTarget = vector(grip).sub(offset);
        const rightPole = new THREE.Vector3(-0.69, -0.85, -0.08).applyQuaternion(yaw);
        solveLimb(rightArm, gripTarget, rightPole);
        applyWorldRotation(wrist, grasp);
        const counter = new THREE.Vector3(0.41 + strength * 0.13, 0.91 + strength * 0.18,
          -0.12 - strength * 0.22 + Math.sin(tick * 0.28) * pose.speed * 0.039);
        const leftPole = new THREE.Vector3(0.65, -0.80, -0.14).applyQuaternion(yaw);
        solveLimb(leftArm, root.localToWorld(counter), leftPole);
      }
      wrist.localToWorld(handW.copy(palm));
    },
    measure() {
      return { palm: handW.toArray(), hips: world(pelvis).toArray(), chest: world(chest).toArray(),
        hips_rotation: rotation(pelvis).toArray(), chest_rotation: rotation(chest).toArray(),
        ankles: legs.map(leg => world(leg.ankle).toArray()), foot_errors: [...footErrors] };
    },
    dispose() {
      mixer.stopAllAction();
      mixer.uncacheRoot(model);
      model.traverse(object => { if (object.isSkinnedMesh) object.skeleton.dispose(); });
    }
  };
}

export function k2Survivor(asset) {
  const model = asset.scene.clone(true), root = actorRoot(model);
  const mesh = named(model, "CHR-0074");
  const { Shelter, Call, StepLeft, StepRight } = mesh.morphTargetDictionary ?? {};
  expect("CHR-0074 poses", [Shelter, Call, StepLeft, StepRight].every(Number.isInteger),
    ["Shelter", "Call", "StepLeft", "StepRight"], mesh.morphTargetDictionary);
  const part = includes => ({ mesh, includes });
  return {
    root,
    parts: {
      head: part(p => p.y > 1.36 && p.z > -0.19 && Math.abs(p.x) < 0.20),
      torso: part(p => p.y > 0.99 && p.y < 1.29 && Math.abs(p.x) < 0.18),
      hips: part(p => p.y > 0.83 && p.y < 1.0 && Math.abs(p.x) < 0.19),
      hand: part(p => p.y < 0.84 && p.y > 0.62 && p.x > 0.41)
    },
    pose(tick, pose) {
      const waiting = pose.mode === "waiting";
      const wave = (1 - Math.cos(tick * Math.PI / 36)) * 0.5;
      const stride = waiting ? 0 : Math.sin(tick * 0.22) * Math.min(1, pose.speed / 1.8);
      mesh.morphTargetInfluences[Shelter] = waiting ? 1 - wave : 1;
      mesh.morphTargetInfluences[Call] = waiting ? wave : 0;
      mesh.morphTargetInfluences[StepLeft] = Math.max(0, stride);
      mesh.morphTargetInfluences[StepRight] = Math.max(0, -stride);
    }
  };
}
