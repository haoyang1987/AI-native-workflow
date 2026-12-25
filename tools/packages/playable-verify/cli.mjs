#!/usr/bin/env node
import {existsSync,readFileSync,realpathSync} from 'node:fs';
import {resolve,join} from 'node:path';
import {pathToFileURL,fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {performance} from 'node:perf_hooks';
import {makeSim,canonical,xorshift32} from '../playable-core/sim.js';
import {checkHosts} from './ad-contract.js';
import {tier0} from '../playable-core/physics.js';
import {cameraFor,inView,project,hudLayout,protectedHead,overlaps} from '../playable-core/view/camera.js';
const digest=bytes=>createHash('sha256').update(bytes).digest('hex');
const hash=v=>digest(canonical(v));
const checkpoints=new Set(['wall-break','rescue','upgrade','node','boss-enter','boss-recover','boss-mutated','wipe','cta']);
const rigs=[[1080,1920],[1080,1350],[1080,1080],[1920,1080]];

function trajectory(rules,spec,rows,sample,strict) {
  const sim=makeSim(rules,spec,spec.seed);
  const points=[[0,hash(sim.state)]],timeline=createHash('sha256');
  const limit=rows?.length??18000;
  while(sim.state.tick<limit) {
    const previous=sim.events.length;
    sim.step(rows?.[sim.state.tick]);
    const tick=sim.state.tick, events=sim.events.slice(previous);
    if (strict) timeline.update(JSON.stringify(sim.state)+'\n');
    if (tick%120===0 || events.some(e=>checkpoints.has(e.kind))) points.push([tick,hash(sim.state)]);
    if (sample && (tick===1 || tick%30===0 || events.some(e=>e.kind==='boss-mutated'))) sample(sim);
    if (!rows && events.some(e=>e.kind==='cta')) break;
  }
  return {sim,points,end:hash(sim.state),events:hash(sim.events),trace:strict?timeline.digest('hex'):null};
}

function worldBox(item) {
  const cos=Math.abs(Math.cos(item.rot||0)),sin=Math.abs(Math.sin(item.rot||0));
  const w=item.w??.5,d=item.d??.5;
  return {...item,w:cos*w+sin*d,d:sin*w+cos*d};
}
function viewportSample(rules,spec) {
  const byRig=rigs.map(([w,h])=>({w,h,camera:cameraFor(w,h,spec),samples:0,outside:0,occluded:0,hudOverlaps:0,first:null}));
  return {byRig,sample(sim){
    const scene=rules.scene(sim.state,spec),z=scene.focusZ||0;
    // Bound the required cast (player, active boss); off-screen spawns and scenery
    // are legal. Project the actual head/feet and test nearer opaque architecture.
    const actors=scene.items.filter(v=>v.kind==='hero'||v.kind==='boss').map(worldBox);
    const blockers=scene.items.filter(v=>['building','wall','masonry','timber','pillar'].includes(v.kind)).map(worldBox);
    for(const r of byRig) {
      const panels=Object.values(hudLayout(scene,r.camera)).filter(Boolean);
      for(const a of actors) {
      r.samples++;
      const head=project(r.camera,a.x,(a.y||0)+a.h*.84,a.z,z);
      const outside=!inView(r.camera,a,z);
      const blocked=blockers.some(b=>{
        if(b.z+(b.d||0)/2<=a.z || Math.abs(b.x-a.x)>(b.w||0)/2)return false;
        const top=project(r.camera,b.x,(b.y||0)+b.h,b.z-b.d/2,z);
        const foot=project(r.camera,b.x,b.y||0,b.z+b.d/2,z);
        return head.y>=top.y && head.y<=foot.y;
      });
      const covered=panels.some(panel=>overlaps(protectedHead(r.camera,a,z),panel));
      if(covered)r.hudOverlaps++;
      if(outside)r.outside++;if(blocked)r.occluded++;
      if(!r.first && (outside||blocked||covered))r.first={tick:sim.state.tick,id:a.id,outside,blocked,covered};
      }
    }
  }};
}
function response(rules,spec){
  const a=makeSim(rules,spec,spec.seed),b=makeSim(rules,spec,spec.seed);
  function pose(s){return s.hero?[s.hero.x,s.hero.z]:[s.x];}
  for(let tick=1;tick<=60;tick++){
    a.step([tick,127,0,1]);b.step([tick,0,0,0]);
    if(JSON.stringify(pose(a.state))!==JSON.stringify(pose(b.state)))return tick/60;
  }
  return null;
}
function fuzz(rules,spec){
  const sim=makeSim(rules,spec,spec.seed);let r=42;
  for(let t=1;t<=300;t++){
    r=xorshift32(r);sim.step([t,t%5===0?NaN:(r%1024)-512,t%7===0?Infinity:511-(r%1024),r%512]);
    if(!sim.track.at(-1).slice(1,3).every(n=>Number.isInteger(n)&&Math.abs(n)<=127))return false;
  }
  hash(sim.state);
  for(const [row,dt] of [[[302,0,0,0],1/60],[[301,0,0,0],1/30]]){
    try{sim.step(row,dt);return false;}catch(e){if(!(e instanceof RangeError))throw e;}
  }
  const b={minX:0,maxX:1,minZ:0,maxZ:1};
  return tier0.ray(-2,.5,4,0,b)?.t===.5 && !tier0.ray(-2,2,4,0,b)
    && tier0.sweepCircle(-2,.5,4,0,.5,b)?.t===.375
    && !tier0.sweepCircle(-1,-.49,.51,0,.5,b)
    && tier0.sweepAABB(-2,.5,4,0,.5,.5,b)?.t===.375
    && tier0.sweepCapsule(-2,-1,-2,2,4,0,.5,b)?.t===.375;
}
export function inspectBundle(html){
  const localOnly=!/<(?:script|link|img|iframe|source)\b[^>]*\s(?:src|href)\s*=\s*["'](?:https?:|\/\/)/i.test(html)
      && !/\b(?:fetch\(|XMLHttpRequest\(|WebSocket\()/i.test(html);
  return {bytes:Buffer.byteLength(html),localOnly,
    singlePage:/^<!doctype html>/i.test(html) && /<canvas\b/i.test(html) && html.includes('__STUDIO__')
      && (html.match(/<script\b/gi)||[]).length===1 && !/<script\b[^>]*\bsrc=/i.test(html),
    sdk:['mraid','viewableChange','getState','ready','openStoreUrl','FbPlayableAd','onCTAClick','install'].every(key=>html.includes(key))};
}
export async function verify(dir,{specPath,htmlPath,strict=true}={}) {
  const start=performance.now(),spec=JSON.parse(readFileSync(specPath||join(dir,'game.spec.json'))),
    rules=await import(pathToFileURL(join(dir,'rules.js')));
  const variant=structuredClone(spec);
  for(const key of Object.keys(variant.skin||{})){
    if (/^#[0-9a-f]{6}$/i.test(variant.skin[key]))variant.skin[key]='#'+(0xffffff^parseInt(variant.skin[key].slice(1),16)).toString(16).padStart(6,'0');
  }
  const vis=viewportSample(rules,spec);
  const original=trajectory(rules,spec,null,vis.sample,strict),input=original.sim.track;
  const repeats=[spec,spec,variant].map(s=>trajectory(rules,s,input,null,strict));
  const ev=original.sim.events,first=k=>ev.find(k)?.tick/60||null;
  const rescue=spec.id.includes('006');
  const firstHit=first(e=>e.kind===(rescue?'wall-break':'hit'));
  const gates={
    replay:repeats.every(v=>v.end===original.end && v.events===original.events && v.trace===original.trace &&
      JSON.stringify(v.points)===JSON.stringify(original.points)),
    frustum:vis.byRig.every(r=>r.samples>0&&r.outside===0&&r.occluded===0&&r.hudOverlaps===0),
    fuzzAndEdges:fuzz(rules,spec)
  };
  const metrics={TTFA:response(rules,spec),TTFR:first(e=>['wall-hit','wall-break','hit','node','pickup'].includes(e.kind)),
    first_hit_s:firstHit,full_arc_s:first(e=>e.kind==='full-arc'),cta_s:first(e=>e.kind==='cta')};
  gates.gameplay=!!(metrics.TTFA && metrics.TTFR && metrics.first_hit_s && metrics.cta_s &&
    (!rescue || (metrics.first_hit_s<=.45 && metrics.full_arc_s)));
  const bundle=inspectBundle(readFileSync(htmlPath||join(dir,'dist/index.html'),'utf8'));
  gates.bundle=bundle.bytes<=800000 && bundle.localOnly && bundle.singlePage && bundle.sdk && checkHosts();
  const report={project:spec.id,seed:spec.seed,gates,metrics,bundle,
    rigSamples:vis.byRig.map(({camera,...r})=>r),
    replay:{inputSha:hash(input),ticks:input.length,anchors:original.points.length,checkpointsSha:hash(original.points),
      stateSha:[original,...repeats].map(v=>v.end),eventsSha:original.events,fullTraceSha:original.trace},
    eventCounts:Object.fromEntries([...new Set(ev.map(e=>e.kind))].map(k=>[k,ev.filter(e=>e.kind===k).length]))};
  report.elapsed_ms=+(performance.now()-start).toFixed(2);
  gates.offlineBudget=report.elapsed_ms<=1000;
  return {ok:Object.values(gates).every(Boolean),...report};
}
if(process.argv[1] && existsSync(process.argv[1]) && realpathSync(process.argv[1])===fileURLToPath(import.meta.url)){
  try{
    const dir=resolve(process.argv[2]||'tools/examples/k2-007p01');
    const r=await verify(dir);
    console.log(JSON.stringify(r,null,2));if(!r.ok)process.exitCode=1;
  }catch(e){console.log(JSON.stringify({ok:false,error:e.message}));process.exitCode=1;}
}
