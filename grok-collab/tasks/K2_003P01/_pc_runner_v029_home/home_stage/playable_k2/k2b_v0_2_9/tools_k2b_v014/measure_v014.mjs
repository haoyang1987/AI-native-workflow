import { sleep } from './flow_v014.mjs';

export const outlineStats = (page, key) => page.evaluate(key => {
  const value = window.__WOS1.debug.outlineStats(key);
  return JSON.parse(JSON.stringify(value));
}, key);

export const labelOverlap = page => page.evaluate(() => JSON.parse(JSON.stringify(window.__WOS1.debug.labelOverlap())));
export const materialAudit = page => page.evaluate(() => JSON.parse(JSON.stringify(window.__WOS1.debug.materialAudit())));

export async function outlineObjectAudit(page) {
  return page.evaluate(() => {
    const scene = window.__WOS1.debug.three.scene;
    const bad = [];
    scene.traverse(o => {
      if (o.isLine || o.isLineSegments || o.type === 'Line' || o.type === 'LineSegments' || o.type === 'EdgesGeometry' || o.type === 'BoxHelper' || o.geometry?.type === 'EdgesGeometry') {
        bad.push({ name: o.name || '', type: o.type || '', geometry: o.geometry?.type || null });
      }
    });
    const shells = {};
    for (const key of ['cutter', 'grill', 'counter']) {
      const group = scene.getObjectByName('upgradeOutline_' + key);
      shells[key] = group ? group.children.map(o => ({ name: o.name, role: o.userData?.role || null, side: o.material?.side ?? null, visible: !!o.visible, renderOrder: o.renderOrder })) : [];
    }
    return { forbidden: bad, shells };
  });
}

export async function priceOverlayDiff(page, id) {
  return page.evaluate(id => {
    const T = window.__WOS1.debug.three, scene = T.scene, camera = T.camera, renderer = T.renderer;
    scene.updateMatrixWorld(true); camera.updateMatrixWorld(true);
    const group = scene.getObjectByName('upgradeOutline_' + id.slice(2));
    const sticker = scene.getObjectByName('sticker_' + id);
    if (!group || !sticker) return { id, error: 'missing sticker/outline' };
    const W = renderer.domElement.width, H = renderer.domElement.height;
    const target = new THREE.WebGLRenderTarget(W, H, { depthBuffer: true, stencilBuffer: false });
    const previous = renderer.getRenderTarget?.() || null;
    const grab = () => { renderer.setRenderTarget(target); renderer.clear(); renderer.render(scene, camera); const pixels = new Uint8Array(W * H * 4); renderer.readRenderTargetPixels(target, 0, 0, W, H, pixels); return pixels; };
    const S = 256, side = sticker.geometry?.parameters?.width || 2.8;
    const corners = [[88, 150], [250, 150], [250, 250], [88, 250]].map(([cx, cy]) => new THREE.Vector3((cx / S - .5) * side, (.5 - cy / S) * side, 0).applyMatrix4(sticker.matrixWorld).project(camera));
    const xs = corners.map(p => (p.x * .5 + .5) * W), ys = corners.map(p => (-p.y * .5 + .5) * H);
    const rect = { left: Math.max(0, Math.floor(Math.min(...xs) - 2)), top: Math.max(0, Math.floor(Math.min(...ys) - 2)), right: Math.min(W, Math.ceil(Math.max(...xs) + 2)), bottom: Math.min(H, Math.ceil(Math.max(...ys) + 2)) };
    const previousVisible = group.visible;
    group.visible = true; const withOutline = grab();
    group.visible = false; const withoutOutline = grab();
    group.visible = previousVisible;
    let diffPixels = 0, maxDiff = 0; const diffPoints = [];
    for (let sy = rect.top; sy < rect.bottom; sy++) {
      const y = H - 1 - sy;
      for (let x = rect.left; x < rect.right; x++) {
        const i = (y * W + x) * 4;
        const d = Math.abs(withOutline[i] - withoutOutline[i]) + Math.abs(withOutline[i + 1] - withoutOutline[i + 1]) + Math.abs(withOutline[i + 2] - withoutOutline[i + 2]);
        if (d > 10) { diffPixels++; if (diffPoints.length < 128) diffPoints.push({ x, y, d }); }
        if (d > maxDiff) maxDiff = d;
      }
    }
    renderer.setRenderTarget(previous); target.dispose(); renderer.render(scene, camera);
    return { id, stickerVisible: !!sticker.visible, rect, diffPixels, maxDiff, diffPoints, pass: !sticker.visible || diffPixels === 0 };
  }, id);
}

export async function plateFrameRatio(page) {
  return page.evaluate(() => {
    const T = window.__WOS1.debug.three, scene = T.scene, camera = T.camera, renderer = T.renderer;
    scene.updateMatrixWorld(true); camera.updateMatrixWorld(true);
    const pile = scene.getObjectByName('counterPile');
    const group = scene.getObjectByName('upgradeOutline_counter');
    const shell = group?.getObjectByName('upgradeOutlineShell_primary');
    if (!pile || !group || !shell) return { error: 'missing counter pile/outline' };
    const W = renderer.domElement.width, H = renderer.domElement.height;
    const target = new THREE.WebGLRenderTarget(W, H, { depthBuffer: true, stencilBuffer: false });
    const previous = renderer.getRenderTarget?.() || null;
    const grab = () => { renderer.setRenderTarget(target); renderer.clear(); renderer.render(scene, camera); const pixels = new Uint8Array(W * H * 4); renderer.readRenderTargetPixels(target, 0, 0, W, H, pixels); return pixels; };
    const originalPileVisible = pile.visible;
    pile.visible = true; const withPile = grab();
    pile.visible = false; const withoutPile = grab();
    pile.visible = originalPileVisible;
    const platePixels = [];
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const i = (y * W + x) * 4;
      const d = Math.abs(withPile[i] - withoutPile[i]) + Math.abs(withPile[i + 1] - withoutPile[i + 1]) + Math.abs(withPile[i + 2] - withoutPile[i + 2]);
      if (d > 24) platePixels.push({ x, y: H - 1 - y });
    }
    const pos = shell.geometry?.attributes?.position, polygon = [];
    if (pos) for (let i = 1; i < pos.count; i += 2) {
      const p = new THREE.Vector3(pos.getX(i), pos.getY(i), pos.getZ(i)).applyMatrix4(shell.matrixWorld).project(camera);
      polygon.push({ x: (p.x * .5 + .5) * W, y: (-p.y * .5 + .5) * H });
    }
    const inside = (p, poly) => { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const a = poly[i], b = poly[j]; if (((a.y > p.y) !== (b.y > p.y)) && p.x < (b.x - a.x) * (p.y - a.y) / (b.y - a.y) + a.x) c = !c; } return c; };
    const distanceToSegment = (p, a, b) => { const dx = b.x - a.x, dy = b.y - a.y, l2 = dx * dx + dy * dy || 1, t = Math.max(0, Math.min(1, ((p.x - a.x) * dx + (p.y - a.y) * dy) / l2)), q = { x: a.x + t * dx, y: a.y + t * dy }; return Math.hypot(p.x - q.x, p.y - q.y); };
    const inWithAA = p => inside(p, polygon) || polygon.some((a, i) => distanceToSegment(p, a, polygon[(i + 1) % polygon.length]) <= 1.0);
    const insidePixels = platePixels.filter(p => inWithAA(p)).length;
    const bbox = platePixels.length ? { left: Math.min(...platePixels.map(p => p.x)), top: Math.min(...platePixels.map(p => p.y)), right: Math.max(...platePixels.map(p => p.x)), bottom: Math.max(...platePixels.map(p => p.y)) } : null;
    renderer.setRenderTarget(previous); target.dispose(); renderer.render(scene, camera);
    return { pileChildren: pile.children.length, platePixels: platePixels.length, insidePixels, ratio: platePixels.length ? +(insidePixels / platePixels.length).toFixed(6) : 0, bbox, polygon, pass: platePixels.length > 0 && insidePixels === platePixels.length };
  });
}

export async function knifeMetrics(page, id = 'u_cutter') {
  return page.evaluate(id => {
    const d = window.__WOS1.debug, T = d.three, scene = T.scene, camera = T.camera;
    scene.updateMatrixWorld(true); camera.updateMatrixWorld(true);
    const sticker = scene.getObjectByName('sticker_' + id);
    const fx = scene.getObjectByName('upgradeFx_' + id.slice(2));
    const icon = fx?.children?.find(o => o.isSprite) || null;
    const dark = (r, g, b, a) => a > 180 && r < 110 && g < 135 && b < 175 && r + g + b < 320;
    const stat = (image, x0 = 0, y0 = 0, x1 = image?.width || 0, y1 = image?.height || 0) => {
      const ctx = image?.getContext?.('2d'); if (!ctx) return null;
      const data = ctx.getImageData(0, 0, image.width, image.height).data; let area = 0, perimeter = 0, minY = y1, maxY = y0 - 1, rr = 0, gg = 0, bb = 0;
      const isDark = (x, y) => { if (x < x0 || y < y0 || x >= x1 || y >= y1) return false; const i = (y * image.width + x) * 4; return dark(data[i], data[i + 1], data[i + 2], data[i + 3]); };
      for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) if (isDark(x, y)) { area++; minY = Math.min(minY, y); maxY = Math.max(maxY, y); const i = (y * image.width + x) * 4; rr += data[i]; gg += data[i + 1]; bb += data[i + 2]; if (!isDark(x - 1, y) || !isDark(x + 1, y) || !isDark(x, y - 1) || !isDark(x, y + 1)) perimeter++; }
      const mean = '#' + [rr, gg, bb].map(v => Math.round(v / Math.max(1, area)).toString(16).padStart(2, '0')).join('');
      return { area, perimeter, strokeWidthTexturePx: perimeter ? +(2 * area / perimeter).toFixed(3) : 0, heightTexturePx: maxY >= y0 ? maxY - minY + 1 : 0, mean };
    };
    const canvas = sticker?.userData?.cv || sticker?.material?.map?.image || null;
    const padStat = canvas ? stat(canvas, 0, 0, canvas.width, 150) : null;
    const spriteImage = icon?.material?.map?.image || null;
    const fxStat = spriteImage ? stat(spriteImage) : null;
    const project = v => { const p = v.clone().project(camera); return { x: (p.x * .5 + .5) * innerWidth, y: (-p.y * .5 + .5) * innerHeight }; };
    const planeRect = o => { if (!o) return null; const b = new THREE.Box3().setFromObject(o), pts = []; for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) pts.push(project(new THREE.Vector3(x, y, z))); return { left: Math.min(...pts.map(p => p.x)), right: Math.max(...pts.map(p => p.x)), top: Math.min(...pts.map(p => p.y)), bottom: Math.max(...pts.map(p => p.y)) }; };
    const padRect = planeRect(sticker); const padHeight = padRect ? padRect.bottom - padRect.top : 0;
    const cameraHeight = Math.abs((camera.top ?? 0) - (camera.bottom ?? 0));
    const pxPerUnit = cameraHeight ? innerHeight / cameraHeight : 0;
    let iconHeightPx = null, iconRect = null;
    if (icon && fxStat && spriteImage && pxPerUnit) {
      iconHeightPx = +(Math.abs(icon.scale.y) * pxPerUnit * fxStat.heightTexturePx / spriteImage.height).toFixed(3);
      const q = project(new THREE.Vector3().setFromMatrixPosition(icon.matrixWorld)); const sw = Math.abs(icon.scale.x) * pxPerUnit, sh = Math.abs(icon.scale.y) * pxPerUnit;
      iconRect = { left: q.x - sw / 2, right: q.x + sw / 2, top: q.y - sh / 2, bottom: q.y + sh / 2 };
    }
    return {
      pad: padStat ? { ...padStat, strokeWidthScreenPx: +(padStat.strokeWidthTexturePx * padHeight / (canvas?.height || 256)).toFixed(3), heightScreenPx: +(padStat.heightTexturePx * padHeight / (canvas?.height || 256)).toFixed(3) } : null,
      popup: fxStat ? { ...fxStat, strokeWidthScreenPx: iconHeightPx != null && fxStat.heightTexturePx ? +(fxStat.strokeWidthTexturePx * iconHeightPx / fxStat.heightTexturePx).toFixed(3) : null, heightScreenPx: iconHeightPx } : null,
      padRect, iconRect, iconScale: icon?.scale?.toArray?.() || null,
      params: d.iconParams ? JSON.parse(JSON.stringify(d.iconParams())) : null
    };
  }, id);
}

export async function sceneVisualAudit(page) {
  return page.evaluate(() => {
    const scene = window.__WOS1.debug.three.scene;
    const hero = scene.getObjectByName('hero');
    const pad = scene.getObjectByName('sticker_u_grill');
    const forbidden = [];
    const rings = [];
    let heroMin = Infinity, heroMax = -Infinity;
    const isHero = o => { for (let p = o; p; p = p.parent) if (p === hero) return true; return false; };
    scene.traverse(o => {
      if (Number.isFinite(o.userData?.expires) && o.geometry?.type === 'TorusGeometry') rings.push(o.name || o.uuid);
      if (o.isLine || o.isLineSegments || o.type === 'Line' || o.type === 'LineSegments' || o.type === 'BoxHelper' || o.geometry?.type === 'EdgesGeometry') forbidden.push(o.name || o.type);
      if (o.isMesh && isHero(o)) { heroMin = Math.min(heroMin, Number(o.renderOrder) || 0); heroMax = Math.max(heroMax, Number(o.renderOrder) || 0); }
    });
    return { rings, forbidden, heroMinRenderOrder: heroMin, heroMaxRenderOrder: heroMax, padRenderOrder: pad?.renderOrder ?? null, heroAbovePad: heroMin > Number(pad?.renderOrder ?? -Infinity) };
  });
}

export async function materialSnapshot(page) {
  return page.evaluate(() => JSON.parse(JSON.stringify(window.__WOS1.debug.materialAudit())));
}

export async function debugSnapshot(page) {
  return page.evaluate(() => {
    const d = window.__WOS1.debug;
    return {
      levelScales: d.levelScales?.() || null,
      outlineParams: d.outlineParams?.() || null,
      iconParams: d.iconParams?.() || null,
      upgradeFx: d.upgradeFx?.() || null,
      upgradeView: d.upgradeView?.() || null,
      overlapReport: d.overlapReport?.() || null,
      materialAudit: d.materialAudit?.() || null
    };
  });
}

export const eventNames = page => page.evaluate(() => window.__WOS1.state().events.map(e => e.name));

