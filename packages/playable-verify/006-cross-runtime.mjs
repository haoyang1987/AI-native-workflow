// Use the inputs actually consumed by the shipping single-page build. Compare every state bit.
// A failed batch is replayed from its first tick to recover the exact scalar that forked.
import {readFileSync} from 'node:fs';
import {makeSim,stateSha} from '../playable-core/sim.js';
import {openPage} from '../video-studio/browser.mjs';
import * as rules from '../../examples/006-rift-alley-rescue/rules.js';
import {fileURLToPath} from 'node:url';
const base=new URL('../../examples/006-rift-alley-rescue/',import.meta.url);
const spec=JSON.parse(readFileSync(new URL('game.spec.json',base))),html=fileURLToPath(new URL('dist/index.html',base));
const page=await openPage(html,{seed:spec.seed,width:240,height:426});
const sim=makeSim(rules,spec,spec.seed),trace=[];
let firstMismatch=null,observedSha=await page.evaluate('__STUDIO__.getStateSha()'),checked=0;
function difference(a,b,path='$'){
  if(typeof a==='object' && a!==null && typeof b==='object' && b!==null){
    for(const k of new Set([...Object.keys(a),...Object.keys(b)])){
      const found=difference(a[k],b[k],path+'.'+k);
      if(found)return found;
    }
  }else if(a!==b)return {path,node:a,chromium:b};
}
try{
  if(observedSha!==await stateSha(sim.state))
    firstMismatch={tick:0,diff:difference(sim.state,await page.evaluate('__REPLAY__.snapshot()'))};
  while(!firstMismatch && (sim.state.ctaAt===null || sim.state.tick<sim.state.ctaAt+60)){
    if(sim.state.tick>18000)throw Error('Run did not reach CTA');
    const count=sim.state.ctaAt?Math.min(60,sim.state.ctaAt+60-sim.state.tick):64;
    const batch=await page.evaluate(`(async()=>{const out=[];
      for(let i=0;i<${count};i++){__STUDIO__.stepFixed(1/60);out.push(await __STUDIO__.getStateSha());}
      return {sha:out,rows:__REPLAY__.inputs().slice(-${count})}})()`);
    for(let i=0;i<count;i++){
      const row=batch.rows[i];trace.push(row);sim.step(row);checked++;
      const expected=await stateSha(sim.state);observedSha=batch.sha[i];
      if(observedSha!==expected){
        const debug=await openPage(html,{seed:spec.seed,width:240,height:426});
        try{
          const actual=await debug.evaluate(`(()=>{for(let i=0;i<${sim.state.tick};i++)__STUDIO__.stepFixed(1/60);return __REPLAY__.snapshot()})()`);
          firstMismatch={tick:sim.state.tick,nodeSha:expected,browserSha:observedSha,diff:difference(sim.state,actual)};
        }finally{await debug.close();}
        break;
      }
    }
  }
  console.log(JSON.stringify({ok:!firstMismatch,seed:spec.seed,checkedTicks:checked,firstMismatch,
    ctaAt:sim.state.ctaAt,inputSha:await stateSha(trace),nodeSha:await stateSha(sim.state),browserSha:observedSha},null,2));
  if(firstMismatch)process.exitCode=1;
}finally{await page.close();}
