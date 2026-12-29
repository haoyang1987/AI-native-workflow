"use strict";
let V12Hud = null;
let V12Joy = null;
let V12JoyStart = null;
let V12JoyKnob = null;
let V12JoyVec = null; // {x,y} screen-space, |v|<=1 (y down)
const V12JoyR = 60, V12JoyDead = 6; // px
function v12MakeHud() {
    V12Hud = document.createElement('div');
    V12Hud.id = 'v12hud';
    V12Hud.style.cssText = 'position:fixed;inset:0;pointer-events:none;z-index:8;font:700 14px system-ui;color:#17324d;';
    const info = document.createElement('div');
    info.id = 'v12info';
    info.style.cssText = 'position:absolute;top:44px;right:12px;min-width:104px;text-align:right;background:#2b3441b3;color:#fff;border-radius:22px;padding:7px 16px 7px 62px;font:900 22px system-ui;pointer-events:none;box-shadow:0 2px 6px #0003;';
    V12Hud.appendChild(info);
    // v1.2.9 J：左上 Logo + Play Now（Play Now 带 data-ui，摇杆忽略；点击走 smoud.cta）
    const logo = document.createElement('div');
    logo.id = 'v129logo';
    logo.innerHTML = '<b>WHITEOUT</b><i>SURVIVAL</i>';
    V12Hud.appendChild(logo);
    const pn = document.createElement('button');
    pn.id = 'v129playnow';
    pn.setAttribute('data-ui', '1');
    pn.textContent = 'Play Now';
    pn.onclick = (e) => { e.stopPropagation(); smoud.cta(); };
    V12Hud.appendChild(pn);
    // v1.2.3 floating joystick: press anywhere = joystick centre; drag vector (clamped to V12JoyR px) drives continuous movement; release = stop
    V12Joy = document.createElement('div');
    V12Joy.id = 'v12joy';
    V12Joy.style.cssText = 'position:fixed;left:0;top:0;width:' + (V12JoyR * 2) + 'px;height:' + (V12JoyR * 2) + 'px;margin:-' + V12JoyR + 'px 0 0 -' + V12JoyR + 'px;border-radius:50%;background:#1f3b5a38;border:4px solid #ffffffe6;box-shadow:0 0 0 2px #1f3b5a55;pointer-events:none;opacity:0;transition:opacity .12s;z-index:9;';
    V12JoyKnob = document.createElement('div');
    V12JoyKnob.id = 'v12joyKnob';
    V12JoyKnob.style.cssText = 'position:absolute;left:50%;top:50%;width:52px;height:52px;margin:-26px 0 0 -26px;border-radius:50%;background:#4d8fbde6;box-shadow:0 2px 6px #0005;';
    V12Joy.appendChild(V12JoyKnob);
    document.body.appendChild(V12Joy);
    const hint = document.createElement('div');
    hint.id = 'v12hint';
    hint.textContent = 'Swipe to move';
    hint.style.cssText = 'position:absolute;bottom:40px;left:20px;color:#fff;font:800 26px system-ui;text-shadow:0 2px 3px #0008;';
    V12Hud.appendChild(hint);
    document.body.appendChild(V12Hud);
    const isUi = (t) => !!(t && t.closest && t.closest('button,a,input,[data-ui]'));
    addEventListener('pointerdown', (e) => { if (V12JoyStart || isUi(e.target) || V12Cta)
        return; V12JoyStart = { x: e.clientX, y: e.clientY, id: e.pointerId }; V12JoyVec = { x: 0, y: 0, m: 0 }; V12Joy.style.left = e.clientX + 'px'; V12Joy.style.top = e.clientY + 'px'; V12JoyKnob.style.transform = 'translate(0px,0px)'; V12Joy.style.opacity = '1'; e.target?.setPointerCapture?.(e.pointerId); }, { passive: true });
    addEventListener('pointermove', (e) => { if (!V12JoyStart || e.pointerId !== V12JoyStart.id)
        return; let dx = e.clientX - V12JoyStart.x, dy = e.clientY - V12JoyStart.y; const d = Math.hypot(dx, dy); if (d > V12JoyR) {
        dx *= V12JoyR / d;
        dy *= V12JoyR / d;
    } V12JoyKnob.style.transform = 'translate(' + dx + 'px,' + dy + 'px)'; V12JoyVec = d < V12JoyDead ? { x: 0, y: 0, m: 0 } : { x: dx / V12JoyR, y: dy / V12JoyR, m: Math.min(1, d / V12JoyR) }; }, { passive: true });
    const end = (e) => { if (!V12JoyStart || e.pointerId !== V12JoyStart.id)
        return; V12JoyStart = null; V12JoyVec = null; V12Joy.style.opacity = '0'; };
    addEventListener('pointerup', end, { passive: true });
    addEventListener('pointercancel', end, { passive: true });
}
function v12HudTick() {
    const el = document.getElementById('v12info');
    if (!el)
        return;
    const txt = '$ ' + V12Cash;
    if (el.textContent !== txt)
        el.textContent = txt;
    el.dataset.stage = V12Stage;
    const hi = document.getElementById('v12hint');
    if (hi && V12Stage !== 'S0' && hi.style.display !== 'none')
        hi.style.display = 'none';
    v12ThiefHudTick();
}
