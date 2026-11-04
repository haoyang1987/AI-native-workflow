"use strict";
// K2B v0.1.1 display-only upgrade pads, outlines, overlap audit and feedback.
const V12UpgradeDefaultScales = [1, 1.10, 1.22, 1.35];
const V12UpgradeFallbackScales = [1, 1.08, 1.16, 1.25];
const V12UpgradeScaleTables = { guard: V12UpgradeDefaultScales.slice(), cutter: V12UpgradeDefaultScales.slice(), grill: V12UpgradeDefaultScales.slice(), counter: V12UpgradeDefaultScales.slice() };
const V12UpgradeOverlapReports = {};
const V12UpgradeOutlines = {};
const V12UpgradeFx = [];
const V12UpgradeFxHistory = [];
const V12UpgradeFxTextures = {};
const V12UpgradeOutlineParams = { lv1: { expand: 0, glow: false }, lv2: { expand: .14, glow: false }, lv3: { expand: .28, glow: true }, glow: { expand: .36, glow: true } };
const V12UpgradeIconParams = { pad: { knife: .90, flame: .90, coin: 1.35 }, fx: { knife: .85, flame: 1.10, coin: 1.25 } };
const V12PadKnifeStroke = 7;
const V12PadKnifeColor = '#26364a';
const V12FxKnifeStroke = 11;
const V12FxKnifeColor = '#1d3047';
function v12UpgradeIconKind(id) { return id === 'u_cutter' ? 'knife' : id === 'u_guard' ? 'guard' : id === 'u_grill' ? 'flame' : 'coin'; }
function v12RoundRect(x, ctx, px, py, w, h, r) { ctx.beginPath(); if (ctx.roundRect)
    ctx.roundRect(px, py, w, h, r);
else
    ctx.rect(px, py, w, h); }
function v12KnifePath(ctx) { ctx.beginPath(); ctx.moveTo(-36, 20); ctx.lineTo(24, -30); ctx.quadraticCurveTo(43, -39, 37, -17); ctx.lineTo(-13, 27); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-25, 27); ctx.lineTo(-4, 45); ctx.stroke(); }
function v12DrawPadIcon(ctx, kind, cx, cy, s) {
    const isKnife = kind === 'knife';
    ctx.save();
    ctx.translate(cx, cy);
    ctx.scale(s, s);
    ctx.strokeStyle = isKnife ? V12PadKnifeColor : V12FxKnifeColor;
    ctx.fillStyle = isKnife ? V12PadKnifeColor : V12FxKnifeColor;
    ctx.lineWidth = isKnife ? V12PadKnifeStroke : V12FxKnifeStroke;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    if (kind === 'knife') {
        v12KnifePath(ctx);
    }
    else if (kind === 'flame') {
        ctx.beginPath();
        ctx.moveTo(0, 42);
        ctx.bezierCurveTo(-34, 25, -33, -7, -9, -23);
        ctx.bezierCurveTo(-7, -39, 5, -50, 12, -57);
        ctx.bezierCurveTo(14, -30, 37, -16, 28, 12);
        ctx.bezierCurveTo(23, 29, 13, 39, 0, 42);
        ctx.fill();
        ctx.fillStyle = '#ffbd38';
        ctx.beginPath();
        ctx.moveTo(2, 28);
        ctx.bezierCurveTo(-11, 16, -10, 1, 2, -10);
        ctx.bezierCurveTo(3, -20, 10, -26, 13, -31);
        ctx.bezierCurveTo(24, -7, 22, 13, 2, 28);
        ctx.fill();
    }
    else if (kind === 'guard') {
        ctx.fillStyle = '#dbe4eb';
        ctx.strokeStyle = '#26364d';
        ctx.lineWidth = 6;
        ctx.beginPath();
        ctx.ellipse(0, 8, 34, 27, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.arc(15, -24, 22, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.moveTo(3, -38);
        ctx.lineTo(8, -66);
        ctx.lineTo(24, -42);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        ctx.beginPath();
        ctx.moveTo(24, -40);
        ctx.lineTo(39, -63);
        ctx.lineTo(42, -32);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        ctx.fillStyle = '#ff8a24';
        ctx.beginPath();
        ctx.arc(-18, 38, 13, 0, Math.PI * 2);
        ctx.fill();
    }
    else {
        ctx.beginPath();
        ctx.arc(0, 0, 31, 0, Math.PI * 2);
        ctx.fillStyle = '#ffcf4a';
        ctx.fill();
        ctx.strokeStyle = '#9b6a11';
        ctx.stroke();
        ctx.fillStyle = 'rgba(255,255,255,.78)';
        ctx.beginPath();
        ctx.arc(-10, -11, 7, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = 'rgba(155,106,17,.8)';
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.arc(0, 0, 20, 0, Math.PI * 2);
        ctx.stroke();
    }
    ctx.restore();
}
function drawUpgradePad(ctx, opt) {
    const S = 256, glow = Number(opt.glow) || 0, progress = Math.max(0, Math.min(1, Number(opt.progress) || 0));
    ctx.clearRect(0, 0, S, S);
    const g = ctx.createRadialGradient(128, 128, 72, 128, 128, 126);
    g.addColorStop(0, 'rgba(76,255,106,' + (0.12 + glow * .18) + ')');
    g.addColorStop(1, 'rgba(76,255,106,0)');
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, S, S);
    ctx.save();
    ctx.shadowColor = 'rgba(20,40,60,.28)';
    ctx.shadowBlur = 10;
    ctx.shadowOffsetY = 5;
    ctx.fillStyle = '#fff';
    v12RoundRect(null, ctx, 12, 12, S - 24, S - 24, 30);
    ctx.fill();
    ctx.restore();
    ctx.strokeStyle = '#d8dee7';
    ctx.lineWidth = 5;
    v12RoundRect(null, ctx, 12, 12, S - 24, S - 24, 30);
    ctx.stroke();
    ctx.strokeStyle = 'rgba(76,255,106,' + (0.45 + glow * .4) + ')';
    ctx.lineWidth = 9;
    v12RoundRect(null, ctx, 7, 7, S - 14, S - 14, 36);
    ctx.stroke();
    ctx.strokeStyle = 'rgba(76,255,106,' + (0.25 + glow * .35) + ')';
    ctx.lineWidth = 10;
    ctx.beginPath();
    ctx.arc(128, 128, 106, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2);
    ctx.stroke();
    ctx.strokeStyle = '#37d85a';
    ctx.lineWidth = 10;
    ctx.beginPath();
    ctx.arc(128, 128, 106, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * progress);
    ctx.stroke();
    const iconKind = opt.icon || 'coin';
    v12DrawPadIcon(ctx, iconKind, 102, 92, V12UpgradeIconParams.pad[iconKind] || .9);
    ctx.strokeStyle = '#3bd764';
    ctx.fillStyle = '#3bd764';
    ctx.lineWidth = 9;
    ctx.beginPath();
    ctx.moveTo(154, 108);
    ctx.lineTo(154, 53);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(137, 69);
    ctx.lineTo(154, 50);
    ctx.lineTo(171, 69);
    ctx.stroke();
    ctx.fillStyle = '#ffcf4a';
    ctx.strokeStyle = '#9b6a11';
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.arc(70, 196, 22, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,.78)';
    ctx.beginPath();
    ctx.arc(63, 188, 6, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = 'rgba(155,106,17,.8)';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(70, 196, 13, 0, Math.PI * 2);
    ctx.stroke();
    ctx.fillStyle = '#24364d';
    ctx.font = '900 90px system-ui';
    ctx.textAlign = 'left';
    ctx.textBaseline = 'middle';
    ctx.fillText(String(Math.max(0, Math.round(Number(opt.price) || 0))), 92, 199);
}
function v12UpgradePadTexture(id, remain) {
    const m = V12StickerMeshes[id];
    if (!m)
        return;
    const cv = m.userData.cv, ctx = cv.getContext('2d');
    const s = V12Stickers[id];
    const cost = Math.max(1, Number(s.cost) || 1);
    drawUpgradePad(ctx, { icon: v12UpgradeIconKind(id), price: remain, progress: Math.max(0, Math.min(1, (Number(s.paid) || 0) / cost)), glow: .5 + .5 * Math.sin((Number(V12WorldTime) || 0) * Math.PI * 2 / 1.2) });
    m.userData.remain = remain;
    m.userData.style = 'upgradePad';
    if (m.material.map)
        m.material.map.needsUpdate = true;
}
function v12UpgradeScaleFor(key, level) { const t = V12UpgradeScaleTables[key] || V12UpgradeDefaultScales; return t[Math.max(0, Math.min(3, level))] || 1; }
function v12UpgradeLevelScales() { return { cutter: V12UpgradeScaleTables.cutter.slice(), grill: V12UpgradeScaleTables.grill.slice(), counter: V12UpgradeScaleTables.counter.slice() }; }
function v12HideShadowsForBox(root) { const hidden = []; root.traverse((o) => { if (o.name === 'artShadow' && o.visible) {
    hidden.push(o);
    o.visible = false;
} }); return hidden; }
function v12RestoreHidden(hidden) { for (const o of hidden)
    o.visible = true; }
function v12XZBox(root) { const hidden = v12HideShadowsForBox(root); V12Scene.updateMatrixWorld(true); const b = new THREE.Box3().setFromObject(root); v12RestoreHidden(hidden); return { minX: b.min.x, maxX: b.max.x, minZ: b.min.z, maxZ: b.max.z }; }
function v12OverlapArea(a, b) { return Math.max(0, Math.min(a.maxX, b.maxX) - Math.max(a.minX, b.minX)) * Math.max(0, Math.min(a.maxZ, b.maxZ) - Math.max(a.minZ, b.minZ)); }
function v12MeasureUpgradeOverlap(target, peers) { const a = v12XZBox(target), out = { totalArea: 0, peers: {} }; for (const p of peers) {
    const b = v12XZBox(p);
    const area = v12OverlapArea(a, b);
    out.peers[p.name] = { area: +area.toFixed(4) };
    out.totalArea += area;
} out.totalArea = +out.totalArea.toFixed(4); return out; }
function v12InitUpgradeLayout() {
    if (!V12Scene)
        return;
    const stationNames = ['legTable_zhiwuban', 'cutter_qierouji', 'rawBoard_zhuangrouban_1', 'grill_kaorouji', 'roastBoard_zhuangrouban_2', 'counter_shoumaizhuo', 'belt1', 'belt2'];
    const all = {};
    for (const n of stationNames) {
        const o = V12Scene.getObjectByName(n);
        if (o)
            all[n] = o;
    }
    for (const id of V12UpgradeIds) {
        const key = v12UpgradeKey(id), target = all[V12Cfg.stickers[id].building];
        if (!target)
            continue;
        const peers = stationNames.filter(n => n !== target.name && all[n]).map(n => all[n]);
        const levels = [];
        for (const n of stationNames)
            if (all[n] && n !== target.name)
                all[n].scale.setScalar(1);
        target.scale.setScalar(1);
        const base = v12MeasureUpgradeOverlap(target, peers);
        levels.push({ level: 0, scale: 1, totalArea: base.totalArea, relative: 0, pressed: false, peers: base.peers });
        let pressed = false;
        for (let lv = 1; lv <= 3; lv++) {
            const scale = V12UpgradeDefaultScales[lv];
            target.scale.setScalar(scale);
            const m = v12MeasureUpgradeOverlap(target, peers), relative = +(m.totalArea - base.totalArea).toFixed(4), bad = relative > 0.05;
            pressed = pressed || bad;
            levels.push({ level: lv, scale, totalArea: m.totalArea, relative, pressed: bad, peers: m.peers });
        }
        const rollback = pressed, chosen = rollback ? V12UpgradeFallbackScales : V12UpgradeDefaultScales;
        const recheck = [];
        target.scale.setScalar(1);
        for (let lv = 1; lv <= 3; lv++) {
            target.scale.setScalar(chosen[lv]);
            const m = v12MeasureUpgradeOverlap(target, peers);
            recheck.push({ level: lv, scale: chosen[lv], totalArea: m.totalArea, relative: +(m.totalArea - base.totalArea).toFixed(4), pressed: +(m.totalArea - base.totalArea).toFixed(4) > 0.05, peers: m.peers });
        }
        target.scale.setScalar(1);
        V12UpgradeScaleTables[key] = chosen.slice();
        V12UpgradeOverlapReports[key] = { building: target.name, base: levels[0], levels, rollback, recheck, applied: chosen.slice() };
    }
}
function v12OutlineHull(points) {
    const sorted = points.slice().sort((a, b) => a.x - b.x || a.y - b.y), cross = (a, b, c) => (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x), lower = [], upper = [];
    for (const p of sorted) {
        while (lower.length >= 2 && cross(lower[lower.length - 2], lower[lower.length - 1], p) <= 0)
            lower.pop();
        lower.push(p);
    }
    for (let i = sorted.length - 1; i >= 0; i--) {
        const p = sorted[i];
        while (upper.length >= 2 && cross(upper[upper.length - 2], upper[upper.length - 1], p) <= 0)
            upper.pop();
        upper.push(p);
    }
    lower.pop();
    upper.pop();
    return lower.concat(upper);
}
function v12OutlineExtraRoots(g) {
    const out = [];
    if (g?.name === 'counter_shoumaizhuo' && typeof V12Piles !== 'undefined' && V12Piles?.counterPile)
        out.push(V12Piles.counterPile);
    return out;
}
function v12OutlineEdgeHitsRect(a, b, r) {
    const inside = (p) => p.x >= r.left && p.x <= r.right && p.y >= r.top && p.y <= r.bottom;
    const orient = (p, q, s) => (q.x - p.x) * (s.y - p.y) - (q.y - p.y) * (s.x - p.x);
    const on = (p, q, s) => Math.min(p.x, q.x) - .001 <= s.x && s.x <= Math.max(p.x, q.x) + .001 && Math.min(p.y, q.y) - .001 <= s.y && s.y <= Math.max(p.y, q.y) + .001;
    const cross = (p, q, s, t) => { const a = orient(p, q, s), b = orient(p, q, t), c = orient(s, t, p), d = orient(s, t, q); return (a === 0 && on(p, q, s)) || (b === 0 && on(p, q, t)) || (c === 0 && on(s, t, p)) || (d === 0 && on(s, t, q)) || ((a > 0) !== (b > 0) && ((c > 0) !== (d > 0))); };
    if (inside(a) || inside(b))
        return true;
    const e = [{ x: r.left, y: r.top }, { x: r.right, y: r.top }, { x: r.right, y: r.bottom }, { x: r.left, y: r.bottom }];
    for (let i = 0; i < 4; i++)
        if (cross(a, b, e[i], e[(i + 1) % 4]))
            return true;
    return false;
}
function v12ClipOutlineSegment(a, b, r) {
    const ts = [0, 1], dx = b.x - a.x, dy = b.y - a.y;
    const add = (t) => { if (t > 0 && t < 1 && Number.isFinite(t))
        ts.push(t); };
    if (Math.abs(dx) > 1e-8) {
        add((r.left - a.x) / dx);
        add((r.right - a.x) / dx);
    }
    if (Math.abs(dy) > 1e-8) {
        add((r.top - a.y) / dy);
        add((r.bottom - a.y) / dy);
    }
    ts.sort((x, y) => x - y);
    const out = [];
    const inside = (p) => p.x >= r.left && p.x <= r.right && p.y >= r.top && p.y <= r.bottom;
    for (let i = 0; i < ts.length - 1; i++) {
        const t0 = ts[i], t1 = ts[i + 1], m = (t0 + t1) / 2, p = { x: a.x + dx * m, y: a.y + dy * m };
        if (!inside(p))
            out.push([{ x: a.x + dx * t0, y: a.y + dy * t0 }, { x: a.x + dx * t1, y: a.y + dy * t1 }]);
    }
    return out;
}
function v12MergedOutlineGeometry(g, expand, key) {
    if (!V12Cam || !V12Scene)
        return new THREE.BufferGeometry();
    V12Scene.updateMatrixWorld(true);
    V12Cam.updateMatrixWorld(true);
    const points = [];
    for (const root of [g, ...v12OutlineExtraRoots(g)])
        root.traverse((o) => { if (!o.isMesh || !o.geometry || o.name === 'artShadow' || /^upgradeOutline/.test(o.name || ''))
            return; const a = o.geometry.attributes?.position; if (!a)
            return; for (let i = 0; i < a.count; i++) {
            const p = new THREE.Vector3(a.getX(i), a.getY(i), a.getZ(i)).applyMatrix4(o.matrixWorld).project(V12Cam);
            points.push({ x: p.x, y: p.y, z: p.z });
        } });
    if (points.length < 3)
        return new THREE.BufferGeometry();
    const hull = v12OutlineHull(points);
    if (hull.length < 3)
        return new THREE.BufferGeometry();
    const cx = hull.reduce((s, p) => s + p.x, 0) / hull.length, cy = hull.reduce((s, p) => s + p.y, 0) / hull.length;
    const camH = Math.abs((V12Cam.top ?? 18) - (V12Cam.bottom ?? -18)) || 36, ndcOffset = Math.max(0, expand) * 2 / camH, frontZ = Math.max(-.98, Math.min(.98, Math.min(...hull.map((p) => p.z)) - .001));
    const inv = new THREE.Matrix4().copy(g.matrixWorld).invert(), pos = [];
    let clip = null;
    if (key) {
        const sticker = V12StickerMeshes['u_' + key];
        if (sticker) {
            const pr = v12UpgradePriceRect(sticker), cw = Math.max(1, innerWidth || 540), ch = Math.max(1, innerHeight || 960), pad = key === 'cutter' ? 14 : 8;
            clip = { left: (pr.left - pad) / cw * 2 - 1, right: (pr.right + pad) / cw * 2 - 1, top: 1 - (pr.bottom + pad) / ch * 2, bottom: 1 - (pr.top - pad) / ch * 2 };
        }
    }
    const idx = [];
    const addPair = (p) => { const dx = p.x - cx, dy = p.y - cy, len = Math.hypot(dx, dy) || 1; const inner = new THREE.Vector3(p.x, p.y, frontZ).unproject(V12Cam).applyMatrix4(inv); const outer = new THREE.Vector3(p.x + dx / len * ndcOffset, p.y + dy / len * ndcOffset, frontZ).unproject(V12Cam).applyMatrix4(inv); const n = pos.length / 3; pos.push(inner.x, inner.y, inner.z, outer.x, outer.y, outer.z); return n; };
    for (let i = 0; i < hull.length; i++) {
        const n = (i + 1) % hull.length, parts = clip ? v12ClipOutlineSegment(hull[i], hull[n], clip) : [[hull[i], hull[n]]];
        for (const part of parts) {
            const a = addPair(part[0]), b = addPair(part[1]);
            idx.push(a, b, a + 1, b, b + 1, a + 1);
        }
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    geo.setIndex(idx);
    geo.computeVertexNormals();
    return geo;
}
function v12EnsureUpgradeOutline(key, g) {
    if (!g)
        return null;
    let h = V12UpgradeOutlines[key];
    if (!h) {
        h = new THREE.Group();
        h.name = 'upgradeOutline_' + key;
        h.renderOrder = 35;
        h.matrixAutoUpdate = false;
        V12Scene.add(h);
        V12UpgradeOutlines[key] = h;
        const makeShell = (role, expand, opacity, blend) => {
            const mat = new THREE.ShaderMaterial({
                uniforms: { uColor: { value: new THREE.Color(0xffc83d) }, uOpacity: { value: opacity }, uExpand: { value: expand } },
                vertexShader: 'uniform float uExpand; varying vec3 vNormal; void main(){vNormal=normal; vec3 p=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.0);}',
                fragmentShader: 'uniform vec3 uColor; uniform float uOpacity; void main(){gl_FragColor=vec4(uColor,uOpacity);}',
                side: THREE.BackSide, transparent: true, depthTest: true, depthWrite: false, blending: blend || THREE.NormalBlending, toneMapped: false
            });
            const shell = new THREE.Mesh(new THREE.BufferGeometry(), mat);
            shell.name = 'upgradeOutlineShell_' + role;
            shell.renderOrder = role === 'glow' ? 24 : 25;
            shell.matrixAutoUpdate = false;
            shell.frustumCulled = false;
            shell.userData = { role, baseExpand: expand, baseOpacity: opacity };
            h.add(shell);
            return shell;
        };
        makeShell('primary', V12UpgradeOutlineParams.lv2.expand, .92);
        makeShell('glow', V12UpgradeOutlineParams.glow.expand, .18, THREE.AdditiveBlending);
    }
    const level = Math.max(0, Number(g.userData.upgradeLevel) || 0);
    V12Scene.updateMatrixWorld(true);
    h.matrix.copy(g.matrixWorld);
    h.matrixWorldNeedsUpdate = true;
    const sourceSig = v12OutlineExtraRoots(g).map((o) => o.uuid + ':' + (o.userData?.n ?? '') + ':' + o.children.map((c) => c.uuid).join(',')).join('|');
    const targetPrimary = level >= 3 ? V12UpgradeOutlineParams.lv3.expand : V12UpgradeOutlineParams.lv2.expand, targetGlow = V12UpgradeOutlineParams.glow.expand;
    h.traverse((o) => {
        if (!o.userData?.role)
            return;
        const isGlow = o.userData.role === 'glow', active = isGlow ? level >= 3 : level >= 2;
        o.visible = active;
        const expand = isGlow ? targetGlow : targetPrimary;
        const opacity = isGlow ? .18 : .92;
        if (V12Cam && (Number(o.userData.geometryExpand) !== expand || o.userData.geometrySources !== sourceSig)) {
            const next = v12MergedOutlineGeometry(g, expand, key);
            o.geometry.dispose();
            o.geometry = next;
            o.userData.geometryExpand = expand;
            o.userData.geometrySources = sourceSig;
        }
        if (o.material?.uniforms) {
            o.material.uniforms.uExpand.value = expand;
            o.material.uniforms.uOpacity.value = opacity;
            o.material.uniforms.uColor.value.setHex(level >= 3 ? 0xffd451 : 0xffc83d);
        }
    });
    h.visible = level >= 2;
    h.userData.level = level;
    h.userData.params = level >= 3 ? V12UpgradeOutlineParams.lv3 : level >= 2 ? V12UpgradeOutlineParams.lv2 : V12UpgradeOutlineParams.lv1;
    return h;
}
function v12UpgradeOutlineVisible(key) { return !!V12UpgradeOutlines[key]?.visible; }
function v12UpgradeOutlineSnapshot() { return JSON.parse(JSON.stringify(V12UpgradeOutlineParams)); }
function v12UpgradeIconSnapshot() { return { ...JSON.parse(JSON.stringify(V12UpgradeIconParams)), knife: { padStroke: V12PadKnifeStroke, padColor: V12PadKnifeColor, fxStroke: V12FxKnifeStroke, fxColor: V12FxKnifeColor } }; }
function v12OutlineStats(key) {
    const group = V12UpgradeOutlines[key], cfg = V12Cfg?.stickers?.['u_' + key], building = cfg && V12Scene?.getObjectByName(cfg.building), empty = { outlinePx: 0, interiorPx: 0, interiorFrac: 0, goldPx: 0, buildingMaskPx: 0, expand: { primary: 0, glow: 0 } };
    if (!group || !building || !V12Renderer || !V12Cam)
        return empty;
    const extras = v12OutlineExtraRoots(building);
    const w = V12Renderer.domElement.width, h = V12Renderer.domElement.height, target = new THREE.WebGLRenderTarget(w, h, { depthBuffer: true, stencilBuffer: false }), prev = V12Renderer.getRenderTarget?.() || null, og = group.visible, ob = building.visible;
    const oe = extras.map((o) => o.visible), setExtras = (v) => extras.forEach((o) => { o.visible = v; });
    const grab = () => { V12Renderer.setRenderTarget(target); V12Renderer.clear(); V12Renderer.render(V12Scene, V12Cam); const p = new Uint8Array(w * h * 4); V12Renderer.readRenderTargetPixels(target, 0, 0, w, h, p); return p; };
    const px = (p, x, y) => { const i = ((h - 1 - y) * w + x) * 4; return [p[i], p[i + 1], p[i + 2]]; };
    try {
        group.visible = true;
        building.visible = true;
        setExtras(true);
        const C = grab();
        group.visible = false;
        const A = grab();
        building.visible = false;
        setExtras(false);
        const B = grab();
        V12Scene.updateMatrixWorld(true);
        const b = new THREE.Box3().setFromObject(building);
        for (const o of extras)
            b.union(new THREE.Box3().setFromObject(o));
        const pts = [];
        for (const x of [b.min.x, b.max.x])
            for (const y of [b.min.y, b.max.y])
                for (const z of [b.min.z, b.max.z]) {
                    const q = new THREE.Vector3(x, y, z).project(V12Cam);
                    pts.push({ x: (q.x * .5 + .5) * w, y: (-q.y * .5 + .5) * h });
                }
        const x0 = Math.max(0, Math.floor(Math.min(...pts.map(p => p.x)) - 25)), y0 = Math.max(0, Math.floor(Math.min(...pts.map(p => p.y)) - 25)), x1 = Math.min(w - 1, Math.ceil(Math.max(...pts.map(p => p.x)) + 25)), y1 = Math.min(h - 1, Math.ceil(Math.max(...pts.map(p => p.y)) + 25));
        const mask = new Uint8Array(w * h), outline = new Uint8Array(w * h);
        let buildingMaskPx = 0, outlinePx = 0, interiorPx = 0, goldPx = 0;
        for (let y = y0; y <= y1; y++)
            for (let x = x0; x <= x1; x++) {
                const i = y * w + x, c = px(C, x, y), a = px(A, x, y), bb = px(B, x, y), md = Math.abs(a[0] - bb[0]) + Math.abs(a[1] - bb[1]) + Math.abs(a[2] - bb[2]), od = Math.abs(c[0] - a[0]) + Math.abs(c[1] - a[1]) + Math.abs(c[2] - a[2]);
                if (md > 24) {
                    mask[i] = 1;
                    buildingMaskPx++;
                }
                if (od > 30) {
                    outline[i] = 1;
                    outlinePx++;
                    if (c[0] > 120 && c[1] > 75 && c[2] < 150)
                        goldPx++;
                }
            }
        for (let y = y0 + 3; y <= y1 - 3; y++)
            for (let x = x0 + 3; x <= x1 - 3; x++) {
                const i = y * w + x;
                if (!outline[i])
                    continue;
                let inside = true;
                for (let dy = -3; dy <= 3 && inside; dy++)
                    for (let dx = -3; dx <= 3; dx++)
                        if (!mask[(y + dy) * w + x + dx]) {
                            inside = false;
                            break;
                        }
                if (inside)
                    interiorPx++;
            }
        // Audit-only estimates for visible line width and silhouette coverage.
        let perimeterPx = 0, coveredPerimeterPx = 0;
        const boundary = new Uint8Array(w * h), silhouette = [];
        for (let y = y0; y <= y1; y++)
            for (let x = x0; x <= x1; x++)
                if (mask[y * w + x])
                    silhouette.push({ x, y });
        const hull = v12OutlineHull(silhouette), markLine = (a, b) => { const n = Math.max(Math.abs(b.x - a.x), Math.abs(b.y - a.y)); for (let s = 0; s <= n; s++) {
            const x = Math.round(a.x + (b.x - a.x) * (n ? s / n : 0)), y = Math.round(a.y + (b.y - a.y) * (n ? s / n : 0));
            if (x >= x0 && x <= x1 && y >= y0 && y <= y1)
                boundary[y * w + x] = 1;
        } };
        for (let i = 0; i < hull.length; i++)
            markLine(hull[i], hull[(i + 1) % hull.length]);
        for (let y = y0; y <= y1; y++)
            for (let x = x0; x <= x1; x++)
                if (boundary[y * w + x])
                    perimeterPx++;
        for (let y = y0; y <= y1; y++)
            for (let x = x0; x <= x1; x++) {
                const i = y * w + x;
                if (!boundary[i])
                    continue;
                let hit = false;
                for (let dy = -4; dy <= 4 && !hit; dy++)
                    for (let dx = -4; dx <= 4; dx++) {
                        const xx = x + dx, yy = y + dy;
                        if (xx >= x0 && xx <= x1 && yy >= y0 && yy <= y1 && outline[yy * w + xx]) {
                            hit = true;
                            break;
                        }
                    }
                if (hit)
                    coveredPerimeterPx++;
            }
        const lv = Math.max(0, Number(building.userData?.upgradeLevel) || 0), p = V12UpgradeOutlineParams, perimeterCoverage = perimeterPx ? coveredPerimeterPx / perimeterPx : 0;
        return { outlinePx, interiorPx, interiorFrac: outlinePx ? +(interiorPx / outlinePx).toFixed(6) : 0, goldPx, buildingMaskPx, perimeterPx, coveredPerimeterPx, perimeterCoverage: +perimeterCoverage.toFixed(6), avgWidthPx: coveredPerimeterPx ? +(outlinePx / coveredPerimeterPx).toFixed(3) : 0, goldFrac: outlinePx ? +(goldPx / outlinePx).toFixed(6) : 0, expand: { primary: lv >= 3 ? p.lv3.expand : lv >= 2 ? p.lv2.expand : 0, glow: lv >= 3 ? p.glow.expand : 0 } };
    }
    finally {
        group.visible = og;
        building.visible = ob;
        extras.forEach((o, i) => { o.visible = oe[i]; });
        V12Renderer.setRenderTarget(prev);
        target.dispose();
        V12Renderer.render(V12Scene, V12Cam);
    }
}
function v12ScreenRect(points) { const xs = points.map((p) => p.x), ys = points.map((p) => p.y); const left = Math.min(...xs), top = Math.min(...ys), right = Math.max(...xs), bottom = Math.max(...ys); return { x: +left.toFixed(2), y: +top.toFixed(2), width: +(right - left).toFixed(2), height: +(bottom - top).toFixed(2), left: +left.toFixed(2), top: +top.toFixed(2), right: +right.toFixed(2), bottom: +bottom.toFixed(2) }; }
function v12UpgradePriceRect(m) { const S = 256, side = m?.geometry?.parameters?.width || 2.8, corners = []; for (const [cx, cy] of [[88, 150], [250, 150], [250, 250], [88, 250]]) {
    const p = new THREE.Vector3((cx / S - .5) * side, (.5 - cy / S) * side, 0).applyMatrix4(m.matrixWorld);
    corners.push(v12WorldToScreen(p));
} return v12ScreenRect(corners); }
function v12LabelOverlap() { const out = []; for (const id of V12UpgradeIds) {
    const key = v12UpgradeKey(id), level = Number(V12Upgrades.levels[key] || 0), el = V12UpgradeLabels[id], m = V12StickerMeshes[id], br = el?.getBoundingClientRect?.();
    const badgeRect = br ? { x: +br.left.toFixed(2), y: +br.top.toFixed(2), width: +br.width.toFixed(2), height: +br.height.toFixed(2), left: +br.left.toFixed(2), top: +br.top.toFixed(2), right: +br.right.toFixed(2), bottom: +br.bottom.toFixed(2) } : { x: 0, y: 0, width: 0, height: 0, left: 0, top: 0, right: 0, bottom: 0 };
    const priceRect = m ? v12UpgradePriceRect(m) : { x: 0, y: 0, width: 0, height: 0, left: 0, top: 0, right: 0, bottom: 0 };
    const overlap = !!(badgeRect.right > priceRect.left && badgeRect.left < priceRect.right && badgeRect.bottom > priceRect.top && badgeRect.top < priceRect.bottom);
    out.push({ id, level, badgeRect, priceRect, overlap });
} return out; }
function v12UpgradeOverlapReport() { return JSON.parse(JSON.stringify(V12UpgradeOverlapReports)); }
function v12FxTexture(kind) { if (V12UpgradeFxTextures[kind])
    return V12UpgradeFxTextures[kind]; const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'); x.clearRect(0, 0, 128, 128); x.strokeStyle = '#4cff6a'; x.fillStyle = '#4cff6a'; x.lineWidth = 11; x.lineCap = 'round'; x.lineJoin = 'round'; if (kind === 'arrow') {
    x.beginPath();
    x.moveTo(64, 103);
    x.lineTo(64, 24);
    x.stroke();
    x.beginPath();
    x.moveTo(38, 49);
    x.lineTo(64, 22);
    x.lineTo(90, 49);
    x.stroke();
}
else if (kind === 'knife') {
    x.save();
    x.translate(64, 64);
    x.scale(.92, .92);
    x.strokeStyle = V12FxKnifeColor;
    x.lineWidth = V12FxKnifeStroke;
    x.lineCap = 'round';
    x.lineJoin = 'round';
    v12KnifePath(x);
    x.restore();
}
else {
    x.strokeStyle = '#26364a';
    x.lineWidth = 9;
    x.fillStyle = kind === 'flame' ? '#ffae38' : '#ffcf4a';
    if (kind === 'flame') {
        x.beginPath();
        x.moveTo(64, 110);
        x.bezierCurveTo(18, 88, 31, 49, 57, 35);
        x.bezierCurveTo(58, 18, 70, 11, 75, 7);
        x.bezierCurveTo(78, 35, 103, 50, 91, 81);
        x.bezierCurveTo(84, 101, 74, 108, 64, 110);
        x.fill();
    }
    else {
        x.beginPath();
        x.arc(64, 64, 38, 0, Math.PI * 2);
        x.fill();
        x.fillStyle = 'rgba(255,255,255,.85)';
        x.beginPath();
        x.arc(50, 48, 10, 0, Math.PI * 2);
        x.fill();
        x.strokeStyle = '#8b6010';
        x.lineWidth = 6;
        x.beginPath();
        x.arc(64, 64, 24, 0, Math.PI * 2);
        x.stroke();
    }
} const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; V12UpgradeFxTextures[kind] = t; return t; }
function v12DisposeUpgradeFlash(fx) { for (const m of fx.flashMeshes || []) {
    if (m.parent)
        m.removeFromParent();
    if (m.material) {
        m.material.dispose();
    }
} fx.flashMeshes = []; }
function v12StartUpgradeFx(key, level) { const g = V12Scene?.getObjectByName(V12Cfg.stickers['u_' + key]?.building); if (!g)
    return; const kind = key === 'cutter' ? 'knife' : key === 'grill' ? 'flame' : 'coin'; const root = new THREE.Group(); root.name = 'upgradeFx_' + key; root.position.set(g.position.x, .25, g.position.z); root.renderOrder = 1000; V12Scene.add(root); const originals = []; g.traverse((o) => { if (o.isMesh && o.geometry && o.parent && o.name !== 'artShadow')
    originals.push(o); }); const flashMeshes = []; for (const o of originals) { /* Keep the source mesh and its shared material untouched. */
    const wm = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 1, depthTest: false, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, toneMapped: false });
    const flash = new THREE.Mesh(o.geometry, wm);
    flash.position.copy(o.position);
    flash.quaternion.copy(o.quaternion);
    flash.scale.copy(o.scale);
    flash.renderOrder = 1000;
    flash.frustumCulled = false;
    flash.userData.upgradeFlash = true;
    o.parent.add(flash);
    flashMeshes.push(flash);
} const icon = new THREE.Sprite(new THREE.SpriteMaterial({ map: v12FxTexture(kind), transparent: true, depthTest: false, depthWrite: false })); icon.position.set(0, 4.0, 0); icon.scale.setScalar(V12UpgradeIconParams.fx[kind] || 1.1); icon.renderOrder = 1000; icon.frustumCulled = false; root.add(icon); const arrows = []; for (let i = 0; i < 8; i++) {
    const a = new THREE.Sprite(new THREE.SpriteMaterial({ map: v12FxTexture('arrow'), transparent: true, depthTest: false, depthWrite: false, color: i % 2 ? 0xffd24a : 0x4cff6a }));
    const col = i % 4, row = Math.floor(i / 4);
    a.position.set((col - 1.5) * .48, .28 + row * .76, ((i % 3) - 1) * .32);
    a.scale.setScalar(.72);
    a.renderOrder = 1000;
    a.frustumCulled = false;
    root.add(a);
    arrows.push(a);
} const fx = { key, level, t: V12WorldTime, age: 0, flash: true, arrows: arrows.length, icon, root, flashMeshes }; V12UpgradeFx.push(fx); V12UpgradeFxHistory.push({ key, level, t: V12WorldTime, flash: true, arrows: arrows.length, icon: kind }); if (V12UpgradeFxHistory.length > 32)
    V12UpgradeFxHistory.shift(); }
function v12UpdateUpgradeFx(dt) { for (let i = V12UpgradeFx.length - 1; i >= 0; i--) {
    const fx = V12UpgradeFx[i];
    fx.age += dt;
    const q = Math.min(1, fx.age / .55);
    if (fx.flash && fx.age > .18) {
        fx.flash = false;
        v12DisposeUpgradeFlash(fx);
    }
    fx.root.position.y += dt * 1.15;
    fx.root.children.forEach((o) => { if (o.material)
        o.material.opacity = 1 - q; });
    if (q >= 1) {
        v12DisposeUpgradeFlash(fx);
        fx.root.removeFromParent();
        V12UpgradeFx.splice(i, 1);
    }
} }
function v12UpgradeFxSnapshot() { return { active: V12UpgradeFx.length, history: V12UpgradeFxHistory.map((x) => ({ ...x })) }; }
