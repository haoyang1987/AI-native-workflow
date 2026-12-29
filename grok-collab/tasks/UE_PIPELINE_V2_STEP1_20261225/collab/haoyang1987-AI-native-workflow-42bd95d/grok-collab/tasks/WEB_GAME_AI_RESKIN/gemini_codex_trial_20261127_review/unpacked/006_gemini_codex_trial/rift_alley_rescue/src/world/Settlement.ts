import * as THREE from 'three';
import { BASE_SAFE_ZONE, BRICK_PAD, COIN_PAD, ROOMS, WALL_TOP_HEIGHT } from '../config';
import type { Footprint } from '../config';
import { Art, group } from './Art';

function masonry(a: Art, palette: string[], mortar: string, cracked: boolean): THREE.CanvasTexture {
  return a.canvas(ctx => {
    ctx.fillStyle = mortar;
    ctx.fillRect(0, 0, 256, 256);
    const rows = cracked ? 8 : 4;
    const columns = cracked ? 5 : 4;
    const w = 256 / columns;
    const h = 256 / rows;
    for (let r = 0; r < rows; r++) for (let c = -1; c < columns; c++) {
      const n = (c + columns) % columns;
      const x = (c + (r % 2) / 2) * w;
      const y = r * h;
      ctx.fillStyle = palette[(n * 3 + r * 7 + n * r) % palette.length];
      ctx.fillRect(x + 1, y + 1, w - 2.5, h - 2.5);
      ctx.fillStyle = '#fff2cc34';
      ctx.fillRect(x + 2, y + 2, w - 5, 1.7);
      ctx.fillStyle = '#46352224';
      ctx.fillRect(x + 3, y + h - 4, w - 6, 1.8);
      for (let j = 0; j < 9; j++) {
        const px = ((n * 17 + r * 11 + j * 29) % 41) / 41;
        const py = ((n * 7 + r * 23 + j * 13) % 37) / 37;
        ctx.fillRect(x + 4 + px * (w - 10), y + 4 + py * (h - 9), 2, 1);
      }
    }
    if (cracked) {
      ctx.strokeStyle = '#593e33'; ctx.lineWidth = 3.7; ctx.lineJoin = 'miter';
      ctx.beginPath(); ctx.moveTo(133, 0); ctx.lineTo(123, 36); ctx.lineTo(139, 65); ctx.lineTo(112, 98); ctx.lineTo(120, 123); ctx.lineTo(96, 150); ctx.lineTo(105, 174); ctx.stroke();
      ctx.lineWidth = 2.3; ctx.beginPath(); ctx.moveTo(114, 98); ctx.lineTo(86, 99); ctx.lineTo(73, 124); ctx.lineTo(54, 131); ctx.stroke();
    }
  });
}

export function buildGround(a: Art, scene: THREE.Scene): void {
  const camp = masonry(a, ['#ceba97', '#d6c5a7', '#c9b698', '#d3bea0'], '#ac9d86', false);
  const alley = masonry(a, ['#a5a89b', '#b3b2a2', '#a5a493', '#aaa999'], '#898d81', false);
  const shoulder = masonry(a, ['#b0a58e', '#b9ac92', '#b9af99', '#afa48e'], '#a89e89', false);
  function floor(w: number, d: number, z: number, y: number, texture: THREE.CanvasTexture, period: number): void {
    texture.repeat.set(w / period, d / period);
    const material = new THREE.MeshStandardMaterial({ map: texture, roughness: 1 });
    const mesh = a.mesh(scene, new THREE.PlaneGeometry(w, d), material, [0, y, z]);
    mesh.rotation.x = -Math.PI / 2; mesh.castShadow = false;
  }
  floor(95, 100, -3, -0.025, shoulder, 4.1);
  floor(20.8, 15.2, 7.7, -0.009, camp, 3.05);
  floor(10.6, 20.4, -9.6, 0, alley, 3.68);
  for (const side of [-1, 1]) for (let i = 0; i < 15; i++) {
    a.box(scene, [side * 5.37, 0.075, 0.03 - i * 1.36], [0.25, 0.15, 1.335], i % 3 ? '#979b8e' : '#a7a99a');
  }
  ROOMS.forEach(({ front }, i) => {
    for (const dz of [0.02, -0.18]) a.box(scene, [0, 0.006, front + dz], [8.15, 0.012, 0.047], '#d0bd91');
    for (let j = 0; j <= i; j++) a.box(scene, [(j - i / 2) * 0.22, 0.014, front - 0.10], [0.092, 0.016, 0.29], '#ede0b7');
  });
}

export function wallBuilder(a: Art, scene: THREE.Scene): (spec: Footprint) => THREE.Mesh {
  const texture = masonry(a, ['#bb8062', '#c68d6c', '#ae735b', '#ce9976', '#b5795e'], '#816857', true);
  const face = new THREE.MeshStandardMaterial({ map: texture, roughness: 0.98 });
  const longTexture = masonry(a, ['#b97e60', '#ca9070', '#b3775d', '#cb9573'], '#806958', true);
  longTexture.repeat.x = 2;
  const sideFace = new THREE.MeshStandardMaterial({ map: longTexture, roughness: 0.98 });
  const end = a.paint('#a8755c');
  const cap = a.paint('#d6aa87');
  return spec => {
    const materials = spec.width > spec.depth ? [end, end, cap, end, face, face] : [sideFace, sideFace, cap, end, end, end];
    const mesh = a.box(scene, [spec.x, WALL_TOP_HEIGHT / 2, spec.z], [spec.width, WALL_TOP_HEIGHT, spec.depth], materials);
    mesh.name = spec.id;
    return mesh;
  };
}

export function buildStations(a: Art, scene: THREE.Scene): void {
  function pad(pos: { x: number; z: number; radius: number }, color: string, fill: string): THREE.Group {
    const p = group(scene, pos.x, 0, pos.z);
    const disc = a.mesh(p, new THREE.CircleGeometry(pos.radius, 64), new THREE.MeshStandardMaterial({ color: fill, transparent: true, opacity: 0.35, depthWrite: false }), [0, 0.008, 0]);
    disc.rotation.x = -Math.PI / 2; disc.castShadow = false;
    for (const [outer, inner] of [[1, 0.938], [0.87, 0.855]]) {
      const ring = a.mesh(p, new THREE.RingGeometry(pos.radius * inner, pos.radius * outer, 64), color, [0, 0.018, 0]);
      ring.rotation.x = -Math.PI / 2; ring.castShadow = false;
    }
    for (let i = 0; i < 8; i++) {
      const angle = i * Math.PI / 4;
      a.box(p, [Math.sin(angle) * pos.radius * 0.91, 0.018, Math.cos(angle) * pos.radius * 0.91], [0.05, 0.012, 0.10], color).rotation.y = angle;
    }
    return p;
  }
  const gold = pad(COIN_PAD, '#f5c56b', '#b5863d');
  const mint = a.mesh(gold, new THREE.RingGeometry(0.16, 0.39, 8), '#f4cb79', [0, 0.023, 0]);
  mint.rotation.x = -Math.PI / 2; mint.castShadow = false;
  const red = pad(BRICK_PAD, '#db845c', '#ab6647');
  for (const [x, z] of [[-0.19, 0.14], [0.19, 0.14], [0, -0.12]]) a.box(red, [x, 0.024, z], [0.34, 0.017, 0.205], '#e89c71');
  const safe = pad(BASE_SAFE_ZONE, '#7cac83', '#6b9a74');
  a.box(safe, [0, 0.023, 0], [0.24, 0.014, 0.81], '#b3d8ac');
  a.box(safe, [0, 0.031, 0], [0.81, 0.012, 0.24], '#b3d8ac');
  const forge = group(scene, -4.91, 0, 5.84);
  a.tube(forge, [0, 0.24, 0], 0.34, 0.39, 0.48, '#79553d', 9);
  a.box(forge, [0, 0.54, 0], [0.62, 0.12, 0.42], '#414b49');
  a.box(forge, [0, 0.70, 0], [0.35, 0.25, 0.28], '#4e5954');
  a.box(forge, [0, 0.86, 0], [0.69, 0.15, 0.41], '#69746b');
  a.tube(forge, [0.45, 0.854, 0], 0.016, 0.15, 0.35, '#64706a', 6).rotation.z = -Math.PI / 2;
  const pallet = group(scene, 4.31, 0, 7.22);
  a.box(pallet, [0, 0.073, 0], [0.86, 0.146, 0.67], '#8f6a46');
  for (let i = 0; i < 6; i++) a.box(pallet, [(i % 2 - 0.5) * 0.36, 0.24 + Math.floor(i / 4) * 0.17, (Math.floor(i / 2) % 2 - 0.5) * 0.28], [0.34, 0.17, 0.25], i % 3 ? '#b47757' : '#cb8965');
}
