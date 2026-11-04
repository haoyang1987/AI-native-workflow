// K2B v0.1.3 box 补充探针（2026-10-29 Asia/Shanghai，Web 收尾执行端）：外轮廓覆盖率/平均宽度（box 独立口径：外部 flood-fill 求剪影外边界，不含内孔）、刀图标笔画/颜色。
export const outlineCover = (p, key, nm, rect) => p.evaluate((key, nm, rect) => {
  const T = window.__WOS1.debug.three, sc = T.scene, cam = T.camera, R = T.renderer; cam.updateMatrixWorld(); const W = R.domElement.width, H = R.domElement.height;
  const grab = () => { R.render(sc, cam); const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'); x.drawImage(R.domElement, 0, 0); return x.getImageData(0, 0, W, H).data; };
  const og = sc.getObjectByName('upgradeOutline_' + key), g = sc.getObjectByName(nm); const v0 = og ? og.visible : false;
  const C = grab(); if (og) og.visible = false; const A = grab(); g.visible = false; const B = grab(); g.visible = true; if (og) og.visible = v0; R.render(sc, cam);
  const [x0, y0, x1, y1] = [Math.max(0, rect[0] - 25), Math.max(0, rect[1] - 25), Math.min(W - 1, rect[2] + 25), Math.min(H - 1, rect[3] + 25)].map(Math.round);
  const d = (P, Q, k) => Math.abs(P[k] - Q[k]) + Math.abs(P[k + 1] - Q[k + 1]) + Math.abs(P[k + 2] - Q[k + 2]);
  const ww = x1 - x0 + 1, hh = y1 - y0 + 1; const mask = new Uint8Array(ww * hh), out = new Uint8Array(ww * hh);
  for (let y = 0; y < hh; y++) for (let x = 0; x < ww; x++) { const k = ((y + y0) * W + x + x0) * 4; if (d(A, B, k) > 24) mask[y * ww + x] = 1; if (d(C, A, k) > 30) out[y * ww + x] = 1; }
  const ext = new Uint8Array(ww * hh); const q = []; for (let x = 0; x < ww; x++) { q.push(x, 0, x, hh - 1); } for (let y = 0; y < hh; y++) { q.push(0, y, ww - 1, y); }
  while (q.length) { const y = q.pop(), x = q.pop(); const i = y * ww + x; if (x < 0 || y < 0 || x >= ww || y >= hh || ext[i] || mask[i]) continue; ext[i] = 1; q.push(x + 1, y, x - 1, y, x, y + 1, x, y - 1); }
  let per = 0, cov = 0, outPx = 0; for (let i = 0; i < ww * hh; i++) outPx += out[i];
  for (let y = 1; y < hh - 1; y++) for (let x = 1; x < ww - 1; x++) { const i = y * ww + x; if (!mask[i]) continue; if (!(ext[i - 1] || ext[i + 1] || ext[i - ww] || ext[i + ww])) continue; per++;
    let hit = false; for (let dy = -4; dy <= 4 && !hit; dy++) for (let dx = -4; dx <= 4; dx++) { const xx = x + dx, yy = y + dy; if (xx >= 0 && yy >= 0 && xx < ww && yy < hh && out[yy * ww + xx]) { hit = true; break; } } if (hit) cov++; }
  let codex = null; try { codex = window.__WOS1.debug.outlineStats ? window.__WOS1.debug.outlineStats(key) : null; } catch (e) { codex = { err: String(e) }; }
  return { outerPerimeterPx: per, coveredPx: cov, coverage: per ? +(cov / per).toFixed(3) : 0, avgWidthPx: cov ? +(outPx / cov).toFixed(3) : 0, outlinePx: outPx, codexOutlineStats: codex && JSON.parse(JSON.stringify(codex)) };
}, key, nm, rect);
// 刀图标：弹出刀（fx sprite 纹理）与升级贴上刀（贴纸 canvas 上半区）的深色笔画平均宽度（2A/P，换算到屏幕 px）与深色均值颜色
export const knifeStroke = (p, id) => p.evaluate(id => {
  const d = window.__WOS1.debug, scene = d.three.scene, camera = d.three.camera, sticker = scene.getObjectByName('sticker_' + id), fx = scene.getObjectByName('upgradeFx_' + id.slice(2));
  scene.updateMatrixWorld(true); camera.updateMatrixWorld();
  const project = v => { const q = v.clone().project(camera); return { x: (q.x * .5 + .5) * innerWidth, y: (-q.y * .5 + .5) * innerHeight }; };
  const cv = sticker?.userData?.cv || sticker?.material?.map?.image; const icon = fx?.children?.find(o => o.isSprite); const iconImg = icon?.material?.map?.image;
  const dark = (r, g, b, a) => a > 180 && r < 100 && g < 125 && b < 170 && r + g + b < 300;
  const stat = (img, x0, y0, x1, y1) => { const ctx = img?.getContext?.('2d'); if (!ctx) return null; const W = img.width; const dd = ctx.getImageData(0, 0, W, img.height).data; const isD = (x, y) => { if (x < x0 || y < y0 || x >= x1 || y >= y1) return false; const i = (y * W + x) * 4; return dark(dd[i], dd[i + 1], dd[i + 2], dd[i + 3]); };
    let A = 0, P = 0, r = 0, g = 0, b = 0; for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) if (isD(x, y)) { A++; const i = (y * W + x) * 4; r += dd[i]; g += dd[i + 1]; b += dd[i + 2]; if (!isD(x + 1, y) || !isD(x - 1, y) || !isD(x, y + 1) || !isD(x, y - 1)) P++; }
    const hx = v => Math.round(v / Math.max(1, A)).toString(16).padStart(2, '0'); return { A, P, wTex: P ? +(2 * A / P).toFixed(3) : 0, mean: '#' + hx(r) + hx(g) + hx(b) }; };
  const b3 = sticker ? new THREE.Box3().setFromObject(sticker) : null; let padH = 0; if (b3) { const pts = []; for (const x of [b3.min.x, b3.max.x]) for (const y of [b3.min.y, b3.max.y]) for (const z of [b3.min.z, b3.max.z]) pts.push(project(new THREE.Vector3(x, y, z))); padH = Math.max(...pts.map(q => q.y)) - Math.min(...pts.map(q => q.y)); }
  const camH = Math.abs((camera.top ?? 0) - (camera.bottom ?? 0)); const pxPerUnit = camH ? innerHeight / (camH / (camera.zoom || 1)) : null;
  const pad = cv ? stat(cv, 0, 0, cv.width, 150) : null, ic = iconImg ? stat(iconImg, 0, 0, iconImg.width, iconImg.height) : null;
  const padScr = pad && cv ? pad.wTex * padH / cv.height : null, icScr = ic && icon ? ic.wTex * Math.abs(icon.scale.y) * pxPerUnit / iconImg.height : null;
  return { alive: !!icon && icon.visible !== false, pad, icon: ic, padStrokePx: padScr && +padScr.toFixed(3), iconStrokePx: icScr && +icScr.toFixed(3), strokeRatio: padScr && icScr ? +(icScr / padScr).toFixed(3) : null, iconParams: d.iconParams ? JSON.parse(JSON.stringify(d.iconParams())) : null };
}, id);
