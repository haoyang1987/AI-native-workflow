import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {readFile, writeFile, mkdir} from 'node:fs/promises';
import {pack} from '../../playable-core/build.mjs';
import {verify} from '../../playable-verify/cli.mjs';
import {makeSim} from '../../playable-core/sim.js';
import {render} from '../../video-studio/render.mjs';
import * as rules from './story/rules.js';

const root=fileURLToPath(new URL('../../../../',import.meta.url));
const story=path.join(root,'tools/packages/workflow-tools/media/story');
const variants={
  rush:{enemyHP:20, bossHP:2000, healAt:-1, damage:30, heroHP:5},
  close:{mutatedArmorDamage:64},
  rally:{mutatedArmorDamage:66}
};
const [out,mode,palettePath]=process.argv.slice(2);
const plan=mode==="--plan"?JSON.parse(await readFile(palettePath)):null;
const palette=mode==="--palette"?JSON.parse(await readFile(palettePath)):plan?.palette;
const input=plan?path.join(path.dirname(palettePath),'input.spec.json'):path.join(root,'tools/examples/k2-007p01/game.spec.json');
if (!out) throw Error('Usage: node bodies.mjs OUTPUT [probe]');
for (const [id,tuning] of Object.entries(variants)) {
  if(plan && !plan.body_stories.includes(id)) continue;
  const spec=JSON.parse(await readFile(input));
  if(palette) Object.assign(spec.skin,{road:palette.road,hero:palette.hero,gate:palette.energy_blue,
    powerGate:palette.energy_red,mutated:palette.energy_red,tracer:palette.key_light});
  spec.id='k2-007a01-'+id;
  Object.assign(spec.rules,tuning);
  const sim=makeSim(rules,spec,spec.seed);
  while(!sim.state.ctaAt && sim.state.tick < 3500) sim.step();
  const s=sim.state;
  const trace={story:id,final:s.phase,victoryAt:s.victoryAt, wipeAt:s.wipeAt,ctaAt:s.ctaAt,
    bossHP:s.boss?.hp,alive:s.heroes.length,
    kills:sim.events.filter(e=>e.kind==='enemy-down').length,
    heroLoss:sim.events.filter(e=>e.kind==='hero-down').length,
    mutatedAt:sim.events.find(e=>e.kind==='boss-mutated')?.tick,
    bossAt:sim.events.find(e=>e.kind==='boss-enter')?.tick};
  console.log(JSON.stringify(trace));
  if(mode==='probe') continue;
  const victory = s.victoryAt!=null;
  if (!s.ctaAt || (id==='close' ? victory || s.boss.hp/spec.rules.bossHP > .01 : !victory) ||
      (id==='rally' && (!trace.mutatedAt || !trace.heroLoss))) throw Error('Unexpected game outcome '+id);
  const dir=path.join(out,id);
  await mkdir(dir,{recursive:true});
  const specPath=path.join(dir,'game.spec.json');
  const htmlPath=path.join(dir,'index.html');
  await writeFile(specPath,JSON.stringify(spec));
  await pack(story,{specPath,out:htmlPath});
  const proof=await verify(story,{specPath,htmlPath});
  await writeFile(path.join(dir,'verify.json'),JSON.stringify(proof,null,2));
  if(!proof.ok) throw Error('Playable verify failed '+JSON.stringify(proof.gates));
  // Four cuts retain an opening station, multiplication, boss and resolved outcome.
  const end=s.ctaAt+46, finalLength=510;
  const cuts=[[0,210],[600,750],[970,1120],[end-finalLength,end]];
  if(cuts[2][1]>cuts[3][0]) throw Error('Overlapping edits');
  const bytes=await readFile(htmlPath);
  for(const [rig,height] of [['4x5',1350],['9x16',1920]]) {
    if(plan && !plan.rigs.includes(rig)) continue;
    const dest=path.join(dir,rig+'.mp4'),start=performance.now();
    const receipt=await render(bytes,dest,{width:1080,height,rig:rig.replace('x',':'),seed:spec.seed,segments:cuts});
    await writeFile(dest+'.json',JSON.stringify({...trace,...receipt,render_seconds:(performance.now()-start)/1000},null,2));
  }
}
