import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFile,writeFile} from 'node:fs/promises';
import {createSimulation,DT} from '../src/sim.js';
import {AutoBot} from '../src/bot.js';
import {InputJournal,ReplayPlayer,validateLog} from '../src/input.js';
import {BUILD} from '../src/version.js';
import {C,rooms,walls,pads,dist,safe,vec} from '../src/layout.js';
import {createEconomy} from '../src/economy.js';
import {growBall} from '../src/growth.js';
import R from '../vendor/rapier.mjs';

const digest=v=>createHash('sha256').update(JSON.stringify(v)).digest('hex');
const idle={x:0,z:0,swing:false};
const action=(sim,cmd)=>{sim.applyInput(cmd);sim.step(DT);return sim.getState();};
const near=(x,y,tol=1e-5)=>assert.ok(Math.abs(x-y)<=tol,`${x} vs ${y} (±${tol})`);
const checkpoint=s=>({tick:s.tick,ballLevel:s.ballTier+1,shedTier:s.shedTier,rescued:s.rescued,capacity:s.capacity,
  coins:s.coins,bricks:s.bricks,remainingTargets:s.targets.length});
function observe(metrics,p,s){
  const b=s.ball,reach=Math.hypot(b.x-s.hand.x,b.y-s.hand.y,b.z-s.hand.z);
  assert.ok([reach,b.speed,b.mass,s.hero.x,s.hero.z].every(Number.isFinite));
  metrics.maxReach=Math.max(metrics.maxReach,reach);metrics.peakSpeed=Math.max(metrics.peakSpeed,b.speed);
  metrics.floorPenetration=Math.max(metrics.floorPenetration,b.radius-b.y);
  const nodes=[s.hand,...s.links,s.ball],unit=C.effective_chain_length_m/C.chain_links;
  for(let i=1;i<nodes.length;i++){
    const a=nodes[i-1],b=nodes[i],span=Math.hypot(a.x-b.x,a.y-b.y,a.z-b.z);
    metrics.maxSegmentExcess=Math.max(metrics.maxSegmentExcess,span-unit*(i===1||i===nodes.length-1?.5:1));
  }
  for(const w of s.targets.filter(t=>t.kind==='wall')){
    const dx=Math.max(0,Math.abs(b.x-w.x)-w.width/2),dy=Math.max(0,Math.abs(b.y-w.y)-w.height/2),
      dz=Math.max(0,Math.abs(b.z-w.z)-w.depth/2);
    const pen=b.radius-Math.hypot(dx,dy,dz);
    metrics.wallPenetration=Math.max(metrics.wallPenetration,pen);
    if(s.ballTier===2)metrics.largeBallWallPenetration=Math.max(metrics.largeBallWallPenetration,pen);
    // A swept centre crossing an intact face below its lintel is tunnelling.
    const axis=w.width>w.depth?'z':'x', tangent=axis==='z'?'x':'z',d=b[axis]-p.ball[axis];
    if(Math.abs(d)<1e-9)continue;
    const alpha=(w[axis]-p.ball[axis])/d;
    if(alpha<=0||alpha>1)continue;
    const lateral=p.ball[tangent]+alpha*(b[tangent]-p.ball[tangent]);
    const height=p.ball.y+alpha*(b.y-p.ball.y);
    if(height>=0&&height<=w.height&&Math.abs(lateral-w[tangent])<(axis==='z'?w.width:w.depth)/2){
      metrics.crossings.push({tick:s.tick,id:w.id,level:s.ballTier+1});
    }
  }
}
const metrics=()=>({maxReach:0,peakSpeed:0,maxSegmentExcess:0,wallPenetration:0,largeBallWallPenetration:0,floorPenetration:0,crossings:[]});
function conservation(s){
  const ids=s.resources.map(r=>r.id);
  assert.equal(new Set(ids).size,ids.length);
  const totals={};
  for(const kind of ['coin','brick']){
    const selected=s.resources.filter(r=>r.kind===kind);
    const counts=Object.fromEntries(['ground','carried','deposited','spent'].map(o=>[o,selected.filter(i=>i.owner===o).length]));
    assert.equal(Object.values(counts).reduce((a,b)=>a+b,0),selected.length);
    const sources=s.events.filter(e=>e.type===(kind==='coin'?'skeleton_defeat':'wall_break'));
    assert.equal(selected.length,sources.length*(kind==='coin'?C.coin_per_skeleton:C.brick_per_wall_unit));
    assert.equal(counts.carried,kind==='coin'?s.coins:s.bricks);
    totals[kind]=counts;
  }
  assert.ok(s.bricks<=s.capacity);
  return totals;
}
async function campaign(upgrades){
  const sim=await createSimulation(606),bot=new AutoBot({upgrades}),journal=new InputJournal(606,BUILD),m=metrics();
  let s=sim.getState(),states={},baseVisits=[],edgeFull=0;
  assert.equal(s.targets.filter(t=>t.kind==='wall').length,12);assert.equal(s.refugees.length,3);
  for(const r of rooms)assert.equal(s.targets.filter(t=>t.kind==='skeleton'&&t.room===r.id).length,2);
  assert.throws(()=>sim.step(.02));
  for(let i=0;i<18000&&bot.room<3;i++){
    const p=s,cmd=bot.sample(s);assert.deepEqual(Object.keys(cmd).sort(),['swing','x','z']);
    journal.append(s.tick,cmd,'auto');s=action(sim,cmd);observe(m,p,s);
    if(s.events.length!==p.events.length)conservation(s);
    if(!states[s.ballTier+1]){
      near(s.ball.mass,C.ball_mass_kg_per_level[s.ballTier]);near(s.ball.radius,C.ball_radii_m[s.ballTier]);
      near(s.ball.inertia.x,2*s.ball.mass*s.ball.radius**2/5);
      states[s.ballTier+1]={...checkpoint(s),radius:s.ball.radius,mass:s.ball.mass,principalInertia:s.ball.inertia};
    }
    if(s.bricks===s.capacity&&s.resources.some(i=>i.kind==='brick'&&i.owner==='ground'&&dist(i,s.hero)<C.pickup_radius_m))edgeFull++;
    for(const e of s.events.slice(p.events.length)){
      if(e.type==='shed_upgrade')baseVisits.push(checkpoint(s));
      if(e.type==='rescue'){
        assert.ok(dist(e,safe)<=C.safe_radius);
        assert.ok(s.events.find(f=>f.type==='follow'&&f.id===e.id&&f.tick<e.tick));
      }
    }
  }
  assert.equal(s.rescued,3);assert.equal(s.targets.length,0);
  const totals=conservation(s),log=journal.export(s);
  assert.equal(log.events.filter(e=>e.type==='drop').length,72);
  assert.equal(s.ballTier,upgrades?2:0);assert.equal(s.shedTier,upgrades?2:0);
  assert.equal(totals.coin.spent,upgrades?22:0);assert.equal(totals.brick.spent,upgrades?20:0);
  assert.equal(m.crossings.length,0);assert.ok(m.maxReach<C.effective_chain_length_m+.075);assert.ok(m.wallPenetration<.08);
  const hits=s.events.filter(e=>e.type==='hit'),groups={};
  for(const hit of hits){
    assert.ok(hit.speed>=C.base_old_values.ball_speed_gate_mps && hit.impulse>=C.hit_impulse_floor);
    const row=groups[hit.id]??=[];if(row.length)assert.ok(hit.tick-row.at(-1).tick>=C.hit_rearm_ticks);
    row.push(hit);
  }
  assert.equal(Object.keys(groups).length,18);
  if(!upgrades)for(const impacts of Object.values(groups)){assert.equal(impacts.length,2);assert.ok(impacts.every(e=>e.level===1));}
  if(upgrades){
    assert.equal(baseVisits[0].rescued,1);assert.equal(baseVisits[1].rescued,2);
    assert.equal(baseVisits[0].ballLevel,2);assert.equal(baseVisits[1].ballLevel,3);
    assert.ok(hits.some(e=>e.level===3&&e.room==='C'&&e.damage===2));
    const replay=await createSimulation(log.seed),player=new ReplayPlayer(validateLog(log,BUILD));
    let rs=replay.getState();
    while(rs.tick<log.ticks)rs=action(replay,player.sample(rs));
    assert.deepEqual(rs,s);replay.dispose();
  }
  const summary={...checkpoint(s),totals,levels:states,baseVisits,fullBackpackWithNearbyBricksTicks:edgeFull,physics:m,
    eventSha256:digest(log.events),inputSha256:digest(log.inputs),walletAndGroundSha256:digest(log.final.resources),
    hitTrace:hits.map(({tick,id,level,speed,impulse,damage,hp})=>({tick,id,level,speed,impulse,damage,hp})),
    replay:upgrades?'deepStrictEqual of entire final simulation, events, bodies and item IDs':undefined};
  sim.dispose();return {summary,log};
}
function economyEdges(){
  const events=[],ledger=createEconomy((type,data)=>events.push({type,...data}),()=>.36);
  let tick=0,index=0;
  const src=(kind,x=0,z=0)=>({id:'test-'+ ++index,kind,room:'A',x,z});
  const move={x:0,z:0},away={x:10,z:5};
  const drop=entity=>ledger.drop(entity,tick);
  const pickup=(nextTick,hero=move,obstacles=[])=>{tick=nextTick;ledger.pickup(hero,obstacles,tick);};
  const stand=(p,ticks,resize=()=>true)=>{for(let i=0;i<ticks;i++)ledger.visit(p,resize);};
  const full=Math.ceil(C.pad_confirmation_seconds/DT);
  const snap=()=>ledger.snapshot();
  let t=src('wall',.34,0);drop(t);drop(t);
  assert.equal(snap().resources.length,3);
  pickup(23);assert.equal(snap().bricks,0);
  pickup(36,{x:-.18,z:0},[{x:.05,z:0,width:.10,depth:2}]);
  for(const e of snap().resources.filter(i=>i.x>.10))assert.equal(e.owner,'ground');
  pickup(37,{x:.34,z:0});assert.equal(snap().bricks,3);
  stand(pads.brick,full-1);stand(away,1);assert.equal(snap().deposited,0);assert.equal(snap().bricks,3);
  stand(pads.brick,full);assert.equal(snap().deposited,3);assert.equal(snap().shedTier,0);
  stand(away,1);for(let j=0;j<4;j++)drop(src('wall'));pickup(tick+36);
  assert.equal(snap().bricks,8);assert.ok(snap().resources.some(i=>i.kind==='brick'&&i.owner==='ground'));
  stand(pads.brick,full);assert.equal(snap().shedTier,1);assert.equal(snap().bricks,3);
  stand(pads.brick,full*2);assert.equal(snap().bricks,3);
  stand(away,1);for(let j=0;j<3;j++)drop(src('wall'));pickup(tick+36);
  stand(pads.brick,full);assert.equal(snap().shedTier,2);assert.equal(snap().capacity,16);
  for(let j=0;j<3;j++)drop(src('wall'));pickup(tick+36);
  stand(away,1);const beforeMaxBrick=snap().resources;stand(pads.brick,full);assert.deepEqual(snap().resources,beforeMaxBrick);
  stand(away,1);drop(src('skeleton'));pickup(tick+36);stand(pads.coin,full);
  assert.equal(snap().coins,6);assert.equal(snap().ballTier,0);
  for(let j=0;j<4;j++)drop(src('skeleton'));pickup(tick+36);
  const denied=snap().resources;stand(away,1);stand(pads.coin,full,()=>false);
  assert.deepEqual(snap().resources,denied);assert.equal(snap().ballTier,0);
  stand(away,1);stand(pads.coin,full-1);stand(away,1);assert.deepEqual(snap().resources,denied);
  stand(pads.coin,full*3);assert.equal(snap().ballTier,1);assert.equal(snap().coins,20);
  stand(away,1);stand(pads.coin,full);assert.equal(snap().ballTier,2);assert.equal(snap().coins,8);
  stand(away,1);const finalIDs=snap().resources;stand(pads.coin,full);assert.deepEqual(snap().resources,finalIDs);
  return {fixture:'isolated production ledger; source issuance, pick radius/age/occlusion, transaction preconditions',confirmTicks:full,
    unique:snap().resources.length,partialBrickDeposit:3,remainingAfterFirstShed:3,coinAfterRefusedPurchase:6,
    checks:['idempotent drop','pickup delay','wall occlusion','full backpack leaves items','partial persists','leave cancels both pads',
      'one tier per entry','insufficient coins','resize veto keeps wallet','both max tiers refuse','overpayment retained'],decisions:events.filter(e=>e.type==='pad_result')};
}
async function blockedGrowth(){
  await R.init();
  const world=new R.World(vec(0,0,0)),body=world.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(0,1,0));
  const ball=world.createCollider(R.ColliderDesc.ball(C.ball_radii_m[0]).setMass(2.8),body);
  const wall=world.createCollider(R.ColliderDesc.cuboid(.1,1,1).setTranslation(.475,1,0));world.step();
  const ledger=createEconomy(()=>{},()=>.4);
  for(let n=0;n<2;n++)ledger.drop({id:'fixture-'+n,kind:'skeleton',room:'A',x:0,z:0},0);
  ledger.pickup({x:0,z:0},[],36);
  const before=ledger.snapshot(),beforeRadius=ball.radius(),beforeMass=body.mass();
  const solid=new Set([wall.handle]),endLink={translation:()=>vec(0,1.18,0)};
  const resize=tier=>growBall(world,body,ball,endLink,.36,solid,tier);
  for(let i=0;i<42;i++)ledger.visit(pads.coin,resize);
  const denied=ledger.snapshot();
  assert.deepEqual(denied.resources,before.resources);near(ball.radius(),beforeRadius);near(body.mass(),beforeMass);
  assert.ok(denied.pad.message.includes('空间不足'));
  world.removeCollider(wall,true);solid.clear();world.step();ledger.visit(safe,resize);
  for(let i=0;i<42;i++)ledger.visit(pads.coin,resize);
  near(ball.radius(),.425);near(body.mass(),2.8);assert.equal(ledger.snapshot().coins,2);
  const report={fixture:'actual Rapier obstacle + production growBall + ledger, outside live game',availableRadius:.375,
    requestedRadius:.425,beforeCoins:before.coins,afterDenialCoins:denied.coins,deniedRadius:beforeRadius,deniedMessage:denied.pad.message,
    afterRemovingFixture:{radius:ball.radius(),mass:body.mass(),coins:ledger.snapshot().coins}};
  world.free();return report;
}
function toward(s,goal,swing){
  const dx=goal.x-s.hero.x,dz=goal.z-s.hero.z,d=Math.max(.2,Math.hypot(dx,dz));
  return {x:dx/d,z:dz/d,swing};
}
async function cornerRoute(log){
  const sim=await createSimulation(log.seed),replay=new ReplayPlayer(log);let s=sim.getState();
  while(s.shedTier<2)s=action(sim,replay.sample(s));
  const start=checkpoint(s),m=metrics(),waypoints=[],room=rooms[2];
  // Approach the intact east wall, travel parallel to it and turn behind the far corner.
  const side=C.room_half_width+C.wall_thickness/2,nearZ=room.z+C.room_half_depth,farZ=room.z-C.room_half_depth;
  const path=[{x:6.85,z:6.4},{x:6.85,z:nearZ+1.6},{x:side+1.18,z:nearZ+.95},
    {x:side+1.18,z:farZ-.12},{x:side+1.18,z:farZ-1.15},{x:0,z:farZ-1.15},{x:-6.8,z:farZ-1.15},{x:-6.8,z:nearZ+1.6}];
  for(const goal of path){
    const began=s.tick;let closest=Infinity;
    while(dist(s.hero,goal)>.14 && s.tick-began<1500){
      const p=s;s=action(sim,toward(s,goal,true));observe(m,p,s);closest=Math.min(closest,dist(s.hero,goal));
    }
    assert.ok(dist(s.hero,goal)<=.14,JSON.stringify({goal,hero:s.hero}));waypoints.push({goal,reached:s.tick,closest});
  }
  assert.equal(m.crossings.length,0);assert.ok(m.maxReach<2.24);assert.ok(m.largeBallWallPenetration<.09);
  const intactAtEnd=s.targets.filter(t=>t.room==='C'&&t.kind==='wall').map(t=>t.id);
  sim.dispose();return {start,waypoints,intactAtEnd,physics:m};
}
async function earlyRescue(){
  const sim=await createSimulation(),bot=new AutoBot();let s=sim.getState();
  while(s.targets.some(t=>t.id==='A-front') && s.tick<1800)s=action(sim,bot.sample(s));
  assert.ok(!s.targets.some(t=>t.id==='A-front'));
  const civilian=()=>s.refugees[0];
  const go=(goal,done,limit)=>{for(let k=0;k<limit&&!done();k++)s=action(sim,toward(s,goal,false));assert.ok(done());};
  go(civilian(),()=>civilian().state==='following',850);
  assert.equal(s.rescued,0);const following={tick:s.tick,remainingInA:s.targets.filter(t=>t.room==='A').map(t=>t.id)};
  assert.ok(following.remainingInA.some(n=>n.includes('guard')));go(safe,()=>s.rescued===1,1000);
  const result={following,arrived:s.events.find(e=>e.type==='rescue')};sim.dispose();return result;
}
async function fullBackpack(log){
  const sim=await createSimulation(log.seed),replay=new ReplayPlayer(log);let s=sim.getState(),item;
  while(s.tick<log.ticks){
    s=action(sim,replay.sample(s));
    if(s.bricks!==s.capacity||s.targets.some(t=>t.room==='A'))continue;
    item=s.resources.find(i=>i.room==='A'&&i.kind==='brick'&&i.owner==='ground');
    if(item)break;
  }
  assert.ok(item);const started=s.tick;
  for(let i=0;i<700 && dist(s.hero,item)>.16;i++)s=action(sim,toward(s,item,false));
  assert.ok(dist(s.hero,item)<C.pickup_radius_m);
  for(let i=0;i<50;i++)s=action(sim,idle);
  assert.equal(s.resources.find(i=>i.id===item.id).owner,'ground');assert.equal(s.bricks,s.capacity);
  const res={branchTick:started,tick:s.tick,id:item.id,owner:'ground',bricks:s.bricks,capacity:s.capacity,distance:dist(s.hero,item)};
  sim.dispose();return res;
}
async function restAndRelease(){
  const sim=await createSimulation();let s=sim.getState();
  const initialSpan=Math.hypot(s.hand.x-s.ball.x,s.hand.y-s.ball.y,s.hand.z-s.ball.z);
  near(initialSpan,C.effective_chain_length_m);
  for(let i=0;i<360;i++)s=action(sim,idle);
  assert.equal(s.events.length,0);const settled=s.ball.speed;
  let peak=0;
  for(let i=0;i<360;i++){s=action(sim,{...idle,swing:true});peak=Math.max(peak,s.ball.speed);}
  for(let i=0;i<720;i++)s=action(sim,idle);
  assert.ok(peak>C.base_old_values.ball_speed_gate_mps);assert.ok(s.ball.speed<.15);assert.equal(s.events.length,0);
  const res={initialSpan,settledSpeed:settled,freeSwingPeak:peak,releasedSpeed:s.ball.speed,releaseTicks:720,unearnedEvents:s.events.length};
  sim.dispose();return res;
}
const full=await campaign(true),initial=await campaign(false);
const result={result:'PASS',stage:'MODIFY',build:BUILD,engine:R.version(),dt:DT,
  configSha256:createHash('sha256').update(await readFile(new URL('../config.json',import.meta.url))).digest('hex'),
  nominalChain:{from:'handBody local origin',to:'ballBody centre',links:C.chain_links,
  perLink:C.effective_chain_length_m/C.chain_links,nominalLength:C.effective_chain_length_m},full:full.summary,
  initialBallAllTargets:initial.summary,largestBallCornerRoute:await cornerRoute(full.log),
  earlyRescue:await earlyRescue(),fullBackpack:await fullBackpack(full.log),freePendulum:await restAndRelease(),
  transactionEdges:economyEdges(),blockedGrowth:await blockedGrowth()};
if(process.argv.includes('--evidence')){
  await writeFile(new URL('../../evidence/LOGIC_PHYSICS.json',import.meta.url),JSON.stringify(result,null,2)+'\n');
  await writeFile(new URL('../../evidence/MODIFY_INPUT_EVENTS.json',import.meta.url),JSON.stringify(full.log)+'\n');
}
console.log(JSON.stringify({ticks:full.summary.tick,initialBallOnly:initial.summary.tick,rescued:full.summary.rescued,levels:full.summary.levels,
  cornerTicks:result.largestBallCornerRoute.waypoints.at(-1).reached,crossings:result.largestBallCornerRoute.physics.crossings.length}));

