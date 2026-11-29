import * as THREE from "three";
import { meshFaces } from "../data/solids.ts";

export function cssTexture(width, height, paint) {
  const canvas = document.createElement("canvas");
  canvas.width = width;
  canvas.height = height;
  const ctx = canvas.getContext("2d");
  paint(ctx, canvas);
  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.anisotropy = 8;
  return texture;
}

function hash(text) {
  let out = 2166136261;
  for (const char of text) out = Math.imul(out ^ char.charCodeAt(0), 16777619);
  return (out >>> 0) / 4294967295;
}

export const surfaceKey = surface => surface.replace(/-\d+$/, "");

function surfaceColor(skin, shape) {
  const key = surfaceKey(shape.surface);
  const styleColor = skin.surfaces[key];
  if (!styleColor) throw new Error("SKIN.surfaces." + key + " is missing for " + shape.id);
  const variation = 0.90 + hash(shape.id) * 0.20;
  return new THREE.Color(styleColor).multiplyScalar(variation);
}

function detailTexture(style) {
  const texture = cssTexture(256, 256, (ctx, { width, height }) => {
    ctx.fillStyle = style === "iron" ? "#d3cfca" : "#f0ebe4";
    ctx.fillRect(0, 0, width, height);
    for (let i = 0; i < 78; i++) {
      const key = "surface/" + style + "/" + i;
      const x = width * hash(key + "x"), y = height * hash(key + "y");
      const size = 6 + 34 * hash(key + "size");
      const gradient = ctx.createRadialGradient(x, y, 0, x, y, size);
      gradient.addColorStop(0, i % 3 === 0 ? "#fffdf89b" : "#6b55422e");
      gradient.addColorStop(1, "#ffffff00");
      ctx.fillStyle = gradient;
      ctx.fillRect(x - size, y - size, size * 2, size * 2);
    }
    for (let i = 0; i < 2150; i++) {
      const key = "fleck/" + style + "/" + i;
      const x = width * hash(key + "x"), y = height * hash(key + "y");
      const run = 1 + hash(key + "span") * (style === "wood" || style === "lacquer" ? 62 : 5);
      ctx.fillStyle = i % 4 ? "#65594c23" : "#fffaf877";
      ctx.fillRect(x, y, run, style === "wood" ? 1.3 : 2.7);
    }
    if (style === "tiles") {
      ctx.globalAlpha = 0.63;
      for (let line = 0; line < 8; line++) {
        const x = line * 32;
        const seam = ctx.createLinearGradient(x, 0, x + 31, 0);
        seam.addColorStop(0, "#665f57");
        seam.addColorStop(0.24, "#e5ddd0");
        seam.addColorStop(0.48, "#fffefb");
        seam.addColorStop(0.8, "#c6bdb2");
        seam.addColorStop(1, "#a2988c");
        ctx.fillStyle = seam;
        ctx.fillRect(x, 0, 32, height);
        for (let course = 0; course < 4; course++) {
          const y = (course * 64 + line % 2 * 9) % height;
          ctx.fillStyle = "#60585299"; ctx.fillRect(x, y, 32, 3);
          ctx.fillStyle = "#f9edcf"; ctx.fillRect(x + 3, y + 3, 20, 1.5);
        }
      }
      ctx.globalAlpha = 1;
    }
    if (style === "wood" || style === "lacquer") {
      ctx.lineWidth = 1.2;
      for (let j = 0; j < 26; j++) {
        const y = j * 10 + 4 * hash("wood/gap" + j);
        ctx.strokeStyle = j % 3 ? "#5c514631" : "#fbf3e852";
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.bezierCurveTo(85, y + 9 * hash("curve/1/" + j), 178, y - 12 * hash("curve/2/" + j), 256, y);
        ctx.stroke();
      }
    }
  });
  texture.wrapS = texture.wrapT = THREE.RepeatWrapping;
  return texture;
}

function shapeKind(shape) {
  const tag = surfaceKey(shape.surface);
  if (/^warehouse\/tray\/\d+\/lip$/.test(shape.id)) return "iron";
  if (/hero-roof|tile-roof|roof-rim/.test(tag)) return "tiles";
  if (/timber|rack|table|wood-roof|black-wood/.test(tag)) return "wood";
  if (/gate-red/.test(tag)) return "lacquer";
  if (/gate-gold|iron-tie/.test(tag)) return "iron";
  if (tag === "mortar") return "mortar";
  return "stone";
}

function projectUV(p, n, grain, size) {
  const [x, y, z] = p;
  if (Math.abs(n.y) > 0.51) return [x * size, z * size];
  const h = Math.abs(n.z) > 0.5 ? x : z;
  return grain ? [y * size, h * size] : [h * size, y * size];
}

export function makeArt(skin) {
  const materials = {};
  for (const [name, roughness, relief, metalness] of [
    ["stone", 0.88, 0.035, 0], ["mortar", 0.99, 0.023, 0],
    ["wood", 0.82, 0.028, 0], ["lacquer", 0.65, 0.017, 0],
    ["tiles", 0.76, 0.03, 0.03], ["iron", 0.56, 0.014, 0.48]
  ]) {
    const pattern = detailTexture(name);
    materials[name] = new THREE.MeshStandardMaterial({
      vertexColors: true, roughness, metalness, map: pattern, bumpMap: pattern, bumpScale: relief
    });
  }
  return {
    brick: new THREE.MeshStandardMaterial({
      color: skin.surfaces["break-stone"], roughness: materials.stone.roughness,
      map: materials.stone.map, bumpMap: materials.stone.bumpMap, bumpScale: materials.stone.bumpScale
    }),
    brickGeometry(size) {
      const geo = new THREE.BoxGeometry(...size);
      const position = geo.getAttribute("position"), normals = geo.getAttribute("normal"), uv = geo.getAttribute("uv");
      const normal = new THREE.Vector3();
      for (let i = 0; i < position.count; i++) {
        normal.fromBufferAttribute(normals, i);
        uv.setXY(i, ...projectUV([position.getX(i), position.getY(i), position.getZ(i)], normal, false, 1.34));
      }
      return geo;
    },
    shapes(instance) {
      const group = new THREE.Group();
      group.name = instance.id;
      group.position.set(...instance.origin);
      for (const [style, material] of Object.entries(materials)) {
        const positions = [], colors = [], uvs = [], shapeRefs = [];
        for (const shape of instance.shapes.filter(s => shapeKind(s) === style)) {
          const color = shape.surface === "stored-brick"
            ? new THREE.Color(skin.surfaces["break-stone"]) : surfaceColor(skin, shape);
          for (const [a, ...tail] of meshFaces(shape)) {
            const edgeA = new THREE.Vector3(...tail[0]).sub(new THREE.Vector3(...a));
            const edgeB = new THREE.Vector3(...tail[1]).sub(new THREE.Vector3(...a));
            const n = edgeA.cross(edgeB).normalize();
            const wood = style === "wood" || style === "lacquer";
            const horizontal = Math.abs(n.z) > 0.5 ? 0 : 2;
            const upright = wood && shape.size && shape.size[1] > shape.size[horizontal] * 1.2;
            for (let j = 1; j < tail.length; j++) {
              shapeRefs.push(shape.id);
              for (const p of [a, tail[j - 1], tail[j]]) {
                positions.push(...p.map((x, k) => x - instance.origin[k]));
                colors.push(color.r, color.g, color.b);
                uvs.push(...projectUV(p, n, upright, style === "tiles" ? 1.11 : 1.34));
              }
            }
          }
        }
        if (!positions.length) continue;
        const geometry = new THREE.BufferGeometry();
        geometry.setAttribute("position", new THREE.Float32BufferAttribute(positions, 3));
        geometry.setAttribute("uv", new THREE.Float32BufferAttribute(uvs, 2));
        geometry.setAttribute("color", new THREE.Float32BufferAttribute(colors, 3));
        geometry.computeVertexNormals();
        const mesh = new THREE.Mesh(geometry, material);
        mesh.userData.shapeRefs = shapeRefs;
        mesh.castShadow = mesh.receiveShadow = true;
        group.add(mesh);
      }
      return group;
    }
  };
}

export function ground(skin, instance) {
  const materialPattern = cssTexture(1152, 1152, (ctx, { width, height }) => {
    ctx.fillStyle = "#8c8170";
    ctx.fillRect(0, 0, width, height);
    for (let row = 0; row < 6; row++) {
      for (let col = -1; col < 6; col++) {
        const key = row + "/" + col;
        const x = col * 192 + (row % 2) * 96;
        const y = row * 192;
        const tint = Math.floor(hash(key) * skin.floor.length);
        const points = [[x + 6, y + 10], [x + 182, y + 4], [x + 190, y + 17],
          [x + 184, y + 182], [x + 171, y + 189], [x + 5, y + 184], [x + 9, y + 103]];
        ctx.beginPath();
        for (const [i, pt] of points.entries()) {
          if (i) ctx.lineTo(...pt);
          else ctx.moveTo(...pt);
        }
        ctx.closePath();
        ctx.fillStyle = skin.floor[tint];
        ctx.fill();
        ctx.strokeStyle = "rgba(201,184,153,0.29)";
        ctx.lineWidth = 3;
        ctx.stroke();
        ctx.save();
        ctx.clip();
        const shine = ctx.createRadialGradient(x + 106, y + 40, 4, x + 97, y + 94, 145);
        shine.addColorStop(0, "#f0e5c513");
        shine.addColorStop(1, "#6856483b");
        ctx.fillStyle = shine;
        ctx.fillRect(x, y, 192, 192);
        for (let j = 0; j < 64; j++) {
          const key2 = key + "/" + j;
          const alpha = (0.04 + hash(key2 + "opacity") * 0.11).toFixed(3);
          ctx.fillStyle = j % 2 ? "rgba(64,46,33," + alpha + ")" : "rgba(252,237,198," + alpha + ")";
          ctx.beginPath();
          ctx.ellipse(x + 19 + hash(key2 + "x") * 153, y + 19 + hash(key2 + "y") * 153,
            0.75 + hash(key2 + "w") * 7, 1 + hash(key2 + "h") * 4, hash(key2 + "a") * Math.PI, 0, 2 * Math.PI);
          ctx.fill();
        }
        ctx.restore();
      }
    }
  });
  materialPattern.wrapS = materialPattern.wrapT = THREE.RepeatWrapping;
  const floor = instance.shapes[0];
  materialPattern.repeat.set(floor.size[0] / 5.4, floor.size[2] / 5.4);
  const geometry = new THREE.PlaneGeometry(floor.size[0], floor.size[2]);
  geometry.rotateX(-Math.PI / 2);
  const object = new THREE.Mesh(geometry, new THREE.MeshStandardMaterial({
    map: materialPattern, bumpMap: materialPattern, bumpScale: 0.025, roughness: 0.96, color: "#e4dbc8"
  }));
  object.position.set(floor.center[0], 0, floor.center[2]);
  object.receiveShadow = true;
  return object;
}

export function plaque(skin, support) {
  const texture = cssTexture(560, 116, (ctx, { width, height }) => {
    ctx.fillStyle = skin.surfaces["black-wood"];
    ctx.fillRect(0, 0, width, height);
    ctx.strokeStyle = skin.surfaces["gate-gold"];
    ctx.lineWidth = 6;
    ctx.strokeRect(12, 13, width - 24, height - 26);
    ctx.font = "bold 58px 'Microsoft YaHei', sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillStyle = skin.pattern;
    ctx.fillText("裂  巷", width / 2, height / 2 + 2);
  });
  const [w, h, d] = support.size;
  const [x, y, z] = support.center;
  const sign = new THREE.Mesh(new THREE.PlaneGeometry(w - 0.024, h - 0.019),
    new THREE.MeshBasicMaterial({ map: texture }));
  sign.position.set(x, y, z + d / 2 + 0.0005);
  return sign;
}

function brickSymbol(ctx, x, y, width, height, color) {
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(x, y + height * 0.34);
  ctx.lineTo(x + width * 0.76, y + height * 0.34);
  ctx.lineTo(x + width, y);
  ctx.lineTo(x + width * 0.23, y);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = "#c0a285";
  ctx.fillRect(x, y + height * 0.34, width * 0.76, height * 0.66);
  ctx.fillStyle = "#9a7359";
  ctx.beginPath();
  ctx.moveTo(x + width * 0.76, y + height);
  ctx.lineTo(x + width, y + height * 0.66);
  ctx.lineTo(x + width, y);
  ctx.lineTo(x + width * 0.76, y + height * 0.34);
  ctx.closePath();
  ctx.fill();
}

export function padLabel(pad, skin, status, needed, progress, feedback) {
  return cssTexture(512, 512, (ctx) => {
    const warehouse = pad.kind === "warehouse";
    const shop = warehouse ? skin.brickPad : skin.coinPad;
    const edge = status === "active" ? "#fff4cc" : "#f5cf87";
    const gradient = ctx.createRadialGradient(258, 246, 46, 256, 256, 255);
    gradient.addColorStop(0, shop);
    gradient.addColorStop(1, warehouse ? "#214f55" : "#694819");
    ctx.fillStyle = gradient;
    ctx.beginPath(); ctx.arc(256, 256, 256, 0, 2 * Math.PI); ctx.fill();
    ctx.strokeStyle = "#333431"; ctx.lineWidth = 13;
    ctx.beginPath(); ctx.arc(256, 256, 249, 0, 2 * Math.PI); ctx.stroke();
    ctx.strokeStyle = edge; ctx.lineWidth = 11;
    ctx.beginPath(); ctx.arc(256, 256, 231, 0, 2 * Math.PI); ctx.stroke();
    ctx.strokeStyle = "rgba(255,231,168,.55)"; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.arc(256, 256, 205, 0, 2 * Math.PI); ctx.stroke();
    for (let index = 0; index < 8; index++) {
      const a = Math.PI * index / 4;
      ctx.save();
      ctx.translate(256 + 219 * Math.cos(a), 256 + 219 * Math.sin(a));
      ctx.rotate(a);
      ctx.fillStyle = "#f8deb0"; ctx.fillRect(-4, -10, 8, 20);
      ctx.restore();
    }
    if (progress > 0) {
      ctx.strokeStyle = "#fff2a4"; ctx.lineWidth = 17;
      ctx.beginPath(); ctx.arc(256, 256, 231, -Math.PI / 2, -Math.PI / 2 + progress * 2 * Math.PI);
      ctx.stroke();
    }
    if (warehouse) {
      brickSymbol(ctx, 138, 204, 124, 76, "#ead0a9");
      brickSymbol(ctx, 245, 204, 124, 76, "#e3c4a5");
      brickSymbol(ctx, 189, 142, 124, 76, "#f2d8b7");
      ctx.strokeStyle = "#fce9b8";
      ctx.lineWidth = 10;
      ctx.beginPath();
      ctx.moveTo(231, 315); ctx.lineTo(256, 345); ctx.lineTo(281, 315);
      ctx.stroke();
    } else {
      const g = ctx.createRadialGradient(222, 158, 6, 256, 195, 94);
      g.addColorStop(0, "#fcf1cb");
      g.addColorStop(0.34, "#b8bbb0");
      g.addColorStop(0.69, "#5d6468");
      g.addColorStop(1, "#333238");
      ctx.fillStyle = g;
      ctx.beginPath(); ctx.arc(256, 192, 74, 0, 2 * Math.PI); ctx.fill();
      ctx.strokeStyle = "#fff2c7"; ctx.lineWidth = 6;
      ctx.beginPath(); ctx.arc(256, 192, 74, 0, 2 * Math.PI); ctx.stroke();
    }
    const text = feedback || (needed === undefined ? "已满级"
      : warehouse ? (status === "active" ? needed + " 砖" : "投砖升棚")
        : needed + " 金币");
    ctx.font = warehouse ? "bold 50px 'Microsoft YaHei', sans-serif" : "bold 65px 'Microsoft YaHei', sans-serif";
    ctx.lineJoin = "round"; ctx.lineWidth = 12;
    ctx.strokeStyle = "#3d362b"; ctx.fillStyle = "#fff0c0"; ctx.textAlign = "center";
    const base = warehouse ? 415 : 367;
    ctx.strokeText(text, 256, base); ctx.fillText(text, 256, base);
  });
}

export function upgradePad(pad, skin) {
  const group = new THREE.Group();
  group.position.set(...pad.center);
  const rim = new THREE.Mesh(new THREE.CylinderGeometry(pad.radius, pad.radius, 0.017, 128),
    new THREE.MeshStandardMaterial({ color: "#a88b53", roughness: 0.77, metalness: .19 }));
  rim.position.y = 0.0085;
  group.add(rim);
  const geom = new THREE.CircleGeometry(pad.radius, 128);
  geom.rotateX(-Math.PI / 2);
  const mat = new THREE.MeshBasicMaterial();
  const face = new THREE.Mesh(geom, mat);
  face.position.y = 0.020;
  group.add(face);
  let last = "";
  return {
    root: group, face,
    refresh(status, needed, progress, feedback) {
      const key = [status, needed, progress, feedback].join("/");
      if (key === last) return;
      last = key;
      if (mat.map) mat.map.dispose();
      mat.map = padLabel(pad, skin, status, needed, progress, feedback);
      mat.needsUpdate = true;
    }
  };
}
