// Gameplay uses world metres. Camera-relative coordinates exist only in scene().
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const radius = (actor, r) => actor.phase ? 0.9 : r.radius;
const squared = (a, b) => (a.x - b.x) ** 2 + (a.z - b.z) ** 2;

function hero(s, r) {
  const id = s.nextId++;
  return { id, x: s.x, z: s.distance, hp: r.heroHP, fireAt: s.tick + (id - 1) % r.gunCycles[s.weapon] };
}

function enemy(s, r, x, z, lane) {
  return { id: s.nextId++, x, z, lane, hp: r.enemyHP, target: 0, hitAt: -20, attackAt: 0 };
}

export function createState(spec, seed) {
  const r = spec.rules;
  const s = { tick: 0, rng: seed, nextId: 1, x: 0, distance: 0, weapon: 0, nodeIndex: 0, nodes: [],
    heroes: [], enemies: [], spawnIndex: 0, boss: null, phase: 'march', wipeAt: null, ctaAt: null, shots: [], bones: [] };
  s.heroes.push(hero(s, r));
  for (const [x, z, lane] of [[-2.4,-15,-1],[0,-11,0],[2.4,-15,1]]) s.enemies.push(enemy(s, r, x, z, lane));
  return s;
}

function formation(s, r) {
  const offsets = [0,-1,1,-2,2];
  const limit = r.street / 2 - r.radius;
  const slots = [];
  // Try the preferred side, then fill the nearest unoccupied slot on the inside of a curb.
  for (const offset of [...offsets,-3,3,-4,4]) {
    const x = s.x + offset*r.spacing;
    if (x >= -limit && x <= limit && slots.length < 5) slots.push(x);
  }
  for (let i = 0; i < s.heroes.length; i++) {
    s.heroes[i].x = slots[i % 5];
    s.heroes[i].z = s.distance + Math.floor(i / 5) * r.spacing;
  }
}

function stations(s, r, api) {
  const n = r.nodes[s.nodeIndex];
  if (!n || s.distance < n.z) return;
  const before = s.heroes.length;
  const acquired = Math.abs(s.x - n.x) <= (n.type === 'weapon' ? 0.75 : 1.2);
  if (acquired && n.type === 'weapon') s.weapon = n.value;
  if (acquired && n.type !== 'weapon') {
    const count = Math.min(r.capacity, n.type === 'add' ? before + n.value : before * n.value);
    while (s.heroes.length < count) s.heroes.push(hero(s, r));
  }
  const result = { nodeId: n.id, outcome: acquired ? 'collected' : 'missed',
    aliveBefore: before, aliveAfter: s.heroes.length, weaponTier: s.weapon };
  s.nodes.push(result);
  s.nodeIndex++;
  api.emit('node', result);
}

function spawn(s, r, api) {
  const target = Math.floor(3 + (r.horde - 3) * clamp((s.distance - 12) / 12, 0, 1));
  if (s.distance >= 12 && s.enemies.length < target) {
    const lane = s.spawnIndex % 3 - 1;
    const x = lane * 3.55 + (api.random() - 0.5) * 1.15;
    const z = s.distance - 15.45 - api.random() * 0.9;
    if (!s.enemies.some(e => (e.x-x)**2 + (e.z-z)**2 < (2*r.radius)**2)) {
      s.enemies.push(enemy(s,r,x,z,lane));
      s.spawnIndex++;
    }
  }
  if (!s.boss && s.distance >= r.bossAt) {
    s.boss = { id: s.nextId++, x: 0, z: s.distance - 14, hp: r.bossHP, phase: 'approach', target: 0,
      phaseAt: s.tick, swingAt: -100, struck: [], arm: 0, hitAt: -20 };
    api.emit('boss-enter', { id: s.boss.id, hp: s.boss.hp });
  }
}

function pursue(e, target, s, r) {
  e.target = target.id;
  const rad = radius(e, r);
  const dz = s.distance - rad - e.z, dx = target.x - e.x;
  const speed = e.phase === 'mutated' ? r.mutatedSpeed : r.enemySpeed;
  const factor = Math.min(1, speed / (60 * (Math.hypot(dx,dz) || 1)));
  e.x = clamp(e.x + dx*factor, -r.street/2+rad, r.street/2-rad);
  e.z = Math.min(s.distance - rad, e.z + Math.max(0,dz)*factor);
}

function enemyMovement(s, r) {
  const front = s.heroes.slice(0,5).sort((a,b) => a.x-b.x);
  const ordered = s.enemies.slice().sort((a,b)=>b.z-a.z || a.id-b.id);
  for (let i=0;i<ordered.length;i++) {
    const e=ordered[i], previousZ=e.z;
    const seat = e.lane < 0 ? 0 : e.lane > 0 ? front.length-1 : Math.floor(front.length/2);
    pursue(e,front[seat],s,r);
    for (let j=0; j<i; j++) {
      const other=ordered[j], dx=e.x-other.x, dz=other.z-e.z;
      const gap=r.radius*2;
      if (Math.abs(dx)>=gap || dz>gap) continue;
      const side = Math.sign(dx) || (e.id%2 ? 1 : -1);
      e.x=clamp(e.x+side*(gap-Math.abs(dx))*0.22,-r.street/2+r.radius,r.street/2-r.radius);
      if (Math.abs(dx)<gap) e.z=Math.max(previousZ,Math.min(e.z,other.z-Math.sqrt(gap*gap-dx*dx)));
    }
  }
  if (s.boss) pursue(s.boss,s.heroes[0],s,r);
}

function targetOf(s, h, r) {
  const limit = r.range * r.range;
  if (s.boss && squared(s.boss,h) < limit) return s.boss;
  let d = limit, target = null;
  for (const e of s.enemies) {
    const v = squared(e,h);
    if (v < d && e.hp > 0) { d = v; target = e; }
  }
  return target;
}

// Intersect a horizontal round collider at the actual beam height. A head-high boss shot
// passes over shorter skeletons once it clears their silhouette.
function fire(s, h, r, api) {
  const target = targetOf(s,h,r);
  const x = h.x, z = h.z - 0.23, y = 1.15;
  const dx = target ? target.x-x : 0, dz = target ? target.z-z : -1;
  const distance = Math.hypot(dx,dz) || 1;
  const ux = dx/distance, uz = dz/distance;
  const slope = ((target?.phase ? 4.8 : 1.08) - y) / distance;
  const stop = s.weapon === 2 ? 2 : 1;
  const hits = [];
  function test(e) {
    if (!e || e.hp <= 0) return;
    const rad = radius(e,r), ex = e.x-x, ez = e.z-z;
    const proj = ux*ex + uz*ez, side = ex*uz - ez*ux;
    if (proj <= 0 || proj-rad > r.range || Math.abs(side)>rad) return;
    const broad = api.physics.ray(x,z,ux*r.range,uz*r.range,
      {minX:e.x-rad,maxX:e.x+rad,minZ:e.z-rad,maxZ:e.z+rad});
    if (!broad) return;
    const t = proj - Math.sqrt(rad*rad - side*side);
    if (t<0 || t>r.range || y+slope*t > (e.phase ? r.bossHeight : r.enemyHeight)) return;
    hits.push({e,t});
  }
  for (const e of s.enemies) test(e);
  test(s.boss);
  hits.sort((a,b) => a.t-b.t || a.e.id-b.e.id);
  const end = hits.length ? hits[Math.min(stop,hits.length)-1].t : r.range;
  s.shots.push({ id: h.id, born: s.tick, x, z, x2: x+ux*end, z2: z+uz*end, y2: y+slope*end });
  api.emit('shot', {sourceId:h.id, weapon:s.weapon});
  for (const {e} of hits.slice(0,stop)) {
    if (e.phase === 'recover') continue;
    const damage = e.phase === 'mutated' ? r.mutatedArmorDamage : r.damage;
    const prev = e.hp;
    // Extreme routes have no designed victory state. Only a living boss can keep attacking.
    e.hp = Math.max(0, e.hp-damage);
    e.hitAt = s.tick;
    api.emit('hit',{ sourceId:h.id, targetId:e.id, damage:prev-e.hp, hpAfter:e.hp });
    if (e.phase === 'approach' && prev > r.healAt && e.hp <= r.healAt) {
      e.hp = r.healAt; e.phase = 'recover'; e.phaseAt = s.tick;
      api.emit('boss-recover',{hpBefore:prev,hpAfter:e.hp});
    }
    if (e.hp === 0) {
      s.bones.push({ id:e.id, x:e.x, z:e.z, born:s.tick });
      api.emit('enemy-down',{sourceId:h.id,targetId:e.id});
    }
  }
}

function damageHero(s,h,amount,source,api) {
  if (!h || h.hp <= 0) return;
  h.hp = Math.max(0,h.hp-amount);
  api.emit('hurt',{sourceId:source.id,targetId:h.id,damage:amount,hpAfter:h.hp,
    sourceX:source.x,sourceZ:source.z,targetX:h.x,targetZ:h.z});
  if (!h.hp) api.emit('hero-down',{sourceId:source.id,targetId:h.id});
}

function counterAttack(s,r,api) {
  for (const e of s.enemies) {
    if (e.attackAt>s.tick || e.z < s.distance-0.49) continue;
    const victim = s.heroes.find(h => h.hp>0 && squared(e,h) <= (r.radius*2)**2);
    if (victim) { damageHero(s,victim,1,e,api); e.attackAt = s.tick+60; }
  }
  const b = s.boss;
  if (!b || b.hp === 0) return;
  if (b.phase === 'recover') {
    const age = s.tick-b.phaseAt;
    b.hp = r.healAt + Math.floor((r.healTo-r.healAt)*age/r.healTicks);
    if (age>=r.healTicks) {
      b.phase='mutated'; b.phaseAt=s.tick;
      api.emit('boss-mutated',{hpAfter:b.hp});
    }
  }
  if (b.phase !== 'mutated') return;
  if (s.tick-b.swingAt>=r.swingPeriod && b.z >= s.distance-2.3) {
    b.swingAt=s.tick; b.struck=[]; api.emit('boss-swing',{id:b.id});
  }
  const age=s.tick-b.swingAt;
  b.arm=clamp((age-r.telegraph)/r.activeTicks,0,1);
  if (age<r.telegraph || age>=r.telegraph+r.activeTicks) return;
  const handX = b.x + (2*b.arm-1)*r.bossSpan/2;
  // Contact the front of a hero's capsule, with the outermost hand held at the defence line.
  const handZ = Math.min(s.distance, b.z+1.65);
  for (const h of s.heroes) if (!b.struck.includes(h.id) &&
      Math.abs(handX-h.x) <= r.radius+0.4 && Math.abs(handZ-h.z) <= r.radius) {
    damageHero(s,h,3,b,api); b.struck.push(h.id);
  }
}

export function update(s,input,api,spec) {
  const r=spec.rules;
  if (s.wipeAt !== null) {
    if (s.ctaAt===null && s.tick-s.wipeAt===r.ctaDelay) {
      s.ctaAt=s.tick; s.phase='cta'; api.emit('cta',{alive:0});
    }
    return;
  }
  s.distance=s.tick*r.march/60;
  s.x=clamp(s.x+input[1]/127*r.strafe/60,-r.street/2+r.radius,r.street/2-r.radius);
  stations(s,r,api);
  formation(s,r);
  spawn(s,r,api);
  enemyMovement(s,r);
  s.shots=s.shots.filter(v=>s.tick-v.born<=3);
  s.bones=s.bones.filter(v=>s.tick-v.born<=22);
  for (const h of s.heroes) if (h.fireAt<=s.tick) {
    fire(s,h,r,api);
    h.fireAt=s.tick+r.gunCycles[s.weapon];
  }
  s.enemies=s.enemies.filter(e=>e.hp>0);
  counterAttack(s,r,api);
  s.heroes=s.heroes.filter(h=>h.hp>0);
  if (!s.heroes.length) {
    s.wipeAt=s.tick; s.phase='wiped'; api.emit('wipe',{alive:0});
  }
}

export function bot(s,spec) {
  const n=spec.rules.nodes[s.nodeIndex];
  const target=n ? n.x : Math.sin(s.tick/95)*0.58;
  return [s.tick+1,clamp(Math.round((target-s.x)*260),-127,127),0,0];
}

export function scene(s,spec) {
  const c=spec.skin,r=spec.rules,items=[];
  function add(id,kind,x,z,w,h,d,color,extras) {
    items.push({id,kind,x,z:z-s.distance,w,h,d,color,...extras});
  }
  const section=Math.floor(s.distance/4);
  for(let i=section-5;i<=section+3;i++) {
    add('p'+i,'road',0,i*4,9,0.08,4,c.road);
    for (const side of [-1,1]) {
      add('walk'+i+side,'road',side*5.55,i*4,2.1,0.19,4,'#8b8d88');
      add('b'+i+side,'building',side*6.8,i*4,0.85,1.5+Math.abs(i+side)%3*0.65,3.7,c.building);
      if((i+side)%3===0) add('a'+i+side,'barricade',side*4.95,i*4,0.68,0.61,0.38,'#e7ae56');
    }
  }
  for(const n of r.nodes.slice(s.nodeIndex)) if (n.z-s.distance<10) {
    const gun=n.type==='weapon', label=gun ? (n.value===1?'MK I':'MK II') : (n.type==='add'?'+':'×')+n.value;
    const gateColor=n.type==='multiply'?(c.powerGate||c.gate):c.gate;
    const gateWidth=c.lookdev?3.05:2.4;
    add(n.id,gun?'weapon':'gate',n.x,n.z,gun?1.5:gateWidth,gun?1.65:2.45,0.24,gun?c.weapon:gateColor,{label});
    if(c.lookdev && !gun)add(n.id+'-light','field',n.x,n.z,gateWidth*.94,2.4,.1,gateColor);
  }
  for(const h of s.heroes) add(h.id,'hero',h.x,h.z,c.lookdev?.82:.62,r.heroHeight,c.lookdev?.73:.52,c.hero,{weapon:s.weapon,leader:h===s.heroes[0]});
  const targetPositions=new Map(s.heroes.map(h=>[h.id,h]));
  function facing(e){
    const to=targetPositions.get(e.target);
    return to?Math.atan2(to.x-e.x,to.z-e.z):0;
  }
  for(const e of s.enemies) add(e.id,'enemy',e.x,e.z,0.57,r.enemyHeight,0.48,c.enemy,{rot:facing(e),hit:clamp(1-(s.tick-e.hitAt)/5,0,1)});
  const b=s.boss;
  if (b && b.hp>0) add(b.id,'boss',b.x,b.z,r.bossSpan,r.bossHeight,1.75,b.phase==='approach'?c.boss:c.mutated,
    {rot:facing(b),mutated:b.phase==='mutated',arm:b.arm,hpRatio:b.hp/r.bossHP,hit:clamp(1-(s.tick-b.hitAt)/4,0,1)});
  for(const t of s.shots) add('t'+t.id,'tracer',t.x,t.z,0.035,0.045,0.05,c.tracer,{x2:t.x2,z2:t.z2-s.distance,y:1.15,y2:t.y2});
  for(const e of s.bones) add('d'+e.id,'debris',e.x,e.z,0.48,0.23,0.38,c.enemy,{rot:e.id%6});
  if(c.lookdev){
    for(const t of s.shots){
      const flash=1.0-(s.tick-t.born)/5;
      add('m'+t.id,'flare',t.x,t.z-.15,1.45*flash,.02,1.12*flash,'#ff8c31',{y:1.19,rot:t.id});
      add('f'+t.id,'flare',t.x,t.z-.15,.81*flash,.02,.72*flash,'#fffad2',{y:1.21,rot:t.id});
    }
    for(const e of s.bones){
      const age=(s.tick-e.born)/22;
      for(let i=0;i<3;i++){
        const a=e.id+i*Math.PI*2/3,rad=.22+age*.83,st=(1-age)*.46+.03;
        add('v'+e.id+'-'+i,'flare',e.x+Math.cos(a)*rad,e.z+Math.sin(a)*rad,st,.02,st,
          i===1?'#ffae54':'#f05e66',{y:.3+Math.sin(age*Math.PI)*.7});
      }
    }
    // One readable impact callout at a time, anchored to an actual hit.
    const hit=s.enemies.find(e=>s.tick-e.hitAt>=0 && s.tick-e.hitAt<12);
    if(hit)add('damage','impact-number',hit.x+.47,hit.z,.5,1,.4,c.weapon,
      {y:.93+(s.tick-hit.hitAt)*.047,label:'−'+r.damage});
  }
  const hud={title:spec.title,subtitle:c.lookdev?'SQUAD  /  MK '+(s.weapon+1):'SQUAD '+s.heroes.length+'  /  MK '+(s.weapon+1),
    commercial:c.lookdev,squad:s.heroes.length,progress:s.nodeIndex/r.nodes.length};
  if(b) hud.hp=b.hp/r.bossHP;
  if(s.phase==='cta') hud.cta=c.lookdev?'PLAY AGAIN':'TRY AGAIN';
  return {items,focusZ:0,travel:s.distance,hud};
}
