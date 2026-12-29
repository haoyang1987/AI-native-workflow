"use strict";
function v12Boot() {
    v12BuildScene();
    v12MakeHud();
    smoud.start();
    addEventListener('keydown', (e) => { if (V12Locked)
        return; const d = { ArrowUp: [-6, 0], ArrowDown: [6, 0], ArrowLeft: [0, 6], ArrowRight: [0, -6] }[e.key]; if (d)
        v12RequestMove(V12Hero.x + d[0], V12Hero.z + d[1]); });
    // v1.2.3: canvas swipe-on-release removed (180 deg reversed, moved only after release); floating joystick in hud.ts
    requestAnimationFrame(v12Frame);
}
let V12MaterialAuditBase = null;
function v12MaterialAudit() {
    const meshes = [];
    V12Scene?.traverse((o) => {
        if (!o.isMesh || /^grillMouth$|^grillGlow$/.test(o.name || ''))
            return;
        let p = o;
        while (p) {
            if (/^upgradeOutline|^upgradeFx/.test(p.name || ''))
                return;
            p = p.parent;
        }
        const mats = Array.isArray(o.material) ? o.material : [o.material];
        meshes.push({ uuid: o.uuid, name: o.name || '', tint: !!o.userData?.tint, materials: mats.map((m) => ({ uuid: m?.uuid || null, color: m?.color?.getHexString?.() || null })) });
    });
    meshes.sort((a, b) => a.uuid.localeCompare(b.uuid));
    if (!V12MaterialAuditBase)
        V12MaterialAuditBase = JSON.parse(JSON.stringify(meshes));
    const before = new Map(V12MaterialAuditBase.map((x) => [x.uuid, x]));
    const changed = [];
    for (const now of meshes) {
        const old = before.get(now.uuid);
        const sameRefs = old && old.materials.length === now.materials.length && old.materials.every((m, j) => m.uuid === now.materials[j]?.uuid);
        // 形态升级会按既有 userData.tint 改英雄颜色；只忽略这类预期颜色变化，仍报告材质引用替换。
        if (old && JSON.stringify(old.materials) !== JSON.stringify(now.materials) && !(now.tint && sameRefs))
            changed.push({ mesh: now.uuid, name: now.name, before: old.materials, after: now.materials });
    }
    return { meshes, changed };
}
v12Boot();
window.__WOS1 = { configSha: window.__WOS1_CONFIG_SHA, config: CONFIG, state: v12State, camera: v12Camera, debug: { moveTo: v12RequestMove, stop: v12StopMove, setTimeScale: v12SetTimeScale, state: v12State, upgrades: v12UpgradeSnapshot, grantCash: v12GrantCash, materialAudit: v12MaterialAudit, levelScales: v12UpgradeLevelScales, upgradeFx: v12UpgradeFxSnapshot, upgradeView: () => { const out = {}; for (const id of V12UpgradeIds) {
            const key = v12UpgradeKey(id), g = V12Scene?.getObjectByName(V12Cfg.stickers[id]?.building), m = V12StickerMeshes[id];
            out[id] = { renderOrder: m?.renderOrder, depthTest: m?.material?.depthTest, style: m?.userData?.style || 'upgradePad', building: { level: g?.userData?.upgradeLevel || 0, scale: g?.scale?.x || 1, outline: g ? v12UpgradeOutlineVisible(key) : false, emissiveTint: false } };
        } return out; }, outlineStats: v12OutlineStats, outlineParams: v12UpgradeOutlineSnapshot, iconParams: v12UpgradeIconSnapshot, labelOverlap: v12LabelOverlap, overlapReport: v12UpgradeOverlapReport, stats: () => ({ ...V12Fx, ...V12ThiefStats, thieves: v12ThiefSnapshot(), worldTime: V12WorldTime, timeScale: V12TimeScale, yjPhase: V12YJ.phase, yjActive: V12YJ.active, carryHeight: V12CarryVisual?.userData.height || 0, tablePile: V12Table.leg, bills: V12Table.bills, joy: V12JoyVec, joyMoving: V12JoyMoving, piles: { legTable: V12TablePile ? V12TablePile.children.length : 0, rawBoard: V12Piles.rawBoardPile?.children.length || 0, roastBoard: V12Piles.roastBoardPile?.children.length || 0, counter: V12Piles.counterPile?.children.length || 0 } }), three: { scene: V12Scene, camera: V12Cam, renderer: V12Renderer } }, events: V12Events };
