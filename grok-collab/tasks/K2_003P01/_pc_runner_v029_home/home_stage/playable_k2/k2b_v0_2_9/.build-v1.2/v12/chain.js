"use strict";
const V12ProcJobs = [];
const V12TransitItems = [];
let V12CashPickupOnce = false;
let V12GrillBusyUntil = 0;
function v12NearZone(name) { const p = V12Cfg.stations.zones[V12ZoneKey[name] || name]; return !!p && v12Dist(V12Hero.x, V12Hero.z, p) < 2.7; }
function v12SetZone(name, on) { V12Zones[name] = on; const m = V12ZoneMeshes[V12ZoneKey[name] || name]; if (m)
    m.visible = on; }
function v12BeltsOn() { return V12Belts.belt1 && V12Belts.belt2; }
function v12UpgradeLevel(id) { return V12Upgrades.levels[v12UpgradeKey(id)] || 0; }
function v12UpgradeLevelCfg(id) { const c = V12Cfg.stickers[id]; return c?.levels?.[v12UpgradeLevel(id) - 1] || null; }
function v12CounterRevenue() { const p = v12UpgradeLevelCfg('u_counter'); return Math.round(V12Cfg.queue.billsPerCustomer * (p?.revenueMul || 1)); }
function v12DropBelts() {
    if (v12BeltsOn())
        return;
    V12Stage = 'S3b';
    V12Belts.belt1 = true;
    V12Belts.belt2 = true;
    V12Belts.dropping = true;
    V12Belts.dropStart = V12WorldTime;
    v12Emit('beltsDropped');
    for (const k of ['g4', 'g5', 'g6'])
        v12SetZone(k, false);
    if (V12Belt1)
        V12Belt1.visible = true;
    if (V12Belt2)
        V12Belt2.visible = true;
    v12BuildFxAt(V12Cfg.belts.belt1_cutterToGrill.center);
    v12BuildFxAt(V12Cfg.belts.belt2_grillToCounter.center);
    while (V12Table.raw > 0) {
        V12Table.raw--;
        v12Schedule('autoGrill', V12Cfg.proc.time_chuansong_shengrou);
    }
    while (V12Table.roastBoard > 0) {
        V12Table.roastBoard--;
        v12Schedule('autoCounter', V12Cfg.proc.time_chuansong_shurou * .4);
    }
    v12FeedCutter();
}
function v12ApplyMilestones() { const ms = V12Cfg.milestones; for (let i = 0; i < ms.cumSpend.length; i++) {
    const n = ms.cumSpend[i];
    if (V12Upgrades.cumSpend < n || V12Upgrades.milestones.length > i)
        continue;
    V12Upgrades.milestones.push(n);
    v12Emit('milestone:' + n);
    if (ms.effects[i] === 'heroToYouJin') {
        V12Stage = 'S3a';
        v12SetHeroForm('youjin');
        v12Emit('heroYouJin');
    }
    if (ms.effects[i] === 'bothBelts')
        v12DropBelts();
    if (ms.effects[i] === 'revealSettle') {
        V12D2RevealAt = V12WorldTime + Number(V12Cfg.stickers.d1.d2Delay || 0);
    }
} }
function v12UpgradeSnapshot() { const stickers = {}; for (const id of V12UpgradeIds) {
    const s = V12Stickers[id];
    stickers[id] = { shown: s.shown, paid: s.paid, cost: s.cost, level: v12UpgradeLevel(id) };
} return { cumSpend: V12Upgrades.cumSpend, levels: { ...V12Upgrades.levels }, milestones: V12Upgrades.milestones.slice(), stickers }; }
function v12GrantCash(n) { const add = Math.max(0, Number(n) || 0); V12Cash += add; V12Carry.cash = V12Cash; return V12Cash; }
function v12GuideTarget() {
    const z = V12Cfg.stations.zones;
    if (V12Stage === 'S4' || V12Stage === 'S5')
        return null;
    if (v12CashPrompt() && V12Carry.leg === 0 && V12Carry.raw === 0 && V12Carry.roast === 0)
        return z.g1_cash;
    if (V12Carry.roast > 0)
        return z.g2_putCounter;
    if (V12Carry.raw > 0)
        return z.g5_putGrill;
    if (V12Carry.leg > 0)
        return z.g3_putLegs;
    if (V12Table.roastBoard > 0 && !v12BeltsOn())
        return z.g6_takeRoast;
    if (V12Table.raw > 0 && !v12BeltsOn())
        return z.g4_takeRaw;
    if (V12Table.counter > 0)
        return z.g2_putCounter;
    for (const k of V12UpgradeIds) {
        const s = V12Stickers[k];
        if (s.shown && !s.done && s.cost > s.paid && V12Cash >= V12Cfg.stickers.payStep)
            return V12Cfg.stickers[k].pos;
    }
    if (V12Stickers.d2.shown)
        return V12Cfg.stickers.d2.pos;
    return V12Cfg.bear.positions[0];
}
function v12Schedule(kind, delay) { V12ProcJobs.push({ kind, at: V12WorldTime + delay }); }
// v1.2.6 creative: arc fly (>=depositFlyTime); optional onDone on land (same frame facility+1 / carry-1)
function v12Transit(from, to, color, duration, onDone) { const m = artTransitMesh(color, from); /* v1.2.9 F: item-shaped, root still 'transitItem' with call colour */ /* v1.2.9 F: item-shaped, root still 'transitItem' with call colour */ V12TransitItems.push({ m, from, to, color, duration: Math.max(0.25, duration), t: 0, onDone, spin: (Math.random() - .5) * 10 }); }
function v12UpdateTransit(dt) { for (let i = V12TransitItems.length - 1; i >= 0; i--) {
    const q = V12TransitItems[i];
    q.t += dt;
    const p = Math.min(1, q.t / q.duration);
    q.m.position.x = v12Lerp(q.from[0], q.to[0], p);
    q.m.position.z = v12Lerp(q.from[1], q.to[1], p);
    q.m.position.y = .9 + Math.sin(p * Math.PI) * 1.85;
    q.m.rotation.y += q.spin * dt;
    q.m.rotation.z = Math.sin(p * Math.PI) * .5;
    if (p >= 1) {
        q.m.removeFromParent();
        V12TransitItems.splice(i, 1);
        if (q.onDone)
            q.onDone();
        artOnLand(q.to, q.color);
    }
} }
let V12DepCdLeg = 0, V12DepCdGrill = 0, V12DepCdCounter = 0, V12FlyRes = { leg: 0, raw: 0, roast: 0 };
// cutter: every legsPerRaw legs on the table -> one raw piece (short belt + cutter time)
function v12FeedCutter() { }
let V12CutterClock = 0, V12CutterLegs = 0;
function v12UpdateCutter(dt) {
    if (V12Table.leg <= 0) {
        V12CutterClock = 0;
        return;
    }
    V12CutterClock += dt;
    const p = V12Cfg.proc, lv = v12UpgradeLevelCfg('u_cutter'), legsPerRaw = lv?.legsPerRaw || p.legsPerRaw, timeMul = lv?.timeMul || 1;
    while (V12CutterClock >= p.time_chuansong_tuirou && V12Table.leg > 0) {
        V12CutterClock -= p.time_chuansong_tuirou;
        V12Table.leg--; // leave pile at launch (frame 07 belt feed)
        v12Transit(V12Cfg.stations.legTable_zhiwuban, V12Cfg.stations.cutter_qierouji, 0xc9402f, p.time_chuansong_tuirou, () => { V12CutterLegs++; if (V12CutterLegs >= legsPerRaw) {
            V12CutterLegs -= legsPerRaw;
            v12Schedule('rawOut', p.time_tuirou_to_shengrou * (legsPerRaw - 1) * timeMul);
        } });
    }
}
let V12TablePileKey = -1, V12TablePile = null;
function v12UpdateTablePile() { if (V12TablePileKey === V12Table.leg)
    return; V12TablePileKey = V12Table.leg; if (!V12TablePile) {
    V12TablePile = new THREE.Group();
    V12TablePile.name = 'legTablePile';
    const t = V12Cfg.stations.legTable_zhiwuban;
    V12TablePile.position.set(t[0], 1.3, t[1]);
    V12Scene.add(V12TablePile);
} while (V12TablePile.children.length)
    V12TablePile.remove(V12TablePile.children[0]); for (let i = 0; i < Math.min(V12Table.leg, V12Cfg.hero.max_meat_tui_tai); i++)
    v12MakeLegMesh(V12TablePile, i * V12Cfg.carry.stackStepLeg, 1.3); }
// v1.2.4 R1: station top piles follow V12Table counts (raw board, roast board, counter); leg table pile above
const V12Piles = {};
// v1.2.5 (2026-10-20 UTC+8, creative): sale counter = countable plated layers like the original (1 portion = 1 layer: white plate + roast patty, visible gap between layers);
// a stack holds CONFIG.v12.carry.counterStackMax layers, then a new stack starts beside it (4 rows x 3 cols on the 2.0 counter top, front row first so the hero at g2 does not hide the first stacks); only if all 12 are full do layers keep adding (count stays exact).
const V12CounterStackMax = V12Cfg.carry.counterStackMax, V12CounterRows = V12Cfg.carry.counterStackRows, V12CounterCols = V12Cfg.carry.counterStackCols; // CONFIG.v12.carry (v1.2.5)
function v12CounterLayer(i) {
    const per = V12CounterStackMax, slots = V12CounterRows * V12CounterCols;
    const k = Math.floor(i / per) % slots, lay = (i % per) + per * Math.floor(i / (per * slots));
    const row = Math.floor(k / V12CounterCols), col = k % V12CounterCols;
    const g = new THREE.Group();
    const plate = new THREE.Mesh(new THREE.CylinderGeometry(.28, .25, .05, 16), v12Mat(0xf4f1ea));
    plate.position.y = .025;
    g.add(plate);
    const meat = new THREE.Mesh(new THREE.CylinderGeometry(.21, .22, .13, 14), v12Mat(0xb4532e));
    meat.position.y = .05 + .065;
    g.add(meat);
    const top = new THREE.Mesh(new THREE.CylinderGeometry(.15, .15, .012, 12), v12Mat(0xd9824e));
    top.position.y = .05 + .13 + .006;
    g.add(top);
    g.position.set(.825 - row * .55, lay * V12Cfg.carry.stackStepRoast, (1 - col) * .6);
    return g;
}
function v12SyncPile(name, count, pos, kind) {
    let g = V12Piles[name];
    if (!g) {
        g = new THREE.Group();
        g.name = name;
        g.position.set(pos[0], 1.33, pos[1]);
        V12Scene.add(g);
        g.userData.n = -1;
        V12Piles[name] = g;
    }
    const n = kind === 'counter' ? Math.max(0, count) : Math.min(count, 24);
    if (g.userData.n === n)
        return;
    g.userData.n = n;
    while (g.children.length)
        g.remove(g.children[0]);
    const st = V12Cfg.carry;
    for (let i = 0; i < n; i++) {
        let m;
        if (kind === 'raw') { // v1.2.8: slab of raw (not a ball); display x1.3
            const g = new THREE.Group();
            const slab = new THREE.Mesh(new THREE.BoxGeometry(.9, .22, .7), v12Mat(0xb85d42));
            slab.position.y = .12;
            g.add(slab);
            const fat = new THREE.Mesh(new THREE.BoxGeometry(.7, .06, .5), v12Mat(0xe8c4a8));
            fat.position.y = .26;
            g.add(fat);
            g.position.set(0, i * st.stackStepRaw, 0);
            g.rotation.y = (i % 2) * .35;
            g.scale.setScalar(1.3);
            m = g;
        }
        else if (kind === 'counter') {
            m = v12CounterLayer(i);
            m.scale.setScalar(1.3);
        }
        else { // roast board stack — plated disk, x1.3
            const g = new THREE.Group();
            const plate = new THREE.Mesh(new THREE.CylinderGeometry(.36, .34, .05, 14), v12Mat(0xf4f1ea));
            plate.position.y = .03;
            g.add(plate);
            const meat = new THREE.Mesh(new THREE.CylinderGeometry(.28, .3, .16, 12), v12Mat(0x8d3f2d));
            meat.position.y = .14;
            g.add(meat);
            g.position.set(0, i * st.stackStepRoast, 0);
            g.scale.setScalar(1.3);
            m = g;
        }
        m.name = name + '_item';
        g.add(m);
    }
}
function v12UpdatePiles() { const s = V12Cfg.stations; v12SyncPile('rawBoardPile', V12Table.raw, s.rawBoard_zhuangrouban_1, 'raw'); v12SyncPile('roastBoardPile', V12Table.roastBoard, s.roastBoard_zhuangrouban_2, 'roast'); v12SyncPile('counterPile', V12Table.counter, s.counter_shoumaizhuo, 'counter'); }
// cash counter bill pile (CONFIG.v12.cash): capped at max_coin; first pickup only at >= firstPickupPromptBills
const V12BillMeshes = [];
// v1.2.4: pickup works whenever bills are on the pile (original DoGreenOver(1): only children>0, bundle.js L11592-11596).
// CONFIG.v12.cash.firstPickupPromptBills (48) now only gates the guide-arrow prompt to the cash zone before the first pickup.
function v12CashPickable() { return V12Table.bills > 0; }
function v12CashPrompt() { return V12Table.bills > 0 && (V12CashPickupOnce || V12Table.bills >= V12Cfg.cash.firstPickupPromptBills); }
function v12SyncBillPile() { const z = V12Cfg.stations.cashZone_greenTie1; while (V12BillMeshes.length > V12Table.bills)
    V12BillMeshes.pop().removeFromParent(); while (V12BillMeshes.length < V12Table.bills) {
    const k = V12BillMeshes.length;
    const m = v12Box('cashBill', 0x5cc24a, [1.1, V12Cfg.cash.stackStepMoney * .7, .62], [z[0] - .6 + (k % 2) * 1.2, .2 + Math.floor(k / 4) * V12Cfg.cash.stackStepMoney, z[1] - .4 + (Math.floor(k / 2) % 2) * .8]);
    V12BillMeshes.push(m);
} }
// grill: up to grillSlots in parallel; one piece = fly + swap + to plate (CONFIG.v12.proc)
function v12GrillIn() {
    artGrillFx(); /* v1.2.9 F: fire flash + sparks + smoke on every grill feed (visual only) */
    const p = V12Cfg.proc, lv = v12UpgradeLevelCfg('u_grill'), roastMul = lv?.roastMul || 1;
    const start = Math.max(V12WorldTime, V12GrillBusyUntil);
    V12GrillBusyUntil = start + p.roastTotalPerPiece * roastMul / V12Cfg.stations.grillSlots;
    V12ProcJobs.push({ kind: 'roastOut', at: start + (p.grillFlyTime + p.roastSwapTime + p.roastToPlateTime) * roastMul });
}
function v12ProcessJobs() {
    for (let i = V12ProcJobs.length - 1; i >= 0; i--) {
        const j = V12ProcJobs[i];
        if (V12WorldTime < j.at)
            continue;
        V12ProcJobs.splice(i, 1);
        if (j.kind === 'rawOut') {
            v12Emit('rawOut');
            if (v12BeltsOn()) {
                const b = V12Cfg.belts.belt1_cutterToGrill.path;
                v12Transit(b[0], b[1], 0xb85d42, V12Cfg.proc.time_chuansong_shengrou);
                v12Schedule('autoGrill', V12Cfg.proc.time_chuansong_shengrou);
            }
            else {
                v12Transit(V12Cfg.stations.cutter_qierouji, V12Cfg.stations.rawBoard_zhuangrouban_1, 0xb85d42, .35, () => { V12Table.raw++; v12SetZone('g4', true); });
            }
        }
        if (j.kind === 'autoGrill') {
            v12Emit('grillIn');
            v12GrillIn();
        }
        if (j.kind === 'roastOut') {
            v12Emit('roastOut');
            if (v12BeltsOn()) {
                const b = V12Cfg.belts.belt2_grillToCounter.path;
                const t = V12Cfg.proc.time_chuansong_shurou * .4;
                v12Transit(b[0], b[1], 0x8d3f2d, t);
                v12Schedule('autoCounter', t);
            }
            else {
                v12Transit(V12Cfg.stations.grill_kaorouji, V12Cfg.stations.roastBoard_zhuangrouban_2, 0x8d3f2d, .5, () => { V12Table.roastBoard++; v12SetZone('g6', true); });
            }
        }
        if (j.kind === 'autoCounter') {
            V12Table.counter += V12Cfg.queue.buyPerCustomer;
            v12Emit('counterPut');
        }
    }
}
function v12RevealFirstCash() { if (V12CashPickupOnce)
    return; V12CashPickupOnce = true; for (const k of V12Cfg.stickers.firstCashReveal) {
    v12SetStickerShown(k, true);
} V12Stage = 'S2'; v12Emit('cashPickup'); for (const k of V12Cfg.stickers.firstCashReveal)
    v12Emit('stickerShown:' + k); }
function v12SpawnCashDrop() { const amount = v12CounterRevenue() * CONFIG.currency.iCoinMianZhi; V12GrossIncome += amount; V12SaleHistory.push({ t: V12WorldTime, amount }); V12Income30Detail.push({ t: V12WorldTime, kind: 'sale', amount }); const cap = Math.max(0, V12Cfg.cash.max_coin - V12Table.bills); const add = !V12CashPickupOnce ? Math.min(v12CounterRevenue(), cap, Math.max(0, V12Cfg.cash.firstPickupPromptBills - V12Table.bills)) : Math.min(v12CounterRevenue(), cap); V12Table.bills += add; v12SyncBillPile(); artSaleFx(); }
function v12PaySticker(id, dt = 0, movingIn = false) {
    const s = V12Stickers[id];
    if (!s || !s.shown)
        return;
    if (id === 'd2' && s.paid >= s.cost) {
        v12StartSettle();
        return;
    }
    if (s.done)
        return;
    if (!V12UpgradeIds.includes(id))
        return;
    const still = movingIn || (Number.isFinite(s._lastX) && Math.hypot(V12Hero.x - s._lastX, V12Hero.z - s._lastZ) < 0.0001);
    s._lastX = V12Hero.x;
    s._lastZ = V12Hero.z;
    if (!still) {
        s.dwell = 0;
        return;
    }
    if (V12Cash < V12Cfg.stickers.payStep || s.payCd > 0 || V12WorldTime < Number(s._nextPayAt || 0))
        return;
    const dwellNeed = Math.max(0, Number(V12Cfg.stickers.payDwell || 0));
    s.dwell = Math.min(dwellNeed, Math.max(0, Number(s.dwell) || 0) + Math.max(0, Number(dt) || 0));
    if (s.dwell < dwellNeed)
        return;
    if (V12ChoiceT === null)
        V12ChoiceT = V12WorldTime;
    if (V12ChoiceKey === null)
        V12ChoiceKey = id;
    s.payCd = 1 / V12Cfg.stickers.max_num;
    s.paid += V12Cfg.stickers.payStep;
    V12Cash -= V12Cfg.stickers.payStep;
    V12Carry.cash = V12Cash;
    V12Upgrades.cumSpend += V12Cfg.stickers.payStep;
    s.dwell = dwellNeed;
    s._nextPayAt = 0;
    const p = V12Cfg.stickers[id].pos;
    v12Transit([V12Hero.x, V12Hero.z], p, 0x7ccf5a, .25);
    v12ApplyMilestones();
    if (s.paid >= s.cost) {
        const key = v12UpgradeKey(id);
        V12Upgrades.levels[key]++;
        const levels = V12Cfg.stickers[id].levels;
        s.done = !levels || V12Upgrades.levels[key] >= levels.length;
        s.cost = levels?.[V12Upgrades.levels[key]]?.cost || 0;
        s.paid = 0;
        if (s.done)
            v12SetStickerShown(id, false);
        v12UpdateUpgradeVisual(id);
        if (levels)
            v12StartUpgradeFx(key, V12Upgrades.levels[key]);
        v12Emit('upgrade:' + key + ':' + V12Upgrades.levels[key]);
    }
}
function v12BuildFxAt(p) { const m = new THREE.Mesh(new THREE.TorusGeometry(2.2, .18, 8, 28), v12Mat(0xffd23f, 0x8a6a00)); m.rotation.x = Math.PI / 2; m.position.set(p[0], .5, p[1]); m.userData.expires = V12WorldTime + .65; V12Scene.add(m); V12BuildFx.push(m); }
function v12InteractAtCurrent(dt) {
    if (V12Locked || V12Cta)
        return;
    if (V12Carry.leg > 0 && !V12Zones.g3)
        v12SetZone('g3', true);
    V12DepCdLeg = Math.max(0, V12DepCdLeg - dt);
    V12DepCdGrill = Math.max(0, V12DepCdGrill - dt);
    V12DepCdCounter = Math.max(0, V12DepCdCounter - dt);
    // v1.2.6 creative frames 06/09: arc fly, land same frame facility+1 & carry-1; consecutive one-by-one
    if (v12NearZone('g3') && V12Carry.leg - V12FlyRes.leg > 0 && V12DepCdLeg <= 0) {
        V12DepCdLeg = V12Cfg.proc.depositStagger;
        V12FlyRes.leg++;
        const from = [V12Hero.x, V12Hero.z];
        v12Transit(from, V12Cfg.stations.legTable_zhiwuban, 0xc9402f, V12Cfg.proc.depositFlyTime, () => { V12FlyRes.leg--; V12Carry.leg--; V12Table.leg++; v12Emit('legToTable'); v12FeedCutter(); });
    }
    if (!v12BeltsOn()) {
        if (v12NearZone('g4') && V12Zones.g4 && V12Table.raw > 0) {
            V12Carry.raw += V12Table.raw;
            V12Table.raw = 0;
            v12Emit('rawPicked');
            v12SetZone('g5', true);
        }
        if (v12NearZone('g5') && V12Zones.g5 && V12Carry.raw - V12FlyRes.raw > 0 && V12DepCdGrill <= 0) {
            V12DepCdGrill = V12Cfg.proc.depositStagger;
            V12FlyRes.raw++;
            v12Transit([V12Hero.x, V12Hero.z], V12Cfg.stations.grill_kaorouji, 0xb85d42, Math.max(V12Cfg.proc.depositFlyTime, V12Cfg.proc.grillFlyTime), () => { V12FlyRes.raw--; V12Carry.raw--; v12GrillIn(); v12Emit('grillIn'); });
        }
        if (v12NearZone('g6') && V12Zones.g6 && V12Table.roastBoard > 0) {
            V12Carry.roast += V12Table.roastBoard;
            V12Table.roastBoard = 0;
            v12Emit('roastPicked');
        }
    }
    if (v12NearZone('g2') && V12Carry.roast - V12FlyRes.roast > 0 && V12DepCdCounter <= 0) {
        // PENDING economy: one plated roast = buyPerCustomer portions; v1.2.6 also arcs one plate at a time
        V12DepCdCounter = V12Cfg.proc.depositStagger;
        V12FlyRes.roast++;
        v12Transit([V12Hero.x, V12Hero.z], V12Cfg.stations.counter_shoumaizhuo, 0x8d3f2d, V12Cfg.proc.depositFlyTime, () => { V12FlyRes.roast--; V12Carry.roast--; V12Table.counter += V12Cfg.queue.buyPerCustomer; v12Emit('counterPut'); });
    }
    if (v12NearZone('g1') && v12CashPickable()) {
        const n = V12Table.bills;
        const amount = n * CONFIG.currency.iCoinMianZhi;
        const first = !V12CashPickupOnce;
        V12Cash += amount;
        V12Income30Detail.push({ t: V12WorldTime, kind: 'cashPick', amount });
        V12Carry.cash = V12Cash;
        for (let i = 0; i < Math.min(n, 12); i++)
            v12Transit(V12Cfg.stations.cashZone_greenTie1, [V12Hero.x, V12Hero.z], 0x5cc24a, .2 + i * .03);
        V12Table.bills = 0;
        v12SyncBillPile();
        v12Emit('cashPick');
        artCashPickFx();
        if (first) {
            V12Fx.firstPickupCash = V12Cash;
            V12Fx.firstPickupBills = n;
            V12Fx.firstPickupT = V12WorldTime;
        }
        v12RevealFirstCash();
    }
    for (const id of V12UpgradeIds) {
        const p = V12Cfg.stickers[id].pos;
        const s = V12Stickers[id];
        const dist = v12Dist(V12Hero.x, V12Hero.z, p), movingIn = V12Hero.moving && v12Dist(V12Hero.targetX, V12Hero.targetZ, p) < 0.1 && dist < 0.75;
        if ((V12Hero.moving && !movingIn) || V12WorldTime < Number(s._moveSuppressUntil || 0)) {
            s.dwell = 0;
            continue;
        }
        if (dist < 2.2)
            v12PaySticker(id, dt, movingIn);
        else {
            s.dwell = 0;
            s._lastX = undefined;
            s._lastZ = undefined;
        }
    }
    if (V12Stickers.d2.shown && V12Stickers.d2.done && v12Dist(V12Hero.x, V12Hero.z, V12Cfg.stickers.d2.pos) < 2.2)
        v12StartSettle();
}
function v12UpdateChain(dt) {
    v12UpdateCutter(dt);
    v12ProcessJobs();
    v12UpdateTransit(dt);
    v12UpdateTablePile();
    v12UpdatePiles(); /* v1.2.6: piles after transit onDone so land +1 matches same frame */
    if (V12D2RevealAt !== null && V12WorldTime >= V12D2RevealAt && !V12Stickers.d2.shown) {
        const s = V12Stickers.d2;
        s.paid = s.cost;
        s.done = true;
        v12SetStickerShown('d2', true);
        v12DrawStickerTex('d2', 0);
        v12Emit('stickerShown:d2');
        V12D2RevealAt = null;
    }
    if (V12Stickers.d2.shown && V12Stickers.d2.done && V12Stickers.d2.paid === V12Stickers.d2.cost && V12StickerMeshes.d2?.userData.remain !== 0)
        v12DrawStickerTex('d2', 0);
    if (V12Belts.dropping) {
        const q = Math.min(1, (V12WorldTime - V12Belts.dropStart) / .5);
        if (V12Belt1) {
            V12Belt1.scale.y = Math.max(.001, q);
        }
        if (V12Belt2) {
            V12Belt2.scale.y = Math.max(.001, q);
        }
        V12BuildFx.forEach((m) => { m.scale.setScalar(1 + q * .6); });
        if (q >= 1) {
            V12Belts.dropping = false;
            V12BuildFx.forEach((m) => m.removeFromParent());
            V12BuildFx.length = 0;
        }
    }
    for (let i = V12BuildFx.length - 1; i >= 0; i--) {
        const m = V12BuildFx[i];
        if (V12WorldTime >= Number(m.userData?.expires || Infinity)) {
            m.removeFromParent();
            V12BuildFx.splice(i, 1);
        }
    }
    for (const k of [...V12UpgradeIds, 'd2'])
        if (V12Stickers[k].payCd)
            V12Stickers[k].payCd = Math.max(0, V12Stickers[k].payCd - dt);
    v12InteractAtCurrent(dt);
}
