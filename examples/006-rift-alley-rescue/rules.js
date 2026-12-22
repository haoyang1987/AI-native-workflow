import {scenery,cast,bendChain,steer,fitBall} from './alley.js';
// The C libraries behind V8's transcendental functions differ between shipping
// Chromium and Node. Persist the same binary fixed-point values for the next
// integrator step, contact tests, ledger events and replay on both runtimes.
const snap=v=>Math.round(v*134217728)/134217728;
const snapPoint=p=>{p.x=snap(p.x);p.z=snap(p.z);};
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const dist=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z);
const near=(p,xy,r)=>Math.hypot(p.x-xy[0],p.z-xy[1])<=r;

export function createState(spec,seed) {
  const r=spec.rules, [x,z]=r.start;
  const s={tick:0,rng:seed,hero:{x,z},ball:{x:x+.32,z:z-.32,vx:0,vz:0},chain:[{x,z},{x:x+.32,z:z-.32}],
    angle:0,orbit:0,orbitAt:null,held:false,ballLevel:0,storeLevel:0,coins:0,bricks:0,stored:0,pad:null,dwell:0,
    walls:[],enemies:[],survivors:[],drops:[],sparks:[],phase:'rescue',ctaAt:null};
  for (const room of r.rooms) {
    const mid=(room.front+room.back)/2, half=r.wallHalfWidth, thick=r.wallThickness;
    function wall(side,x,z,w,d) {
      const id=room.id+'-'+side;
      s.walls.push({id,room:room.id,x,z,w,d,hp:id==='A-front'?1:2,hitAt:-99,contact:false,
        minX:x-w/2,maxX:x+w/2,minZ:z-d/2,maxZ:z+d/2});
    }
    wall('front',0,room.front,2*half,thick);
    wall('back',0,room.back,2*half,thick);
    for (const side of [-1,1]) {
      wall(side<0?'left':'right',side*half,mid,thick,room.front-room.back);
      s.enemies.push({id:room.id+'-bone'+side,room:room.id,x:side*1.25,z:mid-0.6,hp:1});
    }
    s.survivors.push({id:room.id,mode:'waiting',x:0,z:mid-0.35});
  }
  return s;
}

function slide(actor,dx,dz,solids,physics,radius) {
  function travel(mx,mz) {
    if (!mx&&!mz) return;
    const c=cast(physics,actor,mx,mz,radius,solids);
    const f=c?Math.max(0,c.t-0.0001):1;
    actor.x+=mx*f; actor.z+=mz*f;
  }
  travel(dx,0);travel(0,dz);
}

function drops(s,owner,type,count,point,api) {
  for (let i=0;i<count;i++) {
    const angle=(i/count+api.random()*0.06)*2*Math.PI;
    s.drops.push({id:owner+'/'+i,type,x:point.x+Math.cos(angle)*0.28,z:point.z+Math.sin(angle)*0.28,born:s.tick});
  }
}

function combat(s,hold,api,r,solids) {
  const h=s.hero,b=s.ball, old={x:b.x,z:b.z};
  const before=Math.atan2(b.z-h.z,b.x-h.x);
  if (hold && !s.held) {
    s.angle=before; s.orbit=0; s.orbitAt=null;
    api.emit('swing',{x:h.x,z:h.z});
  }
  if (hold) s.angle-=r.spin/60;
  const l=hold ? r.length : 0.65;
  api.physics.chainBall(b,h,{angle:s.angle,length:l,stiffness:r.stiffness,damping:r.damping});
  const active=hold && Math.hypot(b.vx,b.vz)>=4;
  const radius=r.ballRadius[s.ballLevel], dx=b.x-old.x, dz=b.z-old.z;
  const contact=cast(api.physics,old,dx,dz,radius,solids);
  const w=contact?.solid;
  if(w && active && w.hp>0 && !w.contact) {
    w.hp=Math.max(0,w.hp-(s.ballLevel===2?2:1)); w.hitAt=s.tick;
    const p={x:clamp(old.x+dx*contact.t,w.minX,w.maxX),z:clamp(old.z+dz*contact.t,w.minZ,w.maxZ)};
    snapPoint(p); api.emit('wall-hit',{targetId:w.id,x:p.x,z:p.z,hpAfter:w.hp});
    s.sparks.push({id:w.id,born:s.tick,...p});
    if(!w.hp) {
      api.emit('wall-break',{targetId:w.id,x:p.x,z:p.z});
      drops(s,w.id,'brick',r.brickPerWall,p,api);
    }
  }
  for(const wall of s.walls)wall.contact=w===wall && active;
  if(w && w.hp!==0) {
    const t=Math.max(0,contact.t-0.001);
    b.x=old.x+dx*t;b.z=old.z+dz*t;
    const inward=Math.min(0,b.vx*contact.nx+b.vz*contact.nz);
    b.vx-=1.35*inward*contact.nx;b.vz-=1.35*inward*contact.nz;
  }
  s.chain=bendChain(api.physics,h,b,solids,r.length);
  fitBall(api.physics,b,s.chain,radius,solids);
  b.vx=(b.x-old.x)*60;b.vz=(b.z-old.z)*60;
  const now=Math.atan2(b.z-h.z,b.x-h.x);
  if (hold) {
    s.orbit-=Math.atan2(Math.sin(now-before),Math.cos(now-before));
    s.orbit=snap(s.orbit);
    if (s.orbit>=2*Math.PI && s.orbitAt===null) {
      s.orbitAt=s.tick; api.emit('full-arc',{radians:s.orbit});
    }
  }
  for (const e of s.enemies) {
    if (e.hp<=0) continue;
    const room=r.rooms.find(v=>v.id===e.room);
    const d=dist(e,h);
    if (d>0.05 && h.z<room.front && h.z>room.back) {
      const v=Math.min(d,1.05/60)/d;
      slide(e,(h.x-e.x)*v,(h.z-e.z)*v,solids,api.physics,.22);
      e.x=clamp(e.x,-r.wallHalfWidth+0.4,r.wallHalfWidth-0.4);e.z=clamp(e.z,room.back+0.35,room.front-0.35);
    }
    if (!active || Math.abs(b.x-e.x)>radius+0.65 || Math.abs(b.z-e.z)>radius+0.65) continue;
    const hit=api.physics.sweepCircle(old.x,old.z,b.x-old.x,b.z-old.z,radius,
      {minX:e.x-0.21,maxX:e.x+0.21,minZ:e.z-0.21,maxZ:e.z+0.21});
    if(hit) {
      e.hp=0; drops(s,e.id,'coin',r.coinsPerEnemy,e,api);
      api.emit('enemy-down',{targetId:e.id,x:snap(e.x),z:snap(e.z)});
    }
  }
  s.held=hold;
}

function economy(s,api,r,solids) {
  s.drops=s.drops.filter(d=>{
    if (s.tick-d.born < (d.type==='brick'?24:1) || dist(d,s.hero)>r.pickup) return true;
    if (d.type==='brick' && s.bricks>=r.capacity[s.storeLevel]) return true;
    if(d.type==='coin') s.coins++; else s.bricks++;
    api.emit('pickup',{id:d.id,type:d.type}); return false;
  });
  if(near(s.hero,r.base,0.68)) {
    const amount=Math.min(s.bricks,r.capacity[s.storeLevel]-s.stored);
    s.stored+=amount; s.bricks-=amount;
    if(amount) api.emit('deposit',{amount,stored:s.stored});
  }
  const pad=near(s.hero,r.warehousePad,0.65)?'warehouse':near(s.hero,r.ballPad,0.65)?'ball':null;
  if(pad!==s.pad) s.dwell=0;
  s.pad=pad;
  if(!pad) return;
  if(++s.dwell!==r.dwellTicks) return;
  if(pad==='warehouse' && s.stored>=r.warehouseCost[s.storeLevel]) {
    s.stored-=r.warehouseCost[s.storeLevel++]; api.emit('upgrade',{type:pad,level:s.storeLevel+1});
  }
  if(pad==='ball' && s.coins>=r.ballCost[s.ballLevel]) {
    if(cast(api.physics,s.ball,0,0,r.ballRadius[s.ballLevel+1],solids)){s.dwell--;return;}
    s.coins-=r.ballCost[s.ballLevel++]; api.emit('upgrade',{type:pad,level:s.ballLevel+1});
  }
}

function escort(s,r,api,solids) {
  for (const p of s.survivors) {
    if (p.mode==='waiting' && dist(p,s.hero)<=r.rescueRadius && !s.enemies.some(e=>e.room===p.id&&e.hp>0)) {
      p.mode='following'; p.breadcrumbs=[{...s.hero}]; api.emit('escort',{id:p.id});
    }
    if (p.mode==='following') {
      const path=p.breadcrumbs;
      if(dist(path.at(-1),s.hero)>.18)path.push({...s.hero});
      while(path.length>1 && dist(path[0],p)<.13)path.shift();
      const d=dist(path[0],p),reach=Math.min(d,Math.max(0,dist(s.hero,p)-.83),2.75/60)/(d||1);
      slide(p,(path[0].x-p.x)*reach,(path[0].z-p.z)*reach,solids,api.physics,.22);
      if (near(p,r.base,1.6)) {p.mode='safe'; delete p.breadcrumbs; api.emit('rescue',{id:p.id});}
    }
  }
  if(s.survivors.every(p=>p.mode==='safe') && s.storeLevel===2 && s.ballLevel===2 &&
      s.stored===r.capacity[2] && !s.walls.some(w=>w.hp>0) && !s.enemies.some(e=>e.hp>0) && !s.ctaAt) {
    s.ctaAt=s.tick;s.phase='cta';api.emit('cta',{rescued:s.survivors.length});
  }
}

export function update(s,input,api,spec) {
  if (s.ctaAt) return;
  const r=spec.rules;
  const magnitude=Math.max(127,Math.hypot(input[1],input[2]));
  const solids=[...scenery(r),...s.walls];
  slide(s.hero,input[1]/magnitude*r.speed/60,input[2]/magnitude*r.speed/60,solids,api.physics,.27);
  combat(s,!!(input[3]&1),api,r,solids);
  economy(s,api,r,solids); escort(s,r,api,solids);
  snapPoint(s.hero);snapPoint(s.ball);
  s.angle=snap(s.angle);s.ball.vx=snap(s.ball.vx);s.ball.vz=snap(s.ball.vz);
  for(const p of s.chain)snapPoint(p);
  for(const e of s.enemies)snapPoint(e);
  for(const p of s.survivors){snapPoint(p);for(const q of p.breadcrumbs||[])snapPoint(q);}
  for(const d of s.drops)snapPoint(d);
  s.sparks=s.sparks.filter(e=>s.tick-e.born<14);
}

function nextGoal(s,r) {
  if (s.stored>=r.warehouseCost[s.storeLevel]) return r.warehousePad;
  if (s.coins>=r.ballCost[s.ballLevel] && s.hero.z>0.3) return r.ballPad;
  if (s.bricks>=r.capacity[s.storeLevel] && s.stored<r.capacity[s.storeLevel]) return r.base;
  const cur=s.survivors.find(p=>p.mode!=='safe');
  const room=cur ? r.rooms.find(v=>v.id===cur.id) : null;
  const walls=s.walls.filter(w=>w.hp>0 && (!room||w.room===room.id));
  const w=walls[0];
  if (w) {
    const side=w.w<w.d;
    const layout=r.rooms.find(q=>q.id===w.room);
    const z=side?(w.x<0?layout.front-0.45:layout.back+0.45):w.z+1.22;
    return [side?w.x-Math.sign(w.x)*1.22:0,z];
  }
  const e=s.enemies.find(e=>e.hp>0 && (!room||e.room===room.id));
  if(e) return [e.x-Math.sign(e.x||1)*1.6,e.z+1.05];
  // Recover every loose coin/brick from cleared rooms before advancing.
  const available=s.drops.filter(d=>(!room||d.id.startsWith(room.id)) && (d.type!=='brick'||s.bricks<r.capacity[s.storeLevel]));
  if (available.length) {
    const d=available.reduce((a,b)=>dist(a,s.hero)<dist(b,s.hero)?a:b);
    return [d.x,d.z];
  }
  if(cur?.mode==='waiting') return [cur.x,cur.z];
  if(cur?.mode==='following'||s.bricks) return r.base;
  if(s.coins>=r.ballCost[s.ballLevel]) return r.ballPad;
  return [s.hero.x,s.hero.z];
}
export function bot(s,spec) {
  const aim=steer(s,nextGoal(s,spec.rules),spec.rules);
  const dx=aim.x-s.hero.x,dz=aim.z-s.hero.z,d=Math.hypot(dx,dz);
  // Directional movement and swing are exactly the controls available to a hand player.
  return [s.tick+1,d>0.04?Math.round(127*dx/d):0,d>0.04?Math.round(127*dz/d):0,1];
}

export function scene(s,spec) {
  const c=spec.skin,r=spec.rules,items=[],h=s.hero;
  function add(id,kind,x,z,w,height,d,color,extra={}) {
    if (z-h.z<-18 || z-h.z>8) return;
    if(kind==='masonry'||kind==='timber'){
      const sn=Math.abs(Math.sin(extra.rot||0)),cs=Math.abs(Math.cos(extra.rot||0));
      const wx=(w*cs+d*sn)/2,wz=(w*sn+d*cs)/2,nearZ=z-wz-h.z;
      if(z+wz>h.z && Math.abs(x-h.x)<wx+.30){
        // Slice only the camera-facing wall when it would hide the upper body.
        // The ray from a point on the hero rises at tan(pitch) as it crosses the wall.
        const visibleTop=.68+Math.max(0,nearZ)*Math.tan(spec.view.pitch*Math.PI/180);
        height=Math.min(height,visibleTop-(extra.y||0));
        if(height<=0)return;
      }
    }
    items.push({id,kind,x,z:z-h.z,w,h:height,d,color,...extra});
  }
  for (let i=-6;i<=2;i++) {
    add('road'+i,'road',0,i*4,9.8,0.08,4,c.road);
  }
  function masonry(v,height,color,extra) {
    const alongZ=v.d>v.w;
    add(v.id,'masonry',v.x,v.z,alongZ?v.d:v.w,height,alongZ?v.w:v.d,color,{rot:alongZ?Math.PI/2:0,...extra});
  }
  for(const p of scenery(r)) {
    if(p.kind==='masonry')masonry(p,p.h,p.color);
    else if(p.kind==='table'){
      add(p.id,'timber',p.x,p.z,p.w,.10,p.d,p.color,{y:.75});
      for(const x of [-.47,.47])for(const z of [-.23,.23])add(p.id+x+z,'timber',p.x+x,p.z+z,.1,.75,.1,p.color);
    } else add(p.id,p.kind,p.x,p.z,p.w,p.id.startsWith('store-post')?r.roof[s.storeLevel]-.42:p.h,p.d,p.color);
  }
  const roofTop=r.roof[s.storeLevel];
  add('roof','timber',-3.25,3.62,2.82,.12,3.14,'#574942',{y:roofTop-.37});
  add('roof-ridge','timber',-3.25,3.62,.55,.25,3.14,'#996c51',{y:roofTop-.25});
  add('arch','timber',0,0,3.65,.37,.52,'#965040',{y:2.30,label:'RIFT'});
  add('arch-roof','timber',0,0,4.13,.27,.72,'#384844',{y:2.67});
  for (const [id,p,label] of [['stock',r.warehousePad,s.storeLevel<2?'STORE '+r.warehouseCost[s.storeLevel]:'STORE MAX'],['forge',r.ballPad,s.ballLevel<2?'FORGE '+r.ballCost[s.ballLevel]:'FORGE MAX'],['home',r.base,'CAMP']])
    add(id,'road',p[0],p[1],1.15,0.14,1.15,id==='forge'?c.gold:'#6ca29d',{label});
  for (const w of s.walls) if (w.hp>0)
    masonry(w,r.wallHeight,c.wall,{hit:Math.max(0,1-(s.tick-w.hitAt)/8)});
  const bearing={x:s.ball.x-h.x,z:s.ball.z-h.z};
  add('hero','hero',h.x,h.z,0.72,r.heroHeight,0.66,c.hero,{asset:'hero',rot:s.held?Math.atan2(bearing.x,bearing.z):0});
  for (const p of s.survivors) add('s'+p.id,'survivor',p.x,p.z,0.6,1.65,0.58,c.survivor,{asset:'survivor'});
  for (const e of s.enemies) if (e.hp>0) add(e.id,'enemy',e.x,e.z,0.65,1.59,0.5,c.enemy);
  const b=s.ball,reach=r.ballRadius[s.ballLevel]*2;
  add('ball','ball',b.x,b.z,reach,reach,reach,c.ball,{y:0.28});
  let prior=s.chain[0],along=0,link=0;
  const spans=s.chain.slice(1).map((p,i)=>dist(s.chain[i],p));
  const chainLength=spans.reduce((sum,q)=>sum+q,0);
  for(let k=0;k<spans.length;k++){
    const p=s.chain[k+1],span=spans[k];
    while(link<9 && (link+1)*chainLength/10<=along+span+1e-8) {
      const f=clamp(((link+1)*chainLength/10-along)/(span||1),0,1);
      add('link'+link,'chain',prior.x+(p.x-prior.x)*f,prior.z+(p.z-prior.z)*f,.12,.12,.14,'#cab68c',{y:.83-.046*link});
      link++;
    }
    prior=p;along+=span;
  }
  const [bw,bh,bd]=r.brickSize;
  for (const d of s.drops) {
    if(d.type==='coin')add(d.id,'coin',d.x,d.z,.26,.2,.23,c.gold);
    else add(d.id,'brick',d.x,d.z,bw,bh,bd,c.wall);
  }
  for(let i=0;i<s.bricks;i++)add('pack'+i,'brick',h.x+(Math.floor(i/6)-.5)*bw*.72,h.z+.26,bw,bh,bd,c.wall,{y:.65+(i%6)*bh});
  for(let i=0;i<s.stored;i++)add('store'+i,'brick',-4.18+(i%4)*.60,4.78-Math.floor(i/4)*.5,bw,bh,bd,c.wall,{y:.22});
  for (const e of s.sparks) for(let i=0;i<5;i++) {
    const t=(s.tick-e.born)/13;
    add(e.id+i,'debris',e.x+Math.cos(i*2)*t,e.z+Math.sin(i*2)*t,0.16,0.17,0.15,'#edc186',{y:0.25+2*t*(1-t)});
  }
  const rescued=s.survivors.filter(p=>p.mode==='safe').length;
  const hud={title:spec.title,subtitle:'RESCUE '+rescued+'/3   •   GOLD '+s.coins+'   •   BRICKS '+s.bricks};
  if(s.ctaAt) hud.cta='PLAY AGAIN';
  return {items,focusZ:0,travel:h.z,hud};
}
