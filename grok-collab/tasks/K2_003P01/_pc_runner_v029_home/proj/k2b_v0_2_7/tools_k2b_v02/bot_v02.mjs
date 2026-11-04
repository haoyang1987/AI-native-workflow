import { createRequire } from 'node:module';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { mkdirSync, writeFileSync } from 'node:fs';
const require = createRequire(import.meta.url);
const puppeteer = require('C:/Users/Administrator/playable_k2/k2_three/node_modules/puppeteer-core');
const root = resolve(process.cwd()), outDir = join(root, 'shots_v0_2'); mkdirSync(outDir, { recursive: true });
const htmlPath = join(root, 'dist', 'K2_003P01_K2B_v0.2.html');
const P = { den:[34.5,11.5], gate:[29.6,5.4], steal:[28.2,2.8], g2:[23.5,.6], g1:[26.5,-4.6], g3:[15.8,-2.6], raw:[21,8.2], grill:[25,10], roast:[26.5,5.4], cutter:[16.8,2.8], guard:[21,-3.2], d2:[8,1.8], yard:[1.5,-.4] };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const runs = [], errors = [];
async function one(branch, seed) {
  const browser = await puppeteer.launch({ headless:true, executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe', args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'] });
  const page = await browser.newPage(); await page.setViewport({ width:540, height:960, deviceScaleFactor:1, isMobile:true, hasTouch:true });
  const pe=[]; page.on('pageerror',(e)=>pe.push(e.message)); page.on('console',(m)=>{if(m.type()==='error')pe.push(m.text());});
  const jitter=(n)=>(((seed*17+n*13)%11)-5)*.035;
  try {
    await page.goto(pathToFileURL(htmlPath).href,{waitUntil:'load'}); await sleep(700);
    const call=(name,...args)=>page.evaluate(([n,a])=>window.__WOS1?.debug?.[n]?.(...a),[name,args]);
    const state=()=>page.evaluate(()=>window.__WOS1?.debug?.state?.()||{});
    const move=async(p,n=0)=>{await Promise.race([call('moveTo',p[0]+jitter(n),p[1]+jitter(n+1)),sleep(9000)]);await sleep(90);};
    const C=await page.evaluate(()=>window.__WOS1.config.v12); const near=C.bear.positions.slice().sort((a,b)=>b[0]-a[0]).slice(0,5);
    await call('setTimeScale',8);
    async function hunt(){await move(P.yard,seed);for(let i=0;i<near.length;i++){let s=await state();if((s.carry?.leg||0)>=20)break;await move([near[i][0]+1,near[i][1]],i);await sleep(80);}await move(P.yard,2);}
    async function process(){let s=await state();await move(P.g3,3);await sleep(500);s=await state();if(!s.belts?.belt1){await move(P.raw,4);await sleep(350);await move(P.grill,5);await sleep(650);await move(P.roast,6);await sleep(650);}await move(P.g2,7);await sleep(2200);}
    async function shoo(){for(let k=0;k<3;k++){const t=(await state()).thieves?.wolves||[];const w=t.find((q)=>Number(q.carry||0)>0||q.state==='steal');if(!w)break;await move([Number(w.x),Number(w.z)],20);await sleep(180);}}
    let chosen=false, second=false, startReal=Date.now(), s={};
    for(let round=0;round<14 && Date.now()-startReal<120000;round++){
      await hunt(); await process(); await shoo(); s=await state();
      if(!chosen && s.table?.bills>=30){await move(P.g1,8);await sleep(700);s=await state();}
      if(!chosen && s.stickers?.u_guard?.shown){await move(branch==='guard'?P.guard:P.cutter,9);await sleep(9000);chosen=true;s=await state();}
      if(chosen && !second && branch==='cutter' && s.stickers?.u_cutter?.shown && Number(s.upgrades?.levels?.cutter||0)<1 && s.cash>=5){await move(P.cutter,9);await sleep(9000);s=await state();}
      if(chosen && !second && branch==='guard' && s.stickers?.u_cutter?.shown && s.cash>=5){await move(P.cutter,10);await sleep(9000);s=await state();second=Number(s.upgrades?.levels?.cutter||0)>=1;}
      if(chosen && !second && branch==='cutter' && s.stickers?.u_cutter?.shown && Number(s.upgrades?.levels?.cutter||0)>=1 && s.cash>=5){await move(P.cutter,11);await sleep(10000);s=await state();second=Number(s.upgrades?.levels?.cutter||0)>=2;}
      s=await state();
      if(s.table?.bills>0 && s.cash<200){await move(P.g1,12);await sleep(500);}
      s=await state();
      if(s.stickers?.d2?.shown){await move(P.d2,13);await sleep(5200);s=await state();}
      if(s.cta||s.stage==='S5')break;
    }
    s=await state();
    const th=s.thieves||{}; const events=(s.events||[]).map((e)=>e.name);
    runs.push({branch,seed,lostMeat:Number(th.lostMeat||0),recoveredMeat:Number(th.recoveredMeat||0),grossIncome:Number(s.grossIncome||0),spent:Number(s.spent||s.upgrades?.cumSpend||0),netIncome:Number(s.netIncome||((s.grossIncome||0)-(s.spent||0))),income30sAfterChoice:Number(s.income30sAfterChoice||0),ctaSec:Number(s.ctaSec||0),reachedCta:!!(s.cta||s.stage==='S5'),wolves:Number(th.spawned||0),waves:Number(th.waves||0),timeScale:8,events:events.slice(-20),errors:pe.slice(0,5)});
  } catch(e){errors.push(branch+': '+String(e));runs.push({branch,seed,lostMeat:0,recoveredMeat:0,grossIncome:0,spent:0,netIncome:0,income30sAfterChoice:0,ctaSec:0,reachedCta:false,wolves:0,waves:0,timeScale:8,errors:[String(e)]});}
  await browser.close();
}
for(let i=0;i<5;i++)await Promise.all([one('guard',1000+i*37),one('cutter',11000+i*37)]);
const summary={};for(const branch of ['guard','cutter']){const a=runs.filter((r)=>r.branch===branch);const avg=(k)=>a.reduce((x,r)=>x+Number(r[k]||0),0)/Math.max(1,a.length);summary[branch]={runs:a.length,avgLostMeat:avg('lostMeat'),avgRecoveredMeat:avg('recoveredMeat'),avgNetIncome:avg('netIncome'),minNetIncome:Math.min(...a.map((r)=>r.netIncome)),maxNetIncome:Math.max(...a.map((r)=>r.netIncome)),avgCtaSec:avg('ctaSec'),ctaCount:a.filter((r)=>r.reachedCta).length};}
const result={runs,summary,errors};writeFileSync(join(outDir,'bot_v02.json'),JSON.stringify(result,null,2),'utf8');console.log(JSON.stringify(result,null,2));process.exit(errors.length?1:0);
