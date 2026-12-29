// K2B v0.1.2 box checks (2026-10-28 UTC+8, Web 收尾执行端): outline pixel probe, knife/price metrics, label overlap, ring/hero/material snapshots.
// outline probe: pixel toggle of upgradeOutline_<key> group + building mask (building hidden) -> outline px, interior px (inside eroded building silhouette)
export const outlineProbe = (p, key, nm, rect) => p.evaluate((key, nm, rect) => {
  const T = window.__WOS1.debug.three, sc = T.scene, cam = T.camera, R = T.renderer; cam.updateMatrixWorld(); const W = R.domElement.width, H = R.domElement.height;
  const grab = () => { R.render(sc, cam); const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'); x.drawImage(R.domElement, 0, 0); return x.getImageData(0, 0, W, H).data; };
  let lines = 0, edges = 0, boxH = 0; sc.traverse(o => { if (o.type === 'BoxHelper') boxH++; if (o.isLine || o.isLineSegments) { lines++; if (o.geometry?.type === 'EdgesGeometry') edges++; } });
  const og = sc.getObjectByName('upgradeOutline_' + key), g = sc.getObjectByName(nm);
  const shells = { primary: 0, glow: 0, primaryVis: 0, glowVis: 0, expand: {}, side: [] };
  if (og) og.traverse(o => { if (o.userData?.role) { shells[o.userData.role]++; if (o.visible) { shells[o.userData.role + 'Vis']++; shells.expand[o.userData.role] = o.material?.uniforms?.uExpand?.value; } if (!shells.side.includes(o.material?.side)) shells.side.push(o.material?.side); } });
  const ogVis0 = og ? og.visible : false;
  const C = grab(); if (og) og.visible = false; const A = grab(); g.visible = false; const B = grab(); g.visible = true; if (og) og.visible = ogVis0; R.render(sc, cam);
  const [x0, y0, x1, y1] = [Math.max(0, rect[0] - 25), Math.max(0, rect[1] - 25), Math.min(W - 1, rect[2] + 25), Math.min(H - 1, rect[3] + 25)].map(Math.round);
  const d = (P, Q, k) => Math.abs(P[k] - Q[k]) + Math.abs(P[k + 1] - Q[k + 1]) + Math.abs(P[k + 2] - Q[k + 2]);
  const mask = new Uint8Array(W * H); for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { const k = (y * W + x) * 4; if (d(A, B, k) > 24) mask[y * W + x] = 1; }
  const er = 3; const inner = (x, y) => { for (let dy = -er; dy <= er; dy++) for (let dx = -er; dx <= er; dx++) { const xx = x + dx, yy = y + dy; if (xx < 0 || yy < 0 || xx >= W || yy >= H || !mask[yy * W + xx]) return false; } return true; };
  let outPx = 0, interior = 0, maskPx = 0, gold = 0; for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) { const k = (y * W + x) * 4; if (mask[y * W + x]) maskPx++; if (d(C, A, k) > 30) { outPx++; if (inner(x, y)) interior++; if (C[k] > 170 && C[k + 1] > 120 && C[k + 2] < 120) gold++; } }
  return { lines, edgeLines: edges, boxHelpers: boxH, groupVisible: ogVis0, shells, outlinePx: outPx, interiorPx: interior, interiorFrac: outPx ? +(interior / outPx).toFixed(3) : 0, goldPx: gold, buildingMaskPx: maskPx };
}, key, nm, rect);
// knife fx sprite vs price glyph on the same sticker (same frame); plus pad knife glyph vs price (texture px)
export const knifeMetrics = (p, id) => p.evaluate(id => {
  const d = window.__WOS1.debug, scene = d.three.scene, camera = d.three.camera, sticker = scene.getObjectByName('sticker_' + id), fx = scene.getObjectByName('upgradeFx_' + id.slice(2));
  scene.updateMatrixWorld(true); camera.updateMatrixWorld();
  const project = v => { const q = v.clone().project(camera); return { x: (q.x * .5 + .5) * innerWidth, y: (-q.y * .5 + .5) * innerHeight }; };
  const rectOf = o => { const b = new THREE.Box3().setFromObject(o), pts = []; for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) pts.push(project(new THREE.Vector3(x, y, z))); return { top: Math.min(...pts.map(q => q.y)), bottom: Math.max(...pts.map(q => q.y)), left: Math.min(...pts.map(q => q.x)), right: Math.max(...pts.map(q => q.x)) }; };
  const cv = sticker?.userData?.cv || sticker?.material?.map?.image; const icon = fx?.children?.find(o => o.isSprite);
  const png = cv?.toDataURL ? cv.toDataURL('image/png') : null; const iconImg = icon?.material?.map?.image; const iconPng = iconImg?.toDataURL ? iconImg.toDataURL('image/png') : null;
  const pad = sticker ? rectOf(sticker) : null; const camH = Math.abs((camera.top ?? 0) - (camera.bottom ?? 0));
  // icon sprite on-screen px per sprite unit (ortho): innerHeight / camH (zoom aware)
  const pxPerUnit = camH ? innerHeight / (camH / (camera.zoom || 1)) : null;
  const bnds = (img, pred, x0, y0, x1, y1) => { const ctx = img?.getContext?.('2d'); if (!ctx) return null; const dd = ctx.getImageData(0, 0, img.width, img.height).data; let mn = 1e9, mx = -1; for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) { const i = (y * img.width + x) * 4; if (pred(dd[i], dd[i + 1], dd[i + 2], dd[i + 3])) { mn = Math.min(mn, y); mx = Math.max(mx, y); } } return mx >= 0 ? mx - mn + 1 : 0; };
  const dark = (r, g, b, a) => a > 180 && r < 100 && g < 125 && b < 170 && r + g + b < 300;
  const priceTex = cv ? bnds(cv, dark, 100, 150, cv.width, 240) : 0, padKnifeTex = cv ? bnds(cv, dark, 0, 0, cv.width, 150) : 0, iconTex = iconImg ? bnds(iconImg, (r, g, b, a) => a > 8, 0, 0, iconImg.width, iconImg.height) : 0;
  const padH = pad ? pad.bottom - pad.top : 0, pricePx = padH * priceTex / (cv?.height || 256), padKnifePx = padH * padKnifeTex / (cv?.height || 256), fxPx = icon ? Math.abs(icon.scale.y) * pxPerUnit * iconTex / iconImg.height : 0;
  const meas = { priceTex, padKnifeTex, iconTex, pricePx: +pricePx.toFixed(2), padKnifePx: +padKnifePx.toFixed(2), fxKnifePx: +fxPx.toFixed(2), fxRatio: pricePx ? +(fxPx / pricePx).toFixed(3) : null, padRatio: pricePx ? +(padKnifePx / pricePx).toFixed(3) : null };
  return { meas, fxAlive: !!icon && icon.visible !== false, iconScale: icon ? icon.scale.toArray() : null, iconImgH: iconImg?.height, iconImgW: iconImg?.width, pxPerUnit, pad, cvW: cv?.width, cvH: cv?.height, padPng: png, iconPng };
}, id);
export const labelOverlap = p => p.evaluate(() => window.__WOS1.debug.labelOverlap());
export const snap = p => p.evaluate(() => { const sc = window.__WOS1.debug.three.scene; const m = {}; const rings = [];
  sc.traverse(o => { if (o.isMesh) { const mats = Array.isArray(o.material) ? o.material : [o.material]; if (!/^upgradeOutlineShell/.test(o.name)) m[o.uuid] = mats.map(x => x.uuid + ':' + (x.color ? x.color.getHexString() : '-')).join(',');
      const gt = o.geometry?.type || ''; let vis = true; for (let q = o; q; q = q.parent) if (!q.visible) vis = false; if (/Ring|Torus/.test(gt) && vis && o.position.y < 1.5) rings.push({ name: o.name, gt, parent: o.parent?.name, pos: [o.position.x, o.position.z].map(v => +v.toFixed(2)) }); } });
  return { m, rings }; });
export const diffSnap = (a, b2) => { const ch = []; for (const k of Object.keys(a.m)) if (k in b2.m && a.m[k] !== b2.m[k]) ch.push([k, a.m[k], b2.m[k]]); return ch; };
export const heroProbe = (p, id) => p.evaluate((id) => { const T = window.__WOS1.debug.three, sc = T.scene, cam = T.camera, Rr = T.renderer; cam.updateMatrixWorld(); const W = Rr.domElement.width, H = Rr.domElement.height;
  const grab = () => { Rr.render(sc, cam); const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'); x.drawImage(Rr.domElement, 0, 0); return x.getImageData(0, 0, W, H).data; };
  const st = sc.getObjectByName('sticker_' + id); if (!st || !st.visible) return { err: 'sticker not visible' };
  const hero = sc.getObjectByName('hero') || sc.getObjectByName('heroRoot'); if (!hero) return { err: 'no hero' };
  const isActor = o => { for (let q = o; q; q = q.parent) { if (/^heroRing/.test(q.name || '')) return false; if (/^(hero|carryStack)/.test(q.name || '')) return true; } return false; };
  st.updateMatrixWorld(true); st.geometry.computeBoundingBox(); const bb = st.geometry.boundingBox; const rc = new THREE.Raycaster(); const pts = [];
  for (let i = 0; i < 15; i++) for (let j = 0; j < 15; j++) { const w = new THREE.Vector3(bb.min.x + (bb.max.x - bb.min.x) * (i + .5) / 15, bb.min.y + (bb.max.y - bb.min.y) * (j + .5) / 15, 0).applyMatrix4(st.matrixWorld); const nd = w.clone().project(cam); rc.setFromCamera(new THREE.Vector2(nd.x, nd.y), cam);
    const hits = rc.intersectObjects(sc.children, true).filter(hh => { if (!hh.object.isMesh) return false; for (let q = hh.object; q; q = q.parent) if (!q.visible) return false; return hh.object !== st; });
    if (hits.length && isActor(hits[0].object)) pts.push([Math.round((nd.x * .5 + .5) * W), Math.round((-nd.y * .5 + .5) * H)]); }
  const a = grab(); st.visible = false; const c = grab(); st.visible = true; Rr.render(sc, cam);
  let changed = 0; for (const [x, y] of pts) { const k = (y * W + x) * 4; if (Math.abs(a[k] - c[k]) + Math.abs(a[k + 1] - c[k + 1]) + Math.abs(a[k + 2] - c[k + 2]) > 24) changed++; }
  return { heroPtsOverSticker: pts.length, changedWhenStickerHidden: changed }; }, id);
