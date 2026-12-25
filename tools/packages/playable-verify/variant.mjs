// Rebuild the unmodified rules module against a single alternative spec. The
// generated spec and both comparison frames are retained with the local receipt.
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';
import {pack} from '../playable-core/build.mjs';
import {makeSim,stateSha} from '../playable-core/sim.js';
import {openPage} from '../video-studio/browser.mjs';
const started=performance.now(),dir=resolve('tools/examples/k2-007p01'),out=resolve('renders/variant');
await mkdir(out,{recursive:true});
const spec=JSON.parse(await readFile(join(dir,'game.spec.json')));
const alternate=structuredClone(spec);
alternate.skin={...spec.skin,style:'frost',name:'Frost Watch',hero:'#922864',enemy:'#bce7ff',
  boss:'#457594',mutated:'#16cce8',road:'#596a81',building:'#728cb5',gate:'#81d5ff',weapon:'#ffb944'};
const specPath=join(out,'game.spec.json');
await writeFile(specPath,JSON.stringify(alternate,null,2)+'\n');
const {out:html,bytes}=await pack(dir,{specPath,out:join(out,'index.html')});
const buildMs=performance.now()-started;
const rules=await import(pathToFileURL(join(dir,'rules.js')));
let states=[],screens=[];
for(const [index,file] of [join(dir,'dist/index.html'),html].entries()){
  const page=await openPage(file,{width:540,height:960,seed:spec.seed});
  try{
    await page.evaluate('(()=>{for(let i=0;i<1560;i++)__STUDIO__.stepFixed(1/60)})()');
    states.push(await page.evaluate('__STUDIO__.getStateSha()'));
    const frame=await page.screenshot();
    await writeFile(join(out,['base.png','frost.png'][index]),frame);
    screens.push(createHash('sha256').update(frame).digest('hex'));
  }finally{await page.close();}
}
const tuned=structuredClone(spec);tuned.rules.strafe=spec.rules.strafe*.75;
const a=makeSim(rules,spec,spec.seed),b=makeSim(rules,tuned,spec.seed);
for(let t=1;t<=40;t++){a.step([t,65,0,0]);b.step([t,65,0,0]);}
const evidence={bytes,buildMs:+buildMs.toFixed(2),withBrowserCheckMs:+(performance.now()-started).toFixed(2),
  appearanceOnly:{sameState:states[0]===states[1],stateSha:states,differentFrames:screens[0]!==screens[1],pngSha:screens},
  tuning:{changed:'rules.strafe',endX:[a.state.x,b.state.x],differentState:(await stateSha(a.state))!==(await stateSha(b.state))}};
console.log(JSON.stringify(evidence,null,2));
if(!evidence.appearanceOnly.sameState||!evidence.appearanceOnly.differentFrames||a.state.x===b.state.x||buildMs>=120000)
  process.exitCode=1;
