// Companion Mac hardware test, deliberately separate from the portable Node gate.
import {mkdir,readFile,writeFile} from 'node:fs/promises';
import {resolve,join} from 'node:path';
import {pathToFileURL} from 'node:url';
import {openPage} from '../video-studio/browser.mjs';
import {makeSim,stateSha} from '../playable-core/sim.js';
const [target='tools/examples/006-rift-alley-rescue',out='renders/evidence/browser',specFile,htmlFile]=process.argv.slice(2);
const dir=resolve(target),spec=JSON.parse(await readFile(specFile||join(dir,'game.spec.json')));
const rules=await import(pathToFileURL(join(dir,'rules.js'))),html=htmlFile||join(dir,'dist/index.html');
await mkdir(out,{recursive:true});
const page=await openPage(html,{width:1080,height:1920,seed:spec.seed});
const result={project:spec.id,viewport:[1080,1920],keyframes:[]};
try {
  const events=kind=>'__STUDIO__.exportAudioEvents().filter(e=>e.kind==='+JSON.stringify(kind)+')';
  result.renderer=await page.evaluate(`(()=>{
    const g=document.querySelector('canvas').getContext('webgl2'),d=g.getExtension('WEBGL_debug_renderer_info');
    return {renderer:d?g.getParameter(d.UNMASKED_RENDERER_WEBGL):g.getParameter(g.RENDERER),preserve:g.getContextAttributes().preserveDrawingBuffer}
  })()`);
  const demo=makeSim(rules,spec,spec.seed);
  while(demo.state.tick<18000 && !demo.state.ctaAt)demo.step();
  if(!demo.state.ctaAt)throw Error('No CTA in the reference run');
  const checkpoints=spec.id.includes('006')?[1,10,95,480,1400,3000,demo.state.ctaAt+60]:
    [1,180,990,1490,1550,1890,2028,demo.state.ctaAt+60];
  let previous=0;
  const p99=[];
  for(const tick of checkpoints){
    const delta=tick-previous;previous=tick;
    const times=await page.evaluate(`(()=>{
      const g=document.querySelector('canvas').getContext('webgl2'),samples=[],pixel=new Uint8Array(4);
      for(let i=0;i<${delta};i++){
        g.finish();const start=performance.now();__STUDIO__.stepFixed(1/60);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,pixel);
        samples.push(performance.now()-start);
      }
      return samples;
    })()`);
    p99.push(...times);
    const name=spec.id+'-'+tick+'.png';
    await writeFile(join(out,name),await page.screenshot());
    result.keyframes.push({tick,file:name,stateSha:await page.evaluate('__STUDIO__.getStateSha()')});
  }
  const ordered=p99.toSorted((a,b)=>a-b);
  result.frame={samples:ordered.length,p50_ms:ordered[Math.ceil(ordered.length*.5)-1],
    p99_ms:ordered[Math.ceil(ordered.length*.99)-1],max_ms:ordered.at(-1),
    method:'Metal WebGL2 stepFixed + synchronous 1-pixel fence, 1080x1920, includes simulation, GPU completion and diagnostic readback'};
  result.view=await page.evaluate('__STUDIO__.getMetrics()');
  result.keyEvents={cta:await page.evaluate(events('cta')),recover:await page.evaluate(events('boss-recover'))};
  const trace=await page.evaluate('__REPLAY__.inputs()');
  const sim=makeSim(rules,spec,spec.seed);
  for(const r of trace)sim.step(r);
  result.nodeMatchesBrowser=(await stateSha(sim.state))===result.keyframes.at(-1).stateSha;
} finally {await page.close();}
console.log(JSON.stringify(result,null,2));

if(!result.nodeMatchesBrowser || result.view.maxDrawCalls>30 ||
   (spec.id.includes('006') && result.frame.p99_ms>8))process.exitCode=1;
