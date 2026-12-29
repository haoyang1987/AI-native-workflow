"use strict";
// K2_003P01 v1.2.9 美术层（2026-10-22 UTC+8, Web/box）：只做视觉。玩法/坐标/时长/状态一律只读，不写。
// 地面(A) 光影(B) 熊(C) 围栏(D) 地贴(E) 投料动效(F) 设施(G) 肉(H) 人物(I)。粒子一律用 THREE.Sprite（非 Mesh，不进自测的台面堆计数）。
const ART = { t: 0, blob: null, shadowMats: {}, shadowGeo: null, sprites: [], spritePool: [], tex: {}, squash: [], zoneT: {}, heroDecor: null, lastCust: new Map(), smokeAcc: 0, grillGlow: null, grillMouth: null, grillFlash: 0 };
function artRng(seed) { let s = (seed >>> 0) || 1; return () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; }; }
function artCanvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function artTex(cv, rep) { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; if (rep) {
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(rep[0], rep[1]);
} return t; }
function artLam(color, opt) { return new THREE.MeshLambertMaterial(Object.assign({ color }, opt || {})); }
// ---------- B: 接地阴影片 ----------
function artBlobTex() { if (ART.blob)
    return ART.blob; const c = artCanvas(128, 128), x = c.getContext('2d'); const g = x.createRadialGradient(64, 64, 2, 64, 64, 63); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.45, 'rgba(255,255,255,.7)'); g.addColorStop(.8, 'rgba(255,255,255,.18)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); ART.blob = artTex(c); return ART.blob; }
function artShadowMat(op) { const k = op.toFixed(2); if (!ART.shadowMats[k])
    ART.shadowMats[k] = new THREE.MeshBasicMaterial({ map: artBlobTex(), color: 0x24365a, transparent: true, opacity: op, depthWrite: false }); return ART.shadowMats[k]; }
function artShadow(parent, sx, sz, op = .34, ox = 0, oz = 0) {
    if (!ART.shadowGeo) {
        ART.shadowGeo = new THREE.PlaneGeometry(1, 1);
        ART.shadowGeo.rotateX(-Math.PI / 2);
    }
    const m = new THREE.Mesh(ART.shadowGeo, artShadowMat(op));
    m.name = 'artShadow';
    m.scale.set(sx, 1, sz);
    m.position.set(ox, .035, oz);
    m.renderOrder = -1;
    parent.add(m);
    return m;
}
// ---------- 小工具：把若干部件合成一个顶点色网格（熊、人物用，省 draw call） ----------
function artMerge(parts) {
    let n = 0, ni = 0;
    const gs = [];
    for (const p of parts) {
        const g = p.geo.clone();
        g.applyMatrix4(p.m);
        if (!g.index) {
            const ix = [];
            for (let i = 0; i < g.attributes.position.count; i++)
                ix.push(i);
            g.setIndex(ix);
        }
        gs.push(g);
        n += g.attributes.position.count;
        ni += g.index.count;
    }
    const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), col = new Float32Array(n * 3), idx = new Uint32Array(ni);
    let o = 0, oi = 0;
    const c = new THREE.Color(), lo = new THREE.Color();
    gs.forEach((g, i) => {
        const p = parts[i];
        c.setHex(p.color);
        lo.setHex(p.low ?? p.color);
        const P = g.attributes.position, N = g.attributes.normal;
        const y0 = p.y0 ?? 0, y1 = p.y1 ?? 3;
        for (let k = 0; k < P.count; k++) {
            pos[(o + k) * 3] = P.getX(k);
            pos[(o + k) * 3 + 1] = P.getY(k);
            pos[(o + k) * 3 + 2] = P.getZ(k);
            nor[(o + k) * 3] = N.getX(k);
            nor[(o + k) * 3 + 1] = N.getY(k);
            nor[(o + k) * 3 + 2] = N.getZ(k);
            const t = Math.max(0, Math.min(1, (P.getY(k) - y0) / (y1 - y0)));
            col[(o + k) * 3] = lo.r + (c.r - lo.r) * t;
            col[(o + k) * 3 + 1] = lo.g + (c.g - lo.g) * t;
            col[(o + k) * 3 + 2] = lo.b + (c.b - lo.b) * t;
        }
        const I = g.index;
        for (let k = 0; k < I.count; k++)
            idx[oi + k] = I.getX(k) + o;
        o += P.count;
        oi += I.count;
        g.dispose();
    });
    const out = new THREE.BufferGeometry();
    out.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    out.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
    out.setAttribute('color', new THREE.BufferAttribute(col, 3));
    out.setIndex(new THREE.BufferAttribute(idx, 1));
    out.computeBoundingSphere();
    return out;
}
function artM(pos, scale, rot) { const m = new THREE.Matrix4(); const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(rot?.[0] || 0, rot?.[1] || 0, rot?.[2] || 0)); m.compose(new THREE.Vector3(pos[0], pos[1], pos[2]), q, new THREE.Vector3(scale?.[0] ?? 1, scale?.[1] ?? 1, scale?.[2] ?? 1)); return m; }
const ART_SPH = {};
function artSph(seg) { if (!ART_SPH[seg])
    ART_SPH[seg] = new THREE.SphereGeometry(1, seg, Math.max(6, Math.round(seg * .7))); return ART_SPH[seg]; }
// ---------- C: 白熊（头、两耳、口鼻、黑鼻、黑眼、四腿、短尾；顶白底冷灰；相邻深浅交错；巨熊深色口鼻+伤疤） ----------
const ART_BEARGEO = {};
function artBearGeo(kind) {
    if (ART_BEARGEO[kind])
        return ART_BEARGEO[kind];
    const giant = kind === 'giant';
    const W = kind === 'alt' ? 0xedf2f8 : 0xffffff, LOW = kind === 'alt' ? 0xa9b8cc : 0xb8c6d8;
    const S = artSph(7), s = artSph(5), t4 = artSph(4);
    const P = [];
    const add = (geo, color, pos, sc, rot, shade = true) => P.push({ geo, color, low: shade ? LOW : color, y0: .1, y1: 3.2, m: artM(pos, sc, rot) });
    add(S, W, [.35, 1.85, 0], [2.05, 1.3, 1.42]); // 身体
    add(S, W, [-.85, 2.25, 0], [1.15, 1.05, 1.12]); // 肩峰
    add(S, W, [-2.0, 2.5, 0], [.92, .84, .86]); // 头
    add(s, giant ? 0x4a4f59 : 0xe2e8ef, [-2.78, 2.24, 0], [.6, .42, .46], null, false); // 口鼻（巨熊深色）
    add(t4, 0x16191e, [-3.33, 2.36, 0], [.2, .16, .24], null, false); // 鼻头
    add(new THREE.BoxGeometry(.08, .06, .42), 0x2a2e35, [-3.04, 1.98, 0], null, null, false); // 嘴线
    for (const z of [-.4, .4]) {
        add(t4, 0x101318, [-2.6, 2.78, z], [.12, .13, .12], null, false);
    }
    for (const z of [-.58, .58]) {
        add(s, W, [-1.78, 3.22, z], [.3, .3, .18]);
        add(t4, 0xb7c2cf, [-1.86, 3.22, z * 1.02], [.17, .18, .08], null, false);
    } // 耳+耳内
    for (const [x, z] of [[-1.15, -.72], [-1.15, .72], [1.35, -.72], [1.35, .72]]) {
        add(new THREE.CylinderGeometry(.43, .38, 1.25, 5, 1, false), W, [x, .66, z]);
    }
    add(t4, W, [2.4, 2.05, 0], [.32, .3, .3]); // 短尾
    if (giant) {
        add(new THREE.BoxGeometry(.09, .85, .12), 0x6d2a2a, [-2.25, 2.72, -.36], null, [0, 0, .55], false);
        add(new THREE.BoxGeometry(.06, .3, .1), 0x6d2a2a, [-2.22, 2.62, -.36], null, [0, 0, -.6], false); // 伤疤
        for (const z of [-.32, .32])
            add(new THREE.BoxGeometry(.08, .06, .34), 0x1a1c20, [-2.55, 2.98, z], null, [z > 0 ? -.35 : .35, 0, .3], false); // 怒眉
        add(new THREE.TorusGeometry(1.2, .16, 8, 24), 0x8b5a2b, [-.9, 2.2, 0], [1, 1, 1], [0, Math.PI / 2, 0], false); // 颈圈（深色皮带）
    }
    ART_BEARGEO[kind] = artMerge(P);
    return ART_BEARGEO[kind];
}
let ART_BEARMAT = null;
function artBuildBear(g, index) {
    if (!ART_BEARMAT)
        ART_BEARMAT = new THREE.MeshLambertMaterial({ vertexColors: true });
    const kind = index === 999 ? 'giant' : (index % 2 ? 'alt' : 'w');
    const body = new THREE.Mesh(artBearGeo(kind), ART_BEARMAT);
    body.name = 'bearBody';
    body.scale.setScalar(index === 999 ? 1 : .88);
    g.add(body);
    artShadow(g, index === 999 ? 6.4 : 5.4, index === 999 ? 3.6 : 3.3, index === 999 ? .3 : .36);
    return body;
}
// ---------- H: 腿肉（主色 0xc9402f 仅 1 个网格；高光/暗部别的色值；骨头圆白） ----------
const ART_MEAT = {};
function artMeatParts() {
    if (ART_MEAT.ok)
        return ART_MEAT;
    ART_MEAT.ok = true;
    ART_MEAT.meatGeo = artSph(12);
    ART_MEAT.hiGeo = artSph(10);
    ART_MEAT.boneGeo = new THREE.CylinderGeometry(.12, .12, 1.5, 8);
    ART_MEAT.knobGeo = artSph(8);
    ART_MEAT.meat = artLam(0xc9402f);
    ART_MEAT.hi = artLam(0xe2674f);
    ART_MEAT.dark = artLam(0xa23424);
    ART_MEAT.bone = artLam(0xfbf6ee);
    return ART_MEAT;
}
function artLeg(g) {
    const M = artMeatParts();
    const meat = new THREE.Mesh(M.meatGeo, M.meat);
    meat.name = 'legMeat';
    meat.position.set(0, .72, 0);
    meat.scale.set(.56, .68, .52);
    g.add(meat);
    const dk = new THREE.Mesh(M.meatGeo, M.dark);
    dk.position.set(.05, .5, 0);
    dk.scale.set(.5, .36, .48);
    g.add(dk);
    const hi = new THREE.Mesh(M.hiGeo, M.hi);
    hi.position.set(.24, .98, -.12);
    hi.scale.set(.24, .2, .22);
    g.add(hi);
    const bone = new THREE.Mesh(M.boneGeo, M.bone);
    bone.position.set(0, .55, 0);
    bone.rotation.set(Math.PI / 2, .15, 0);
    g.add(bone);
    for (const z of [-.74, .74])
        for (const dx of [-.09, .09]) {
            const k = new THREE.Mesh(M.knobGeo, M.bone);
            k.position.set(dx, .55, z);
            k.scale.setScalar(.17);
            g.add(k);
        }
}
// ---------- A: 地面 ----------
function artGround() {
    const F = V12Cfg.fence;
    // v1.2.9 A：一张不透明地面图（雪地 + 圈内暖土 + 雪路，一层绘制，headless 性能）；外圈纯色雪地盒
    const snow = v12Box('snow', 0xffffff, [163, .2, 130], [5, -.12, -4], 0, new THREE.MeshBasicMaterial({ color: 0xeef3fa }));
    const X0 = -32, X1 = 64, Z0 = -30, Z1 = 30, S = 11;
    const W = Math.round((X1 - X0) * S), H = Math.round((Z1 - Z0) * S);
    const c = artCanvas(W, H), x = c.getContext('2d');
    const px = (v) => (v - X0) * S, pz = (v) => (v - Z0) * S;
    const r = artRng(7);
    // 雪：冷白底 + 低频冷蓝/亮白斑 + 细雪点
    x.fillStyle = '#eef3fa';
    x.fillRect(0, 0, W, H);
    for (let i = 0; i < 260; i++) {
        const cx = r() * W, cy = r() * H, rad = (1.5 + r() * 5) * S;
        const g = x.createRadialGradient(cx, cy, 0, cx, cy, rad);
        const cool = r() < .55;
        g.addColorStop(0, cool ? 'rgba(200,216,238,.45)' : 'rgba(255,255,255,.8)');
        g.addColorStop(1, 'rgba(255,255,255,0)');
        x.fillStyle = g;
        x.fillRect(cx - rad, cy - rad, rad * 2, rad * 2);
    }
    for (let i = 0; i < 9000; i++) {
        x.fillStyle = r() < .5 ? 'rgba(176,196,226,.28)' : 'rgba(255,255,255,.95)';
        x.fillRect(r() * W, r() * H, 1.3, 1.3);
    }
    // 圈内暖土：yard ∪ shopGround，圆角 + 羽化边，2–3 色阶低频斑块
    const yg = F.yardGround_nitudi, sg = F.shopGround_tudi;
    const m = artCanvas(W, H), mx = m.getContext('2d');
    const rr = (ctx, b, rad) => { ctx.beginPath(); ctx.roundRect(px(b[0]), pz(b[1]), (b[2] - b[0]) * S, (b[3] - b[1]) * S, rad * S); ctx.fill(); };
    mx.filter = 'blur(6px)';
    mx.fillStyle = '#fff';
    rr(mx, yg, 2.2);
    rr(mx, sg, 2.6);
    mx.filter = 'none';
    mx.globalCompositeOperation = 'source-in';
    mx.fillStyle = 'rgb(250,156,110)';
    mx.fillRect(0, 0, W, H);
    mx.globalCompositeOperation = 'source-atop';
    const r2 = artRng(11);
    for (let i = 0; i < 150; i++) {
        const cx = px(yg[0] - 1 + r2() * (sg[2] - yg[0] + 2)), cy = pz(sg[1] - 1 + r2() * (sg[3] - sg[1] + 2)), rad = (1.8 + r2() * 4.5) * S;
        const tone = r2();
        const g = mx.createRadialGradient(cx, cy, 0, cx, cy, rad);
        g.addColorStop(0, tone < .45 ? 'rgba(205,124,90,.5)' : tone < .85 ? 'rgba(255,172,128,.55)' : 'rgba(226,142,104,.45)');
        g.addColorStop(1, 'rgba(250,156,110,0)');
        mx.fillStyle = g;
        mx.fillRect(cx - rad, cy - rad, rad * 2, rad * 2);
    }
    for (let i = 0; i < 7000; i++) {
        mx.fillStyle = r2() < .5 ? 'rgba(160,84,52,.18)' : 'rgba(255,214,182,.25)';
        const d = .8 + r2() * 1.6;
        mx.fillRect(px(yg[0] + r2() * (sg[2] - yg[0])), pz(sg[1] + r2() * (sg[3] - sg[1])), d, d);
    }
    for (let i = 0; i < 90; i++) {
        mx.fillStyle = 'rgba(168,104,72,.4)';
        mx.beginPath();
        mx.ellipse(px(yg[0] + r2() * (sg[2] - yg[0])), pz(sg[1] + r2() * (sg[3] - sg[1])), 1.2 + r2() * 2, 1 + r2() * 1.4, r2() * 3, 0, Math.PI * 2);
        mx.fill();
    }
    // 土地边缘一圈淡淡的雪沿（白偏冷）
    x.drawImage(m, 0, 0);
    // 雪路（替换原 road 硬边灰矩形）：与雪地同色系，羽化边，浅脚印
    const rd = F.road_lu1;
    const q = artCanvas(W, H), qx = q.getContext('2d');
    qx.filter = 'blur(9px)';
    qx.fillStyle = '#fff';
    qx.beginPath();
    qx.roundRect(px(rd[0]), pz(rd[1]), (rd[2] - rd[0] + 6) * S, (rd[3] - rd[1]) * S, 2.4 * S);
    qx.fill();
    qx.filter = 'none';
    qx.globalCompositeOperation = 'source-in';
    qx.fillStyle = '#f1f6fc';
    qx.fillRect(0, 0, W, H);
    qx.globalCompositeOperation = 'source-atop';
    const r3 = artRng(5);
    for (let i = 0; i < 220; i++) {
        qx.fillStyle = 'rgba(176,196,224,.4)';
        qx.beginPath();
        qx.ellipse(px(rd[0] + r3() * (rd[2] - rd[0] + 6)), pz(4.1 + (r3() - .5) * 1.4), 2, 1.3, 0, 0, Math.PI * 2);
        qx.fill();
    }
    for (let i = 0; i < 3000; i++) {
        qx.fillStyle = r3() < .5 ? 'rgba(176,196,226,.25)' : 'rgba(255,255,255,.9)';
        qx.fillRect(r3() * W, r3() * H, 1.3, 1.3);
    }
    x.drawImage(q, 0, 0);
    const geo = new THREE.PlaneGeometry(X1 - X0, Z1 - Z0);
    geo.rotateX(-Math.PI / 2);
    const tex = artTex(c);
    tex.minFilter = THREE.LinearFilter;
    tex.generateMipmaps = false;
    const ground = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex }));
    ground.name = 'yard';
    ground.position.set((X0 + X1) / 2, .004, (Z0 + Z1) / 2);
    V12Scene.add(ground);
    return snow;
}
// ---------- B: 光 ----------
function artLights() {
    V12Scene.background = new THREE.Color(0xe6eff9);
    V12Scene.add(new THREE.HemisphereLight(0xeef4ff, 0x8a98b4, 1.35));
    const sun = new THREE.DirectionalLight(0xfff0d8, 1.55);
    sun.position.set(-18, 40, 16);
    V12Scene.add(sun);
    V12Scene.add(sun.target);
    V12Scene.add(new THREE.AmbientLight(0xa9bddb, .18));
}
// ---------- D: 木栅栏（立柱+两道横杆，柱头压雪；沿原 RT 线段连续画；删孤立柱/厚板） ----------
// v1.2.10 D：RT 角度换算修正（仅显示层）。CONFIG 角度 a 对应的实际走线方向为 (-cos a, sin a)，即 rotation.y=(a-90)°；
// 旧换算 -a 会让沿 z 走的段横过来变成“孤桩+细杆”，斜段错开 30° 交叉。碰撞不读此处。
function artFenceTh(a) { return (a - 90) * Math.PI / 180; }
function artFence() {
    const F = V12Cfg.fence, L = F.segmentStraight[2];
    const segs = [];
    for (const key of ['yardInner_zhalan1G', 'outer_zhalan3g_huntZone', 'outer_zhalan3g_shopZone'])
        for (const p of F[key])
            segs.push({ x: p[0], z: p[1], th: artFenceTh(p[2]), len: L });
    const post = [], rail = [], cap = [], shadow = [], plank = [];
    const seg = (s) => {
        const dz = Math.cos(s.th), dx = Math.sin(s.th);
        const ends = [[s.x - dx * s.len / 2, s.z - dz * s.len / 2], [s.x + dx * s.len / 2, s.z + dz * s.len / 2]];
        const rot = [0, s.th, 0];
        for (const y of [.62, 1.18])
            rail.push(artM([s.x, y, s.z], [1, 1, s.len], rot));
        for (const t of [-.5, 0]) {
            const px = s.x + dx * s.len * t, pz = s.z + dz * s.len * t;
            post.push(artM([px, .78, pz], [1, 1, 1], rot));
            cap.push(artM([px, 1.62, pz], [1, 1, 1], rot));
        }
        shadow.push(artM([s.x + .35, .03, s.z - .25], [1.1, 1, s.len + .3], rot));
        return ends;
    };
    segs.forEach(seg);
    // 大柱子：只保留在栅栏线上的（离任一段 ≤1.3），其余视为散落柱删除
    const dSeg = (px, pz, s) => { const dx = Math.sin(s.th), dz = Math.cos(s.th); const t = Math.max(-s.len / 2, Math.min(s.len / 2, (px - s.x) * dx + (pz - s.z) * dz)); return Math.hypot(px - (s.x + dx * t), pz - (s.z + dz * t)); };
    const bigPost = [], bigCap = [];
    for (const p of F.posts_dazhuzi) {
        if (Math.min(...segs.map((s) => dSeg(p[0], p[1], s))) > 1.3)
            continue;
        bigPost.push(artM([p[0], .95, p[1]], [1, 1, 1], [0, artFenceTh(p[2]), 0]));
        bigCap.push(artM([p[0], 1.95, p[1]], [1.25, 1, 1.25]));
    }
    // 锁着的门：做成栅栏门扇（同木色，X 撑）
    for (const p of F.lockedDoors_men) {
        const th = artFenceTh(p[2]), dx = Math.sin(th), dz = Math.cos(th);
        for (const y of [.5, 1.25])
            plank.push(artM([p[0], y, p[1]], [1, 1, 2.8], [0, th, 0]));
        for (const t of [-1.35, 1.35])
            bigPost.push(artM([p[0] + dx * t, .95, p[1] + dz * t], [.8, 1, .8], [0, th, 0]));
        plank.push(artM([p[0], .88, p[1]], [1, 1, 3.0], [Math.atan2(.75, 2.7), th, 0]));
        shadow.push(artM([p[0] + .35, .03, p[1] - .25], [1.1, 1, 3.2], [0, th, 0]));
    }
    // 入口：门柱 + 两扇向外敞开的门（铰在开口两侧 z=0.55 / -1.55）
    const gx = F.gate.lineX;
    for (const [hz, sgn] of [[.55, 1], [-1.55, -1]]) {
        bigPost.push(artM([gx, .95, hz]));
        bigCap.push(artM([gx, 1.95, hz], [1.25, 1, 1.25]));
        const ph = 78 * Math.PI / 180;
        const d = [-Math.sin(ph), sgn * Math.cos(ph) * -1]; // 向圈外(-x)敞开
        const cx = gx + d[0] * .85, cz = hz + (-sgn) * Math.cos(ph) * .85;
        void cx;
        void cz;
    }
    const wood = artLam(0xe3b07a), wood2 = artLam(0xd29a63), snowM = artLam(0xffffff);
    const inst = (geo, mat, list, name) => { if (!list.length)
        return null; const im = new THREE.InstancedMesh(geo, mat, list.length); list.forEach((m, i) => im.setMatrixAt(i, m)); im.instanceMatrix.needsUpdate = true; im.frustumCulled = false; im.name = name; V12Scene.add(im); return im; };
    inst(new THREE.BoxGeometry(.3, 1.56, .3), wood, post, 'fencePost');
    inst(new THREE.BoxGeometry(.14, .17, 1), wood2, rail, 'fenceRail');
    const capG = new THREE.CylinderGeometry(.2, .27, .16, 5);
    inst(capG, snowM, cap, 'fenceSnowCap');
    inst(new THREE.BoxGeometry(.44, 1.9, .44), wood, bigPost, 'fenceBigPost');
    const bcG = new THREE.CylinderGeometry(.24, .33, .2, 6);
    inst(bcG, snowM, bigCap, 'fenceSnowCap2');
    inst(new THREE.BoxGeometry(.12, .2, 1), wood2, plank, 'fenceGatePlank');
    if (!ART.shadowGeo) {
        ART.shadowGeo = new THREE.PlaneGeometry(1, 1);
        ART.shadowGeo.rotateX(-Math.PI / 2);
    }
    const sh = inst(ART.shadowGeo, artShadowMat(.22), shadow, 'fenceShadow');
    if (sh)
        sh.renderOrder = -1;
}
// ---------- E: 地贴（白色圆角虚线框 + 图标 + 数量气泡；站上脉冲+进度） ----------
const ART_ZONE_ICON = { g1_cash: 'bill', g2_putCounter: 'plate', g3_putLegs: 'leg', g4_takeRaw: 'raw', g5_putGrill: 'fire', g6_takeRoast: 'roast' };
function artZoneCount(k) { switch (k) {
    case 'g1_cash': return V12Table.bills;
    case 'g2_putCounter': return V12Table.counter;
    case 'g3_putLegs': return V12Carry.leg;
    case 'g4_takeRaw': return V12Table.raw;
    case 'g5_putGrill': return V12Carry.raw;
    case 'g6_takeRoast': return V12Table.roastBoard;
} return 0; }
function artIcon(x, icon, cx, cy) {
    x.save();
    x.translate(cx, cy);
    x.strokeStyle = '#fff';
    x.fillStyle = '#fff';
    x.lineWidth = 8;
    x.lineJoin = 'round';
    x.lineCap = 'round';
    if (icon === 'bill') {
        x.beginPath();
        x.roundRect(-50, -30, 100, 60, 8);
        x.stroke();
        x.beginPath();
        x.arc(0, 0, 14, 0, Math.PI * 2);
        x.stroke();
        x.fillRect(-38, -4, 8, 8);
        x.fillRect(30, -4, 8, 8);
    }
    else if (icon === 'plate') {
        x.beginPath();
        x.ellipse(0, 18, 54, 16, 0, 0, Math.PI * 2);
        x.stroke();
        x.beginPath();
        x.arc(0, 10, 34, Math.PI, 0);
        x.stroke();
        x.beginPath();
        x.arc(0, -30, 6, 0, Math.PI * 2);
        x.fill();
    }
    else if (icon === 'leg') {
        x.rotate(-.6);
        x.beginPath();
        x.ellipse(-14, 0, 34, 24, 0, 0, Math.PI * 2);
        x.fill();
        x.fillRect(16, -6, 30, 12);
        x.beginPath();
        x.arc(50, -9, 9, 0, Math.PI * 2);
        x.arc(50, 9, 9, 0, Math.PI * 2);
        x.fill();
    }
    else if (icon === 'raw') {
        x.beginPath();
        x.roundRect(-46, -24, 92, 48, 14);
        x.stroke();
        x.beginPath();
        x.moveTo(-26, -6);
        x.quadraticCurveTo(0, -20, 24, -4);
        x.moveTo(-22, 10);
        x.quadraticCurveTo(4, -2, 28, 12);
        x.stroke();
    }
    else if (icon === 'fire') {
        x.beginPath();
        x.moveTo(0, -44);
        x.bezierCurveTo(30, -14, 40, 8, 28, 28);
        x.bezierCurveTo(18, 46, -18, 46, -28, 28);
        x.bezierCurveTo(-38, 8, -22, -6, -12, -18);
        x.bezierCurveTo(-8, -4, 4, -2, 0, -44);
        x.fill();
        x.fillStyle = 'rgba(60,40,30,.55)';
        x.beginPath();
        x.ellipse(0, 24, 12, 15, 0, 0, Math.PI * 2);
        x.fill();
    }
    else {
        x.beginPath();
        x.ellipse(0, 22, 50, 14, 0, 0, Math.PI * 2);
        x.stroke();
        x.beginPath();
        x.ellipse(0, 6, 32, 16, 0, 0, Math.PI * 2);
        x.fill();
        x.fillStyle = 'rgba(60,40,30,.45)';
        x.beginPath();
        x.ellipse(0, 2, 18, 7, 0, 0, Math.PI * 2);
        x.fill();
    }
    x.restore();
}
function artDrawZone(m, count) {
    const cv = m.userData.cv, x = cv.getContext('2d');
    const W = 256, H = 330;
    x.clearRect(0, 0, W, H);
    x.fillStyle = 'rgba(70,44,22,0.34)';
    x.beginPath();
    x.roundRect(14, 14, 228, 228, 34);
    x.fill();
    x.setLineDash([28, 15]);
    x.strokeStyle = '#ffffff';
    x.lineWidth = 14;
    x.lineCap = 'round';
    x.beginPath();
    x.roundRect(14, 14, 228, 228, 34);
    x.stroke();
    x.setLineDash([]);
    artIcon(x, ART_ZONE_ICON[m.name] || 'bill', 128, 128);
    // 数量气泡（框下方，白底深字）
    x.fillStyle = '#ffffff';
    x.strokeStyle = 'rgba(40,50,70,.35)';
    x.lineWidth = 4;
    x.beginPath();
    x.roundRect(78, 256, 100, 62, 31);
    x.fill();
    x.stroke();
    x.fillStyle = '#24303f';
    x.font = '900 46px system-ui,Arial';
    x.textAlign = 'center';
    x.textBaseline = 'middle';
    x.fillText(String(count), 128, 289);
    m.userData.count = count;
    m.material.map.needsUpdate = true;
}
function artMakeZone(k, pos) {
    const cv = artCanvas(256, 330);
    const tex = artTex(cv);
    const W = 3.2, H = 3.2 * 330 / 256;
    const geo = new THREE.PlaneGeometry(W, H);
    geo.translate(0, -(H - W) / 2, 0); // 框中心对准 zone 中心，气泡在框下方（屏幕下 = 世界 +x）
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false }));
    m.name = k;
    m.rotation.set(-Math.PI / 2, 0, Math.PI / 2);
    m.position.set(pos[0], .09, pos[1]);
    m.renderOrder = 1;
    m.userData.cv = cv;
    V12Scene.add(m);
    const ring = new THREE.Mesh(new THREE.RingGeometry(1.72, 1.95, 64, 1, Math.PI / 2, Math.PI * 2), new THREE.MeshBasicMaterial({ color: 0x6cf08a, transparent: true, opacity: .95, depthWrite: false }));
    ring.position.z = .005;
    ring.renderOrder = 2;
    ring.geometry.setDrawRange(0, 0);
    m.add(ring);
    m.userData.ring = ring;
    artDrawZone(m, 0);
    return m;
}
function artUpdateZones(dt) {
    const zp = V12Cfg.stations.zones;
    for (const k of Object.keys(V12ZoneMeshes)) {
        const m = V12ZoneMeshes[k];
        if (!m || !m.userData.cv)
            continue;
        if (!m.visible) {
            ART.zoneT[k] = 0;
            continue;
        }
        const n = artZoneCount(k);
        if (m.userData.count !== n)
            artDrawZone(m, n);
        const on = Math.hypot(V12Hero.x - zp[k][0], V12Hero.z - zp[k][1]) < 2.7;
        const t = ART.zoneT[k] = on ? (ART.zoneT[k] || 0) + dt : 0;
        const pr = on ? Math.min(1, t / .8) : 0;
        m.userData.ring.geometry.setDrawRange(0, Math.round(64 * pr) * 6);
        const s = on ? 1 + .07 * Math.sin(t * 9) : 1;
        m.scale.set(s, s, 1);
        m.material.opacity = on ? .85 + .15 * Math.sin(t * 9) : 1;
    }
}
// ---------- F/G: 粒子（Sprite 池） ----------
function artSpriteTex(kind) {
    if (ART.tex[kind])
        return ART.tex[kind];
    const c = artCanvas(64, 64), x = c.getContext('2d');
    if (kind === 'glow') {
        const g = x.createRadialGradient(32, 32, 0, 32, 32, 31);
        g.addColorStop(0, 'rgba(255,255,230,1)');
        g.addColorStop(.35, 'rgba(255,190,80,.9)');
        g.addColorStop(1, 'rgba(255,90,20,0)');
        x.fillStyle = g;
        x.fillRect(0, 0, 64, 64);
    }
    else if (kind === 'smoke') {
        const g = x.createRadialGradient(32, 32, 0, 32, 32, 31);
        g.addColorStop(0, 'rgba(235,238,244,.9)');
        g.addColorStop(1, 'rgba(235,238,244,0)');
        x.fillStyle = g;
        x.fillRect(0, 0, 64, 64);
    }
    else if (kind === 'star') {
        x.fillStyle = '#fff';
        x.beginPath();
        for (let i = 0; i < 8; i++) {
            const a = i * Math.PI / 4, r = i % 2 ? 9 : 30;
            x.lineTo(32 + Math.cos(a) * r, 32 + Math.sin(a) * r);
        }
        x.fill();
    }
    else if (kind === 'coin') {
        x.fillStyle = '#ffcf3a';
        x.beginPath();
        x.arc(32, 32, 26, 0, Math.PI * 2);
        x.fill();
        x.strokeStyle = '#d99a14';
        x.lineWidth = 5;
        x.stroke();
        x.fillStyle = '#fff3b0';
        x.beginPath();
        x.arc(24, 24, 7, 0, Math.PI * 2);
        x.fill();
    }
    else if (kind === 'bill') {
        x.fillStyle = '#4fbf4a';
        x.beginPath();
        x.roundRect(4, 16, 56, 32, 5);
        x.fill();
        x.strokeStyle = '#c8f5c0';
        x.lineWidth = 3;
        x.stroke();
        x.fillStyle = '#2f8f34';
        x.beginPath();
        x.arc(32, 32, 8, 0, Math.PI * 2);
        x.fill();
    }
    else {
        const g = x.createRadialGradient(32, 32, 0, 32, 32, 31);
        g.addColorStop(0, 'rgba(255,255,255,.95)');
        g.addColorStop(1, 'rgba(255,255,255,0)');
        x.fillStyle = g;
        x.fillRect(0, 0, 64, 64);
    }
    ART.tex[kind] = artTex(c);
    return ART.tex[kind];
}
function artSpawn(kind, pos, vel, life, size, opt) {
    if (ART.sprites.length > 220)
        return null;
    let s = ART.spritePool.pop();
    if (!s) {
        s = new THREE.Sprite(new THREE.SpriteMaterial({ transparent: true, depthWrite: false }));
        s.name = 'artFx';
    }
    s.material.map = artSpriteTex(kind);
    s.material.color.setHex(opt?.color ?? 0xffffff);
    s.material.blending = kind === 'glow' ? THREE.AdditiveBlending : THREE.NormalBlending;
    s.material.needsUpdate = true;
    s.position.set(pos[0], pos[1], pos[2]);
    s.scale.set(size, size, 1);
    s.renderOrder = 5;
    s.visible = true;
    V12Scene.add(s);
    ART.sprites.push({ s, v: [vel[0], vel[1], vel[2]], life, t: 0, size, grow: opt?.grow ?? 0, g: opt?.g ?? 0, fade: opt?.fade ?? 1 });
    return s;
}
function artUpdateSprites(dt) {
    for (let i = ART.sprites.length - 1; i >= 0; i--) {
        const p = ART.sprites[i];
        p.t += dt;
        const k = p.t / p.life;
        if (k >= 1) {
            p.s.removeFromParent();
            ART.spritePool.push(p.s);
            ART.sprites.splice(i, 1);
            continue;
        }
        p.v[1] -= p.g * dt;
        p.s.position.x += p.v[0] * dt;
        p.s.position.y += p.v[1] * dt;
        p.s.position.z += p.v[2] * dt;
        const sz = p.size * (1 + p.grow * k);
        p.s.scale.set(sz, sz, 1);
        p.s.material.opacity = p.fade ? Math.min(1, (1 - k) * 2) : 1;
    }
}
function artBurst(pos, kind, n, sp, life, size, opt) { for (let i = 0; i < n; i++) {
    const a = Math.random() * Math.PI * 2, r = sp * (.5 + Math.random() * .5);
    artSpawn(kind, pos, [Math.cos(a) * r, (opt?.up ?? 3) + Math.random() * (opt?.upv ?? 2), Math.sin(a) * r], life * (.7 + Math.random() * .5), size * (.7 + Math.random() * .6), opt);
} }
// 料堆压扁回弹（只动 group.scale，不增减子节点）
function artSquash(g) { if (!g)
    return; g.userData.sq = 0.0001; if (ART.squash.indexOf(g) < 0)
    ART.squash.push(g); }
function artUpdateSquash(dt) {
    for (let i = ART.squash.length - 1; i >= 0; i--) {
        const g = ART.squash[i];
        g.userData.sq += dt;
        const t = g.userData.sq / .2;
        if (t >= 1) {
            g.scale.set(1, 1, 1);
            ART.squash.splice(i, 1);
            continue;
        }
        const y = t < .35 ? 1 - .25 * (t / .35) : t < .7 ? .75 + .37 * ((t - .35) / .35) : 1.12 - .12 * ((t - .7) / .3);
        const xz = 1 + (1 - y) * .45;
        g.scale.set(xz, y, xz);
    }
}
function artNear(a, b, r = .6) { return Math.hypot(a[0] - b[0], a[1] - b[1]) < r; }
// 飞行物落地：目标堆弹一下 + 星点；烤炉火光
function artOnLand(to, color) {
    const S = V12Cfg.stations;
    if (artNear(to, S.legTable_zhiwuban)) {
        artSquash(V12TablePile);
        artBurst([to[0], 1.6, to[1]], 'star', 4, 2.2, .4, .45, { up: 2.5, g: 6, color: 0xfff3c8 });
    }
    else if (artNear(to, S.rawBoard_zhuangrouban_1)) {
        artSquash(V12Piles.rawBoardPile);
        artBurst([to[0], 1.5, to[1]], 'star', 3, 2, .35, .4, { up: 2, g: 6 });
    }
    else if (artNear(to, S.roastBoard_zhuangrouban_2)) {
        artSquash(V12Piles.roastBoardPile);
    }
    else if (artNear(to, S.counter_shoumaizhuo)) {
        artSquash(V12Piles.counterPile);
        artBurst([to[0], 1.6, to[1]], 'star', 3, 2, .35, .4, { up: 2, g: 6 });
    }
    else if (artNear(to, S.grill_kaorouji)) {
        artGrillFx();
    }
    else if (artNear(to, S.cutter_qierouji)) {
        artBurst([to[0], 1.9, to[1]], 'puff', 2, 1.2, .3, .6, { up: 1.5, color: 0xffd9cc });
    }
    if (color === 0x5cc24a || color === 0x7ccf5a) {
        artBurst([to[0], 1.8, to[1]], 'star', 1, .6, .25, .5, { up: 1, color: 0xd8ffc8 });
    }
}
function artGrillFx() {
    const p = V12Cfg.stations.grill_kaorouji;
    ART.grillFlash = .45;
    artBurst([p[0] + .9, 1.1, p[1]], 'glow', 5, 1.6, .45, 1.6, { up: 2.5, upv: 1.5, grow: .6 });
    artBurst([p[0], 1.6, p[1]], 'glow', 9, 2.6, .6, .35, { up: 4, upv: 3, g: 3, color: 0xffd27a });
    artBurst([p[0] - .6, 2.8, p[1] + .6], 'smoke', 3, .5, 1.0, 1.2, { up: 1.6, upv: .6, grow: 1.2 });
}
function artSaleFx() {
    const c = V12Cfg.stations.counter_shoumaizhuo, z = V12Cfg.stations.cashZone_greenTie1; // 售卖桌弹钞票/金币飞向收钱区
    for (let i = 0; i < 4; i++) {
        const dx = (z[0] - c[0]), dz = (z[1] - c[1]);
        artSpawn(i % 2 ? 'coin' : 'bill', [c[0] + .9, 2.2, c[1]], [dx / 0.75 * (.85 + Math.random() * .3), 7 + Math.random() * 2, dz / 0.75 * (.85 + Math.random() * .3)], .75, i % 2 ? .75 : 1.0, { g: 20 });
    }
    artBurst([z[0], 1.2, z[1]], 'star', 4, 2.5, .45, .5, { up: 3, g: 6, color: 0xfff2a8 });
}
function artCashPickFx() { artBurst([V12Hero.x, 2.6, V12Hero.z], 'coin', 6, 3, .55, .6, { up: 5, upv: 2, g: 14 }); artBurst([V12Hero.x, 2.4, V12Hero.z], 'star', 5, 2.5, .4, .5, { up: 3, g: 4, color: 0xfff2a8 }); }
// ---------- F: 飞行物外形（根 Mesh 名 transitItem、颜色保持调用色；子网格不叫 transitItem） ----------
const ART_TR = {};
function artTransitMesh(color, from) {
    if (!ART_TR.ok) {
        ART_TR.ok = true;
        const M = artMeatParts();
        ART_TR.leg = new THREE.SphereGeometry(1, 12, 9);
        ART_TR.leg.scale(.5, .62, .48);
        ART_TR.leg.translate(0, .12, 0);
        ART_TR.raw = new THREE.BoxGeometry(.9, .24, .7);
        ART_TR.roast = new THREE.CylinderGeometry(.3, .32, .18, 12);
        ART_TR.bill = new THREE.BoxGeometry(1.0, .1, .56);
        ART_TR.def = new THREE.BoxGeometry(.62, .3, .42);
        ART_TR.boneG = new THREE.CylinderGeometry(.11, .11, 1.3, 8);
        ART_TR.fat = new THREE.BoxGeometry(.7, .07, .5);
        ART_TR.plate = new THREE.CylinderGeometry(.42, .38, .06, 14);
        ART_TR.band = new THREE.BoxGeometry(.3, .11, .58);
        ART_TR.boneM = M.bone;
        ART_TR.fatM = artLam(0xf0d2b8);
        ART_TR.plateM = artLam(0xf6f3ec);
        ART_TR.bandM = artLam(0xd8f7cf);
        ART_TR.hiM = M.hi;
    }
    let geo = ART_TR.def;
    if (color === 0xc9402f)
        geo = ART_TR.leg;
    else if (color === 0xb85d42)
        geo = ART_TR.raw;
    else if (color === 0x8d3f2d)
        geo = ART_TR.roast;
    else if (color === 0x5cc24a || color === 0x7ccf5a)
        geo = ART_TR.bill;
    const m = new THREE.Mesh(geo, v12Mat(color));
    m.name = 'transitItem';
    m.position.set(from[0], .9, from[1]);
    if (color === 0xc9402f) {
        const b = new THREE.Mesh(ART_TR.boneG, ART_TR.boneM);
        b.rotation.x = Math.PI / 2;
        b.position.y = -.05;
        m.add(b);
        for (const z of [-.66, .66]) {
            const k = new THREE.Mesh(artSph(8), ART_TR.boneM);
            k.scale.setScalar(.16);
            k.position.set(0, -.05, z);
            m.add(k);
        }
        const h = new THREE.Mesh(artSph(8), ART_TR.hiM);
        h.scale.set(.2, .16, .18);
        h.position.set(.22, .42, -.1);
        m.add(h);
        m.scale.setScalar(1.15);
    }
    else if (color === 0xb85d42) {
        const f = new THREE.Mesh(ART_TR.fat, ART_TR.fatM);
        f.position.y = .15;
        m.add(f);
        m.scale.setScalar(1.15);
    }
    else if (color === 0x8d3f2d) {
        const pl = new THREE.Mesh(ART_TR.plate, ART_TR.plateM);
        pl.position.y = -.1;
        m.add(pl);
        m.scale.setScalar(1.2);
    }
    else if (geo === ART_TR.bill) {
        const bd = new THREE.Mesh(ART_TR.band, ART_TR.bandM);
        m.add(bd);
    }
    V12Scene.add(m);
    return m;
}
// ---------- I: 英雄脚下青色圈 + 阴影（独立物体，不挂在 hero 下） ----------
function artHeroDecor() {
    const g = new THREE.Group();
    g.name = 'heroRing';
    const ring = new THREE.Mesh(new THREE.RingGeometry(1.25, 1.55, 40), new THREE.MeshBasicMaterial({ color: 0x3fe6ef, transparent: true, opacity: .9, depthWrite: false }));
    ring.rotation.x = -Math.PI / 2;
    ring.position.y = .05;
    ring.renderOrder = 0;
    g.add(ring);
    const inner = new THREE.Mesh(new THREE.CircleGeometry(1.25, 40), new THREE.MeshBasicMaterial({ color: 0x7ff3f7, transparent: true, opacity: .18, depthWrite: false }));
    inner.rotation.x = -Math.PI / 2;
    inner.position.y = .045;
    g.add(inner);
    artShadow(g, 2.4, 2.0, .34);
    V12Scene.add(g);
    ART.heroDecor = g;
}
// ---------- I: Q 版工人（大头、身体、手臂、腿；青色系；走路摆臂摆腿，只动子网格） ----------
function artBuildCustomer(g, index) {
    const coat = index % 2 ? 0x23a3ad : 0x2bb5ba, dark = 0x1f5f78, skin = 0xf2c49b;
    const mk = (geo, c, p, sc) => { const m = new THREE.Mesh(geo, artLam(c)); m.position.set(p[0], p[1], p[2]); if (sc)
        m.scale.set(sc[0], sc[1], sc[2]); return m; };
    const body = mk(new THREE.CylinderGeometry(.48, .6, 1.15, 12), coat, [0, 1.12, 0]);
    g.add(body);
    const head = mk(artSph(12), skin, [0, 2.12, 0], [.56, .54, .56]);
    g.add(head);
    const hood = mk(new THREE.SphereGeometry(1, 12, 8, 0, Math.PI * 2, 0, Math.PI * .62), coat, [0, 2.18, 0], [.66, .66, .66]);
    hood.rotation.z = .35;
    g.add(hood);
    for (const z of [-.2, .2])
        g.add(mk(artSph(6), 0x1c1f24, [.5, 2.15, z], [.07, .08, .07]));
    const limbs = [];
    for (const z of [-.62, .62]) {
        const pv = new THREE.Group();
        pv.position.set(0, 1.6, z);
        const arm = mk(new THREE.CylinderGeometry(.15, .14, .8, 8), coat, [0, -.38, 0]);
        pv.add(arm);
        pv.add(mk(artSph(6), skin, [0, -.8, 0], [.16, .16, .16]));
        g.add(pv);
        limbs.push(pv);
    }
    for (const z of [-.24, .24]) {
        const pv = new THREE.Group();
        pv.position.set(0, .62, z);
        pv.add(mk(new THREE.CylinderGeometry(.17, .16, .62, 8), dark, [0, -.3, 0]));
        g.add(pv);
        limbs.push(pv);
    }
    g.userData.limbs = limbs;
    artShadow(g, 1.7, 1.5, .32);
}
function artUpdateCustomers(dt) {
    for (const g of V12Customers) {
        const L = g.userData.limbs;
        if (!L)
            continue;
        const last = ART.lastCust.get(g) || [g.position.x, g.position.z];
        const mv = Math.hypot(g.position.x - last[0], g.position.z - last[1]);
        ART.lastCust.set(g, [g.position.x, g.position.z]);
        const w = g.userData.walkT = (g.userData.walkT || 0) + (mv > 1e-4 ? dt * 11 : 0);
        const a = mv > 1e-4 ? Math.sin(w) * .6 : 0;
        L[0].rotation.z = a;
        L[1].rotation.z = -a;
        L[2].rotation.z = -a * .8;
        L[3].rotation.z = a * .8;
    }
}
// ---------- G: 设施 ----------
function artTable(g, top, legs = true) {
    const wood = artLam(0xc8935e), wood2 = artLam(0xb07a48), legM = artLam(0x7a5233);
    for (let i = 0; i < 3; i++) {
        const p = new THREE.Mesh(new THREE.BoxGeometry(.74, .14, 2.3), i % 2 ? wood2 : wood);
        p.position.set(-.76 + i * .76, top, 0);
        g.add(p);
    }
    if (legs)
        for (const [x, z] of [[-.95, -.95], [-.95, .95], [.95, -.95], [.95, .95]]) {
            const l = new THREE.Mesh(new THREE.BoxGeometry(.16, top - .05, .16), legM);
            l.position.set(x, (top - .05) / 2, z);
            g.add(l);
        }
    const br = new THREE.Mesh(new THREE.BoxGeometry(.1, .1, 1.9), legM);
    br.position.set(.95, .35, 0);
    g.add(br);
}
function artBuildStation(name, g) {
    if (name === 'cutter_qierouji') {
        const blue = artLam(0x2f62c9), blue2 = artLam(0x234c9e), steel = artLam(0xc9d3dc), dark = artLam(0x2b3038);
        const a = new THREE.Mesh(new THREE.BoxGeometry(2.1, 1.05, 1.9), blue);
        a.position.y = .62;
        g.add(a);
        const b = new THREE.Mesh(new THREE.BoxGeometry(2.2, .14, 2.0), blue2);
        b.position.y = 1.2;
        g.add(b);
        for (const [x, z] of [[-.85, -.75], [-.85, .75], [.85, -.75], [.85, .75]]) {
            const f = new THREE.Mesh(new THREE.BoxGeometry(.2, .12, .2), dark);
            f.position.set(x, .06, z);
            g.add(f);
        }
        const hop = new THREE.Mesh(new THREE.CylinderGeometry(.62, .42, .6, 4, 1, true), steel);
        hop.rotation.y = Math.PI / 4;
        hop.position.set(-.35, 1.55, 0);
        hop.material.side = THREE.DoubleSide;
        g.add(hop);
        const hood = new THREE.Mesh(new THREE.BoxGeometry(1.0, .5, 1.7), blue2);
        hood.position.set(.35, 1.5, 0);
        g.add(hood);
        const chute = new THREE.Mesh(new THREE.BoxGeometry(.9, .1, 1.3), steel);
        chute.position.set(1.05, 1.0, 0);
        chute.rotation.z = -.35;
        g.add(chute);
        for (const z of [-.55, 0, .55]) {
            const t = new THREE.Mesh(new THREE.ConeGeometry(.14, .4, 4), steel);
            t.position.set(.35, 1.9, z);
            g.add(t);
        } // 刀齿
        artShadow(g, 3.2, 3.0, .36);
    }
    else if (name === 'grill_kaorouji') {
        const stone = artLam(0x8d939c), iron = artLam(0x3a3f47), iron2 = artLam(0x262a30);
        const base = new THREE.Mesh(new THREE.BoxGeometry(2.35, .5, 2.2), stone);
        base.position.y = .25;
        g.add(base);
        const body = new THREE.Mesh(new THREE.BoxGeometry(2.15, .75, 2.0), iron);
        body.position.y = .85;
        g.add(body);
        const lip = new THREE.Mesh(new THREE.BoxGeometry(2.25, .12, 2.1), iron2);
        lip.position.y = 1.28;
        g.add(lip);
        for (let i = 0; i < 6; i++) {
            const r = new THREE.Mesh(new THREE.BoxGeometry(2.0, .05, .06), artLam(0x9aa3ab));
            r.position.set(0, 1.36, -.8 + i * .32);
            g.add(r);
        }
        const mouth = new THREE.Mesh(new THREE.PlaneGeometry(1.3, .42), new THREE.MeshBasicMaterial({ color: 0xff8a2a }));
        mouth.name = 'grillMouth';
        mouth.position.set(1.081, .78, 0);
        mouth.rotation.y = Math.PI / 2;
        g.add(mouth);
        ART.grillMouth = mouth;
        const glow = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 1.6), new THREE.MeshBasicMaterial({ color: 0xff9a3a, transparent: true, opacity: .0, depthWrite: false, blending: THREE.AdditiveBlending }));
        glow.name = 'grillGlow';
        glow.rotation.x = -Math.PI / 2;
        glow.position.y = 1.42;
        g.add(glow);
        ART.grillGlow = glow;
        const ch = new THREE.Mesh(new THREE.CylinderGeometry(.22, .26, 1.4, 10), iron2);
        ch.position.set(-.8, 2.0, .75);
        g.add(ch);
        const chc = new THREE.Mesh(new THREE.CylinderGeometry(.3, .3, .12, 10), iron);
        chc.position.set(-.8, 2.72, .75);
        g.add(chc);
        artShadow(g, 3.3, 3.1, .38);
    }
    else if (name === 'counter_shoumaizhuo') {
        artTable(g, 1.22);
        const awn = new THREE.Mesh(new THREE.BoxGeometry(2.3, .1, .16), artLam(0xe0574a));
        awn.position.set(1.08, 1.3, 0);
        g.add(awn);
        artShadow(g, 3.1, 3.0, .34);
    }
    else {
        artTable(g, 1.22);
        if (name === 'rawBoard_zhuangrouban_1') {
            const tray = new THREE.Mesh(new THREE.BoxGeometry(1.9, .06, 1.9), artLam(0xb9c0c8));
            tray.position.y = 1.31;
            g.add(tray);
        }
        artShadow(g, 3.0, 3.0, .34);
    }
}
// 传送带外观：深灰带面 + 银色边框 + 滚轮（保留原 Mesh 名/位置/缩放动画）
let ART_BELTMAT = null;
function artBeltLook(m, len, alongZ) {
    if (!m)
        return;
    if (!ART_BELTMAT) {
        const c = artCanvas(64, 64), x = c.getContext('2d');
        x.fillStyle = '#3a3f47';
        x.fillRect(0, 0, 64, 64);
        x.fillStyle = '#4c535d';
        for (let i = 0; i < 4; i++)
            x.fillRect(0, i * 16, 64, 6);
        ART_BELTMAT = artLam(0xffffff, { map: artTex(c, [1, 6]) });
    }
    m.material = ART_BELTMAT;
    const steel = artLam(0xc3ccd5);
    const sx = m.geometry.parameters.width, sz = m.geometry.parameters.depth;
    for (const s of [-1, 1]) {
        const rail = new THREE.Mesh(new THREE.BoxGeometry(alongZ ? .1 : sx, .42, alongZ ? sz : .1), steel);
        if (alongZ)
            rail.position.x = s * sx / 2;
        else
            rail.position.z = s * sz / 2;
        m.add(rail);
    }
    const n = Math.max(2, Math.round(len / 1.4));
    for (let i = 0; i < n; i++) {
        const t = (i / (n - 1) - .5) * len * .9;
        const leg = new THREE.Mesh(new THREE.BoxGeometry(.12, .5, .12), steel);
        if (alongZ)
            leg.position.set(0, -.3, t);
        else
            leg.position.set(t, -.3, 0);
        m.add(leg);
    }
}
// ---------- 每帧 ----------
function artTick(dt) {
    ART.t += dt;
    artUpdateZones(dt);
    artUpdateSprites(dt);
    artUpdateSquash(dt);
    artUpdateCustomers(dt);
    if (ART.heroDecor && V12HeroRoot) {
        ART.heroDecor.position.set(V12HeroRoot.position.x, 0, V12HeroRoot.position.z);
        const r = ART.heroDecor.children[0];
        r.material.opacity = .75 + .2 * Math.sin(ART.t * 4);
    }
    // 烤炉：常亮炉口闪烁；进料火光；有料在烤时冒烟
    ART.grillFlash = Math.max(0, ART.grillFlash - dt);
    const busy = V12WorldTime < (typeof V12GrillBusyUntil !== 'undefined' ? V12GrillBusyUntil : 0) + 1.2;
    if (ART.grillMouth) {
        const f = .8 + .2 * Math.sin(ART.t * 17) + .15 * Math.sin(ART.t * 31);
        ART.grillMouth.material.color.setRGB(1, (.45 + .15 * f) + ART.grillFlash * .5, .12 + ART.grillFlash * .4);
    }
    if (ART.grillGlow)
        ART.grillGlow.material.opacity = Math.min(1, (busy ? .35 : .12) + ART.grillFlash * 1.4 + .06 * Math.sin(ART.t * 13));
    ART.smokeAcc += dt;
    const every = busy ? .22 : .7;
    if (ART.smokeAcc > every) {
        ART.smokeAcc = 0;
        const p = V12Cfg.stations.grill_kaorouji;
        artSpawn('smoke', [p[0] - .8 + (Math.random() - .5) * .2, 2.9, p[1] + .75], [(Math.random() - .5) * .4, 1.4 + Math.random() * .5, (Math.random() - .5) * .4], 1.4, .8, { grow: 1.6 });
        if (busy && Math.random() < .5)
            artSpawn('glow', [p[0] + (Math.random() - .5) * 1.4, 1.5, p[1] + (Math.random() - .5) * 1.4], [0, 2.2, 0], .5, .28, { color: 0xffc060 });
    }
}
