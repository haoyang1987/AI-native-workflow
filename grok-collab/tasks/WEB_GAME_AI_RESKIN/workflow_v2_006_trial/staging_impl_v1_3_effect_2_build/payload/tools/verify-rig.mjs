import { readFile, writeFile } from "node:fs/promises";
import * as THREE from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { k2Hero, k2Survivor } from "../src/view/k2.ts";
import { createTurnSteps } from "../src/view/steps.ts";
import { SKIN } from "../src/view/skin.ts";
import { LEVEL_LAYOUT as layout } from "../src/data/level.ts";
import { PHYSICS_SPEC as physics } from "../src/data/physics.ts";
import { SCALE_SPEC as scale } from "../src/data/scale.ts";
import { RUNTIME_CONFIG as runtime } from "../src/data/config.ts";
import { createWorld } from "../src/sim/createWorld.ts";
import { update } from "../src/sim/update.ts";
import { NEUTRAL, quantize } from "../src/sim/controls.ts";
import { sha256 } from "../src/boot.ts";
import { meshFaces } from "../src/data/solids.ts";

// GLTFLoader still reads the embedded PNG bytes and the real model. Geometry
// and pose checks do not require image pixels or a WebGL context.
globalThis.self = globalThis;
globalThis.createImageBitmap = async blob => {
  const header = new DataView(await blob.arrayBuffer());
  if (header.getUint32(0) !== 0x89504e47) throw new Error("Expected embedded PNG");
  return { width: header.getUint32(16), height: header.getUint32(20), close() {} };
};

async function load(spec) {
  const bytes = await readFile("." + spec.url);
  if (await sha256(bytes) !== spec.sha256) throw new Error(spec.url + " mismatched SHA");
  return await new GLTFLoader().parseAsync(bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength), "");
}

function measuredBounds(root) {
  const bounds = new THREE.Box3(), vertex = new THREE.Vector3();
  root.updateMatrixWorld(true);
  root.traverse(mesh => {
    if (!mesh.isMesh) return;
    for (let i = 0; i < mesh.geometry.getAttribute("position").count; i++) {
      mesh.getVertexPosition(i, vertex).applyMatrix4(mesh.matrixWorld);
      bounds.expandByPoint(vertex);
    }
  });
  return { min: bounds.min.toArray(), max: bounds.max.toArray() };
}

function distance(a, b) {
  return Math.hypot(...a.map((n, i) => n - b[i]));
}

const [heroAsset, survivorAsset] = await Promise.all([load(SKIN.primary.actors.hero), load(SKIN.primary.actors.refugee)]);
const hero = k2Hero(heroAsset), steps = createTurnSteps();
const sim = await createWorld({ layout, physics, scale, runtime });
const poses = [], planted = [];
let last, maximumHandError = 0, maximumFootError = 0, maximumPlantedDrift = 0;
for (let i = 0; i <= 342; i++) {
  if (i) {
    const swing = i >= 14 && i < 110 || i >= 124 && i < 278 || i >= 304;
    const walk = i > 111 && i <= 197 ? -1 : i > 245 && i < 291 ? 1 : 0;
    update(sim, i < 14 ? NEUTRAL : quantize(i >= 202 && i < 236 ? -1 : 0, walk, swing));
    steps.tick(sim.previous, sim.current);
  }
  const { swingDrive, poses: world } = sim.current;
  const turn = { ...swingDrive, ...steps.sample(1), handIK: true };
  const pose = world.hero, grip = world.hand.position;
  hero.root.position.fromArray(pose.position);
  hero.root.rotation.y = turn.yaw;
  hero.pose(i, pose, grip, turn);
  const sample = hero.measure();
  const handError = distance(grip, sample.palm);
  maximumHandError = Math.max(maximumHandError, handError);
  maximumFootError = Math.max(maximumFootError, ...sample.foot_errors);
  const supporting = turn.feet?.map(foot => foot.planted);
  if (supporting && last?.supporting && turn.held && last.held) {
    for (let side = 0; side < 2; side++) {
      if (!supporting[side] || !last.supporting[side]) continue;
      const drift = distance(sample.ankles[side], last.ankles[side]);
      maximumPlantedDrift = Math.max(maximumPlantedDrift, drift);
      planted.push({ tick: i, side, drift, at: sample.ankles[side] });
    }
  }
  last = { supporting, held: turn.held, ankles: sample.ankles };
  if ([0, 14, 28, 42, 56, 108, 122, 168, 220, 270, 310, 342].includes(i)) {
    hero.pose(i, pose, grip, { ...turn, handIK: false });
    const unassisted = hero.measure();
    poses.push({ tick: i, heading: pose.heading, position: pose.position, yaw: turn.yaw,
      rate: turn.speed, grip, hand_error_m: handError, foot_targets: turn.feet, with_ik: sample,
      no_hand_ik: unassisted, bounds_no_hand_ik: measuredBounds(hero.root) });
  }
}
sim.world.free();

function visibleObstacles() {
  const objects = [];
  const material = new THREE.MeshBasicMaterial();
  for (const instance of layout.static.filter(x => ["gate", "A-front"].includes(x.id))) {
    const coords = [];
    for (const shape of instance.shapes) {
      for (const [a, ...polygon] of meshFaces(shape)) {
        for (let i = 1; i < polygon.length; i++) coords.push(...a, ...polygon[i - 1], ...polygon[i]);
      }
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.Float32BufferAttribute(coords, 3));
    const mesh = new THREE.Mesh(geo, material);
    mesh.updateMatrixWorld(true);
    objects.push(mesh);
  }
  return objects;
}

const survivor = k2Survivor(survivorAsset), survivors = [], cast = new THREE.Raycaster();
const obstacles = visibleObstacles();
const towardCamera = new THREE.Vector3(0, Math.sin(43 * Math.PI / 180), Math.cos(43 * Math.PI / 180));
const source = new THREE.Vector3(), posed = new THREE.Vector3();
for (const id of ["A-refugee", "B-refugee", "C-refugee"]) {
  survivor.root.position.fromArray(layout.npcs.find(n => n.id === id).origin);
  for (const tick of [0, 18, 36, 54, 72]) {
    survivor.pose(tick, { mode: "waiting", speed: 0 });
    const bounds = measuredBounds(survivor.root);
    const throughCrack = {};
    if (id === "A-refugee") {
      for (const [key, part] of Object.entries(survivor.parts)) {
        const verts = part.mesh.geometry.getAttribute("position");
        let trials = 0, visible = 0;
        for (let i = 0; i < verts.count; i += 3) {
          if (!part.includes(source.fromBufferAttribute(verts, i))) continue;
          part.mesh.getVertexPosition(i, posed).applyMatrix4(part.mesh.matrixWorld);
          trials++;
          const q = posed.y - posed.z * Math.tan(43 * Math.PI / 180);
          if (q >= 2.30 || Math.abs(posed.x) > 1.50) continue;
          cast.set(posed, towardCamera);
          if (!cast.intersectObjects(obstacles, false).length) visible++;
        }
        throughCrack[key] = { trials, visible };
      }
    }
    survivors.push({ id, tick, bounds, through_crack: throughCrack });
  }
}
const summary = { maximumHandError, maximumFootError, maximumPlantedDrift,
  stationary_hero_displacement: distance(poses[0].position, poses[5].position),
  stationary_spin_radians: poses[5].yaw - poses[0].yaw, planted_samples: planted.length,
  survivor_opening: survivors.filter(row => row.id === "A-refugee") };
const report = { method: "Three.js GLTFLoader, morph and skin sampling without a browser or WebGL",
  summary, clips: heroAsset.animations.map(clip => ({ name: clip.name, duration: clip.duration })),
  poses, planted, survivors };
console.log(JSON.stringify(summary, null, 2));
await writeFile(process.argv[2] ?? "evidence/v1_3/rigs.json", JSON.stringify(report, null, 2) + "\n");
