// Test the actual opening, the sealed route, stock ledger and contacts throughout the demo.
import {readFileSync} from 'node:fs';
import {makeSim} from '../playable-core/sim.js';
import {tier0} from '../playable-core/physics.js';
import * as rules from '../../examples/006-rift-alley-rescue/rules.js';
import {scenery,cast} from '../../examples/006-rift-alley-rescue/alley.js';
const spec=JSON.parse(readFileSync(new URL('../../examples/006-rift-alley-rescue/game.spec.json',import.meta.url)));
const r=spec.rules,newGame=()=>makeSim(rules,spec,spec.seed);
const run=newGame(),s=run.state,side=newGame(),idle=newGame(),hold=newGame();
let bentTicks=0,penetrations=0,obstructedLinks=0,maxReach=0,firstWrap=null;
for(let i=1;i<=10000&&!s.ctaAt;i++){
  run.step();
  const solids=[...scenery(r),...s.walls],rad=r.ballRadius[s.ballLevel];
  const knots=s.chain;
  if(knots.length>2){bentTicks++;firstWrap??={tick:i,knots};}
  let reach=0;
  for(let k=1;k<knots.length;k++){
    const a=knots[k-1],b=knots[k];
    const dx=b.x-a.x,dz=b.z-a.z;
    reach+=Math.hypot(dx,dz);
    if(cast(tier0,a,dx,dz,.013,solids))obstructedLinks++;
  }
  maxReach=Math.max(maxReach,reach);
  if(cast(tier0,s.ball,0,0,rad-.0001,solids))penetrations++;
}
for(let i=1;i<=610;i++)side.step([i,i<=113?127:0,i>113?-127:0,0]);
for(let i=1;i<=5000;i++)idle.step([i,0,0,0]);
for(let i=1;i<=90;i++)hold.step([i,0,0,1]);
const number=(k)=>run.events.filter(e=>e.kind===k).length;
const first=(a,k)=>a.events.find(e=>e.kind===k)?.tick;
const report={
  checks:{
    opening: first(hold,'wall-break')/60<=.45,
    sealed:side.state.hero.z>r.rooms[0].front && side.state.walls.every(w=>w.hp>0),
    neutral:idle.events.length===0 && idle.state.ctaAt===null,
    chain:maxReach<=r.length+1e-7 && bentTicks>0 && obstructedLinks===0 && penetrations===0,
    economy:number('wall-break')===12 && number('enemy-down')===6 && number('rescue')===3 &&
      s.stored===16 && s.coins===14 && s.ballLevel===2 && s.storeLevel===2 && !!s.ctaAt
  },
  opening:{stationaryFirstBreakTick:first(hold,'wall-break'),botFirstBreakTick:first(run,'wall-break'),botFirstCircleTick:first(run,'full-arc')},
  attemptedSideRoute:side.state.hero,neutralTicks:idle.state.tick,
  chain:{bentTicks,firstWrap,maxReach,penetrations,obstructedLinks},
  ledger:{walls:number('wall-break'),kills:number('enemy-down'),rescued:number('rescue'),bricks:s.stored,coins:s.coins,ctaAt:s.ctaAt}
};
report.ok=Object.values(report.checks).every(Boolean);
console.log(JSON.stringify(report,null,2));if(!report.ok)process.exitCode=1;
