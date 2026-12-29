"use strict";
let V12Whirl = null;
let V12FormFx = null;
function v12HeroSpeed() { return V12Form === 'youjin' ? V12Cfg.hero.speedYouJin : V12Cfg.hero.speedWorld; }
function v12SetHeroForm(form) {
    V12Form = form;
    V12Hero.form = form;
    if (!V12HeroRoot)
        return;
    V12HeroRoot.userData.form = form;
    const color = form === 'youjin' ? 0xd59b28 : form === 'lingNai' ? 0xe4a5ca : 0x3478bd;
    V12HeroRoot.traverse((o) => { if (o.material && o.userData.tint)
        o.material.color.setHex(color); });
    if (form === 'youjin' && !V12Whirl) {
        V12Whirl = new THREE.Mesh(new THREE.TorusGeometry(2.8, .12, 8, 32), v12Mat(0xf6c72e, 0x8b5e00));
        V12Whirl.rotation.x = Math.PI / 2;
        V12Whirl.position.y = .35;
        V12HeroRoot.add(V12Whirl);
    }
    if (form !== 'youjin' && V12Whirl) {
        V12HeroRoot.remove(V12Whirl);
        V12Whirl = null;
    }
    if (form === 'lingNai' && !V12FormFx) {
        V12FormFx = new THREE.Mesh(new THREE.TorusGeometry(1.8, .1, 8, 24), v12Mat(0xffc8f1, 0x844d72));
        V12FormFx.rotation.x = Math.PI / 2;
        V12FormFx.position.y = .6;
        V12HeroRoot.add(V12FormFx);
    }
    if (form !== 'lingNai' && V12FormFx) {
        V12HeroRoot.remove(V12FormFx);
        V12FormFx = null;
    }
}
function v12SyncBearDamage(b) { }
function v12BearDie(b) {
    if (!b.userData.alive)
        return;
    b.userData.alive = false;
    b.visible = false;
    b.userData.respawn = V12WorldTime + V12Cfg.bear.respawnDelay;
    v12MakeDrop([b.position.x, b.position.z]);
    v12Emit('bearDefeated');
}
function v12DamageHero(amount) { if (V12Locked || V12Cta)
    return; V12Hp = Math.max(0, V12Hp - amount); if (V12Hp <= 0)
    v12Fail(); }
function v12UpdateBears(dt) {
    let nearest = null, nearestD = Infinity, attacker = null, attackerD = Infinity;
    for (const b of V12Bears) {
        if (b.name === 'giantWhiteBear')
            continue;
        if (!b.userData.alive) {
            if (b.userData.respawn && V12WorldTime >= b.userData.respawn) {
                b.userData.alive = true;
                b.visible = true;
                b.userData.hp = 6;
                v12SyncBearDamage(b);
                b.userData.respawn = 0;
            }
            continue;
        }
        const dx = V12Hero.x - b.position.x, dz = V12Hero.z - b.position.z, d = Math.hypot(dx, dz);
        if (d < nearestD) {
            nearest = b;
            nearestD = d;
        }
        // v1.2.8 art: always face hero when alive (readable white bear orientation)
        b.rotation.y = Math.atan2(dz, -dx);
        if (b.userData.bar?.visible)
            b.userData.bar.rotation.y = -Math.PI / 2 - b.rotation.y;
        if (V12Hero.x < V12Cfg.hero.homeLineX && d <= V12Cfg.bear.dis_bear) {
            if (d > V12Cfg.bear.dis_atk_bear) {
                const n = d || 1;
                b.position.x += (dx / n) * dt * 2.4;
                b.position.z += (dz / n) * dt * 2.4;
            }
            else if (d < attackerD) {
                attacker = b;
                attackerD = d;
            }
        }
        else {
            b.position.x += (b.userData.home[0] - b.position.x) * Math.min(1, dt * 2);
            b.position.z += (b.userData.home[1] - b.position.z) * Math.min(1, dt * 2);
        }
    }
    if (attacker) {
        attacker.userData.attackCd -= dt;
        if (attacker.userData.attackCd <= 0) {
            attacker.userData.attackCd = 1;
            v12DamageHero(V12Combat.atk_bear);
        }
    }
    // v1.2.1: hero swing = sector AoE (CONFIG.v12.attack), youjin whirlwind = original per-tick AI (CONFIG.v12.whirlwind, v1.2.2)
    const W = V12Cfg.whirlwind, A = V12Cfg.attack, outside = V12Hero.x < V12Cfg.hero.homeLineX;
    if (V12Form === 'youjin') {
        V12YJ.t += dt * W.tickHz;
        if (V12YJ.phase === 'normal' && V12YJ.t >= W.normal_ticks) {
            V12YJ.phase = 'whirl';
            V12YJ.t = 0;
            V12YJ.acc = 0;
            V12YJ.epHits = 0;
            V12YJ.epBears = new Set();
        }
        else if (V12YJ.phase === 'whirl' && V12YJ.t >= W.whirl_ticks) {
            V12YJ.phase = 'normal';
            V12YJ.t = 0;
            v12EndWhirlEpisode();
        }
    }
    const whirling = V12Form === 'youjin' && V12YJ.phase === 'whirl' && outside;
    V12YJ.active = whirling;
    V12YJ.chasing = false;
    // v1.2.2: original per-tick whirlwind (bundle.js L31812-31830), run on a fixed 1/60 s game-time tick so time scale does not change hit counts
    if (whirling) {
        V12YJ.acc += dt * W.tickHz;
        let n = 0;
        while (V12YJ.acc >= 1 && n < 32) {
            V12YJ.acc -= 1;
            n++;
            v12WhirlTick();
        }
    }
    else if (nearest && nearestD <= A.radius) {
        V12Hero.attackCd -= dt;
        if (V12Hero.attackCd <= 0) {
            V12Hero.attackCd = V12Combat.attackCooldown;
            const a0 = Math.atan2(nearest.position.z - V12Hero.z, nearest.position.x - V12Hero.x);
            const lim = A.angle_daXiong * Math.PI / 180;
            const hit = V12Bears.filter((b) => { if (b.name === 'giantWhiteBear' || !b.userData.alive)
                return false; const dx = b.position.x - V12Hero.x, dz = b.position.z - V12Hero.z; if (Math.hypot(dx, dz) > A.radius)
                return false; let da = Math.atan2(dz, dx) - a0; while (da > Math.PI)
                da -= 2 * Math.PI; while (da < -Math.PI)
                da += 2 * Math.PI; return Math.abs(da) <= lim + 1e-6; })
                .sort((p, q) => Math.hypot(p.position.x - V12Hero.x, p.position.z - V12Hero.z) - Math.hypot(q.position.x - V12Hero.x, q.position.z - V12Hero.z)).slice(0, A.max_atk_xiong);
            if (V12Axe)
                V12Axe.userData.swing = .24;
            if (!V12Hero.moving && V12HeroRoot)
                V12HeroRoot.rotation.y = Math.atan2(-(nearest.position.z - V12Hero.z), nearest.position.x - V12Hero.x);
            V12Fx.swings++;
            V12Fx.lastSwingHits = hit.length;
            V12Fx.maxSwingHits = Math.max(V12Fx.maxSwingHits, hit.length);
            const before = V12Fx.chunksSpawned;
            hit.forEach((b) => v12HitBear(b, V12Combat.atk_fuTou));
            if (V12Stage === 'S0' && hit.length) {
                V12Stage = 'S1';
                V12Fx.firstHitBears = hit.length;
                V12Fx.firstHitChunks = V12Fx.chunksSpawned - before;
                v12Emit('firstHit');
            }
        }
    }
    if (V12YJ.chasing && V12HeroRoot && V12YJ.target)
        V12HeroRoot.rotation.y = Math.atan2(-(V12YJ.target.position.z - V12Hero.z), V12YJ.target.position.x - V12Hero.x);
    V12Fx.yjChasing = V12YJ.chasing;
    V12Fx.curWhirlHits = V12YJ.phase === 'whirl' ? V12YJ.epHits : 0;
    if (V12Whirl) {
        V12Whirl.visible = whirling;
        if (whirling)
            V12Whirl.rotateZ(dt * V12Cfg.youjin.ani_speed_xuanfeng * Math.PI * 2);
    }
    if (V12Form === 'lingNai')
        V12FormFx?.rotateZ(dt * 1.8);
    v12UpdateChunks(dt);
    for (let i = V12Drops.length - 1; i >= 0; i--) {
        const d = V12Drops[i];
        if (d.userData.flying)
            continue;
        if (v12Dist(V12Hero.x, V12Hero.z, [d.position.x, d.position.z]) <= (V12Form === 'youjin' ? V12Cfg.whirlwind.meat_get_rand : V12Cfg.hero.meat_get_rand) && V12Carry.leg < V12Cfg.hero.max_meat_tui_tai) {
            d.removeFromParent();
            V12Drops.splice(i, 1);
            V12Carry.leg++;
            v12Emit('legPickup');
        }
    }
    if (V12Hero.x > V12Cfg.hero.homeLineX && V12Hp < 60) {
        V12Hp = 60;
        V12Hero.regen = 0;
    }
}
function v12MoveActor(g, target, speed, dt) { const dx = target[0] - g.position.x, dz = target[1] - g.position.z, d = Math.hypot(dx, dz); if (d < .05) {
    g.position.x = target[0];
    g.position.z = target[1];
    return true;
} const s = Math.min(d, speed * dt); g.position.x += dx / d * s; g.position.z += dz / d * s; g.rotation.y = Math.atan2(-dz, dx); return false; }
const V12QueueOrder = [];
let V12Serving = null;
function v12CustomerTarget(g) { const q = V12Cfg.queue, u = g.userData; if (u.phase === 'queue') {
    const i = V12QueueOrder.indexOf(g);
    return q.slots[Math.max(0, Math.min(q.slots.length - 1, i))];
} if (u.phase === 'tocounter')
    return q.toCounterPath[u.path]; if (u.phase === 'exit')
    return q.exitPath[u.path]; return null; }
function v12UpdateCustomers(dt) {
    if (!V12QueueOrder.length && !V12Serving)
        V12Customers.forEach((g) => { g.userData.phase = 'queue'; V12QueueOrder.push(g); });
    const q = V12Cfg.queue;
    const heroIn = v12NearZone(q.sellNeedsHeroInZone);
    for (const g of V12Customers) {
        const u = g.userData;
        if (!u.active)
            continue;
        u.wait += dt;
        if (u.phase === 'queue') {
            const atSlot = v12MoveActor(g, v12CustomerTarget(g), 4, dt);
            if (atSlot && !V12Serving && V12QueueOrder[0] === g) {
                V12QueueOrder.shift();
                V12Serving = g;
                u.phase = 'tocounter';
                u.path = 0;
                u.wait = 0;
            }
        }
        else if (u.phase === 'tocounter') {
            if (v12MoveActor(g, v12CustomerTarget(g), 4, dt)) {
                if (u.path < q.toCounterPath.length - 1)
                    u.path++;
                else {
                    u.phase = 'serve';
                    u.wait = 0;
                    g.rotation.y = Math.PI;
                }
            }
        }
        else if (u.phase === 'serve') {
            if (heroIn && V12Table.counter > 0 && u.wait >= .25) {
                u.wait = 0;
                u.need--;
                u.carry++;
                V12Table.counter--;
                v12Transit(V12Cfg.stations.counter_shoumaizhuo, [g.position.x, g.position.z], 0x8d3f2d, .2);
                if (u.need <= 0) {
                    u.phase = 'exit';
                    u.path = 0;
                    u.wait = 0;
                    V12Serving = null;
                    v12SpawnCashDrop();
                    v12Emit('sale');
                }
            }
        }
        else if (u.phase === 'exit') {
            if (v12MoveActor(g, v12CustomerTarget(g), 4.5, dt)) {
                if (u.path < q.exitPath.length - 1)
                    u.path++;
                else {
                    g.position.set(q.enter[0], 0, q.enter[1]);
                    u.phase = 'queue';
                    u.path = 0;
                    u.need = q.buyPerCustomer;
                    u.carry = 0;
                    u.wait = 0;
                    V12QueueOrder.push(g);
                }
            }
        }
    }
}
function v12UpdateHeroVisual(dt) {
    if (!V12HeroRoot)
        return;
    V12HeroRoot.position.x += (V12Hero.x - V12HeroRoot.position.x) * Math.min(1, dt * 18);
    V12HeroRoot.position.z += (V12Hero.z - V12HeroRoot.position.z) * Math.min(1, dt * 18);
    if (V12Hero.moving) {
        const p = V12MoveRoute[0] || [V12Hero.targetX, V12Hero.targetZ];
        V12HeroRoot.rotation.y = Math.atan2(-(p[1] - V12Hero.z), p[0] - V12Hero.x);
    }
    if (V12Hero.moving)
        V12HeroRoot.rotation.z = Math.sin(V12WorldTime * 16) * .04;
    if (V12Axe && V12Axe.userData.swing > 0) {
        V12Axe.userData.swing -= dt;
        V12Axe.rotation.z = -Math.sin((.24 - V12Axe.userData.swing) * 13) * 1.1;
    }
    else if (V12Axe)
        V12Axe.rotation.z = 0;
    if (Number(V12Hero.shooFeedbackUntil || 0) > V12WorldTime) {
        const t = V12WorldTime - Number(V12Hero.shooFeedbackAt || 0);
        V12HeroRoot.rotation.z = Math.sin(t * 28) * .14;
        if (V12Axe)
            V12Axe.rotation.z = -.8 - .45 * Math.sin(t * 24);
    }
    else if (!V12Hero.moving)
        V12HeroRoot.rotation.z = 0;
}
function v12Fail() {
    if (V12FailPanel || V12Cta)
        return;
    V12FailCount++;
    V12Locked = true;
    V12FailPanel = document.createElement('div');
    V12FailPanel.style.cssText = 'position:fixed;inset:0;display:flex;align-items:center;justify-content:center;z-index:20;background:#17324d66;font:800 22px system-ui;color:#17324d;';
    const card = document.createElement('div');
    card.style.cssText = 'background:#fff8e8;border-radius:20px;padding:24px;text-align:center;min-width:220px;';
    card.innerHTML = '<div>Defeat</div>';
    const btn = document.createElement('button');
    btn.style.cssText = 'margin-top:14px;border:0;border-radius:14px;padding:10px 18px;background:#4cba70;color:white;font-weight:800;';
    btn.textContent = V12FailCount >= 2 ? 'Download' : 'Revive';
    card.appendChild(btn);
    V12FailPanel.appendChild(card);
    document.body.appendChild(V12FailPanel);
    if (V12FailCount >= 3) {
        V12Cta = true;
        V12Locked = true;
        smoud.cta();
        return;
    }
    btn.onclick = () => { if (V12FailCount === 1) {
        V12Hp = 60;
        V12FailPanel?.remove();
        V12FailPanel = null;
        V12Locked = false;
    }
    else {
        V12Cta = true;
        V12Locked = true;
        smoud.cta();
    } };
}
// ---- v1.2.1 hit feedback: red meat chunks pop out of the bear on every hit; dropped leg flies out in an arc ----
const V12Fx = { chunksSpawned: 0, firstHitChunks: 0, firstHitBears: 0, swings: 0, lastSwingHits: 0, maxSwingHits: 0, whirlEpisodes: 0, lastWhirlHits: 0, maxWhirlHits: 0, maxWhirlDistinct: 0, curWhirlHits: 0, whirlHitsTotal: 0, chaseTicks: 0, yjChasing: false, liveChunks: 0, firstPickupCash: null, firstPickupT: null, firstPickupBills: null };
const V12YJ = { phase: 'normal', t: 0, acc: 0, active: false, chasing: false, target: null, epHits: 0, epBears: new Set() };
const V12Chunks = [];
let V12ChunkGeo = null, V12ChunkMat = null;
function v12SpawnChunks(x, z, n) {
    if (!V12ChunkGeo) {
        V12ChunkGeo = new THREE.BoxGeometry(.42, .32, .36);
        V12ChunkMat = v12Mat(0xd23a2e, 0x3a0000);
    }
    for (let i = 0; i < n; i++) {
        const m = new THREE.Mesh(V12ChunkGeo, V12ChunkMat);
        m.name = 'meatChunk';
        m.position.set(x, 2.2, z);
        V12Scene.add(m);
        const ang = Math.random() * Math.PI * 2, sp = 2.5 + Math.random() * 2.5;
        V12Chunks.push({ m, vx: Math.cos(ang) * sp, vz: Math.sin(ang) * sp, vy: 7 + Math.random() * 3, life: 0, rot: (Math.random() - .5) * 12 });
        V12Fx.chunksSpawned++;
    }
}
function v12UpdateChunks(dt) {
    for (let i = V12Chunks.length - 1; i >= 0; i--) {
        const c = V12Chunks[i];
        c.life += dt;
        c.vy -= 24 * dt;
        c.m.position.x += c.vx * dt;
        c.m.position.z += c.vz * dt;
        c.m.position.y = Math.max(.18, c.m.position.y + c.vy * dt);
        c.m.rotation.x += c.rot * dt;
        c.m.rotation.z += c.rot * dt;
        if (c.m.position.y <= .18) {
            c.vx *= .6;
            c.vz *= .6;
        }
        if (c.life > 1.1) {
            c.m.removeFromParent();
            V12Chunks.splice(i, 1);
        }
    }
    for (const d of V12Drops) {
        const u = d.userData;
        if (!u.flying)
            continue;
        u.ft += dt;
        const p = Math.min(1, u.ft / .45);
        d.position.x = v12Lerp(u.from[0], u.to[0], p);
        d.position.z = v12Lerp(u.from[1], u.to[1], p);
        d.position.y = .35 + Math.sin(p * Math.PI) * 3.2 + (1 - p) * 1.6;
        d.rotation.z = p * 6;
        if (p >= 1) {
            u.flying = false;
            d.position.y = .35;
            d.rotation.z = .25;
        }
    }
    V12Fx.liveChunks = V12Chunks.length;
}
function v12HitBear(b, dmg, chunks = 4) { b.userData.hp -= dmg; b.userData.hurtUntil = V12WorldTime + V12Cfg.whirlwind.hurtCooldown; v12SyncBearDamage(b); if (V12Chunks.length < 160)
    v12SpawnChunks(b.position.x, b.position.z, chunks); if (b.userData.hp <= 0)
    v12BearDie(b); }
// GetNearNotHurtBear (bundle.js L7635-7654): nearest alive bear that is not in its 0.1 s hurt window
function v12NearNotHurtBear() { let best = null, bd = Infinity; for (const b of V12Bears) {
    if (b.name === 'giantWhiteBear' || !b.userData.alive || (b.userData.hurtUntil || 0) > V12WorldTime)
        continue;
    const d = Math.hypot(b.position.x - V12Hero.x, b.position.z - V12Hero.z);
    if (d < bd) {
        bd = d;
        best = b;
    }
} return best ? { b: best, d: bd } : null; }
function v12WhirlTick() {
    const W = V12Cfg.whirlwind;
    const q = v12NearNotHurtBear();
    if (!q)
        return;
    V12YJ.target = q.b;
    if (q.d < W.range) {
        v12HitBear(q.b, V12Combat.atk_fuTou, 2);
        V12YJ.epHits++;
        V12YJ.epBears.add(q.b.name);
        V12Fx.whirlHitsTotal++;
        V12Fx.maxWhirlHits = Math.max(V12Fx.maxWhirlHits, V12YJ.epHits);
        V12Fx.maxWhirlDistinct = Math.max(V12Fx.maxWhirlDistinct, V12YJ.epBears.size);
        if (V12YJ.epHits === 1)
            v12Emit('whirlHit');
    }
    else if (W.control === 'ai') {
        const s = Math.min(W.speed_xuan_feng, q.d);
        V12Hero.x += (q.b.position.x - V12Hero.x) / q.d * s;
        V12Hero.z += (q.b.position.z - V12Hero.z) / q.d * s;
        V12YJ.chasing = true;
        V12Fx.chaseTicks++;
    }
}
function v12EndWhirlEpisode() { if (V12YJ.epHits > 0) {
    V12Fx.whirlEpisodes++;
    V12Fx.lastWhirlHits = V12YJ.epHits;
} V12YJ.epHits = 0; V12YJ.epBears = new Set(); }
