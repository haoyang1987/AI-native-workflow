"use strict";
const V12Cfg = CONFIG.v12;
const V12Combat = CONFIG.combat;
const V12SpecCamera = CONFIG.v12.camera;
const V12SpecBears = CONFIG.v12.bear.positions;
const V12Events = [];
let V12Stage = 'S0';
let V12Form = 'bst';
let V12Cash = 0;
let V12GrossIncome = 0;
let V12ChoiceT = null;
let V12ChoiceKey = null;
let V12D2RevealAt = null;
let V12PaySuppressedUntil = 0;
const V12Income30Detail = [];
const V12SaleHistory = [];
let V12CtaSec = null;
let V12Hp = 60;
let V12TimeScale = 1;
let V12WorldTime = 0;
let V12Locked = false;
let V12Cta = false;
let V12FailCount = 0;
let V12FailPanel = null;
const V12Carry = { leg: 0, raw: 0, roast: 0, cash: 0 };
const V12Table = { leg: 0, raw: 0, roastBoard: 0, counter: 0, bills: 0 };
const V12Zones = { g1: true, g2: true, g3: false, g4: false, g5: false, g6: false };
const V12ZoneKey = { g1: 'g1_cash', g2: 'g2_putCounter', g3: 'g3_putLegs', g4: 'g4_takeRaw', g5: 'g5_putGrill', g6: 'g6_takeRoast' };
const V12Stickers = {};
const V12UpgradeIds = ['u_guard', 'u_cutter'];
const V12Upgrades = { cumSpend: 0, levels: { guard: 0, cutter: 0, grill: 0, counter: 0 }, milestones: [] };
const V12StickerIds = ['d2', 'd3', 'd4', ...V12UpgradeIds];
V12StickerIds.forEach((k) => { const c = V12Cfg.stickers[k]; V12Stickers[k] = { shown: false, paid: 0, cost: c.levels ? c.levels[0].cost : c.cost, done: false, dwell: 0 }; });
const V12Belts = { belt1: false, belt2: false, dropping: false, dropStart: 0 };
const V12Hero = { x: V12Cfg.hero.spawn[0], z: V12Cfg.hero.spawn[1], targetX: V12Cfg.hero.spawn[0], targetZ: V12Cfg.hero.spawn[1], moving: false, form: 'bst', attackCd: 0, regen: 0 };
const V12Bears = [];
const V12Drops = [];
const V12Customers = [];
const V12CashDrops = [];
const V12CashBillMeshes = [];
const V12BuildFx = [];
const V12ZoneMeshes = {};
const V12StickerMeshes = {};
const V12StickerLabels = {};
const V12UpgradeLabels = {};
const V12UpgradeLabelOffsetsPx = { u_cutter: -70, u_grill: 70, u_counter: -70 };
let V12Scene;
let V12Cam;
let V12Renderer;
let V12HeroRoot;
let V12CarryVisual;
let V12Axe;
let V12Guide;
let V12Belt1;
let V12Belt2;
let V12GiantBear;
let V12GuardGroup = null;
let V12GuardRing = null;
let V12OrthoHeight = 18;
let V12MoveRoute = [];
let V12MoveResolve = null;
let V12MoveReject = null;
let V12SettleTimeline = null;
let V12AutoClock = 0;
function v12Emit(name) { V12Events.push({ t: Math.round(V12WorldTime * 1000) / 1000, name }); if (name === 'sale' && typeof v12ThiefOnSale === 'function')
    v12ThiefOnSale(); }
function v12Dist(x, z, p) { return Math.hypot(x - p[0], z - p[1]); }
function v12Mat(color, emissive = 0) { return new THREE.MeshLambertMaterial({ color, emissive }); }
function v12Box(name, color, size, pos, rot = 0, material) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(size[0], size[1], size[2]), material || v12Mat(color));
    m.name = name;
    m.position.set(pos[0], pos[1] ?? size[1] / 2, pos[2]);
    m.rotation.y = rot;
    V12Scene.add(m);
    return m;
}
function v12Cylinder(name, color, r, h, pos, segments = 12) {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, segments), v12Mat(color));
    m.name = name;
    m.position.set(pos[0], pos[1] ?? h / 2, pos[2]);
    V12Scene.add(m);
    return m;
}
function v12Group(name) { const g = new THREE.Group(); g.name = name; V12Scene.add(g); return g; }
function v12Part(group, geo, color, pos, rot) { const m = new THREE.Mesh(geo, v12Mat(color)); m.position.set(pos[0], pos[1], pos[2]); if (rot)
    m.rotation.set(rot[0] || 0, rot[1] || 0, rot[2] || 0); group.add(m); return m; }
function v12AddLabel(id, text, pos) { const el = document.createElement('div'); el.id = id; el.textContent = text; el.style.cssText = 'position:fixed;pointer-events:none;z-index:6;font:800 14px system-ui;color:#17324d;background:#fff9;padding:3px 7px;border-radius:10px;transform:translate(-50%,-50%);display:none;white-space:nowrap;'; document.body.appendChild(el); V12StickerLabels[id] = el; return el; }
function v12AddUpgradeLabel(id) { const el = document.createElement('div'); el.id = 'lv_' + id; el.style.cssText = 'position:fixed;pointer-events:none;z-index:6;font:900 13px system-ui;color:#5b2a08;background:#ffe39aee;padding:2px 6px;border-radius:8px;transform:translate(-50%,-50%);display:none;white-space:nowrap;'; document.body.appendChild(el); V12UpgradeLabels[id] = el; return el; }
function v12Ell(group, r, color, pos, seg = 10) { const m = v12Part(group, new THREE.SphereGeometry(1, seg, Math.max(6, seg - 3)), color, pos); m.scale.set(r[0], r[1], r[2]); m.material.flatShading = true; return m; }
function v12MakeHero() {
    const g = new THREE.Group();
    g.name = 'hero';
    V12Scene.add(g);
    // forward = +x local; low-poly parka hunter ~2.8 tall (CONFIG.v12.hero.bboxWorld)
    for (const z of [-.38, .38])
        v12Part(g, new THREE.CylinderGeometry(.26, .3, .8, 8), 0x23384f, [0, .4, z]);
    const body = v12Part(g, new THREE.CylinderGeometry(.72, .9, 1.45, 10), 0x2f7fc4, [0, 1.42, 0]);
    body.userData.tint = true;
    v12Part(g, new THREE.CylinderGeometry(.92, .92, .18, 10), 0xf1f4f7, [0, .78, 0]);
    const hood = v12Ell(g, [.78, .74, .78], 0xf6f8fa, [0, 2.38, 0]);
    v12Ell(g, [.42, .44, .5], 0xf0c39a, [.42, 2.36, 0], 8);
    for (const z of [-.85, .85]) {
        const arm = v12Part(g, new THREE.CylinderGeometry(.22, .24, 1.1, 8), 0x2f7fc4, [.15, 1.5, z], [0, 0, .35]);
        arm.userData.tint = true;
    }
    const axe = new THREE.Group();
    axe.position.set(.55, 1.45, .95);
    g.add(axe);
    V12Axe = axe;
    v12Part(axe, new THREE.CylinderGeometry(.09, .09, 2.2, 6), 0x6b4327, [.55, .55, 0], [0, 0, -1.0]);
    v12Part(axe, new THREE.BoxGeometry(.9, .75, .12), 0x3a3f46, [1.35, 1.05, 0], [0, 0, -1.0]);
    const carry = new THREE.Group();
    carry.name = 'carryStack';
    carry.position.set(-1.0, 1.0, 0);
    g.add(carry);
    V12CarryVisual = carry;
    g.traverse((o) => { if (!o.isMesh)
        return; o.renderOrder = 40; const mats = Array.isArray(o.material) ? o.material : [o.material]; for (const m of mats)
        if (m) {
            m.transparent = true;
            m.opacity = 1;
            m.depthWrite = true;
        } });
    g.position.set(V12Hero.x, 0, V12Hero.z);
    g.rotation.y = Math.PI;
    g.userData.form = 'bst';
    V12HeroRoot = g;
    return g;
}
function v12MakeBear(index, pos) {
    const g = new THREE.Group();
    g.name = 'bear' + index;
    V12Scene.add(g);
    g.position.set(pos[0], 0, pos[1]);
    // v1.2.9 art (art.ts): merged vertex-colour polar bear (head/ears/snout/nose/eyes/4 legs/tail), alt tint by index, giant = dark muzzle+scar; blob shadow
    artBuildBear(g, index);
    g.rotation.y = Math.atan2(-(pos[1] + 0.4), -(pos[0] - 8) || .01);
    g.userData = { alive: true, hp: 6, home: [pos[0], pos[1]], respawn: 0, attackCd: 0, bar: null };
    V12Bears.push(g);
    return g;
}
function v12MakeLegMesh(group, y, visScale = 1) {
    const g = new THREE.Group();
    g.position.set(0, y, 0);
    group.add(g);
    // v1.2.9 H: drumstick with highlight/shade + round white bone (exactly one 0xc9402f mesh per leg for N1); per-layer jitter <=0.1 / ±5deg so stacks look piled
    artLeg(g);
    const k = Math.round(y * 7.3 + group.children.length * 3.1);
    const j = Math.sin(k * 12.9898) * 43758.5453;
    const r = j - Math.floor(j);
    g.position.x = (r - .5) * .18;
    g.position.z = (((r * 7.13) % 1) - .5) * .18;
    g.rotation.y = (r - .5) * .17;
    if (visScale !== 1)
        g.scale.setScalar(visScale);
    return g;
}
function v12MakeDrop(pos) { const g = new THREE.Group(); g.name = 'legDrop'; V12Scene.add(g); v12MakeLegMesh(g, -.75, 1.3); /* v1.2.8 drop readable */ /* v1.2.8 drop readable */ const ang = Math.random() * Math.PI * 2, r = 1.2 + Math.random() * 1.2; const to = [pos[0] + Math.cos(ang) * r, pos[1] + Math.sin(ang) * r]; g.position.set(pos[0], 2, pos[1]); g.userData = { picked: false, flying: true, ft: 0, from: [pos[0], pos[1]], to }; V12Drops.push(g); return g; }
function v12MakeCustomer(index) {
    const g = new THREE.Group();
    g.name = 'customer' + index;
    V12Scene.add(g);
    artBuildCustomer(g, index); /* v1.2.9 I: Q worker */
    g.position.set(V12Cfg.queue.enter[0] + index * 1.5, 0, V12Cfg.queue.enter[1]);
    g.userData = { index, active: true, path: 0, need: 4, paid: 0, carry: 0, wait: 0, phase: 'enter' };
    V12Customers.push(g);
    return g;
}
// v1.2.4 R3 (product spec K2_003P01_v1.2.4_expansion_spec.html): flat dark translucent rounded tile, white corner brackets, white line icon (top), green bill + live remaining price (bottom)
function v12DrawStickerTex(id, remain) {
    const m = V12StickerMeshes[id];
    if (V12UpgradeIds.includes(id)) {
        v12UpgradePadTexture(id, remain);
        return;
    }
    const cv = m.userData.cv, x = cv.getContext('2d');
    const S = 256;
    x.clearRect(0, 0, S, S);
    x.fillStyle = 'rgba(28,38,52,0.62)';
    x.beginPath();
    x.roundRect ? x.roundRect(10, 10, S - 20, S - 20, 34) : x.rect(10, 10, S - 20, S - 20);
    x.fill();
    x.strokeStyle = '#fff';
    x.lineWidth = 9;
    x.lineCap = 'round';
    const k = 46, a = 26;
    for (const [cx, cy, sx, sy] of [[a, a, 1, 1], [S - a, a, -1, 1], [a, S - a, 1, -1], [S - a, S - a, -1, -1]]) {
        x.beginPath();
        x.moveTo(cx, cy + sy * k);
        x.lineTo(cx, cy);
        x.lineTo(cx + sx * k, cy);
        x.stroke();
    }
    x.lineWidth = 7;
    x.lineJoin = 'round';
    const icon = V12Cfg.stickers[id].effect;
    const person = (px, py, hat) => { x.beginPath(); x.arc(px, py, 17, 0, Math.PI * 2); x.stroke(); x.beginPath(); x.moveTo(px - 28, py + 52); x.quadraticCurveTo(px, py + 14, px + 28, py + 52); x.stroke(); if (hat) {
        x.beginPath();
        x.moveTo(px - 24, py - 14);
        x.lineTo(px + 24, py - 14);
        x.moveTo(px - 14, py - 14);
        x.lineTo(px - 10, py - 32);
        x.lineTo(px + 10, py - 32);
        x.lineTo(px + 14, py - 14);
        x.stroke();
    } };
    if (icon === 'heroToYouJin') {
        person(108, 62, true);
        x.beginPath();
        x.moveTo(160, 118);
        x.lineTo(196, 46);
        x.stroke();
        x.beginPath();
        x.moveTo(184, 40);
        x.quadraticCurveTo(214, 52, 206, 78);
        x.lineTo(188, 66);
        x.closePath();
        x.stroke();
    }
    else if (icon === 'bothBelts') {
        x.beginPath();
        x.roundRect ? x.roundRect(56, 70, 144, 40, 20) : x.rect(56, 70, 144, 40);
        x.stroke();
        for (const cx of [80, 128, 176]) {
            x.beginPath();
            x.arc(cx, 90, 9, 0, Math.PI * 2);
            x.stroke();
        }
        x.beginPath();
        x.moveTo(78, 52);
        x.lineTo(170, 52);
        x.moveTo(156, 40);
        x.lineTo(172, 52);
        x.lineTo(156, 64);
        x.stroke();
    }
    else if (icon === 'settle') {
        person(128, 58, false);
        x.beginPath();
        x.moveTo(100, 40);
        x.lineTo(112, 26);
        x.moveTo(156, 40);
        x.lineTo(144, 26);
        x.stroke();
    }
    else {
        x.beginPath();
        x.moveTo(66, 118);
        x.lineTo(66, 72);
        x.lineTo(128, 40);
        x.lineTo(190, 72);
        x.lineTo(190, 118);
        x.closePath();
        x.stroke();
        x.beginPath();
        x.moveTo(110, 118);
        x.lineTo(110, 88);
        x.lineTo(146, 88);
        x.lineTo(146, 118);
        x.stroke();
    }
    if (id === 'd2' && remain <= 0) {
        x.fillStyle = '#fff2b0';
        x.font = '900 34px system-ui,sans-serif';
        x.textAlign = 'center';
        x.textBaseline = 'middle';
        x.fillText('已付清', 128, 180);
    }
    else {
        x.fillStyle = '#5cc24a';
        x.strokeStyle = '#e9ffe4';
        x.lineWidth = 4;
        x.beginPath();
        x.roundRect ? x.roundRect(44, 160, 58, 36, 6) : x.rect(44, 160, 58, 36);
        x.fill();
        x.stroke();
        x.fillStyle = '#e9ffe4';
        x.beginPath();
        x.arc(73, 178, 8, 0, Math.PI * 2);
        x.fill();
        x.fillStyle = '#fff';
        x.font = '900 58px system-ui,sans-serif';
        x.textAlign = 'left';
        x.textBaseline = 'middle';
        x.fillText(String(remain), 112, 180);
    }
    m.userData.remain = remain;
    m.material.map.needsUpdate = true;
}
function v12MakeSticker(id) {
    const cfg = V12Cfg.stickers[id];
    const cv = document.createElement('canvas');
    cv.width = cv.height = 256;
    const tex = new THREE.CanvasTexture(cv);
    tex.colorSpace = THREE.SRGBColorSpace;
    const isUpgrade = V12UpgradeIds.includes(id), side = isUpgrade ? 2.8 : 3.4;
    const mesh = new THREE.Mesh(new THREE.PlaneGeometry(side, side), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, depthTest: isUpgrade ? false : true }));
    mesh.name = 'sticker_' + id;
    mesh.rotation.set(-Math.PI / 2, 0, Math.PI / 2); /* texture top -> world -x = screen up (yaw 90) */
    mesh.position.set(cfg.pos[0], .14, cfg.pos[1]);
    mesh.renderOrder = isUpgrade ? 36 : 2;
    mesh.visible = false;
    mesh.userData.cv = cv;
    if (isUpgrade)
        mesh.userData.style = 'upgradePad';
    V12Scene.add(mesh);
    V12StickerMeshes[id] = mesh;
    v12DrawStickerTex(id, V12Stickers[id].cost);
    v12AddLabel('label_' + id, id.toUpperCase() + '  ' + V12Stickers[id].cost, cfg.pos);
    return mesh;
}
function v12BuildStation(name, pos, color) {
    const g = new THREE.Group();
    g.name = name;
    g.position.set(pos[0], 0, pos[1]);
    V12Scene.add(g);
    // v1.2.9 G (art.ts): wood tables with legs, cutter blue chassis+blades+chute, stone/iron grill with lit mouth+chimney; footprint <=2.4 (same trigger/occupy)
    artBuildStation(name, g);
    return g;
}
function v12BuildGuardVisual() {
    const c = V12Cfg.stickers.u_guard;
    if (!c || !c.firePos)
        return;
    V12GuardGroup = new THREE.Group();
    V12GuardGroup.name = 'campfireDog';
    V12GuardGroup.position.set(c.firePos[0], 0, c.firePos[1]);
    V12GuardGroup.visible = false;
    V12Scene.add(V12GuardGroup);
    const fire = new THREE.Group();
    fire.name = 'guardCampfire';
    V12GuardGroup.add(fire);
    v12Part(fire, new THREE.CylinderGeometry(.62, .72, .22, 8), 0x5b3a28, [0, .12, 0]);
    v12Part(fire, new THREE.ConeGeometry(.48, 1.0, 8), 0xff8b24, [0, .65, 0]);
    v12Part(fire, new THREE.ConeGeometry(.23, .58, 8), 0xffd05a, [0, .82, 0]);
    const dog = new THREE.Group();
    dog.name = 'guardDog';
    dog.position.set(.9, .2, .1);
    V12GuardGroup.add(dog);
    v12Part(dog, new THREE.SphereGeometry(.58, 10, 8), 0xdbe4eb, [0, .78, 0]);
    v12Part(dog, new THREE.SphereGeometry(.36, 10, 8), 0xf0f4f8, [.38, 1.3, 0]);
    for (const z of [-.3, .3])
        v12Part(dog, new THREE.CylinderGeometry(.11, .14, .55, 6), 0x8c9aa7, [.05, .32, z]);
    v12Part(dog, new THREE.ConeGeometry(.14, .34, 4), 0x7c8b98, [.34, 1.58, .22], [0, 0, .28]);
    v12Part(dog, new THREE.ConeGeometry(.14, .34, 4), 0x7c8b98, [.34, 1.58, -.22], [0, 0, -.28]);
    const radius = Number(c.guardRadius) || 3;
    const warm = new THREE.Mesh(new THREE.CircleGeometry(radius, 48), new THREE.MeshBasicMaterial({ color: 0xffa640, transparent: true, opacity: .18, depthWrite: false }));
    warm.name = 'guardWarmCircle';
    warm.rotation.x = -Math.PI / 2;
    warm.position.y = .045;
    V12GuardGroup.add(warm);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(radius, .1, 8, 48), v12Mat(0xffa640, 0x6a2b00));
    ring.name = 'guardCircle';
    ring.rotation.x = Math.PI / 2;
    ring.position.y = .06;
    V12GuardGroup.add(ring);
    V12GuardRing = ring;
}
function v12SetGuardVisual(on) { if (V12GuardGroup)
    V12GuardGroup.visible = on; }
function v12UpgradeKey(id) { return id.slice(2); }
function v12UpgradeConfig(id) { return V12Cfg.stickers[id]; }
function v12UpdateUpgradeVisual(id) { const c = v12UpgradeConfig(id), key = v12UpgradeKey(id), level = V12Upgrades.levels[key] || 0, g = V12Scene?.getObjectByName(c?.building); if (g) {
    g.scale.setScalar(v12UpgradeScaleFor(key, level));
    g.userData.upgradeLevel = level;
    g.userData.upgradeScale = g.scale.x;
    g.traverse((o) => { if (o.material?.emissive) {
        o.material.emissive.setHex(0x000000);
        o.material.emissiveIntensity = 0;
    } });
    v12EnsureUpgradeOutline(key, g);
} if (id === 'u_guard')
    v12SetGuardVisual(level > 0); const el = V12UpgradeLabels[id]; if (el) {
    el.textContent = level >= 3 ? 'MAX' : 'Lv' + level;
    el.style.display = level > 0 ? 'block' : 'none';
} }
function v12UpgradeLabelLayout(id) { const el = V12UpgradeLabels[id]; if (!el)
    return null; const r = el.getBoundingClientRect(); return { left: r.left, top: r.top, right: r.right, bottom: r.bottom, width: r.width, height: r.height, sidePx: Number(V12UpgradeLabelOffsetsPx[id] || 0) }; }
function v12UpdateUpgradeLabels() { for (const id of V12UpgradeIds) {
    const el = V12UpgradeLabels[id], c = v12UpgradeConfig(id), key = v12UpgradeKey(id), g = V12Scene?.getObjectByName(c?.building);
    if (!el || !g)
        continue;
    v12EnsureUpgradeOutline(key, g);
    const p = v12WorldToScreen(new THREE.Vector3(g.position.x, 3.1, g.position.z));
    const side = Number(V12UpgradeLabelOffsetsPx[id] || 0);
    el.style.left = (p.x + side) + 'px';
    el.style.top = p.y + 'px';
} }
function v12BuildScene() {
    V12Scene = new THREE.Scene(); /* v1.2.9 A/B/D (art.ts): warm key + cold hemi, snow/dirt/snow-road ground, continuous wooden fence */
    artLights();
    artGround();
    artFence();
    V12Cfg.fence.locks.forEach((p) => { const lock = v12Cylinder('lock', 0x9aa3ab, .24, .34, [p[0], 1.55, p[1]], 12); /* v1.2.4 spec: grey padlock */ /* v1.2.4 spec: grey padlock */ lock.rotation.x = Math.PI / 2; const sh = new THREE.Mesh(new THREE.TorusGeometry(.17, .05, 6, 12, Math.PI), v12Mat(0x7d868f)); sh.position.set(0, 0, -.2); sh.rotation.x = -Math.PI / 2; lock.add(sh); });
    const stations = [['legTable_zhiwuban', V12Cfg.stations.legTable_zhiwuban, 0x5a6470], ['cutter_qierouji', V12Cfg.stations.cutter_qierouji, 0x3563c8], ['rawBoard_zhuangrouban_1', V12Cfg.stations.rawBoard_zhuangrouban_1, 0x5a6470], ['grill_kaorouji', V12Cfg.stations.grill_kaorouji, 0x3f454a], ['roastBoard_zhuangrouban_2', V12Cfg.stations.roastBoard_zhuangrouban_2, 0x5a6470], ['counter_shoumaizhuo', V12Cfg.stations.counter_shoumaizhuo, 0xc98b52]];
    stations.forEach(a => v12BuildStation(a[0], a[1], a[2]));
    v12BuildGuardVisual();
    const cutter = V12Scene.getObjectByName('cutter_qierouji');
    for (let i = 0; i < 3; i++) {
        const blade = v12Part(cutter, new THREE.CylinderGeometry(.52, .52, .12, 16), 0xc8d5db, [0, 1.65, (i - 1) * .55], [Math.PI / 2, 0, 0]);
        blade.userData.spin = true;
    }
    const grill = V12Scene.getObjectByName('grill_kaorouji');
    for (let i = 0; i < V12Cfg.stations.grillSlots; i++)
        v12Part(grill, new THREE.BoxGeometry(.38, .08, .38), 0xff8a3a, [-.95 + i * .15, 1.28, .05]); /* v1.2.8: lit grate slots */
    const zp = V12Cfg.stations.zones;
    Object.keys(zp).forEach(k => { const m = artMakeZone(k, zp[k]); /* v1.2.9 E: white dashed tile + icon + count bubble, pulse+progress when standing */ /* v1.2.9 E: white dashed tile + icon + count bubble, pulse+progress when standing */ m.visible = !!V12Zones[k.split('_')[0]]; V12ZoneMeshes[k] = m; });
    const sb = V12Cfg.stations.shortBelt_chuanSongDai;
    artBeltLook(v12Box('shortBelt', 0xd4a72c, [4.3, .18, 1.05], [sb[0], .28, sb[1]], Math.PI / 2), 4.3, false);
    const b1 = V12Cfg.belts.belt1_cutterToGrill;
    V12Belt1 = v12Box('belt1', 0xd4a72c, [7, .3, 1.25], [b1.center[0], .3, b1.center[1]], b1.rotY * Math.PI / 180);
    artBeltLook(V12Belt1, 7, false);
    V12Belt1.scale.y = 0;
    V12Belt1.visible = false;
    const b2 = V12Cfg.belts.belt2_grillToCounter;
    V12Belt2 = v12Box('belt2', 0xd4a72c, [1.4, .3, 6], [b2.center[0], .3, b2.center[1]], b2.rotY * Math.PI / 180);
    artBeltLook(V12Belt2, 6, true);
    V12Belt2.scale.y = 0;
    V12Belt2.visible = false;
    v12InitUpgradeLayout();
    V12Cfg.fence.outer_zhalan3g_huntZone.concat(V12Cfg.fence.outer_zhalan3g_shopZone).forEach((p, i) => { if (i % 2 === 0 && p[0] < -18)
        v12Cylinder('tree', 0x3f7848, .9, 4, [p[0] - 2, 2, p[1] + 2], 8); });
    V12Cfg.bear.positions.forEach((p, i) => v12MakeBear(i, p));
    V12HeroRoot = v12MakeHero();
    artHeroDecor();
    V12StickerIds.forEach(k => v12MakeSticker(k));
    V12UpgradeIds.forEach(k => { v12AddUpgradeLabel(k); v12UpdateUpgradeVisual(k); });
    for (let i = 0; i < V12Cfg.queue.max; i++)
        v12MakeCustomer(i);
    V12Guide = v12Part(new THREE.Group(), new THREE.ConeGeometry(.42, .9, 3), 0xffd744, [0, 0, 0], [0, 0, 0]);
    V12Guide.name = 'guideArrow';
    V12Guide.rotation.x = -Math.PI / 2;
    V12Scene.add(V12Guide);
    V12GiantBear = v12MakeBear(999, [V12Cfg.settle.woof.pos[0], V12Cfg.settle.woof.pos[2]]);
    V12GiantBear.name = 'giantWhiteBear';
    V12GiantBear.visible = false;
    V12GiantBear.userData.giantScale = 4.2; /* v1.2.8 art: bigger readable woof; gameplay unused scale field, settle applies this */ /* was 3; CONFIG says 6x of original baixiong model; our base mesh is the regular bear (5.15 long), 3x matches frame 29 (~15 units) */
    V12GiantBear.scale.setScalar(.001);
    V12GiantBear.rotation.y = Math.PI / 2;
    V12Cam = new THREE.OrthographicCamera(-18, 18, 18, -18, V12Cfg.camera.near, V12Cfg.camera.far);
    V12Cam.name = 'WOS1OrthoCamera';
    V12Cam.rotation.order = 'YXZ';
    V12Cam.rotation.set(-Math.PI / 4, Math.PI / 2, 0);
    V12Cam.position.set(V12Hero.x + V12Cfg.camera.offsetFromHero[0], V12Cfg.camera.offsetFromHero[1], V12Hero.z + V12Cfg.camera.offsetFromHero[2]);
    V12Scene.add(V12Cam);
    v12ApplyCameraSize(18);
    V12Renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
    V12Renderer.toneMapping = THREE.ACESFilmicToneMapping;
    V12Renderer.toneMappingExposure = 1.05;
    V12Renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    const app = document.getElementById('app');
    if (app)
        app.appendChild(V12Renderer.domElement);
    v12Resize();
    addEventListener('resize', v12Resize);
}
function v12ApplyCameraSize(h) { V12OrthoHeight = h; const a = window.innerWidth / window.innerHeight; V12Cam.top = h; V12Cam.bottom = -h; V12Cam.left = -h * a; V12Cam.right = h * a; V12Cam.updateProjectionMatrix(); }
function v12Resize() { if (!V12Cam)
    return; if (!V12SettleTimeline)
    v12ApplyCameraSize(window.innerHeight > window.innerWidth ? V12Cfg.camera.orthoHeightPortrait : V12Cfg.camera.orthoHeightLandscape); if (V12Renderer)
    V12Renderer.setSize(window.innerWidth, window.innerHeight, false); }
function v12WorldToScreen(pos) { const v = pos.clone(); v.project(V12Cam); return { x: (v.x * .5 + .5) * window.innerWidth, y: (-v.y * .5 + .5) * window.innerHeight }; }
function v12SetStickerShown(id, on) { V12Stickers[id].shown = on; const m = V12StickerMeshes[id]; if (m)
    m.visible = on; }
function v12UpdateStickerLabels() { Object.keys(V12StickerLabels).forEach(id => { const k = id.replace('label_', ''); const m = V12StickerMeshes[k], el = V12StickerLabels[id]; if (!m || !el || !m.visible) {
    if (el)
        el.style.display = 'none';
    return;
} const p = v12WorldToScreen(m.position); el.style.left = p.x + 'px'; el.style.top = (p.y - 18) + 'px'; el.style.display = 'block'; const s = V12Stickers[k]; const rem = Math.max(0, s.cost - s.paid); el.textContent = '$ ' + rem; el.style.display = 'none'; /* v1.2.4: price is drawn on the tile */ /* v1.2.4: price is drawn on the tile */ if (V12UpgradeIds.includes(k) || m.userData.remain !== rem)
    v12DrawStickerTex(k, rem); }); v12UpdateUpgradeLabels(); }
function v12UpdateCarryVisual() {
    if (!V12CarryVisual)
        return;
    const K = V12Cfg.carry;
    const bills = Math.min(20, Math.floor(V12Cash / CONFIG.currency.iCoinMianZhi));
    const key = V12Carry.leg + ':' + V12Carry.raw + ':' + V12Carry.roast + ':' + bills;
    if (V12CarryVisual.userData.key === key)
        return;
    V12CarryVisual.userData.key = key;
    while (V12CarryVisual.children.length)
        V12CarryVisual.remove(V12CarryVisual.children[0]);
    let y = 0;
    for (let i = 0; i < V12Carry.leg; i++) {
        v12MakeLegMesh(V12CarryVisual, y);
        y += K.stackStepLeg;
    }
    for (let i = 0; i < V12Carry.raw; i++) {
        const raw = v12Part(V12CarryVisual, new THREE.BoxGeometry(.95, .22, .7), 0xb85d42, [0, y + .14, 0]);
        raw.scale.setScalar(1.3);
        y += K.stackStepRaw * 1.15;
    }
    for (let i = 0; i < V12Carry.roast; i++) {
        const rg = new THREE.Group();
        V12CarryVisual.add(rg);
        rg.position.set(0, y, 0);
        rg.scale.setScalar(1.3);
        v12Part(rg, new THREE.CylinderGeometry(.34, .32, .05, 12), 0xf4f1ea, [0, .03, 0]);
        v12Part(rg, new THREE.CylinderGeometry(.26, .28, .14, 12), 0x8d3f2d, [0, .14, 0]);
        y += K.stackStepRoast * 1.15;
    }
    for (let i = 0; i < bills; i++) {
        v12Part(V12CarryVisual, new THREE.BoxGeometry(1.0, K.stackStepMoney * .7, .6), 0x5cc24a, [0, y + K.stackStepMoney / 2, 0]);
        y += K.stackStepMoney;
    }
    V12CarryVisual.traverse((o) => { if (!o.isMesh)
        return; o.renderOrder = 40; const mats = Array.isArray(o.material) ? o.material : [o.material]; for (const m of mats)
        if (m) {
            m.transparent = true;
            m.opacity = 1;
            m.depthWrite = true;
        } });
    V12CarryVisual.userData.height = y;
}
