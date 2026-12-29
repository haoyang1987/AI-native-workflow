import * as T from '../vendor/three.module.min.js';
import {CONFIG as C} from './config/game-config.js';
import {group,box,cyl,truckModel,heroModel,targetModel,fuse} from './art.js';
import {makeWorld,inside,territory} from './world.js';
import {fresh,restore,capacity,maxHp,cost,remaining,pay,objective} from './rules.js';
import {controls} from './input.js';
import {soundBank} from './sound.js';

const $=id=>document.getElementById(id), canvas=$('world'),state=restore(),sound=soundBank(()=>state.mute),input=controls(canvas,sound.unlock);
const scene=new T.Scene();scene.background=new T.Color(0xb6d99c);
const renderer=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});
renderer.setPixelRatio(Math.min(devicePixelRatio,1.8));renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap;
scene.add(new T.HemisphereLight(0xfff5d5,0xa5b899,2.12));
const sun=new T.DirectionalLight(0xffe3ad,2.65);scene.add(sun,sun.target);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);
Object.assign(sun.shadow.camera,{left:-33,right:33,top:33,bottom:-33,near:1,far:125});sun.shadow.normalBias=.035;sun.shadow.bias=-.00025;sun.shadow.camera.updateProjectionMatrix();
const world=makeWorld(scene),camera=new T.OrthographicCamera(-20,20,15,-15,.1,200),focus=new T.Vector3(state.position[0],0,state.position[1]);
const offsets=[[11,27,20],[0,38,14]],tmp=new T.Vector3(),frustum=new T.Frustum(),proj=new T.Matrix4();
function resize(){const w=innerWidth,h=innerHeight,a=w/h,half=Math.max(state.view?19:15.3,(state.view?15.2:12.5)/a);Object.assign(camera,{left:-half*a,right:half*a,top:half,bottom:-half});camera.updateProjectionMatrix();renderer.setSize(w,h,false);}
addEventListener('resize',resize);resize();
let rig,heroRig,bed=[],speed=0,heading=state.heading,hit=0,clampClose=0,clampPhase=0,clampHasTarget=false,recoil=0,fireTimer=0,muzzleTime=0,hurtCd=0,repairFx=0,shake=0,timer=0,saveTime=0,clock=0,trans=1,padTimer=0,activePad=null,tipTime=0,notice='';
const player=group(scene);player.position.set(state.position[0],0,state.position[1]);player.rotation.y=heading;
const cubes=[new T.BoxGeometry(.45,.34,.46),new T.CylinderGeometry(.28,.31,.38,6)];
const cubeMats=[0xa9bec1,0xf3a627].map(c=>new T.MeshStandardMaterial({color:c,flatShading:true,metalness:.2,roughness:.55}));
function chunk(type){const m=new T.Mesh(cubes[type],cubeMats[type]);m.castShadow=true;return m;}
function bedSlot(i){const cols=4,rows=4;return new T.Vector3(((i%cols)-1.5)*.46,1.44+Math.floor(i/(cols*rows))*.35,((Math.floor(i/cols)%rows)-1.5)*.45-.96);}
function refit(){if(rig)player.remove(rig.root);rig=truckModel(state.truck);player.add(rig.root);refitHero();}
function refitHero(){if(heroRig)player.remove(heroRig.root);heroRig=heroModel(state.hero);heroRig.root.position.set(0,2.56,.46);player.add(heroRig.root);}
function addCargoMesh(type){const m=chunk(type);m.position.copy(bedSlot(bed.length));player.add(m);bed.push(m);return m;}
refit();state.load.forEach(addCargoMesh);
const guide=group(scene);box(guide,0xffcb46,0,.13,-.26,.34,.22,1.06);
for(const a of [-1,1])box(guide,0xffcb46,a*.3,.13,.26,.3,.22,1.12).rotation.y=-a*.69;fuse(guide);
const actors=[],templates=new Map(),flights=[],particles=[],texts=[],dropMeshes=[],bullets=[];
const hpBarBgGeo=new T.BoxGeometry(1,.32,.1),hpBarFillGeo=new T.BoxGeometry(1,.2,.12);
const hpBarBgMat=new T.MeshBasicMaterial({color:0x1f2b26});
const hpBarPropMat=new T.MeshBasicMaterial({color:0xffb703});
const hpBarMobMat=new T.MeshBasicMaterial({color:0xf97316});
function makeUnitBar(w,isFixed){
 const g=group(scene);
 const bg=new T.Mesh(hpBarBgGeo,hpBarBgMat);bg.scale.x=w+.18;g.add(bg);
 const fill=new T.Mesh(hpBarFillGeo,isFixed?hpBarPropMat:hpBarMobMat);fill.position.z=.03;fill.scale.x=w;g.add(fill);
 g.visible=false;return {g,fill,w};
}
const bossBar=group(scene);box(bossBar,0x46372e,0,0,0,4.3,.42,.12);const bar=box(bossBar,0xf76146,0,0,.09,4,.23,.08);bossBar.visible=false;
function inZone(x,z,id){return territory(x,z)===id&&(id!=='b'||inside(x,z,C.zones.b.bounds)||inside(x,z,C.zones.b.wing));}
function visible(x,z){return frustum.containsPoint(tmp.set(x,1,z));}
function spot(id,offscreen,type){
 if(type==='boss')return [3,-71];
 for(let i=0;i<75;i++){const [l,r,t,b]=id==='b'&&Math.random()<.16?C.zones.b.wing:C.zones[id].bounds;const x=l+2+Math.random()*(r-l-4),z=t+2+Math.random()*(b-t-4);
 if(inZone(x,z,id)&&Math.hypot(x,z)>23&&(!offscreen||!visible(x,z))&&actors.every(a=>a.zone!==id||!a.object.visible||Math.hypot(x-a.x,z-a.z)>1.65))return [x,z];}return null;
}
function cameraMove(dt){
 const o=offsets[state.view],p=player.position;focus.x=T.MathUtils.damp(focus.x,p.x,6,dt);focus.z=T.MathUtils.damp(focus.z,p.z-1.2,6,dt);
 camera.position.set(focus.x+o[0],o[1],focus.z+o[2]);camera.lookAt(focus.x,0,focus.z);if(shake>0){camera.position.x+=(Math.random()-.5)*shake*.55;camera.position.z+=(Math.random()-.5)*shake*.4;}
 camera.updateMatrixWorld();frustum.setFromProjectionMatrix(proj.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse));
 sun.position.set(focus.x-20,44,focus.z+17);sun.target.position.copy(focus);
}
cameraMove(1);
for(const [zone,pop] of Object.entries(C.populations))for(const [type,n] of Object.entries(pop))for(let i=0;i<n;i++){
 const key=type+(i%2),id=zone+'_'+type+i;if(!templates.has(key))templates.set(key,targetModel(type,i%2));
 const object=templates.get(key).clone();scene.add(object);const saved=state.targets[id],cfg=C.targets[type];let pos=saved?.pos||spot(zone,false,type);
 if(!saved&&zone==='b'&&type==='zombie'&&i<6)pos=[(i%3-1)*2.2+1,-23-Math.floor(i/3)*2.6];
 pos??=[C.zones[zone].bounds[0]+4,C.zones[zone].bounds[2]+4];object.position.set(pos[0],0,pos[1]);object.rotation.y=Math.random()*6;
 const hpBar=cfg.barY?makeUnitBar(cfg.barW||2.4,Boolean(cfg.fixed)):null;
 const a={id,type,zone,object,cfg,hpBar,x:pos[0],z:pos[1],home:saved?.home??pos,hp:saved?.hp??cfg.hp,respawn:saved?.respawn||0,phase:Math.random()*9,cd:0,vx:0,vz:0,tilt:0,clamped:false,squeeze:0};object.visible=!a.respawn&&state.base>=C.zones[zone].level;actors.push(a);
}
function record(a){state.targets[a.id]={pos:[a.x,a.z],home:a.home,hp:a.hp,respawn:a.respawn};}
function save(){state.position=[player.position.x,player.position.z];state.heading=heading;try{localStorage.setItem(C.saveKey,JSON.stringify(state));}catch{if(!notice)toast('本机存储不可用，本次仍可继续游玩');}}
function toast(s){notice=s;tipTime=2.15;$('toast').textContent=s;$('toast').style.opacity=1;}
addEventListener('pagehide',save);document.addEventListener('visibilitychange',()=>{if(document.hidden)save();});
function fly(type,start,end,finish){const m=chunk(type);m.scale.setScalar(1.22);scene.add(m);flights.push({m,start:start.clone(),end,t:0,finish});}
function float(s,x,y,z){const el=document.createElement('span');el.textContent=s;$('floaters').append(el);texts.push({el,x,y,z,t:0});}
const debrisGeo=new T.IcosahedronGeometry(1,0),debrisMats=new Map();
function burst(x,y,z,colors,n,force=1){for(let i=0;i<n;i++){const c=colors[i%colors.length];if(!debrisMats.has(c))debrisMats.set(c,new T.MeshLambertMaterial({color:c,flatShading:true}));
 const m=new T.Mesh(debrisGeo,debrisMats.get(c));m.position.set(x,y,z);m.scale.setScalar((.09+Math.random()*.18)*force);scene.add(m);particles.push({m,v:new T.Vector3((Math.random()-.5)*7*force,2+Math.random()*5*force,(Math.random()-.5)*7*force),life:.48+Math.random()*.36});}}
function carried(type,start){
 state.load.push(type);const m=addCargoMesh(type);m.visible=false;
 fly(type,start,()=>player.localToWorld(m.position.clone()),()=>{m.visible=true;});sound.play('collect');
 if(state.load.length===capacity(state))toast('车斗满载 · 返回基地交付');
}
function makeDrop(d){const m=chunk(d.type);scene.add(m);m.position.set(d.x,.3,d.z);m.rotation.y=Math.random()*6;dropMeshes.push(m);}
state.drops.forEach(makeDrop);
function loot(a){
 for(const [type,count] of [a.cfg.yield.iron,a.cfg.yield.alloy].entries())for(let i=0;i<count;i++){const start=new T.Vector3(a.x+Math.random()-.5,1+Math.random(),a.z+Math.random()-.5);
 if(state.load.length<capacity(state))carried(type,start);else{
 const d={type,x:a.x+(Math.random()-.5)*4,z:a.z+(Math.random()-.5)*4};state.drops.push(d);makeDrop(d);const m=dropMeshes.at(-1);m.visible=false;fly(type,start,()=>m.position,()=>{m.visible=true;});}}
}
function allowed(x,z){const id=territory(x,z),level=C.zones[id]?.level;
 if(level>state.base){if(tipTime<=0)toast('升级基地至 Lv.'+level+' 解锁');return false;}
 if(state.base===4){const w=C.wall,g=C.opening/2-1.5;
 if((Math.abs(z+w)<1.65&&Math.abs(x)>g&&Math.abs(x)<w+1.5)||(Math.abs(x+w)<1.65&&Math.abs(z)>g&&Math.abs(z)<w+1.5)||(Math.abs(z-w)<1.65&&Math.abs(x)<w+1.5)||(Math.abs(x-w)<1.65&&Math.abs(z)<w+1.5))return false;}
 return !world.blocks.some(b=>state.base>=b.stage&&Math.abs(x-b.x)<b.rx+.8&&Math.abs(z-b.z)<b.rz+.8);
}
function move(vx,vz){const p=player.position,[l,r,t,b]=C.world,x=T.MathUtils.clamp(p.x+vx,l+1,r-1),z=T.MathUtils.clamp(p.z+vz,t+1,b-1);if(allowed(x,p.z))p.x=x;if(allowed(p.x,z))p.z=z;}
function drive(dt){const [sx,sy]=input.read(),o=offsets[state.view],ang=Math.atan2(o[0],o[2]),forwardX=sx*Math.cos(ang)+sy*Math.sin(ang),forwardZ=-sx*Math.sin(ang)+sy*Math.cos(ang),amount=Math.hypot(sx,sy);
 if(amount>.03){const target=Math.atan2(forwardX,forwardZ),diff=Math.atan2(Math.sin(target-heading),Math.cos(target-heading));heading+=diff*(1-Math.exp(-C.motion.turn*dt));}
 const vmax=C.trucks[state.truck-1].speed*(1+state.engine*C.auxiliary.engine.step);
 speed=T.MathUtils.damp(speed,amount*vmax*(recoil>0?.22:1),C.motion.accel,dt);player.rotation.y=heading;
 move(Math.sin(heading)*speed*dt,Math.cos(heading)*speed*dt);
 for(const w of rig.wheels)w.rotation.x+=speed*dt/.59;
 if(clampHasTarget){
  // 周期性液压咬合动作：先微张蓄力再狠狠合拢夹紧，配合每次伤害爆发形成明显“咔嚓-咔嚓”机械感
  clampPhase=(clampPhase+dt/C.motion.hitInterval)%1;
  const chomp=clampPhase<.42?(1-clampPhase/.42)*.82+.18:.18+Math.pow((clampPhase-.42)/.58,1.6)*.82;
  const targetClamp=chomp;
  clampClose=T.MathUtils.damp(clampClose,targetClamp,26,dt);
 }else{
  clampPhase=0;
  clampClose=T.MathUtils.damp(clampClose,hit>.15?.55:0,10,dt);
 }
 for(let i=0;i<rig.tools.length;i++){
  const m=rig.tools[i],side=m.userData.side||(i?1:-1);
  if(state.truck===1){
   const baseX=m.userData.baseX??side*1.62;
   m.position.x=baseX-side*clampClose*.96;
   m.rotation.y=-side*clampClose*.22;
  }else{
   const arm=m.userData.arm;
   if(arm)arm.position.x=arm.userData.baseX-side*clampClose*.42;
   m.rotation.z+=(i%2?-1:1)*(2.5+speed*2.2+(clampHasTarget?26:hit*16))*dt;
  }
 }
 if(trans<1){trans=Math.min(1,trans+dt*1.2);rig.root.scale.setScalar(1-Math.cos(trans*12)*Math.exp(-trans*5)*.32);}
 if(state.truck===3&&Math.random()<dt*7)burst(player.position.x+Math.sin(heading)*2,1.7,player.position.z+Math.cos(heading)*2,[0xffcf48],1,.52);
}
function canPlaceActor(nx,nz,reach){
 const [l,r,t,b]=C.world;
 if(nx<l+1||nx>r-1||nz<t+1||nz>b-1)return false;
 const safe=C.zones.a;
 if(Math.hypot(nx-safe.x,nz-safe.z)<=safe.r+reach)return false;
 const zone=territory(nx,nz);
 return zone!=='a'&&C.zones[zone].level<=state.base;
}
function stepMonster(a,x,z,step){
 const dx=x-a.x,dz=z-a.z,dist=Math.hypot(dx,dz);
 if(dist<.001)return;
 const ratio=Math.min(1,step/dist);
 let nx=a.x+dx*ratio,nz=a.z+dz*ratio;
 const safe=C.zones.a,rx=a.x-safe.x,rz=a.z-safe.z,r=Math.hypot(rx,rz)||1;
 if(Math.hypot(nx-safe.x,nz-safe.z)<=safe.r+a.cfg.reach){
   const dir=Math.sign(rx*dz-rz*dx)||1;
   nx=a.x-dir*rz/r*step;nz=a.z+dir*rx/r*step;
 }
 a.object.rotation.y=Math.atan2(nx-a.x,nz-a.z);
 if(!canPlaceActor(nx,nz,a.cfg.reach))return;
 a.x=nx;a.z=nz;
}
function destroyTarget(a){
 const {iron,alloy}=a.cfg.yield;
 float('废铁 +'+iron+(alloy?' · 合金 +'+alloy:''),a.x,2.7,a.z);
 state.stats[a.cfg.alert?'kills':'props']++;
 burst(a.x,1.1,a.z,[0xfff3d6,0xddc8a0,0xf59e0b],a.type==='boss'?46:16,a.type==='boss'?1.8:1.15);
 if(a.type==='boss'){state.stats.bosses++;shake=1;toast('巨怪击破 · 合金 +'+alloy+' · 废铁 +'+iron);}
 loot(a);a.clamped=false;a.squeeze=0;a.vx=a.vz=a.tilt=0;
 a.object.scale.set(1,1,1);a.object.rotation.x=0;a.object.rotation.z=0;
 if(a.hpBar)a.hpBar.g.visible=false;a.object.visible=false;a.respawn=Date.now()+a.cfg.respawn*1000;
}
const bulletGeo=new T.SphereGeometry(.14,6,6);
const bulletMats=[0xfff099,0x7dd3fc,0xff9f43].map(c=>new T.MeshBasicMaterial({color:c}));

function damageTruck(amount,fromX,fromZ){
 if(hurtCd>0||territory(player.position.x,player.position.z)==='a')return;
 hurtCd=C.motion.hurtCd;
 state.hp=Math.max(0,state.hp-amount);
 shake=Math.max(shake,.42);
 sound.play('hurt');
 burst(player.position.x,1.5,player.position.z,[0xff6b6b,0xffd166],8,.85);
 float('-'+amount,player.position.x,3.1,player.position.z);
 if(state.hp<=0){
  sound.play('wreck');
  burst(player.position.x,1.6,player.position.z,[0xff595e,0xffca3a,0x334155],32,1.5);
  const dropCount=Math.floor(state.load.length*C.motion.deathLoss);
  for(let i=0;i<dropCount;i++){
   const m=bed.pop();if(m)player.remove(m);
   state.load.pop();
  }
  state.hp=maxHp(state);
  player.position.set(C.spawn[0],0,C.spawn[1]);
  heading=Math.PI;player.rotation.y=heading;speed=0;recoil=.5;
  toast(dropCount?'车体受损已拖回基地修满（损失未卸物资 '+dropCount+' 块）':'车体受损，已自动拖回基地修满装甲');
  save();
 }
}

function updateHero(dt){
 const hCfg=C.heroes[state.hero-1],p=player.position;
 fireTimer=Math.max(0,fireTimer-dt);
 if(muzzleTime>0){muzzleTime-=dt;if(muzzleTime<=0&&heroRig)heroRig.flash.visible=false;}
 if(territory(p.x,p.z)==='a')return;

 // 仅索敌射程内的怪物（固定道具仍由卡车碾碎），优先击杀靠近车身的威胁怪
 let best=null,bestScore=Infinity;
 for(const a of actors){
  if(!a.object.visible||!a.cfg.alert||a.hp<=0)continue;
  const d=Math.hypot(a.x-p.x,a.z-p.z);
  if(d>hCfg.range)continue;
  const score=d-(a.clamped?-3:0);
  if(score<bestScore){bestScore=score;best=a;}
 }
 if(!best)return;

 const aimWorld=Math.atan2(best.x-p.x,best.z-p.z);
 const localYaw=aimWorld-heading;
 const diff=Math.atan2(Math.sin(localYaw-heroRig.root.rotation.y),Math.cos(localYaw-heroRig.root.rotation.y));
 heroRig.root.rotation.y+=diff*Math.min(1,dt*16);

 if(fireTimer<=0){
  fireTimer=hCfg.fireRate;
  muzzleTime=.06;
  heroRig.flash.visible=true;
  heroRig.flash.rotation.set(Math.random()*3,Math.random()*3,0);
  sound.play('shoot'+state.hero);
  player.updateMatrixWorld(true);
  const muzzle=new T.Vector3(0,1.02,1.55);
  heroRig.root.localToWorld(muzzle);
  for(let i=0;i<hCfg.pellets;i++){
   const off=hCfg.pellets===1?0:(i/(hCfg.pellets-1)-.5)*hCfg.spread;
   const ang=aimWorld+off;
   const m=new T.Mesh(bulletGeo,bulletMats[state.hero-1]);
   m.position.copy(muzzle);
   m.scale.set(1,1,state.hero===3?2.2:1.8);
   m.rotation.y=ang;
   scene.add(m);
   bullets.push({m,vx:Math.sin(ang)*hCfg.speed,vz:Math.cos(ang)*hCfg.speed,dmg:hCfg.damage,knock:hCfg.knock,life:.75,tier:state.hero});
  }
 }
}

function updateBullets(dt){
 for(let i=bullets.length-1;i>=0;i--){
  const b=bullets[i];
  b.life-=dt;
  b.m.position.x+=b.vx*dt;b.m.position.z+=b.vz*dt;
  let hitActor=null;
  for(const a of actors){
   if(!a.object.visible||!a.cfg.alert||a.hp<=0)continue;
   if(Math.hypot(a.x-b.m.position.x,a.z-b.m.position.z)<=a.cfg.reach+.48){hitActor=a;break;}
  }
  if(hitActor){
   hitActor.hp-=b.dmg;
   hitActor.tilt=Math.max(hitActor.tilt||0,.22);
   if(!hitActor.clamped&&hitActor.type!=='boss'){
    const len=Math.hypot(b.vx,b.vz)||1;
    hitActor.vx+=b.vx/len*b.knock;hitActor.vz+=b.vz/len*b.knock;
   }
   burst(b.m.position.x,1.3,b.m.position.z,[0xffe066,0xffffff,0xf97316],b.tier===3?7:3,.65);
   if(hitActor.hp<=0){destroyTarget(hitActor);record(hitActor);}
   scene.remove(b.m);bullets.splice(i,1);continue;
  }
  if(b.life<=0){scene.remove(b.m);bullets.splice(i,1);}
 }
}

function updateActors(dt){
 const p=player.position,sin=Math.sin(heading),cos=Math.cos(heading),cfg=C.trucks[state.truck-1];
 bossBar.visible=false;
 hurtCd=Math.max(0,hurtCd-dt);
 let nearBoss=false,damped=false;
 clampHasTarget=false;
 const outside=territory(p.x,p.z)!=='a';

 // 基地安全区自动极速维修回血
 if(!outside&&state.hp<maxHp(state)){
  const cap=maxHp(state);
  state.hp=Math.min(cap,state.hp+cap*C.motion.repairRate*dt);
  repairFx-=dt;
  if(repairFx<=0){
   repairFx=.22;
   burst(p.x,1.8,p.z,[0x4ade80,0xbbf7d0],4,.75);
   sound.play('repair');
  }
 }

 const bodyHW=1.28,bodyMinZ=-2.12,bodyMaxZ=2.05;
 const jawHalfW=state.truck===1?1.66:state.truck===2?2.05:2.45;
 const activeMobs=[];

 for(const a of actors){
  if(state.base<C.zones[a.zone].level){a.object.visible=false;if(a.hpBar)a.hpBar.g.visible=false;continue;}
  if(a.respawn){
   if(Date.now()<a.respawn)continue;
   const q=spot(a.zone,true,a.type);if(!q){a.respawn=Date.now()+1200;continue;}
   [a.x,a.z]=a.home=q;a.respawn=0;a.clamped=false;a.squeeze=0;a.vx=a.vz=a.tilt=0;a.hp=a.cfg.hp;
   a.object.scale.set(1,1,1);a.object.rotation.set(0,Math.random()*6,0);record(a);
  }
  a.object.visible=true;a.cd-=dt;

  if(!a.cfg.fixed&&(a.vx||a.vz)){
   const nx=a.x+a.vx*dt,nz=a.z+a.vz*dt;
   if(canPlaceActor(nx,nz,a.cfg.reach)){a.x=nx;a.z=nz;}
   const damp=Math.exp(-8.5*dt);a.vx*=damp;a.vz*=damp;
   if(Math.hypot(a.vx,a.vz)<.08)a.vx=a.vz=0;
  }
  if(a.tilt){a.tilt*=Math.exp(-7*dt);if(Math.abs(a.tilt)<.01)a.tilt=0;}

  let dx=a.x-p.x,dz=a.z-p.z,side=dx*cos-dz*sin,front=dx*sin+dz*cos;
  const r=a.cfg.reach;
  const inJaw=front>=bodyMaxZ-0.15&&front<=4.25+r*.35&&Math.abs(side)<=jawHalfW+r*.42;

  if(inJaw){
   if(a.cfg.tier>state.truck){
    const pen=(bodyMaxZ+r+.35)-front;
    if(pen>0)move(-sin*pen,-cos*pen);
    if(recoil<=0){
     recoil=C.motion.bounce;speed*=.18;shake=.38;sound.play('block');
     burst(p.x+sin*2.4,1.12,p.z+cos*2.4,[0xffcc45,0xfff0a5],12);
     toast('需要卡车 Lv.'+a.cfg.tier+' 才能碾碎');
     if(a.cfg.atk)damageTruck(a.cfg.atk,a.x,a.z);
    }
    a.clamped=false;
   }else{
    a.clamped=true;clampHasTarget=true;
    a.squeeze=Math.min(1,(a.squeeze||0)+dt*(a.type==='boss'?1.3:a.cfg.fixed?2.3:2.9));

    if(a.cfg.fixed){
     // 固定物品原地不动！卡车顶着物品在原地挤压碾碎，绝不把固定物品拖走或穿透
     const minFront=bodyMaxZ+Math.max(.75,r*.82);
     if(front<minFront){
      const pushBack=minFront-front;
      move(-sin*pushBack,-cos*pushBack);
      speed*=.35;
     }else{
      speed*=.72;
     }
     dx=a.x-p.x;dz=a.z-p.z;side=dx*cos-dz*sin;front=dx*sin+dz*cos;
    }else{
     // 活体怪物可被夹子兜在车头夹口槽位内短距离前推压扁
     const slotFront=T.MathUtils.clamp(front,bodyMaxZ+Math.max(.55,r*.62),3.55);
     const maxSlotSide=Math.max(.15,jawHalfW*(1-clampClose*.52));
     const slotSide=T.MathUtils.clamp(side*(1-Math.min(1,dt*10)),-maxSlotSide,maxSlotSide);
     const tx=p.x+sin*slotFront+cos*slotSide,tz=p.z+cos*slotFront-sin*slotSide;
     if(canPlaceActor(tx,tz,r*.5)){a.x=tx;a.z=tz;}
     dx=a.x-p.x;dz=a.z-p.z;side=dx*cos-dz*sin;front=dx*sin+dz*cos;
    }

    if(a.cd<=0){
     if(!damped&&!a.cfg.fixed){speed*=.91;damped=true;}
     a.hp-=cfg.damage;a.cd=C.motion.hitInterval;hit=1;
     shake=a.type==='boss'?.55:a.cfg.fixed?.28:.22;sound.play('hit');
     burst(a.x,1.1,a.z,[0xffffff,0xffe49e,0xf59e0b],a.hp<=0?14:5,.9);
     // 红皮 Boss 正面硬绞时仍会周期性反击扣血，鼓励结合英雄射击拉扯
     if(a.type==='boss'&&Math.random()<.35)damageTruck(Math.round(a.cfg.atk*.45),a.x,a.z);
     if(a.hp<=0){destroyTarget(a);record(a);continue;}
     record(a);
    }
   }
  }else{
   a.clamped=false;
   a.squeeze=Math.max(0,(a.squeeze||0)-dt*5);
  }

  // 刚体车身 OBB 碰撞防穿帮（侧面/车尾撞怪会推开并受击扣血，撞固定物品卡车被刚体挡住）
  const cx=T.MathUtils.clamp(side,-bodyHW,bodyHW);
  const cz=T.MathUtils.clamp(front,bodyMinZ,bodyMaxZ);
  const lx=side-cx,lz=front-cz,dist=Math.hypot(lx,lz);
  if(dist<r){
   let nxL,nzL,pen;
   if(dist<1e-4){
    const dSide=bodyHW-Math.abs(side),dFront=bodyMaxZ-front,dBack=front-bodyMinZ;
    if(dSide<=dFront&&dSide<=dBack){nxL=side>=0?1:-1;nzL=0;pen=dSide+r;}
    else if(dFront<=dBack){nxL=0;nzL=1;pen=dFront+r;}
    else{nxL=0;nzL=-1;pen=dBack+r;}
   }else{
    nxL=lx/dist;nzL=lz/dist;pen=r-dist;
   }
   const wx=nxL*cos+nzL*sin,wz=-nxL*sin+nzL*cos;
   const isPushableMob=Boolean(a.cfg.alert)&&a.type!=='boss'&&a.cfg.tier<=state.truck;
   if(isPushableMob&&!a.clamped){
    const tx=a.x+wx*(pen+.08),tz=a.z+wz*(pen+.08);
    if(canPlaceActor(tx,tz,r)){a.x=tx;a.z=tz;}
    else move(-wx*pen,-wz*pen);
    const knock=Math.max(5.5,Math.abs(speed)*.85);
    a.vx=wx*knock;a.vz=wz*knock;a.tilt=.45;
    // 怪物咬到侧面或车尾时，扣卡车血量（正面夹口免伤）
    if(a.cfg.atk)damageTruck(a.cfg.atk,a.x,a.z);
   }else if(!a.clamped){
    move(-wx*(pen+.04),-wz*(pen+.04));
    speed*=.74;
    if(a.cfg.atk)damageTruck(a.cfg.atk,a.x,a.z);
    if(a.cfg.tier>state.truck&&recoil<=0){
     recoil=.32;sound.play('block');
     burst(a.x-wx*r,1,a.z-wz*r,[0xffcc45,0xfff0a5],8,.8);
     toast('需要卡车 Lv.'+a.cfg.tier+' 才能碾碎');
    }
   }
  }

  if(a.cfg.alert){
   activeMobs.push(a);
   if(!a.clamped&&!a.vx&&!a.vz){
    if(outside&&Math.hypot(a.x-p.x,a.z-p.z)<=a.cfg.alert){
     stepMonster(a,p.x,p.z,a.cfg.chaseSpeed*dt);
    }else{
     const v=clock*.47+a.phase,f=a.type==='boss'?.38:1;
     const nx=a.home[0]+Math.sin(v)*1.5*f,nz=a.home[1]+Math.sin(v*.84)*1.1*f;
     const patrol=inZone(nx,nz,a.zone)?[nx,nz]:a.home;
     stepMonster(a,patrol[0],patrol[1],dt*1.4);
    }
   }
  }

  const dmgRatio=Math.max(0,1-a.hp/a.cfg.hp);
  if(a.squeeze>.01||dmgRatio>.01&&a.cfg.fixed){
   const bitePulse=a.clamped?clampClose*.26:0;
   const sq=Math.min(.92,Math.max(a.squeeze*.55,dmgRatio*.65)+bitePulse);
   const jit=a.clamped?(Math.random()-.5)*.16*sq:0;
   a.object.scale.set(1-sq*.48,1+sq*.18,1-sq*.2);
   a.object.position.set(a.x+jit,a.clamped?Math.abs(Math.sin(clock*34+a.phase))*.1*sq:0,a.z+jit);
   a.object.rotation.z=a.clamped?Math.sin(clock*44+a.phase)*.14*sq:0;
   a.object.rotation.x=0;
  }else{
   a.object.scale.set(1,1,1);
   a.object.position.set(a.x,a.cfg.alert?Math.abs(Math.sin(clock*3+a.phase))*.06:0,a.z);
   a.object.rotation.z=a.cfg.alert?Math.sin(clock*3+a.phase)*.039:0;
   a.object.rotation.x=a.tilt||0;
  }

  if(a.hpBar){
   const show=a.object.visible&&(a.hp<a.cfg.hp||a.clamped);
   a.hpBar.g.visible=show;
   if(show){
    const k=Math.max(0,Math.min(1,a.hp/a.cfg.hp));
    a.hpBar.g.position.set(a.x,a.cfg.barY,a.z);
    a.hpBar.g.quaternion.copy(camera.quaternion);
    a.hpBar.fill.scale.x=Math.max(.001,a.hpBar.w*k);
    a.hpBar.fill.position.x=-a.hpBar.w*(1-k)/2;
   }
  }
  if(a.type==='boss'){
   bossBar.visible=true;bossBar.position.set(a.x,8.9,a.z);bossBar.quaternion.copy(camera.quaternion);
   const k=a.hp/a.cfg.hp;bar.scale.x=4*k;bar.position.x=-2*(1-k);
   if(Math.hypot(a.x-p.x,a.z-p.z)<36){nearBoss=true;$('bossHealth').value=k;$('bossStatus').textContent=state.truck>=3?'已破防':'需卡车 Lv.3';}
  }
 }

 for(let i=0;i<activeMobs.length;i++){
  const a=activeMobs[i];if(a.clamped)continue;
  for(let j=i+1;j<activeMobs.length;j++){
   const b=activeMobs[j];if(b.clamped)continue;
   const dx=b.x-a.x,dz=b.z-a.z,minD=(a.cfg.reach+b.cfg.reach)*.78,d2=dx*dx+dz*dz;
   if(d2>1e-5&&d2<minD*minD){
    const d=Math.sqrt(d2),push=(minD-d)*.35,ux=dx/d*push,uz=dz/d*push;
    if(canPlaceActor(a.x-ux,a.z-uz,a.cfg.reach)){a.x-=ux;a.z-=uz;a.object.position.x=a.x;a.object.position.z=a.z;}
    if(canPlaceActor(b.x+ux,b.z+uz,b.cfg.reach)){b.x+=ux;b.z+=uz;b.object.position.x=b.x;b.object.position.z=b.z;}
   }
  }
 }

 $('bossHud').hidden=!nearBoss;
}
function upgrade(key){if(key==='truck'){refit();state.hp=maxHp(state);trans=0;}if(key==='hero'){refitHero();}sound.play('upgrade');shake=.4;burst(player.position.x,1,player.position.z,[0xffc949,0xffe6a0,0x68b9be],30,1.2);
 const names={base:C.bases[state.base-1].name,truck:C.trucks[state.truck-1].name,hero:'英雄武器 · '+C.heroes[state.hero-1].name,cargo:'车斗容量 +15',engine:'引擎速度 +12%'};
 toast(names[key]+(key==='base'&&state.base<4?' · '+(state.base===2?'西部废墟':'北方焦土')+'已开放':' · 升级完成'));
 if(key==='base'&&state.base===4)modal(false);}
function unload(index){
 const [m]=bed.splice(index,1),start=player.localToWorld(m.position.clone());
 const [type]=state.load.splice(index,1);
 player.remove(m);state.stock[type]++;
 for(let i=index;i<bed.length;i++)bed[i].position.copy(bedSlot(i));
 return {type,start};
}
function workPads(dt){const p=player.position;activePad=Object.keys(C.pads).find(k=>Math.hypot(p.x-C.pads[k].pos[0],p.z-C.pads[k].pos[1])<C.pads[k].radius);
 padTimer-=dt;if(!activePad||padTimer>0)return;
 const key=activePad,[x,z]=C.pads[key].pos;
 if(key==='depot'&&state.load.length){const {type,start}=unload(bed.length-1);fly(type,start,()=>new T.Vector3(-9,1.5,-13));sound.play('unload');padTimer=C.motion.unload/(state.base>=3?2:1);}
 else if(key!=='depot'){const left=remaining(state,key);
 if(!left)return;
 let start;
 if(!left.some((n,i)=>n>0&&state.stock[i]>0)){
   const index=state.load.findIndex(i=>left[i]>0);
   if(index>=0)start=unload(index).start;
 }
 const step=pay(state,key);if(step){fly(step.i,start??new T.Vector3(-9,2.1,-13),()=>new T.Vector3(x,.5,z));sound.play('unload');padTimer=C.motion.feed;if(step.done){upgrade(key);save();}}}}
function effects(dt){for(let i=flights.length-1;i>=0;i--){const a=flights[i];a.t=Math.min(1,a.t+dt/C.motion.flight);a.m.position.lerpVectors(a.start,a.end(),a.t);a.m.position.y+=Math.sin(a.t*Math.PI)*2.5;a.m.rotation.y=a.t*4;if(a.t===1){scene.remove(a.m);a.finish?.();flights.splice(i,1);}}
 for(let i=particles.length-1;i>=0;i--){const a=particles[i];a.life-=dt;a.v.y-=12*dt;a.m.position.addScaledVector(a.v,dt);a.m.rotation.x+=dt*4;a.m.scale.multiplyScalar(Math.exp(-1.8*dt));if(a.life<=0){scene.remove(a.m);particles.splice(i,1);}}
 for(let i=texts.length-1;i>=0;i--){const a=texts[i];a.t+=dt;tmp.set(a.x,a.y+a.t*2,a.z).project(camera);a.el.style.transform='translate('+((tmp.x+1)*innerWidth/2)+'px,'+((1-tmp.y)*innerHeight/2)+'px)';a.el.style.opacity=Math.min(1,(1-a.t)*3);if(a.t>=1){a.el.remove();texts.splice(i,1);}}
 for(let i=state.drops.length-1;i>=0&&state.load.length<capacity(state);i--){const d=state.drops[i],m=dropMeshes[i];if(m.visible&&Math.hypot(player.position.x-d.x,player.position.z-d.z)<C.motion.pickup){carried(d.type,m.position);scene.remove(m);state.drops.splice(i,1);dropMeshes.splice(i,1);}}
}
const areas={a:'基地安全区',b:'北郊草地',c:'西部废墟',d:'北方焦土'};
function aim(goal){
 if(goal.pad){const dest=C.pads[goal.pad].pos,p=player.position,w=C.wall;
 if(state.base===4&&(Math.abs(p.x)>w+1||Math.abs(p.z)>w+1)){
 if(p.z>w-1)return [-w-4,p.x< -w-1?0:w+4];
 if(p.x>w-1)return [p.z< -w-1?0:w+4,-w-4];
 if(p.x< -w-1)return [Math.abs(p.z)<4?-w+4:-w-4,0];
 return [0,Math.abs(p.x)<4?-w+4:-w-4];}
 return dest;}
 const p=player.position;if(state.base===4&&Math.abs(p.x)<C.wall&&Math.abs(p.z)<C.wall-1&&Math.abs(p.x+C.wall)>1)return goal.zone==='c'?[-C.wall-2,0]:[0,-C.wall-2];
 let best=null,d=Infinity;for(const a of actors){if(a.zone!==goal.zone||!a.object.visible||(goal.zone==='d'&&a.type!=='boss'))continue;const n=Math.hypot(p.x-a.x,p.z-a.z);if(n<d){d=n;best=[a.x,a.z];}}
 return best||(goal.zone==='d'?[3,-71]:goal.zone==='c'?[-38,-20]:[0,-29]);
}
function minimap(dest){
 const ctx=$('map').getContext('2d'),size=160,sc=1.23,X=x=>88+x*sc,Z=z=>120+z*sc;
 ctx.fillStyle='#829f66';ctx.fillRect(0,0,size,size);
 for(const [k,col] of [['c','#b69c71'],['d','#866e5b']]){const [l,r,t,b]=C.zones[k].bounds;ctx.fillStyle=col;ctx.fillRect(X(l),Z(t),(r-l)*sc,(b-t)*sc);}
 ctx.fillStyle='#c9c495';ctx.beginPath();ctx.arc(X(0),Z(0),23,0,Math.PI*2);ctx.fill();ctx.strokeStyle='#ece1b2';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(X(-28),Z(0));ctx.lineTo(X(0),Z(0));ctx.lineTo(X(0),Z(-52));ctx.stroke();
 ctx.font='bold 12px monospace';ctx.textAlign='center';for(const [s,x,z] of [['A',0,9],['B',19,-29],['C',-48,-30],['D',4,-68]]){ctx.fillStyle='#374b37';ctx.fillText(s,X(x),Z(z));}
 ctx.fillStyle='#ffd557';ctx.strokeStyle='#634f29';ctx.lineWidth=1.5;ctx.save();ctx.translate(X(dest[0]),Z(dest[1]));ctx.rotate(Math.PI/4);ctx.fillRect(-3,-3,6,6);ctx.strokeRect(-3,-3,6,6);ctx.restore();
 ctx.save();ctx.translate(X(player.position.x),Z(player.position.z));ctx.rotate(-heading);ctx.beginPath();ctx.moveTo(0,7);ctx.lineTo(-4.5,-4.5);ctx.lineTo(0,-2.5);ctx.lineTo(4.5,-4.5);ctx.closePath();ctx.fillStyle='#216fa7';ctx.fill();ctx.strokeStyle='white';ctx.lineWidth=1.7;ctx.stroke();ctx.restore();
 ctx.textAlign='right';ctx.fillStyle='#f8f6d9';ctx.fillText('N ↑',155,14);
}
const padLabels={};
for(const [key,pad] of Object.entries(C.pads)){
 const el=document.createElement('div'),name=document.createElement('b'),detail=document.createElement('span');
 el.append(name,detail);$('padLabels').append(el);padLabels[key]={el,name,detail};
 name.textContent=pad.name;
}
function updatePadLabel(key,left){
 const {el,name,detail}=padLabels[key],pad=C.pads[key],[x,z]=pad.pos,p=player.position;
 el.hidden=Math.hypot(x-p.x,z-p.z)>34;
 if(el.hidden)return;
 tmp.set(x,.9,z).project(camera);
 el.style.left=(tmp.x+1)*50+'%';el.style.top=(1-tmp.y)*50+'%';
 if(key==='depot'){detail.textContent=state.load.length?'待卸 '+state.load.length:'车斗已空';return;}
 const locked=key==='truck'&&C.trucks[state.truck]?.base>state.base;
 name.textContent=pad.name+(left||locked?' Lv.'+(state[key]+1):'');
 detail.textContent=locked?'需基地 Lv.'+C.trucks[state.truck].base:left?
   left.map((n,i)=>n?(i?'合金 ':'废铁 ')+n:'').filter(Boolean).join(' · '):'已满级 ✓';
}
function updateUI(){
 const goal=objective(state),dest=aim(goal),p=player.position;
 $('task').textContent=goal.title;$('detail').textContent=goal.detail;
 if(activePad){if(activePad==='depot'&&state.load.length){$('task').textContent='仓库正在卸货';$('detail').textContent='车斗剩余 '+state.load.length+' 块物资';}
 if(activePad!=='depot'){const left=remaining(state,activePad);$('task').textContent=C.pads[activePad].name;$('detail').textContent=left?'尚需废铁 '+left[0]+' · 合金 '+left[1]:activePad==='truck'&&state.truck<3?'需要基地 Lv.'+C.trucks[state.truck].base:'已升至最高等级';}}
 $('iron').textContent=state.stock[0];$('alloy').textContent=state.stock[1];$('lv').textContent='LV.'+state.truck;$('model').textContent=C.trucks[state.truck-1].name;
 const hpCap=maxHp(state),hpPct=Math.max(0,Math.min(100,state.hp/hpCap*100));$('hpText').textContent=Math.ceil(state.hp)+' / '+hpCap;$('hpFill').style.width=hpPct+'%';$('hpFill').className=hpPct<35?'low':hpPct<65?'mid':'';$('heroTag').textContent='LV.'+state.hero+' '+C.heroes[state.hero-1].name;$('count').textContent=state.load.length+' / '+capacity(state);$('fill').style.width=state.load.length/capacity(state)*100+'%';$('area').textContent=territory(p.x,p.z)==='a'?C.bases[state.base-1].name+' Lv.'+state.base:areas[territory(p.x,p.z)];
 for(const [k,arc] of Object.entries(world.pads)){const price=cost(state,k),left=remaining(state,k);updatePadLabel(k,left);const pct=k==='depot'?state.load.length/capacity(state):price?1-(left[0]+left[1])/(price[0]+price[1]):0;arc.geometry.setDrawRange(0,Math.round(pct*64)*6);}
 const a=Math.atan2(dest[0]-p.x,dest[1]-p.z);guide.rotation.y=a;guide.position.set(p.x+Math.sin(a)*4.65,.3+Math.sin(clock*3)*.09,p.z+Math.cos(a)*4.65);guide.visible=Math.hypot(dest[0]-p.x,dest[1]-p.z)>3;minimap(dest);
}
function muteUI(){$('mute').classList.toggle('active',state.mute);$('mute').setAttribute('aria-pressed',String(state.mute));$('mute').title=state.mute?'开启音效':'静音';$('mute').setAttribute('aria-label',$('mute').title);}
$('mute').onclick=()=>{state.mute=!state.mute;muteUI();save();toast(state.mute?'音效已关闭':'音效已开启');};
$('cam').onclick=()=>{state.view=1-state.view;resize();cameraMove(1);input.clear();save();toast(state.view?'全景俯视':'跟随视角');};
let resetting=false;
function modal(reset){input.clear();resetting=reset;$('modalTitle').textContent=reset?'重置营地存档？':'要塞建成！';$('modalText').textContent=reset?'当前仓库、卡车改装和基地建造进度将清空。':`粉碎怪物 ${state.stats.kills} · 拆除杂物 ${state.stats.props} · 击败红皮 Boss ${state.stats.bosses}`;$('cancel').textContent=reset?'取消':'重新开局';$('accept').textContent=reset?'重置存档':'继续自由碾压';if(!$('modal').open)$('modal').showModal();}
$('resetBtn').onclick=()=>modal(true);$('cancel').onclick=()=>resetting?$('modal').close():modal(true);$('accept').onclick=()=>{if(resetting){
 Object.assign(state,fresh());player.position.set(C.spawn[0],0,C.spawn[1]);heading=Math.PI;save();location.reload();}else $('modal').close();};
world.refresh(state.base,1);muteUI();updateUI();
let last=performance.now();
function frame(now){const dt=Math.min(.05,(now-last)/1000);last=now;
 if(!document.hidden&&!$('modal').open){
 clock+=dt;timer+=dt;saveTime+=dt;hit=Math.max(0,hit-dt*4);shake=Math.max(0,shake-dt*2.7);recoil-=dt;tipTime-=dt;if(tipTime<=0)$('toast').style.opacity=0;
 drive(dt);cameraMove(dt);updateActors(dt);updateHero(dt);updateBullets(dt);workPads(dt);world.refresh(state.base,dt);effects(dt);
 if(timer>.065){updateUI();timer=0;}if(saveTime>1){saveTime=0;save();}
 }
 renderer.render(scene,camera);requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
