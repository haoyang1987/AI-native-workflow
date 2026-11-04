// K2_003P01_K2B v0.2.3 LOCKED bot (Web, 2026-10-30 UTC+8). From v0.2.2 bot: tests dist/K2_003P01_K2B_v0.2.3.html; CONFIG must equal lock 1c83bc65 (=v0.2.2); payDwell=0.4; full event log; d2ToSettle. If logic untouched, runner may accept reuse of v0.2.2 box 10/10 (see gate). CTA slow = gap.
// Only debug.moveTo / stop / setTimeScale / state are used (no grantCash). Owned by Web. Codex must NOT edit this file (runner watchdog checks its SHA). Output: shots_v0_2_3/bot_v023.json
import { createRequire } from 'node:module';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { mkdirSync, writeFileSync, readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
const require = createRequire(import.meta.url);
const puppeteer = require('C:/Users/Administrator/playable_k2/k2_three/node_modules/puppeteer-core');
const CFG_LOCK='1c83bc65c1cff0c0f12242ed44a93bd0848d9c499a4b04c449b50df524d582aa';
const CFG_BASE='460b7249e8f8c934ee2871a2db659287a5afe971be6c266e557fdbfc8380a560';
const root = resolve(process.cwd()), outDir = join(root, 'shots_v0_2_3'); mkdirSync(outDir, { recursive: true });
const htmlPath = join(root, 'dist', 'K2_003P01_K2B_v0.2.3.html');
const cfgSha = createHash('sha256').update(readFileSync(join(root,'src','config.ts'))).digest('hex');
const cfgOkFile = cfgSha === CFG_LOCK && /\bpayDwell\s*:\s*0\.4\b/.test(readFileSync(join(root,'src','config.ts'),'utf8'));
const P = { g2:[23.5,.6], g1:[26.5,-4.6], g3:[15.8,-2.6], raw:[21,8.2], grill:[25,10], roast:[26.5,5.4], cutter:[16.8,2.8], guard:[21,-3.2], d2:[8,1.8], yard:[1.5,-.4] };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const runs = [], errors = [];
const TS = 8, REAL_LIMIT_MS = 150000, MAX_ROUNDS = 30;
async function one(branch, seed) {
  const browser = await puppeteer.launch({ headless:true, executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe', args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'] });
  const page = await browser.newPage(); await page.setViewport({ width:540, height:960, deviceScaleFactor:1, isMobile:true, hasTouch:true });
  const pe=[]; page.on('pageerror',(e)=>pe.push(e.message)); page.on('console',(m)=>{if(m.type()==='error')pe.push(m.text());});
  const jitter=(n)=>(((seed*17+n*13)%11)-5)*.035;
  let d2Steps=0; const trace=[];
  try {
    await page.goto(pathToFileURL(htmlPath).href,{waitUntil:'load'}); await sleep(700);
    const runtimeCfg = await page.evaluate(()=>window.__WOS1?.configSha||null);
    const runtimePayDwell = await page.evaluate(()=>window.__WOS1?.config?.v12?.stickers?.payDwell);
    if(runtimePayDwell!==0.4) pe.push('payDwell!='+runtimePayDwell);
    const call=(name,...args)=>page.evaluate(([n,a])=>window.__WOS1?.debug?.[n]?.(...a),[name,args]);
    const state=()=>page.evaluate(()=>window.__WOS1?.debug?.state?.()||{});
    const done=(s)=>!!(s.cta||s.stage==='S5');
    const d2Check=async()=>{ let s=await state(); if(done(s)||s.stage==='S4')return true; if(s.stickers?.d2?.shown){ d2Steps++; await Promise.race([call('moveTo',P.d2[0],P.d2[1]),sleep(9000)]); for(let i=0;i<80;i++){ s=await state(); if(done(s))return true; await sleep(100);} } return done(s); };
    const move=async(p,n=0)=>{await Promise.race([call('moveTo',p[0]+jitter(n),p[1]+jitter(n+1)),sleep(9000)]);await sleep(90);};
    const C=await page.evaluate(()=>window.__WOS1.config.v12); const near=C.bear.positions.slice().sort((a,b)=>b[0]-a[0]).slice(0,5);
    await call('setTimeScale',TS);
    async function hunt(){await move(P.yard,seed);for(let i=0;i<near.length;i++){if(await d2Check())return;let s=await state();if((s.carry?.leg||0)>=20)break;await move([near[i][0]+1,near[i][1]],i);await sleep(80);}await move(P.yard,2);}
    async function process(){if(await d2Check())return;let s=await state();await move(P.g3,3);await sleep(500);s=await state();if(!s.belts?.belt1){await move(P.raw,4);await sleep(350);await move(P.grill,5);await sleep(650);await move(P.roast,6);await sleep(650);}if(await d2Check())return;await move(P.g2,7);await sleep(2200);}
    async function shoo(){for(let k=0;k<3;k++){if(await d2Check())return;const t=(await state()).thieves?.wolves||[];const w=t.find((q)=>Number(q.carry||0)>0||q.state==='steal');if(!w)break;await move([Number(w.x),Number(w.z)],20);await sleep(180);}}
    const snap=async(tag)=>{const s=await state();const ev=s.events||[];trace.push({tag,t:ev.length?ev[ev.length-1].t:null,cash:s.cash,spent:s.spent,bills:s.table?.bills,counter:s.table?.counter,guardPaid:s.stickers?.u_guard?.paid,guardCost:s.stickers?.u_guard?.cost,cutterPaid:s.stickers?.u_cutter?.paid,cutterCost:s.stickers?.u_cutter?.cost,levels:s.upgrades?.levels,hero:s.hero});};
    async function payWait(p,n,ms,tag){await snap('payStart:'+tag);await move(p,n);for(let k=0;k<ms;k+=500){if(await d2Check())break;await sleep(500);}await snap('payEnd:'+tag);}
    let chosen=false, second=false, startReal=Date.now(), s={}, rounds=0;
    for(let round=0;round<MAX_ROUNDS && Date.now()-startReal<REAL_LIMIT_MS;round++){
      rounds=round+1; await snap('round'+rounds);
      await hunt(); if(await d2Check())break; await process(); if(await d2Check())break; await shoo(); if(await d2Check())break; s=await state();
      if(!chosen && s.table?.bills>=30){await move(P.g1,8);await sleep(700);s=await state();}
      if(!chosen && s.stickers?.u_guard?.shown){await payWait(branch==='guard'?P.guard:P.cutter,9,9000,'choice');chosen=true;s=await state();}
      if(await d2Check())break;
      if(chosen && !second && branch==='cutter' && s.stickers?.u_cutter?.shown && Number(s.upgrades?.levels?.cutter||0)<1 && s.cash>=5){await payWait(P.cutter,9,9000,'cutterLv1');s=await state();}
      if(chosen && !second && branch==='guard' && s.stickers?.u_cutter?.shown && s.cash>=5){await payWait(P.cutter,10,9000,'guardThenCutter');s=await state();second=Number(s.upgrades?.levels?.cutter||0)>=1;}
      if(chosen && !second && branch==='cutter' && s.stickers?.u_cutter?.shown && Number(s.upgrades?.levels?.cutter||0)>=1 && s.cash>=5){await payWait(P.cutter,11,10000,'cutterLv2');s=await state();second=Number(s.upgrades?.levels?.cutter||0)>=2;}
      if(await d2Check())break;
      s=await state();
      if(s.table?.bills>0 && s.cash<200){await move(P.g1,12);await sleep(500);}
      if(await d2Check())break;
    }
    for(let i=0;i<60;i++){ s=await state(); if(done(s))break; await sleep(100); }
    s=await state();
    const th=s.thieves||{}; const ev=(s.events||[]).map((e)=>({t:Number(e.t),name:String(e.name)})); const names=ev.map((e)=>e.name);
    const firstT=(n)=>{const e=ev.find((x)=>x.name===n);return e?e.t:null;}; const firstPre=(pre)=>{const e=ev.find((x)=>x.name.startsWith(pre));return e?e.t:null;};
    const iD2=names.indexOf('stickerShown:d2'), iSet=names.indexOf('settleStart'), iD3=names.indexOf('stickerShown:d3'), iD4=names.indexOf('stickerShown:d4'); const tD3=firstT('stickerShown:d3');
    const tY=firstT('heroYouJin'), tD2=firstT('stickerShown:d2'), tSet=firstT('settleStart'), tCta=firstT('cta');
    const fin=(x)=>typeof x==='number'&&isFinite(x)?+x.toFixed(3):null;
    runs.push({branch,seed,runtimeConfigSha:runtimeCfg,configOk:(runtimeCfg===cfgSha)&&cfgOkFile&&runtimePayDwell===0.4,reachedCta:done(s),ctaSec:Number(s.ctaSec||tCta||0),
      d2Shown:iD2>=0,d2ToSettle:iD2>=0&&iSet>iD2&&(iD3<0||(iD3>iD2&&tD3>=firstT('settleStart')))&&(iD4<0||iD4>iD2),tYouJin:fin(tY),tD2Shown:fin(tD2),d2DelaySec:(tY!==null&&tD2!==null)?fin(tD2-tY):null,tSettleStart:fin(tSet),settleToCtaSec:(tSet!==null&&tCta!==null)?fin(tCta-tSet):null,
      tMilestone300:fin(firstT('milestone:300')),tFirstSale:fin(firstT('sale')),tFirstCashPick:fin(firstT('cashPick')),tChoice:fin(firstPre('upgrade:')),
      stall:{toFirstCashPick:fin(firstT('cashPick')),firstCashToChoice:(firstT('cashPick')!==null&&firstPre('upgrade:')!==null)?fin(firstPre('upgrade:')-firstT('cashPick')):null,choiceTo300:(firstPre('upgrade:')!==null&&firstT('milestone:300')!==null)?fin(firstT('milestone:300')-firstPre('upgrade:')):null,t300ToD2:(firstT('milestone:300')!==null&&tD2!==null)?fin(tD2-firstT('milestone:300')):null,d2ToSettle:(tD2!==null&&tSet!==null)?fin(tSet-tD2):null},
      lostMeat:Number(th.lostMeat||0),recoveredMeat:Number(th.recoveredMeat||0),grossIncome:Number(s.grossIncome||0),spent:Number(s.spent||0),netIncome:Number(s.netIncome??((s.grossIncome||0)-(s.spent||0))),
      income30sAfterChoice:Number(s.income30sAfterChoice||0),wolves:Number(th.spawned||0),waves:Number(th.waves||0),sales:names.filter((n)=>n==='sale').length,cashPicks:names.filter((n)=>n==='cashPick').length,
      upgrades:s.upgrades?.levels||{},finalStickers:{u_guard:s.stickers?.u_guard,u_cutter:s.stickers?.u_cutter,d2:s.stickers?.d2},trace,d2Steps,rounds,timeScale:TS,realMs:Date.now()-startReal,events:ev,errors:pe.slice(0,5)});
  } catch(e){errors.push(branch+': '+String(e));runs.push({branch,seed,reachedCta:false,ctaSec:0,d2Shown:false,d2ToSettle:false,lostMeat:0,netIncome:0,income30sAfterChoice:0,errors:[String(e)]});}
  await browser.close();
}
for(let i=0;i<5;i++)await Promise.all([one('guard',1000+i*37),one('cutter',11000+i*37)]);
const summary={};for(const branch of ['guard','cutter']){const a=runs.filter((r)=>r.branch===branch);const avg=(k)=>+(a.reduce((x,r)=>x+Number(r[k]||0),0)/Math.max(1,a.length)).toFixed(2);summary[branch]={runs:a.length,ctaCount:a.filter((r)=>r.reachedCta).length,d2ToSettleCount:a.filter((r)=>r.d2ToSettle).length,avgCtaSec:avg('ctaSec'),minCtaSec:Math.min(...a.map((r)=>r.ctaSec)),maxCtaSec:Math.max(...a.map((r)=>r.ctaSec)),avgD2DelaySec:avg('d2DelaySec'),avgMilestone300:avg('tMilestone300'),avgLostMeat:avg('lostMeat'),avgRecoveredMeat:avg('recoveredMeat'),avgNetIncome:avg('netIncome'),avgIncome30sAfterChoice:avg('income30sAfterChoice')};}
const result={tool:'bot_v023.mjs (locked)',html:htmlPath,configWant:cfgSha,configBase:CFG_BASE,configLock:CFG_LOCK,cfgOkFile,runs,summary,errors};writeFileSync(join(outDir,'bot_v023.json'),JSON.stringify(result,null,2),'utf8');console.log(JSON.stringify({summary,errors}));process.exit(errors.length?1:0);
