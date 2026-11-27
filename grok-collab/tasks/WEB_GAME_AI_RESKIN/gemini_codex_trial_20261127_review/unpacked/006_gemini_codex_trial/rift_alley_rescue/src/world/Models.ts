import * as THREE from 'three';
import { ARCHWAY_CENTER, ARCHWAY_HEIGHT, HAND_GRIP, HERO_HEIGHT, SHED_CENTER, SHED_ROOF_BASE_TOP, SHED_ROOF_STEP } from '../config';
import type { FurnitureSpec } from '../config';
import type { ShedLevel } from '../types';
import { Art, group } from './Art';

const wood = '#73503a';
const honey = '#b8824f';
const teal = '#285e60';
const brass = '#d8a253';
const ink = '#343832';

export function makeHero(a: Art, parent: THREE.Object3D) {
  const root = group(parent);
  root.name = '救援队员';
  for (const side of [-1, 1]) {
    const x = side * 0.13;
    a.box(root, [x, 0.125, -0.035], [0.195, 0.25, 0.32], '#44362e');
    a.tube(root, [x, 0.37, 0], 0.095, 0.09, 0.36, '#65503c');
    a.tube(root, [x, 0.57, 0], 0.13, 0.10, 0.31, '#374e52');
    a.tube(root, [x, 0.31, 0], 0.103, 0.105, 0.045, brass);
  }
  a.tube(root, [0, 0.97, 0], 0.235, 0.335, 0.64, teal, 8).scale.z = 0.77;
  a.oval(root, [0, 1.26, 0], [0.30, 0.245, 0.195], '#367778');
  a.tube(root, [0, 1.0, 0], 0.287, 0.295, 0.095, '#503c2e', 8).scale.z = 0.82;
  a.box(root, [0, 1.0, -0.237], [0.10, 0.087, 0.032], brass);
  const cape = a.tube(root, [-0.015, 1.03, 0.171], 0.218, 0.325, 0.71, '#204951', 6);
  cape.scale.z = 0.34;
  cape.rotation.x = -0.15;
  a.beam(root, [-0.22, 1.34, 0], [-0.33, 0.98, -0.055], 0.16, 0.17, '#44797a');
  a.oval(root, [-0.33, 0.93, -0.06], [0.089, 0.11, 0.09], '#c18c65');
  a.beam(root, [0.225, 1.36, 0], [0.365, 1.12, -0.035], 0.19, 0.18, '#367375');
  a.beam(root, [0.36, 1.13, -0.035], [HAND_GRIP.x, HAND_GRIP.y, HAND_GRIP.z], 0.145, 0.15, '#775439');
  a.oval(root, [HAND_GRIP.x, HAND_GRIP.y, HAND_GRIP.z], [0.096, 0.091, 0.10], brass);
  const grip = group(root, HAND_GRIP.x, HAND_GRIP.y, HAND_GRIP.z);
  grip.name = 'right-hand-grip';
  a.oval(grip, [0, 0, 0], [0.054, 0.060, 0.109], ink);
  a.tube(root, [0, 1.455, -0.01], 0.176, 0.216, 0.12, '#f0bf75', 8);
  a.oval(root, [0, 1.655, -0.027], [0.21, 0.227, 0.19], '#cf9b73');
  for (const x of [-0.081, 0.081]) a.box(root, [x, 1.675, -0.204], [0.041, 0.033, 0.014], ink);
  a.oval(root, [0, 1.785, 0.003], [0.225, 0.145, 0.202], '#39382e');
  a.tube(root, [0, 1.866, 0.043], 0.110, 0.122, 0.06, '#a26439', 8);
  a.oval(root, [0, HERO_HEIGHT - 0.08, 0.043], [0.128, 0.08, 0.12], '#35372f');
  a.box(root, [0, 1.17, 0.245], [0.405, 0.35, 0.18], '#826042');
  for (const x of [-0.13, 0.13]) a.box(root, [x, 1.17, 0.34], [0.047, 0.36, 0.025], '#513e30');
  const backpack = group(root, 0, 0.89, 0.35);
  backpack.name = 'brick-backpack-mount';
  return { root, grip, backpack };
}

export function makeBall(a: Art, parent: THREE.Object3D): THREE.Group {
  const ball = group(parent);
  const iron = a.paint('#3b4950', 0.53);
  const edge = a.paint('#84918b', 0.48);
  a.oval(ball, [0, 0, 0], [0.86, 0.86, 0.86], iron);
  const band = new THREE.TorusGeometry(0.846, 0.059, 6, 32);
  a.mesh(ball, band, edge, [0, 0, 0]).rotation.x = Math.PI / 2;
  a.mesh(ball, band, edge, [0, 0, 0]).rotation.y = Math.PI / 3;
  const up = new THREE.Vector3(0, 1, 0);
  const dirs = [up.clone(), new THREE.Vector3(0, -1, 0)];
  for (let i = 0; i < 8; i++) {
    const t = i * Math.PI / 4;
    dirs.push(new THREE.Vector3(Math.cos(t), i % 2 ? -0.28 : 0.28, Math.sin(t)).normalize());
  }
  for (const n of dirs) {
    const spike = a.tube(ball, [n.x * 0.885, n.y * 0.885, n.z * 0.885], 0, 0.155, 0.23, edge, 6);
    spike.quaternion.setFromUnitVectors(up, n);
  }
  return ball;
}

export function makeSkeleton(a: Art, parent: THREE.Object3D, x: number, z: number): THREE.Group {
  const p = group(parent, x, 0, z);
  const bone = '#e1d6ac';
  for (const side of [-1, 1]) {
    a.beam(p, [side * 0.12, 0.66, 0], [side * 0.16, 0.12, 0.025], 0.079, 0.09, bone);
    a.box(p, [side * 0.16, 0.071, 0.06], [0.14, 0.14, 0.23], '#797564');
    a.beam(p, [side * 0.245, 1.20, 0], [side * 0.32, 0.79, 0.095], 0.082, 0.093, bone);
  }
  a.box(p, [0, 0.71, 0], [0.36, 0.18, 0.22], '#755549');
  a.box(p, [0, 0.99, 0], [0.09, 0.63, 0.14], bone);
  for (let i = 0; i < 3; i++) a.oval(p, [0, 0.9 + i * 0.116, 0], [0.18 + i * 0.028, 0.047, 0.12], bone);
  a.oval(p, [0, 1.47, 0.015], [0.202, 0.206, 0.171], bone);
  a.box(p, [0, 1.337, 0.062], [0.22, 0.12, 0.186], bone);
  for (const sx of [-0.081, 0.081]) a.oval(p, [sx, 1.473, 0.164], [0.052, 0.054, 0.027], '#423c35');
  a.box(p, [0, 1.412, 0.174], [0.039, 0.041, 0.025], '#53463a');
  a.box(p, [-0.18, 1.186, 0], [0.19, 0.115, 0.27], '#985042');
  return p;
}

export function makeRefugee(a: Art, parent: THREE.Object3D, x: number, z: number): void {
  const p = group(parent, x, 0, z);
  a.tube(p, [0, 0.50, 0], 0.20, 0.31, 0.93, '#518881', 8);
  a.oval(p, [0, 1.01, 0], [0.235, 0.27, 0.185], '#6f9990');
  a.oval(p, [0, 1.34, -0.015], [0.216, 0.24, 0.19], '#ead3a0');
  a.oval(p, [0, 1.325, 0.098], [0.15, 0.156, 0.127], '#be906e');
  a.tube(p, [0, 1.13, 0.01], 0.17, 0.195, 0.094, '#e5ba73');
}

export function makeFurniture(a: Art, parent: THREE.Object3D, f: FurnitureSpec): THREE.Group {
  const p = group(parent, f.x, 0, f.z);
  const { width: w, height: h, depth: d } = f;
  if (f.kind === 'table') {
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) a.box(p, [sx * (w / 2 - 0.10), h / 2, sz * (d / 2 - 0.10)], [0.12, h, 0.12], wood);
    a.box(p, [0, h * 0.35, 0], [w * 0.87, 0.09, 0.11], wood);
    for (let i = 0; i < 3; i++) a.box(p, [0, h - 0.07, (i - 1) * d / 3], [w, 0.14, d / 3 - 0.012], i === 1 ? '#ae784a' : honey);
  } else {
    a.box(p, [0, h / 2, 0], [w - 0.045, h - 0.06, d - 0.07], '#9c714c');
    for (const y of [0.069, h - 0.069]) a.box(p, [0, y, 0], [w, 0.138, d], wood);
    for (const sx of [-1, 1]) a.box(p, [sx * (w / 2 - 0.065), h / 2, 0], [0.13, h, d], honey);
    for (const sz of [-1, 1]) a.beam(p, [-w * 0.38, 0.14, sz * (d / 2 - 0.018)], [w * 0.38, h - 0.14, sz * (d / 2 - 0.018)], 0.096, 0.036, honey);
  }
  return p;
}

export function makeShed(a: Art, parent: THREE.Object3D) {
  const root = group(parent, SHED_CENTER.x, 0, SHED_CENTER.z);
  a.box(root, [0, 0.085, 0], [1.66, 0.17, 2.76], '#857c67');
  for (const x of [-0.72, 0.72]) for (const z of [-1.24, 1.24]) {
    a.box(root, [x, 1.27, z], [0.18, 2.54, 0.18], wood);
    a.box(root, [x, 0.25, z], [0.225, 0.30, 0.225], '#676d61');
  }
  for (const z of [-1.23, 1.23]) a.box(root, [0, 2.39, z], [1.62, 0.21, 0.18], honey);
  for (let i = 0; i < 8; i++) a.box(root, [0.70, 1.17, -1.10 + i * 0.314], [0.09, 2.05, 0.297], i % 2 ? '#956541' : '#a37249');
  a.beam(root, [-0.71, 1.64, 1.24], [-0.16, 2.37, 1.24], 0.13, 0.13, honey);
  a.box(root, [0.06, 0.78, 0.60], [1.24, 0.13, 0.85], honey);
  const roof = group(root);
  const top = SHED_ROOF_BASE_TOP;
  a.box(roof, [0, top - 0.53, 0], [1.96, 0.18, 3.09], wood);
  a.roof(roof, 2.16, 3.28, top, 0.46, '#477879');
  for (const z of [-1.645, 1.645]) for (const side of [-1, 1]) a.beam(roof, [0, top - 0.045, z], [side * 1.06, top - 0.49, z], 0.062, 0.05, '#a0ad94');
  const tiers = [0, 1].map(i => {
    const tier = new THREE.Group();
    const base = 2.44 + i * SHED_ROOF_STEP;
    for (const x of [-0.72, 0.72]) for (const z of [-1.24, 1.24]) a.box(tier, [x, base + 0.21, z], [0.18, 0.42, 0.18], honey);
    for (const x of [-0.72, 0.72]) a.box(tier, [x, base + 0.27, 0], [0.13, 0.13, 2.65], teal);
    a.beam(tier, [-0.72, base + 0.05, 1.24], [0.72, base + 0.36, 1.24], 0.10, 0.11, brass);
    return tier;
  });
  function setLevel(level: ShedLevel): void {
    roof.position.y = level * SHED_ROOF_STEP;
    tiers.forEach((tier, i) => { if (i < level) root.add(tier); else tier.removeFromParent(); });
  }
  return { root, setLevel };
}

export function makeArch(a: Art, parent: THREE.Object3D): THREE.Group {
  const p = group(parent, ARCHWAY_CENTER.x, 0, ARCHWAY_CENTER.z);
  for (const x of [-1.88, 1.88]) {
    a.box(p, [x, 0.18, 0], [0.53, 0.36, 0.57], '#878977');
    a.box(p, [x, 1.46, 0], [0.266, 2.35, 0.29], '#994f37');
    a.box(p, [x, 2.42, 0], [0.51, 0.21, 0.44], honey);
    a.tube(p, [x * 0.8, 2.14, 0.065], 0.13, 0.11, 0.27, '#d97644', 8);
  }
  a.box(p, [0, 2.53, 0], [4.52, 0.22, 0.43], wood);
  a.box(p, [0, 2.65, 0], [4.78, 0.105, 0.59], brass);
  a.box(p, [0, 2.765, 0], [4.92, 0.15, 0.71], teal);
  for (const side of [-1, 1]) a.box(p, [side * 2.38, ARCHWAY_HEIGHT - 0.065, 0], [0.29, 0.13, 0.7], teal);
  a.box(p, [0, 2.52, -0.24], [0.76, 0.29, 0.075], '#314944');
  for (let i = -1; i <= 1; i++) a.box(p, [i * 0.15, 2.52, -0.286], [0.064, 0.14, 0.02], brass);
  return p;
}

export function makeHouse(a: Art, parent: THREE.Object3D, z: number, top: number): THREE.Group {
  const p = group(parent, 8.9, 0, z);
  const eave = top - 0.54;
  a.box(p, [0, eave / 2, 0], [2.24, eave, 2.65], '#d1bc92');
  for (const side of [-1, 1]) a.box(p, [-1.13, eave / 2, side * 1.21], [0.09, eave, 0.12], wood);
  a.box(p, [-1.14, 0.73, 0.52], [0.08, 1.46, 0.67], '#765942');
  a.box(p, [-1.15, 1.16, -0.60], [0.09, 0.59, 0.63], teal);
  for (const dz of [-0.17, 0, 0.17]) a.box(p, [-1.21, 1.16, -0.60 + dz], [0.04, 0.60, 0.044], honey);
  a.box(p, [0, eave - 0.064, 0], [2.58, 0.128, 2.95], wood);
  a.roof(p, 2.70, 3.08, top, 0.54, z < 6 ? '#697f78' : '#847467');
  return p;
}
