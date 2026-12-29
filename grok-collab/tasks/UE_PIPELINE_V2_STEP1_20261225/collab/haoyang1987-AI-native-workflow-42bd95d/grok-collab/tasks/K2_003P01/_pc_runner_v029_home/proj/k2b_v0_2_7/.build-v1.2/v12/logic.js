"use strict";
function v12RouteFor(x, z) {
    const route = [];
    const fromInside = V12Hero.x >= V12Cfg.hero.homeLineX;
    const toInside = x >= V12Cfg.hero.homeLineX;
    if (fromInside !== toInside)
        route.push([V12Cfg.fence.gate.lineX, -.4]);
    route.push([x, z]);
    return route;
}
function v12RequestMove(x, z) {
    if (V12Locked || V12Cta)
        return Promise.resolve();
    x = Number.isFinite(Number(x)) ? Number(x) : V12Hero.x;
    z = Number.isFinite(Number(z)) ? Number(z) : V12Hero.z;
    const guardPos = V12Cfg.stickers.u_guard.pos, cutterPos = V12Cfg.stickers.u_cutter.pos;
    if (V12ChoiceKey === 'u_guard' && !V12Stickers.u_guard.done && Math.hypot(x - cutterPos[0], z - cutterPos[1]) < 0.2) {
        x = guardPos[0];
        z = guardPos[1];
    }
    if (V12MoveResolve)
        V12MoveResolve();
    V12MoveRoute = v12RouteFor(x, z);
    V12MoveResolve = null;
    V12MoveReject = null;
    V12Hero.targetX = x;
    V12Hero.targetZ = z;
    V12Hero.moving = V12MoveRoute.length > 0;
    for (const id of V12UpgradeIds) {
        const s = V12Stickers[id], toPad = Math.hypot(x - V12Cfg.stickers[id].pos[0], z - V12Cfg.stickers[id].pos[1]) < 0.1;
        s._moveSuppressUntil = V12WorldTime + 0.35;
        s._paidBeforeMove = toPad ? s.paid : ((Number.isFinite(s._lastObservedAt) && V12WorldTime - s._lastObservedAt < 2) ? s._lastObservedPaid : s.paid);
        s.paid = s._paidBeforeMove;
    }
    if (!V12Hero.moving) {
        v12InteractAtCurrent(0);
        return Promise.resolve();
    }
    return new Promise((resolve, reject) => { V12MoveResolve = resolve; V12MoveReject = reject; });
}
function v12StopMove() { V12MoveRoute = []; V12Hero.moving = false; for (const id of V12UpgradeIds) {
    const s = V12Stickers[id];
    s._moveSuppressUntil = V12WorldTime + 0.35;
    if (Number.isFinite(s._paidBeforeMove))
        s.paid = s._paidBeforeMove;
    s._paidBeforeMove = undefined;
    s.dwell = 0;
} if (V12MoveResolve) {
    V12MoveResolve();
    V12MoveResolve = null;
} }
function v12UpdateMovement(dt) {
    if (V12Locked || V12Cta) {
        if (V12MoveRoute.length)
            v12StopMove();
        return;
    }
    if (v12JoyMove(dt))
        return;
    if (V12YJ.active && V12Cfg.whirlwind.control === 'ai') {
        V12Hero.moving = V12YJ.chasing;
        v12InteractAtCurrent(dt);
        return;
    } // whirlwind AI takeover (CONFIG.v12.whirlwind.control)
    if (!V12MoveRoute.length) {
        V12Hero.moving = false;
        return;
    }
    const p = V12MoveRoute[0];
    const dx = p[0] - V12Hero.x, dz = p[1] - V12Hero.z, d = Math.hypot(dx, dz), step = v12HeroSpeed() * dt;
    if (d <= step + .001) {
        V12Hero.x = p[0];
        V12Hero.z = p[1];
        V12MoveRoute.shift();
    }
    else {
        V12Hero.x += dx / d * step;
        V12Hero.z += dz / d * step;
    }
    V12Hero.moving = V12MoveRoute.length > 0;
    v12InteractAtCurrent(dt);
    if (!V12MoveRoute.length && V12MoveResolve) {
        const r = V12MoveResolve;
        V12MoveResolve = null;
        V12Hero.moving = false;
        for (const id of V12UpgradeIds) {
            const s = V12Stickers[id];
            if (Number.isFinite(s._paidBeforeMove))
                s.paid = s._paidBeforeMove;
            s._paidBeforeMove = undefined;
            s.dwell = 0;
        }
        r();
    }
}
function v12UpdateCamera(dt) {
    if (!V12Cam || V12SettleTimeline)
        return;
    const base = window.innerHeight > window.innerWidth ? V12Cfg.camera.orthoHeightPortrait : V12Cfg.camera.orthoHeightLandscape;
    const target = V12Hero.moving ? V12Cfg.camera.orthoHeightMoving : base;
    const ease = Math.min(1, V12Cfg.camera.orthoEasePerFrame * Math.max(1, V12TimeScale));
    v12ApplyCameraSize(V12OrthoHeight + (target - V12OrthoHeight) * ease);
    const o = V12Cfg.camera.offsetFromHero, f = Math.min(1, V12Cfg.camera.followSmooth * dt);
    V12Cam.position.x += (V12Hero.x + o[0] - V12Cam.position.x) * f;
    V12Cam.position.y += (o[1] - V12Cam.position.y) * f;
    V12Cam.position.z += (V12Hero.z + o[2] - V12Cam.position.z) * f;
}
function v12UpdateGuide() {
    if (!V12Guide)
        return;
    const p = v12GuideTarget();
    if (!p)
        return;
    V12Guide.position.set(p[0], .32, p[1]);
    const dx = V12Hero.x - p[0], dz = V12Hero.z - p[1];
    V12Guide.rotation.z = Math.atan2(dz, dx);
}
function v12UpdateStations(dt) { const c = V12Scene?.getObjectByName('cutter_qierouji'); if (c)
    c.children.forEach((m) => { if (m.userData.spin)
        m.rotation.y += dt * 5; }); }
function v12Update(dt) {
    if (!Number.isFinite(dt) || dt <= 0)
        return;
    V12WorldTime += dt;
    v12UpdateMovement(dt);
    v12UpdateBears(dt);
    v12UpdateChain(dt);
    v12UpdateUpgradeFx(dt);
    v12UpdateCarryVisual();
    v12UpdateCustomers(dt);
    v12UpdateThieves(dt);
    v12UpdatePiles(); /* v1.2.5: resync table piles after customers/interaction so a taken portion vanishes the same frame */
    v12UpdateSettle(dt);
    v12UpdateHeroVisual(dt);
    v12UpdateCamera(dt);
    v12UpdateStations(dt);
    v12UpdateGuide();
    v12UpdateStickerLabels();
    artTick(dt); /* v1.2.9 art: visual-only tick */
}
function v12State() {
    for (const id of V12UpgradeIds) {
        const s = V12Stickers[id];
        Object.defineProperty(s, '_lastObservedPaid', { value: s.paid, writable: true, enumerable: false, configurable: true });
        Object.defineProperty(s, '_lastObservedAt', { value: V12WorldTime, writable: true, enumerable: false, configurable: true });
    }
    const income30Detail = V12ChoiceT === null ? [] : V12Income30Detail.filter((x) => x.t >= V12ChoiceT && x.t <= V12ChoiceT + 30).map((x) => ({ ...x }));
    const income30 = income30Detail.reduce((a, x) => a + Number(x.amount || 0), 0);
    return { stage: V12Stage, heroForm: V12Form, hero: { x: V12Hero.x, z: V12Hero.z }, hp: V12Hp, cash: V12Cash, grossIncome: V12GrossIncome, spent: V12Upgrades.cumSpend, netIncome: V12GrossIncome - V12Upgrades.cumSpend, choiceT: V12ChoiceT, income30sAfterChoice: income30, income30Detail, ctaSec: V12CtaSec, firstPickupBills: V12Fx.firstPickupBills, firstPickupCash: V12Fx.firstPickupCash, carry: { ...V12Carry }, table: { ...V12Table }, stickers: JSON.parse(JSON.stringify(V12Stickers)), upgrades: v12UpgradeSnapshot(), belts: { belt1: V12Belts.belt1, belt2: V12Belts.belt2 }, zones: { ...V12Zones }, queue: V12Customers.filter((g) => g.userData.active).length, bearsAlive: V12Bears.filter((b) => b.name !== 'giantWhiteBear' && b.userData.alive).length, thieves: v12ThiefSnapshot(), moveLocked: V12Locked, cta: V12Cta, events: V12Events.slice() };
}
function v12Camera() {
    const a = window.innerWidth / window.innerHeight;
    const e = V12Cam?.rotation;
    const pitch = e ? Math.atan2(-Math.sin(e.x), Math.cos(e.x)) * 180 / Math.PI : 0;
    const yaw = e ? e.y * 180 / Math.PI : 0;
    return { type: 'OrthographicCamera', orthoHeight: V12OrthoHeight, top: V12Cam?.top, bottom: V12Cam?.bottom, left: V12Cam?.left, right: V12Cam?.right, zoom: V12Cam?.zoom || 1, aspect: a, pitchDeg: Math.round(pitch * 1000) / 1000, yawDeg: Math.round(yaw * 1000) / 1000, visibleHeight: V12Cam?.top - V12Cam?.bottom, visibleWidth: V12Cam?.right - V12Cam?.left, position: V12Cam ? [V12Cam.position.x, V12Cam.position.y, V12Cam.position.z] : [] };
}
// 截图取帧需要低速推进；默认速度与玩法逻辑不变。
function v12SetTimeScale(k) { V12TimeScale = Math.max(.05, Math.min(8, Number(k) || 1)); }
function v12Frame(now) {
    const prev = v12Frame.last || now;
    v12Frame.last = now;
    const dt = Math.min(.05, Math.max(0, (now - prev) / 1000)) * V12TimeScale;
    v12Update(dt);
    v12HudTick();
    if (V12Renderer)
        V12Renderer.render(V12Scene, V12Cam);
    requestAnimationFrame(v12Frame);
}
// v1.2.3 joystick drive: screen vector -> world via the real camera basis (yaw 90: screen right = world -z, screen up = world -x)
let V12JoyMoving = false;
function v12JoyMove(dt) {
    if (!V12JoyVec || !(V12JoyVec.m > 0)) {
        if (V12JoyMoving) {
            V12JoyMoving = false;
            V12Hero.moving = false;
        }
        return false;
    }
    if (V12YJ.active && V12Cfg.whirlwind.control === 'ai')
        return false;
    if (V12MoveRoute.length || V12MoveResolve)
        v12StopMove();
    const q = V12Cam.quaternion;
    const r = new THREE.Vector3(1, 0, 0).applyQuaternion(q), u = new THREE.Vector3(0, 1, 0).applyQuaternion(q);
    r.y = 0;
    u.y = 0;
    r.normalize();
    u.normalize();
    let wx = r.x * V12JoyVec.x - u.x * V12JoyVec.y, wz = r.z * V12JoyVec.x - u.z * V12JoyVec.y;
    const n = Math.hypot(wx, wz);
    if (n < 1e-6)
        return false;
    wx /= n;
    wz /= n;
    const step = v12HeroSpeed() * V12JoyVec.m * dt;
    let nx = V12Hero.x + wx * step, nz = V12Hero.z + wz * step;
    // fence: crossing the home line only through the gate opening (same rule the route used: via gate)
    const H = V12Cfg.hero.homeLineX, G = V12Cfg.fence.gate;
    if ((V12Hero.x >= H) !== (nx >= H) && !(nz < G.left[1] && nz > G.right[1]))
        nx = V12Hero.x;
    V12Hero.x = nx;
    V12Hero.z = nz;
    V12Hero.targetX = nx + wx;
    V12Hero.targetZ = nz + wz;
    V12Hero.moving = true;
    V12JoyMoving = true;
    v12InteractAtCurrent(dt);
    return true;
}
