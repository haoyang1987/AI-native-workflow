// Frozen §1 and §12 simulation evidence. This command never uses a browser or a port.
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { makeSim, canonical } from '../playable-core/sim.js';
import { makeModel } from '../playable-core/view/geometry.js';
import { cameraFor, project, inView } from '../playable-core/view/camera.js';
import * as rules from '../../examples/k2-007p01/rules.js';

const spec=JSON.parse(readFileSync(new URL('../../examples/k2-007p01/game.spec.json',import.meta.url)));
const knobs=spec.rules, sha=value=>createHash('sha256').update(canonical(value)).digest('hex');
const camera=cameraFor(1080,1920,spec);
const maxTicks=3600;
const rounded=x=>Math.round(x*10000)/10000;

function run(seed,route,inspect=false) {
  const sim=makeSim(rules,spec,seed), state=sim.state;
  let worstOver=0,visiblePeak=0,sideContact=null,frontContact=null,frontReplacement=null;
  const candidates=[];
  let previous;
  for(let tick=1;tick<=maxTicks&&!state.ctaAt;tick++) {
    let input;
    if(route==='curb-cross') input=[tick,tick<600?0:tick<1350?127:-127,0,0];
    if(route==='miss-N1' && tick<=180) input=[tick,-127,0,0];
    if(route==='gentle') {
      const station=knobs.nodes[state.nodeIndex];
      const target=(station?.x||0)+Math.sin(tick/64)*0.48;
      input=[tick,Math.max(-127,Math.min(127,Math.round((target-state.x)*250))),0,0];
    }
    const eventIndex=sim.events.length;
    if(inspect && tick>=720 && !frontReplacement)
      previous=state.enemies.map(({id,x,z})=>({id,x,z})).sort((a,b)=>b.z-a.z);
    sim.step(input);
    if(!inspect || !state.heroes.length) continue;
    const line=Math.min(...state.heroes.map(h=>h.z));
    for(const e of state.enemies) worstOver=Math.max(worstOver,e.z+knobs.radius-line);
    const boss=state.boss;
    if(boss) {
      worstOver=Math.max(worstOver,boss.z+0.9-line);
      if(boss.phase==='mutated' && boss.arm>0 && boss.arm<1)
        worstOver=Math.max(worstOver,Math.min(state.distance,boss.z+1.65)-line);
    }
    if(tick%10===0) {
      const scene=rules.scene(state,spec);
      const count=scene.items.filter(e=>e.kind==='enemy' && inView(camera,e)).length;
      visiblePeak=Math.max(visiblePeak,count);
    }
    for(const e of sim.events.slice(eventIndex)) {
      if(e.kind==='hurt' && (!sideContact || !frontContact)) {
        const skeleton=state.enemies.find(v=>v.id===e.sourceId);
        if(!skeleton) continue;
        const dx=e.sourceX-e.targetX,dz=e.sourceZ-e.targetZ;
        const measurement={tick,source:skeleton.id,hero:e.targetId,dx:rounded(dx),dz:rounded(dz),hpAfter:e.hpAfter};
        if(Math.abs(dx)>0.1) sideContact??=measurement;
        if(Math.abs(dx)<0.1) frontContact??=measurement;
      }
      if(e.kind==='enemy-down' && previous && !frontReplacement && tick>=720) {
        const front=previous.find(v=>v.id===e.targetId);
        if(!front || previous.indexOf(front)>=Math.ceil(previous.length*.25)) continue;
        const back=previous.filter(v=>v.z<front.z-.7 && v.z>front.z-4 && Math.abs(v.x-front.x)<1.25);
        if(back.length) candidates.push({tick,front,back});
      }
    }
    // A surviving rear ID must physically enter the one-metre neighbourhood of a
    // front ID killed earlier. Compare against its own displacement in world metres.
    for(let i=candidates.length-1;i>=0;i--) {
      const sample=candidates[i], age=tick-sample.tick;
      if(age>90 || frontReplacement) {candidates.splice(i,1);continue;}
      if(age<12) continue;
      for(const back of sample.back) {
        const live=state.enemies.find(v=>v.id===back.id);
        if(!live || live.z-back.z<=0.7 || Math.hypot(live.x-sample.front.x,live.z-sample.front.z)>=0.85) continue;
        frontReplacement={killTick:sample.tick,observationTick:tick,frontId:sample.front.id,rearId:back.id,
          frontZ:rounded(sample.front.z),rearZBefore:rounded(back.z),rearZAfter:rounded(live.z),
          worldAdvance:rounded(live.z-back.z),distanceToOldFront:rounded(Math.hypot(live.x-sample.front.x,live.z-sample.front.z))};
        break;
      }
    }
  }
  const events=sim.events;
  return {seed,route,inputSha:sha(sim.track),stateSha:sha(state),endTick:state.tick,nodes:state.nodes,
    firstShot:events.find(e=>e.kind==='shot')?.tick,firstHit:events.find(e=>e.kind==='hit')?.tick,
    boss:events.filter(e=>['boss-enter','boss-recover','boss-mutated'].includes(e.kind)),
    wipedAt:state.wipeAt,ctaAt:state.ctaAt,
    geometry:inspect?{maxLineExcess:rounded(worstOver),visiblePeak,frontContact,sideContact,frontReplacement}:undefined};
}

function lateralFork() {
  const left=makeSim(rules,spec,spec.seed),right=makeSim(rules,spec,spec.seed);
  const start=1140,end=start+38;
  for(let i=0;i<start;i++) {left.step();right.step();}
  const before=left.state.enemies.map(({id,x,z,lane})=>({id,x,z,lane}));
  for(let i=start+1;i<=end;i++){left.step([i,-127,0,0]);right.step([i,127,0,0]);}
  const wings=[];
  for(const lane of [-1,0,1]) {
    const candidates=before.filter(e=>e.lane===lane);
    if(lane) candidates.sort((a,b)=>(b.x-a.x)*lane);
    for(const e of candidates) {
      const a=left.state.enemies.find(v=>v.id===e.id),b=right.state.enemies.find(v=>v.id===e.id);
      if(!a||!b) continue;
      const ha=left.state.heroes.find(h=>h.id===a.target),hb=right.state.heroes.find(h=>h.id===b.target);
      if(!ha||!hb) continue;
      const result={lane,id:e.id,initialX:rounded(e.x),leftX:rounded(a.x),rightX:rounded(b.x),
        targetLeft:rounded(ha.x),targetRight:rounded(hb.x),forwardLeft:rounded(a.z-e.z),forwardRight:rounded(b.z-e.z)};
      if(b.x-a.x>0.05 && hb.x-ha.x>1 && result.forwardLeft>0 && result.forwardRight>0) {
        wings.push(result);break;
      }
    }
  }
  return {start,end,leftLeader:rounded(left.state.x),rightLeader:rounded(right.state.x),wings};
}

const baseline=run(spec.seed,'bot',true), forks=lateralFork(),
  routes=[run(7002,'gentle'),run(7003,'gentle'),run(7004,'miss-N1'),run(7001,'curb-cross',true)];
const foot=project(camera,0,0,0);
const frozen={streetMetres:knobs.street,eachSide:knobs.sidewalk,heroMetres:knobs.heroHeight,ordinaryRatio:knobs.enemyHeight/knobs.heroHeight,
  bossRatio:knobs.bossHeight/knobs.heroHeight,bossArmStreetRatio:knobs.bossSpan/knobs.street,pitch:spec.view.pitch,
  footFromBottom:(camera.height-foot.y)/camera.height,expectedCapacity:knobs.capacity,nominalCTASeconds:38,actualCTASeconds:baseline.ctaAt/60};
// Measure the shipped neutral mesh, including boots, head and every hand.
const silhouettes={};
for(const [kind,w,h] of [['hero',.62,knobs.heroHeight],['enemy',.57,knobs.enemyHeight],['boss',knobs.bossSpan,knobs.bossHeight],
  ['mutant',knobs.bossSpan,knobs.bossHeight]]){
  const vertices=makeModel(kind,spec.skin.style).vertices;
  let minX=Infinity,maxX=-Infinity,minY=Infinity,maxY=-Infinity;
  for(let i=0;i<vertices.length;i+=12){
    minX=Math.min(minX,vertices[i]*w);maxX=Math.max(maxX,vertices[i]*w);
    minY=Math.min(minY,vertices[i+1]*h);maxY=Math.max(maxY,vertices[i+1]*h);
  }
  silhouettes[kind]={width:rounded(maxX-minX),height:rounded(maxY-minY),base:rounded(minY)};
}
const checks={
  opening:baseline.firstShot===1 && baseline.nodes[0].aliveAfter===2 && routes[2].nodes[0].aliveAfter===1,
  models:silhouettes.hero.height===1.75 && silhouettes.enemy.height===1.6625 &&
    ['boss','mutant'].every(k=>silhouettes[k].height===6.3 && silhouettes[k].width===4.86 && silhouettes[k].base===0),
  camera:Math.abs(frozen.footFromBottom-.32)<1e-9 && frozen.pitch===52,
  horde:baseline.geometry.visiblePeak===48,
  pressure:!!baseline.geometry.frontReplacement,
  containment:baseline.geometry.maxLineExcess<1e-7 && routes[3].geometry.maxLineExcess<1e-7 && !!routes[3].geometry.frontContact && !!routes[3].geometry.sideContact,
  pursuit:forks.wings.length===3,
  ending:baseline.boss.length===3 && baseline.boss[2].hpAfter===8200 && baseline.ctaAt-baseline.wipedAt===72
};
const report={ok:Object.values(checks).every(Boolean),domain:'Node simulation and projection; synthetic input, no independent human trials',
  checks,frozen,silhouettes,baseline,forks,routes};
console.log(JSON.stringify(report,null,2));
if(!report.ok) process.exitCode=1;
