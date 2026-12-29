"use strict";
/* K2B v0.2 shop defence: low-poly snow wolves steal plated meat and can only be shooed by proximity. */
const V12ThiefCfg = V12Cfg.thief;
const V12Thieves = [];
const V12ThiefStats = { spawned: 0, bites: 0, lostMeat: 0, recoveredMeat: 0, waves: 0, nextWaveAt: Infinity, firstSaleAt: null, lastSaleAt: null, lastWaveEnd: null, warning: false, autoBeltsAt: null };
// v0.2.5 只改显示：吼叫气泡跟随背负堆顶，波纹半径不参与驱赶判定。
const V12SHOO_DISPLAY = { roarSec: .42, jumpSec: .18, exclaimTailSec: .18, ringInner: .62, ringOuter: .90, rippleStart: .72, ringMax: 6.4, rippleOpacity: 1, bubbleGap: .86, bubbleMinY: 3.2, bubbleScaleX: 2.4, bubbleScaleY: 1.2 };
let V12HeroShooFx = null, V12HeroShooBubble = null, V12HeroShooRing = null, V12HeroShooTex = null;
function v12ShooBubbleTexture() { if (V12HeroShooTex)
    return V12HeroShooTex; const cv = document.createElement('canvas'); cv.width = 256; cv.height = 128; const x = cv.getContext('2d'); x.fillStyle = '#ffffff'; x.strokeStyle = '#121820'; x.lineWidth = 8; x.beginPath(); x.roundRect ? x.roundRect(10, 10, 236, 84, 26) : x.rect(10, 10, 236, 84); x.moveTo(66, 94); x.lineTo(48, 120); x.lineTo(96, 94); x.closePath(); x.fill(); x.stroke(); x.fillStyle = '#182433'; x.font = '900 66px system-ui,sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('吼!', 128, 54); V12HeroShooTex = new THREE.CanvasTexture(cv); V12HeroShooTex.colorSpace = THREE.SRGBColorSpace; return V12HeroShooTex; }
function v12EnsureShooFx() { if (V12HeroShooFx?.parent)
    return V12HeroShooFx; if (!V12Scene)
    return null; const g = new THREE.Group(); g.name = 'heroShooFeedback'; g.renderOrder = 100; const ring = new THREE.Mesh(new THREE.RingGeometry(V12SHOO_DISPLAY.ringInner, V12SHOO_DISPLAY.ringOuter, 48), new THREE.MeshBasicMaterial({ color: 0xffc02e, transparent: true, opacity: V12SHOO_DISPLAY.rippleOpacity, depthTest: false, depthWrite: false, side: THREE.DoubleSide })); ring.name = 'heroShooRipple'; ring.rotation.x = -Math.PI / 2; ring.position.y = .08; ring.renderOrder = 100; g.add(ring); const b = new THREE.Sprite(new THREE.SpriteMaterial({ map: v12ShooBubbleTexture(), transparent: true, depthTest: false, depthWrite: false })); b.name = 'heroRoarBubble'; b.scale.set(V12SHOO_DISPLAY.bubbleScaleX, V12SHOO_DISPLAY.bubbleScaleY, 1); b.renderOrder = 101; b.visible = false; g.add(b); V12Scene.add(g); V12HeroShooFx = g; V12HeroShooBubble = b; V12HeroShooRing = ring; return g; }
function v12TriggerShooFeedback(g) { const u = g.userData; if (u.shooFeedbackAt === V12WorldTime)
    return; u.shooFeedbackAt = V12WorldTime; u.shooFeedbackUntil = V12WorldTime + V12SHOO_DISPLAY.roarSec; u.shooJumpUntil = V12WorldTime + V12SHOO_DISPLAY.jumpSec; u.tailTucked = true; u.fleeVisual = true; const dx = g.position.x - V12Hero.x, dz = g.position.z - V12Hero.z; u.fleeHeading = Math.atan2(-dz, dx); if (V12Hero) {
    V12Hero.shooFeedbackAt = V12WorldTime;
    V12Hero.shooFeedbackUntil = Math.max(Number(V12Hero.shooFeedbackUntil || 0), u.shooFeedbackUntil);
} const fx = v12EnsureShooFx(); if (fx) {
    fx.position.set(V12Hero.x, 0, V12Hero.z);
    fx.visible = true;
} if (typeof v12Emit === 'function')
    v12Emit('heroRoar'); }
function v12UpdateShooFeedback() { const fx = v12EnsureShooFx(); if (!fx || !V12Hero)
    return; fx.position.set(V12Hero.x, 0, V12Hero.z); const until = Number(V12Hero.shooFeedbackUntil || 0), active = V12WorldTime < until; fx.visible = active; if (!active) {
    if (V12HeroShooBubble)
        V12HeroShooBubble.visible = false;
    if (V12HeroShooRing)
        V12HeroShooRing.visible = false;
    return;
} const k = Math.max(0, Math.min(1, 1 - (until - V12WorldTime) / V12SHOO_DISPLAY.roarSec)); if (V12HeroShooBubble) {
    V12HeroShooBubble.visible = true;
    const stackH = Number(V12CarryVisual?.userData?.height || 0);
    const y = Math.max(V12SHOO_DISPLAY.bubbleMinY, 1 + stackH + V12SHOO_DISPLAY.bubbleGap);
    if (V12HeroRoot?.updateWorldMatrix) {
        V12HeroRoot.updateWorldMatrix(true, false);
        const p = V12HeroRoot.localToWorld(new THREE.Vector3(-1, y, 0));
        fx.worldToLocal(p);
        V12HeroShooBubble.position.copy(p);
    }
    else
        V12HeroShooBubble.position.set(.6, y, 0);
    const s = 1 + .12 * Math.sin(k * Math.PI);
    V12HeroShooBubble.scale.set(V12SHOO_DISPLAY.bubbleScaleX * s, V12SHOO_DISPLAY.bubbleScaleY * s, 1);
} if (V12HeroShooRing) {
    V12HeroShooRing.visible = true;
    const radius = V12SHOO_DISPLAY.rippleStart + (V12SHOO_DISPLAY.ringMax - V12SHOO_DISPLAY.rippleStart) * k;
    const s = radius / V12SHOO_DISPLAY.ringOuter;
    V12HeroShooRing.scale.set(s, s, 1);
    V12HeroShooRing.material.opacity = V12SHOO_DISPLAY.rippleOpacity * (1 - k * .45);
} }
function v12UpdateThiefVisual(g) { const u = g.userData, body = u.body, tail = u.tail, jumpUntil = Number(u.shooJumpUntil || 0), feedbackUntil = Number(u.shooFeedbackUntil || 0); const jumping = V12WorldTime < jumpUntil; if (jumping) {
    const k = Math.max(0, Math.min(1, 1 - (jumpUntil - V12WorldTime) / V12SHOO_DISPLAY.jumpSec));
    g.position.y = .18 * Math.sin(k * Math.PI);
    if (body)
        body.scale.y = .92 * (1 - .18 * Math.sin(k * Math.PI));
}
else {
    g.position.y = 0;
    if (body)
        body.scale.y = .92;
} if (u.fleeVisual && u.fleeHeading !== undefined)
    g.rotation.y = u.fleeHeading; if (tail)
    tail.rotation.z = u.tailTucked || u.state === 'flee' ? -2.15 : -1.1; const ex = u.exclaim; if (ex)
    ex.visible = V12WorldTime < feedbackUntil + V12SHOO_DISPLAY.exclaimTailSec; }
let V12ThiefHint = null;
let V12ThiefFirstWaveDone = false;
let V12ThiefWaveActive = false;
let V12ThiefExclaimTex = null;
let V12GuardBubbleTex = null;
let V12GuardBubble = null;
let V12GuardBubbleUntil = 0;
function v12ThiefExclaimTexture() { if (V12ThiefExclaimTex)
    return V12ThiefExclaimTex; const cv = document.createElement('canvas'); cv.width = cv.height = 64; const x = cv.getContext('2d'); x.fillStyle = '#d92d3f'; x.beginPath(); x.arc(32, 32, 27, 0, Math.PI * 2); x.fill(); x.fillStyle = '#fff'; x.font = '900 44px system-ui'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('!', 32, 33); V12ThiefExclaimTex = new THREE.CanvasTexture(cv); V12ThiefExclaimTex.colorSpace = THREE.SRGBColorSpace; return V12ThiefExclaimTex; }
function v12GuardBubbleTexture() { if (V12GuardBubbleTex)
    return V12GuardBubbleTex; const cv = document.createElement('canvas'); cv.width = 128; cv.height = 64; const x = cv.getContext('2d'); x.fillStyle = '#fffdf4'; x.strokeStyle = '#6b3a23'; x.lineWidth = 5; x.beginPath(); x.roundRect ? x.roundRect(7, 7, 114, 42, 16) : x.rect(7, 7, 114, 42); x.moveTo(30, 49); x.lineTo(22, 61); x.lineTo(45, 49); x.closePath(); x.fill(); x.stroke(); x.fillStyle = '#d63a2e'; x.font = '900 30px system-ui,sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('汪!', 72, 29); V12GuardBubbleTex = new THREE.CanvasTexture(cv); V12GuardBubbleTex.colorSpace = THREE.SRGBColorSpace; return V12GuardBubbleTex; }
function v12EnsureGuardBubble() { if (V12GuardBubble?.parent)
    return V12GuardBubble; const dog = V12Scene?.getObjectByName('guardDog'); if (!dog)
    return null; const b = new THREE.Sprite(new THREE.SpriteMaterial({ map: v12GuardBubbleTexture(), transparent: true, depthTest: false, depthWrite: false })); b.name = 'guardBarkBubble'; b.position.set(.25, 2.35, 0); b.scale.set(1.55, .78, 1); b.visible = false; dog.add(b); V12GuardBubble = b; return b; }
function v12GuardBark() { const b = v12EnsureGuardBubble(); if (b) {
    b.visible = true;
    V12GuardBubbleUntil = V12WorldTime + 1.2;
} }
function v12UpdateGuardBubble() { if (!V12GuardBubble)
    return; V12GuardBubble.visible = V12WorldTime < V12GuardBubbleUntil; if (V12GuardBubble.visible)
    V12GuardBubble.position.y = 2.35 + Math.sin(V12WorldTime * 8) * .04; }
function v12ThiefOnSale() { V12ThiefStats.lastSaleAt = V12WorldTime; if (V12ThiefStats.firstSaleAt === null) {
    V12ThiefStats.firstSaleAt = V12WorldTime;
    V12ThiefStats.nextWaveAt = V12WorldTime + Number(V12ThiefCfg.waves.first.afterSaleSec || 6);
    V12ThiefStats.autoBeltsAt = V12WorldTime + Number(V12Cfg.belts.autoOn.delay || 3);
} }
function v12ThiefMakeWolf(index) { const g = new THREE.Group(); g.name = 'thiefWolf'; const body = v12Part(g, new THREE.SphereGeometry(1, 10, 7), 0xd9e2e8, [0, .82, 0]); body.name = 'wolfBody'; body.scale.set(1.55, .92, .84); const stripe = v12Part(g, new THREE.SphereGeometry(1, 10, 7), 0x3b4652, [-.12, 1.48, 0]); stripe.name = 'wolfBackStripe'; stripe.scale.set(1.08, .18, .72); v12Part(g, new THREE.SphereGeometry(.52, 10, 7), 0xe8eef2, [.86, 1.30, 0]); for (const z of [-.42, .42]) {
    v12Part(g, new THREE.CylinderGeometry(.13, .17, .68, 6), 0x71808e, [.38, .32, z]);
    v12Part(g, new THREE.CylinderGeometry(.13, .17, .68, 6), 0x71808e, [-.38, .32, z]);
} v12Part(g, new THREE.ConeGeometry(.20, .42, 4), 0x71808e, [.82, 1.76, .28], [0, 0, .28]); v12Part(g, new THREE.ConeGeometry(.20, .42, 4), 0x71808e, [.82, 1.76, -.28], [0, 0, -.28]); v12Part(g, new THREE.SphereGeometry(.11, 8, 6), 0x26384a, [1.24, 1.30, .20]); v12Part(g, new THREE.SphereGeometry(.11, 8, 6), 0x26384a, [1.24, 1.30, -.20]); const tail = new THREE.Group(); tail.name = 'wolfTail'; tail.position.set(-1.38, .95, 0); const tailMesh = v12Part(tail, new THREE.ConeGeometry(.22, .92, 7), 0x71808e, [0, .43, 0]); tailMesh.rotation.z = Math.PI / 2; g.add(tail); const mouth = new THREE.Group(); mouth.name = 'wolfMouth'; mouth.position.set(1.02, 1.28, 0); g.add(mouth); const exclaim = new THREE.Sprite(new THREE.SpriteMaterial({ map: v12ThiefExclaimTexture(), transparent: true, depthTest: false, depthWrite: false })); exclaim.name = 'wolfExclaim'; exclaim.position.set(0, 3.42, 0); exclaim.scale.set(1.02, 1.02, 1); exclaim.renderOrder = 102; exclaim.visible = false; g.add(exclaim); g.scale.setScalar(1.12); g.userData = { body, tail, mouth, meatMeshes: [], exclaim, state: 'sniff', wp: 0, carry: 0, bites: 0, bitesInGuard: 0, biteClock: 0, sniff: 0, spawnAt: V12WorldTime, shooUntil: 0, shooFeedbackAt: -1, shooFeedbackUntil: 0, shooJumpUntil: 0, tailTucked: false, fleeVisual: false, mouthMeatClearedAt: null, speed: Number(V12ThiefCfg.pace.speedIn) }; V12Scene.add(g); V12Thieves.push(g); return g; }
function v12ThiefAddMeat(g) { const m = new THREE.Mesh(new THREE.SphereGeometry(.19, 8, 6), v12Mat(0xc9402f)); m.name = 'wolfCarriedMeat'; m.scale.setScalar(1.3); m.position.set(.22, .35, (g.userData.meatMeshes.length % 2 ? -.55 : .55)); const bone = new THREE.Mesh(new THREE.CylinderGeometry(.06, .06, .45, 6), v12Mat(0xfbf6ee)); bone.name = 'wolfCarriedBone'; bone.rotation.z = Math.PI / 2; bone.position.set(.02, .03, 0); m.add(bone); g.userData.mouth.add(m); g.userData.meatMeshes.push(m); }
function v12ThiefClearMeat(g) { for (const m of g.userData.meatMeshes || [])
    m.removeFromParent(); g.userData.meatMeshes = []; }
function v12ThiefActive() { return V12Thieves.filter((g) => g.parent && g.userData.state !== 'done'); }
function v12ThiefGuardActive() { return (V12Upgrades.levels.guard || 0) > 0; }
function v12ThiefInGuard(g) { const c = V12Cfg.stickers.u_guard; return !!(c && v12Dist(g.position.x, g.position.z, c.firePos) <= Number(c.guardRadius)); }
function v12ThiefMove(g, to, speed, dt) { const dx = to[0] - g.position.x, dz = to[1] - g.position.z, d = Math.hypot(dx, dz); if (d <= speed * dt + .02) {
    g.position.x = to[0];
    g.position.z = to[1];
    return true;
} g.position.x += dx / d * speed * dt; g.position.z += dz / d * speed * dt; g.rotation.y = g.userData.fleeVisual && g.userData.fleeHeading !== undefined ? g.userData.fleeHeading : Math.atan2(-dz, dx); return false; }
function v12ThiefShowHint(on) { if (!V12ThiefHint) {
    const cv = document.createElement('canvas');
    cv.width = 72;
    cv.height = 48;
    cv.style.width = '72px';
    cv.style.height = '48px';
    cv.setAttribute('aria-label', 'wolf warning');
    const x = cv.getContext('2d');
    x.fillStyle = '#e35b27';
    x.beginPath();
    x.arc(24, 25, 15, 0, Math.PI * 2);
    x.fill();
    x.fillStyle = '#f3f6f8';
    x.beginPath();
    x.moveTo(11, 14);
    x.lineTo(14, 2);
    x.lineTo(22, 12);
    x.lineTo(26, 4);
    x.lineTo(34, 13);
    x.lineTo(40, 3);
    x.lineTo(41, 19);
    x.closePath();
    x.fill();
    x.fillStyle = '#fff';
    x.font = '900 28px system-ui';
    x.fillText('!', 51, 31);
    V12ThiefHint = document.createElement('div');
    V12ThiefHint.id = 'wolfEdgeHint';
    V12ThiefHint.dataset.icon = 'wolfHead';
    V12ThiefHint.style.cssText = 'position:fixed;z-index:12;display:none;left:50%;bottom:' + Number(V12ThiefCfg.waves.edgeHint.inset || 48) + 'px;transform:translateX(-50%);filter:drop-shadow(0 3px 4px #0005);pointer-events:none;';
    V12ThiefHint.appendChild(cv);
    document.body.appendChild(V12ThiefHint);
} V12ThiefHint.style.display = on ? 'block' : 'none'; V12ThiefHint.style.opacity = String(.78 + .22 * Math.sin(V12WorldTime * 7)); }
function v12ThiefHudTick() { if (V12Stage === 'S4' || V12Stage === 'S5' || V12Cta) {
    v12ThiefShowHint(false);
    return;
} let off = false; const g = v12ThiefActive()[0]; if (g && V12Cam) {
    const s = new THREE.Vector3(g.position.x, 1.2, g.position.z).project(V12Cam);
    off = Math.abs(s.x) > 1.05 || Math.abs(s.y) > 1.05;
} v12ThiefShowHint(!!V12ThiefStats.warning || off); }
function v12ThiefSpawn(delay = 0) { if (v12ThiefActive().length >= Number(V12ThiefCfg.waves.maxConcurrent || 2))
    return false; const r = V12ThiefCfg.route, g = v12ThiefMakeWolf(V12Thieves.length); g.position.set(r.den[0], 0, r.den[1]); g.userData.spawnAt = V12WorldTime + delay; g.userData.state = 'sniff'; g.userData.sniff = 0; V12ThiefStats.spawned++; return true; }
function v12ThiefStartWave() { if (v12ThiefActive().length || V12ThiefWaveActive)
    return; const w = V12ThiefCfg.waves; if (V12Table.counter < Number(w.skipIfCounterLt || 2)) {
    V12ThiefStats.nextWaveAt = V12WorldTime + 3;
    V12ThiefStats.warning = false;
    v12Emit('waveSkipLowCounter');
    return;
} const count = !V12ThiefFirstWaveDone ? 1 : (V12Table.counter >= Number(w.sizeByCounter.ge12 || 12) ? 2 : 1); const n = Math.min(Number(w.maxConcurrent || 2), count); V12ThiefWaveActive = true; V12ThiefStats.waves++; V12ThiefStats.warning = false; for (let i = 0; i < n; i++)
    v12ThiefSpawn(i * Number(w.stagger || .8)); V12ThiefFirstWaveDone = true; V12ThiefStats.nextWaveAt = Infinity; v12Emit('waveStart'); }
function v12ThiefDropRecovered(g) { const n = g.userData.carry; if (!n)
    return; const p = V12ThiefCfg.route.steal, dur = Number(V12ThiefCfg.pace.dropBackFly || .35); v12ThiefClearMeat(g); g.userData.mouthMeatClearedAt = V12WorldTime; g.userData.carry = 0; g.userData.dropPending = n; g.userData.exclaim.visible = true; for (let i = 0; i < n; i++)
    v12Transit([g.position.x, g.position.z], p, 0x8d3f2d, dur, () => { V12Table.counter++; V12ThiefStats.recoveredMeat++; g.userData.dropPending = Math.max(0, Number(g.userData.dropPending || 0) - 1); v12Emit('meatRecovered'); }); g.userData.state = 'shoo'; g.userData.shooUntil = V12WorldTime + dur; v12Emit('wolfShooed'); }
function v12ThiefFinish(g) { if (g.userData.state === 'done')
    return; if (g.userData.carry > 0) {
    V12ThiefStats.lostMeat += g.userData.carry;
    v12Emit('meatLost');
}
else
    v12Emit('wolfEscaped'); g.userData.state = 'done'; g.removeFromParent(); if (v12ThiefActive().length === 0 && V12ThiefWaveActive) {
    V12ThiefWaveActive = false;
    V12ThiefStats.lastWaveEnd = V12WorldTime;
    V12ThiefStats.nextWaveAt = V12WorldTime + Number(V12ThiefCfg.waves.gap || 12);
    v12Emit('waveEnd');
} }
function v12ThiefUpdateOne(g, dt) { const u = g.userData, r = V12ThiefCfg.route, p = V12ThiefCfg.pace; v12UpdateThiefVisual(g); if (u.spawnAt > V12WorldTime)
    return; if ((u.state === 'in' || u.state === 'steal' || u.state === 'flee') && v12Dist(V12Hero.x, V12Hero.z, [g.position.x, g.position.z]) <= Number(p.shooRadius || 4)) {
    v12TriggerShooFeedback(g);
    if (u.carry > 0)
        v12ThiefDropRecovered(g);
    else {
        u.state = 'shoo';
        u.shooUntil = V12WorldTime + .1;
        v12Emit('wolfShooed');
    }
    return;
} if (u.state === 'sniff') {
    u.sniff += dt;
    if (u.sniff >= Number(p.firstSniff || 1))
        u.state = 'in';
    return;
} if (u.state === 'in') {
    const to = u.wp === 0 ? r.gate : r.steal;
    if (v12ThiefMove(g, to, Number(p.speedIn || 7), dt)) {
        if (u.wp === 0)
            u.wp = 1;
        else {
            u.state = 'steal';
            u.biteClock = 0;
        }
    }
    return;
} if (u.state === 'steal') {
    if (V12Table.counter <= 0 || u.carry >= Number(p.maxCarry || 3)) {
        u.state = 'flee';
        u.wp = 1;
        u.speed = Number(p.speedCarry || 5);
        return;
    }
    u.biteClock += dt;
    if (u.biteClock >= Number(p.biteInterval || .5)) {
        u.biteClock = 0;
        V12Table.counter--;
        u.carry++;
        u.bites++;
        V12ThiefStats.bites++;
        v12ThiefAddMeat(g);
        v12Emit('wolfBite');
        if (v12ThiefGuardActive() && v12ThiefInGuard(g)) {
            u.bitesInGuard++;
            if (u.bitesInGuard >= Number(V12Cfg.stickers.u_guard.maxBitesInGuard || 1)) {
                u.state = 'flee';
                u.wp = 1;
                u.speed = Number(p.speedCarry || 5);
                v12Emit('guardBark');
                v12GuardBark();
            }
        }
    }
    return;
} if (u.state === 'shoo') {
    if (V12WorldTime >= u.shooUntil) {
        u.state = 'flee';
        u.wp = 1;
        u.speed = Number(p.speedFlee || 9);
    }
    return;
} if (u.state === 'flee') {
    const to = u.wp === 1 ? r.gate : r.den;
    if (v12ThiefMove(g, to, Number(u.speed || p.speedCarry || 5), dt)) {
        if (u.wp === 1)
            u.wp = 2;
        else
            v12ThiefFinish(g);
    }
} }
function v12ThiefCanStart() { const w = V12ThiefCfg.waves; if (V12Stage === 'S4' || V12Stage === 'S5' || V12Cta || v12ThiefActive().length)
    return false; if (V12ThiefStats.firstSaleAt === null)
    return false; if (!V12ThiefFirstWaveDone) {
    const first = w.first, base = V12ThiefStats.firstSaleAt + Number(first.afterSaleSec || 6), fallback = V12ThiefStats.firstSaleAt + Number(first.fallbackSec || 20), due = Math.max(base, Number(V12ThiefStats.nextWaveAt || base));
    if (V12WorldTime < due)
        return false;
    if (V12Table.counter < Number(w.skipIfCounterLt || 2)) {
        V12ThiefStats.nextWaveAt = V12WorldTime + 3;
        return false;
    }
    const away = v12Dist(V12Hero.x, V12Hero.z, V12Cfg.stations.zones.g2_putCounter) >= Number(first.heroAwayFromG2 || 8);
    if (!away && V12WorldTime < fallback)
        return false;
    return true;
} if (V12Table.counter < Number(w.skipIfCounterLt || 2))
    return false; return V12WorldTime >= Number(V12ThiefStats.nextWaveAt || Infinity); }
function v12UpdateThieves(dt) { if (V12Stage === 'S4' || V12Stage === 'S5' || V12Cta) {
    V12ThiefStats.warning = false;
    v12ThiefShowHint(false);
    v12UpdateGuardBubble();
    return;
} if (V12ThiefStats.autoBeltsAt !== null && V12WorldTime >= V12ThiefStats.autoBeltsAt) {
    V12ThiefStats.autoBeltsAt = null;
    if (!v12BeltsOn())
        v12DropBelts();
} if (v12ThiefCanStart())
    v12ThiefStartWave(); const due = !V12ThiefFirstWaveDone ? (V12ThiefStats.firstSaleAt === null ? Infinity : Math.max(V12ThiefStats.firstSaleAt + Number(V12ThiefCfg.waves.first.afterSaleSec || 6), Number(V12ThiefStats.nextWaveAt || Infinity))) : Number(V12ThiefStats.nextWaveAt || Infinity); V12ThiefStats.warning = due < Infinity && V12WorldTime >= due - Number(V12ThiefCfg.waves.warnLead || 1.5) && V12WorldTime < due && V12Table.counter >= Number(V12ThiefCfg.waves.skipIfCounterLt || 2); for (const g of V12Thieves)
    v12ThiefUpdateOne(g, dt); v12UpdateShooFeedback(); v12UpdateGuardBubble(); }
function v12ThiefSnapshot() { const active = v12ThiefActive(); return { wolves: active.map((g) => ({ x: g.position.x, z: g.position.z, state: g.userData.state, phase: g.userData.state, carry: g.userData.carry, bites: g.userData.bites, bitesInGuard: g.userData.bitesInGuard, mouthMeatVisible: (g.userData.meatMeshes || []).some((m) => !!m?.parent && m.visible !== false), mouthMeatClearedAt: g.userData.mouthMeatClearedAt, display: { exclaim: !!g.userData.exclaim?.visible, jump: V12WorldTime < Number(g.userData.shooJumpUntil || 0), tailTucked: !!g.userData.tailTucked, fleeAway: !!g.userData.fleeVisual && g.userData.state === 'flee', meatReturning: Number(g.userData.dropPending || 0) > 0 } })), lostMeat: V12ThiefStats.lostMeat, recoveredMeat: V12ThiefStats.recoveredMeat, waves: V12ThiefStats.waves, spawned: V12ThiefStats.spawned, warning: !!V12ThiefStats.warning, firstSaleAt: V12ThiefStats.firstSaleAt, lastWaveEnd: V12ThiefStats.lastWaveEnd, nextWaveAt: V12ThiefStats.nextWaveAt }; }
