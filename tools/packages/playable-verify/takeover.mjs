// Real CDP input dispatch goes through the same PointerEvent handlers as a finger.
// Preserve each resulting quantized input row and compare the resulting browser
// state and event trail with a clean Node replay.
import {readFile,mkdir,writeFile} from 'node:fs/promises';
import {resolve,join} from 'node:path';
import {pathToFileURL} from 'node:url';
import {openPage} from '../video-studio/browser.mjs';
import {makeSim,stateSha} from '../playable-core/sim.js';
const dir=resolve(process.argv[2]||'tools/examples/k2-007p01'),out=resolve(process.argv[3]||'renders/evidence/browser');
const spec=JSON.parse(await readFile(join(dir,'game.spec.json'))),rules=await import(pathToFileURL(join(dir,'rules.js')));
await mkdir(out,{recursive:true});
const results=[];
for(const scenario of [{at:25,dx:0,end:185},{at:25,dx:150,end:185},{at:1520,dx:-140,end:2160}]){
  const page=await openPage(join(dir,'dist/index.html'),{width:540,height:960,seed:spec.seed});
  try{
    const step=n=>page.evaluate(`(()=>{for(let i=0;i<${n};i++)__STUDIO__.stepFixed(1/60)})()`);
    await step(scenario.at);
    const before=await page.evaluate('__STUDIO__.getStateSha()');
    await page.send('Input.dispatchMouseEvent',{type:'mousePressed',x:240,y:750,button:'left',buttons:1,clickCount:1});
    await page.send('Input.dispatchMouseEvent',{type:'mouseMoved',x:240+scenario.dx,y:750,buttons:1});
    const continuous=await page.evaluate('__STUDIO__.getStateSha()')===before;
    await step(scenario.end-scenario.at);
    await page.send('Input.dispatchMouseEvent',{type:'mouseReleased',x:240+scenario.dx,y:750,button:'left',buttons:0});
    const input=await page.evaluate('__REPLAY__.inputs()'),terminal=await page.evaluate('__STUDIO__.getStateSha()');
    const frost=structuredClone(spec);frost.skin={...spec.skin,style:'frost',hero:'#922864'};
    const replays=[spec,spec,frost].map(s=>makeSim(rules,s,spec.seed));
    for(const replay of replays)for(const row of input)replay.step(row);
    const replay=replays[0],replayShas=await Promise.all(replays.map(v=>stateSha(v.state)));
    const browserEvents=await page.evaluate('__STUDIO__.exportAudioEvents()');
    const sameEvents=replays.every(v=>JSON.stringify(v.events)===JSON.stringify(browserEvents));
    const manual=await page.evaluate('__STUDIO__.getMetrics().manual');
    const nodes=replay.events.filter(e=>e.kind==='node');
    results.push({scenario,continuous,manual,nodeReplayMatch:replayShas.every(sha=>sha===terminal)&&sameEvents,replayShas,sameEvents,
      inputSha:await stateSha(input),endSha:terminal,firstNode:nodes[0],nodeCount:nodes.length,
      bossSeen:replay.events.some(e=>e.kind==='boss-enter')});
    await writeFile(join(out,'input-'+scenario.at+'-'+scenario.dx+'.json'),JSON.stringify(input));
  }finally{await page.close();}
}
console.log(JSON.stringify(results,null,2));
if(!results.every(r=>r.continuous&&r.manual&&r.nodeReplayMatch) ||
  results[0].firstNode?.aliveAfter!==2 || results[1].firstNode?.aliveAfter!==1 || !results[2].bossSeen)process.exitCode=1;
