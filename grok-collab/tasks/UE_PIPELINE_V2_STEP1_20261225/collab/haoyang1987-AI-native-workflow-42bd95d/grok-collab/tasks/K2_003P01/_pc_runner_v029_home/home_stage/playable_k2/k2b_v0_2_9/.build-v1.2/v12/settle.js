"use strict";
function v12Lerp(a, b, t) { return a + (b - a) * Math.max(0, Math.min(1, t)); }
function v12StartSettle() {
    if (V12SettleTimeline || V12Cta)
        return;
    V12Stage = 'S4';
    V12Locked = true;
    v12SetHeroForm('lingNai');
    v12SetStickerShown('d3', true);
    v12SetStickerShown('d4', true);
    v12Emit('stickerShown:d3');
    v12Emit('stickerShown:d4');
    v12Emit('settleStart');
    v12Emit('heroLingNai');
    V12SettleTimeline = { t: 0, start: [V12Cam.position.x, V12Cam.position.y, V12Cam.position.z], c1: false, woof: false, c2: false, back: false };
}
function v12UpdateSettle(dt) {
    const q = V12SettleTimeline;
    if (!q)
        return;
    q.t += dt;
    const t = q.t;
    const c1 = V12Cfg.camera.camera1, c2 = V12Cfg.camera.camera2, s = q.start;
    if (t >= 2.5 && !q.woof) {
        q.woof = true;
        if (V12GiantBear) {
            V12GiantBear.visible = true;
            V12GiantBear.scale.setScalar(.3 * (V12GiantBear.userData.giantScale || 6));
        }
        v12Emit('woof');
    }
    if (t >= 2.5 && !q.c2) {
        q.c2 = true;
        v12Emit('camera2');
    }
    if (t <= .5) {
        const p = t / .5;
        V12Cam.position.set(v12Lerp(s[0], c1[0], p), v12Lerp(s[1], c1[1], p), v12Lerp(s[2], c1[2], p));
        v12ApplyCameraSize(v12Lerp(18, 13, p));
        if (!q.c1) {
            q.c1 = true;
            v12Emit('camera1');
        }
    }
    else if (t <= 1.5) {
        V12Cam.position.set(c1[0], c1[1], c1[2]);
        v12ApplyCameraSize(13);
    }
    else if (t <= 2) {
        V12Cam.position.set(c1[0], c1[1], c1[2]);
        v12ApplyCameraSize(v12Lerp(13, 18, (t - 1.5) / .5));
    }
    else if (t <= 2.5) {
        const p = (t - 2) / .5;
        V12Cam.position.set(v12Lerp(c1[0], c2[0], p), v12Lerp(c1[1], c2[1], p), v12Lerp(c1[2], c2[2], p));
        v12ApplyCameraSize(18);
    }
    else if (t <= 3.5) {
        V12Cam.position.set(c2[0], c2[1], c2[2]);
        v12ApplyCameraSize(18);
        const p = t - 2.5;
        if (V12GiantBear) {
            if (p < .3)
                V12GiantBear.scale.setScalar(v12Lerp(.3, 1.2, p / .3) * (V12GiantBear.userData.giantScale || 6));
            else if (p < .6)
                V12GiantBear.scale.setScalar(v12Lerp(1.2, 1, (p - .3) / .3) * (V12GiantBear.userData.giantScale || 6));
            else
                V12GiantBear.scale.setScalar(V12GiantBear.userData.giantScale || 6);
        }
    }
    else if (t <= 4) {
        const p = (t - 3.5) / .5;
        V12Cam.position.set(v12Lerp(c2[0], s[0], p), v12Lerp(c2[1], s[1], p), v12Lerp(c2[2], s[2], p));
        v12ApplyCameraSize(18);
        if (!q.back) {
            q.back = true;
            v12Emit('cameraBack');
        }
        if (V12GiantBear)
            V12GiantBear.visible = false;
    }
    else {
        V12SettleTimeline = null;
        V12Stage = 'S5';
        V12Locked = true;
        if (!V12Cta) {
            V12Cta = true;
            V12CtaSec = V12WorldTime;
            v12Emit('cta');
            smoud.cta();
            v12ShowCtaButton();
        }
    }
}
function v12ShowCtaButton() {
    if (document.getElementById('v12cta'))
        return;
    const wrap = document.createElement('div');
    wrap.id = 'v12cta';
    wrap.style.cssText = 'position:fixed;inset:0;z-index:30;display:flex;align-items:flex-end;justify-content:center;padding-bottom:22vh;background:#0002;';
    const b = document.createElement('button');
    b.textContent = 'Play Now';
    b.style.cssText = 'border:0;border-radius:18px;padding:16px 46px;background:linear-gradient(#4fd16a,#23a447);color:#fff;font:900 28px system-ui;box-shadow:0 6px 0 #17802f,0 10px 22px #0005;';
    b.onclick = () => smoud.cta();
    wrap.appendChild(b);
    document.body.appendChild(wrap);
}
