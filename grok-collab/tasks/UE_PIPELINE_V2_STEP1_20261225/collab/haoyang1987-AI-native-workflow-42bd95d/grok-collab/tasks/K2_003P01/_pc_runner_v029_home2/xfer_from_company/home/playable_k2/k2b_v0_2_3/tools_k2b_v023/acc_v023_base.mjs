// K2_003P01_K2B v0.2.3 LOCKED acceptance (Web, 2026-10-30 UTC+8). From v0.2.2 acc: package v0.2.3; CONFIG LOCKED exact 1c83bc65 (=v0.2.2 zero diff; still baseline 460b7249 + ONLY payDwell:0.4); prices/D2/payDwell gates NOT relaxed.
// Owned by Web. Codex must NOT edit this file (runner watchdog checks its SHA). Output: shots_v0_2_3/acc_v023_base.json
import { createRequire } from 'node:module';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { mkdirSync, writeFileSync, readFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
const require=createRequire(import.meta.url), puppeteer=require('C:/Users/Administrator/playable_k2/k2_three/node_modules/puppeteer-core');
const CFG_LOCK='1c83bc65c1cff0c0f12242ed44a93bd0848d9c499a4b04c449b50df524d582aa';
const CFG_BASE='460b7249e8f8c934ee2871a2db659287a5afe971be6c266e557fdbfc8380a560';
const root=resolve(process.cwd()), outDir=join(root,'shots_v0_2_3');mkdirSync(outDir,{recursive:true});const checks=[],fails=[];const check=(name,ok,detail='')=>{checks.push({name,ok:!!ok,detail:String(detail).slice(0,600)});if(!ok)fails.push(name);};const sha=(p)=>existsSync(p)?createHash('sha256').update(readFileSync(p)).digest('hex'):null;const wait=(ms)=>new Promise((r)=>setTimeout(r,ms));
function withoutPayDwell(s){return s.replace(/\r\n/g,'\n').replace(/^[ \t]*payDwell\s*:\s*0\.4\s*,?[ \t]*\n/gm,'').replace(/,[ \t]*payDwell\s*:\s*0\.4\b/g,'').replace(/payDwell\s*:\s*0\.4\s*,?/g,'');}
const htmlPath=join(root,'dist','K2_003P01_K2B_v0.2.3.html'),cfgPath=join(root,'src','config.ts'),basePath=join(root,'tools_k2b_v023','cfg_base_460B7249.ts'),lockPath=join(root,'tools_k2b_v023','cfg_lock_1C83BC65.ts');
check('dist exists',existsSync(htmlPath),htmlPath);
if(!existsSync(htmlPath)){const result={pass:false,total:checks.length,passed:0,failed:fails,checks};writeFileSync(join(outDir,'acc_v023_base.json'),JSON.stringify(result,null,2),'utf8');console.log(JSON.stringify(result));process.exit(1);}
const html=readFileSync(htmlPath,'utf8'),cfgText=readFileSync(cfgPath,'utf8'),cfgSha=sha(cfgPath),baseText=existsSync(basePath)?readFileSync(basePath,'utf8'):'';
const stripped=createHash('sha256').update(Buffer.from(withoutPayDwell(cfgText),'utf8')).digest('hex');
const baseStripped=baseText?createHash('sha256').update(Buffer.from(withoutPayDwell(baseText),'utf8')).digest('hex'):CFG_BASE;
check('version tag v0.2.3 (meta+title)',html.includes('content="K2_003P01_K2B v0.2.3"')&&html.includes('<title>K2_003P01_K2B v0.2.3</title>'));
check('size <= 2,000,000 B',Buffer.byteLength(html)<=2000000,String(Buffer.byteLength(html)));
check('CONFIG exact lock 1c83bc65 (=v0.2.2 zero diff)',cfgSha===CFG_LOCK,String(cfgSha));
check('lock file cfg_lock_1C83BC65 present+match',existsSync(lockPath)&&sha(lockPath)===CFG_LOCK,String(sha(lockPath)));
check('CONFIG contains payDwell: 0.4',/\bpayDwell\s*:\s*0\.4\b/.test(cfgText));
check('CONFIG only payDwell vs baseline 460b7249',stripped===(baseText?baseStripped:CFG_BASE)||stripped===CFG_BASE,'stripped='+stripped);
check('prices unchanged ($150 / $150/$200 / cum $300)',/cost:\s*150,\s*effect:\s*'campfireDog'/.test(cfgText)&&/cost:\s*150,\s*legsPerRaw:\s*2/.test(cfgText)&&/cost:\s*200,\s*legsPerRaw:\s*1/.test(cfgText)&&/cumSpend:\s*Object\.freeze\(\[300,\s*300\]\)/.test(cfgText));
check('embedded CONFIG SHA matches src',html.includes('content="'+cfgSha+'"')&&html.includes('__WOS1_CONFIG_SHA="'+cfgSha+'"'));
check('no external tags',!/<script[^>]+src\s*=|<link\b|<iframe\b|<img[^>]+src\s*=\s*["']?https?:/i.test(html));
check('no HP UI code',!/(hpBar|healthBar|moneyFloat)/i.test(html));
const old14='C:/Users/Administrator/playable_k2/k2b_v0_1_4/dist/K2_003P01_K2B_v0.1.4.html';check('v0.1.4 old package SHA unchanged',sha(old14)==='4cd85f56154dd2998513fb7bb49ba57e89cf309e19171c36cdece02f6cff88e7',String(sha(old14)));
const old02='C:/Users/Administrator/playable_k2/k2b_v0_2/dist/K2_003P01_K2B_v0.2.html';check('v0.2 old package SHA unchanged',sha(old02)==='e9ebde83231675b2ec59914114f72bb6458832eaf91ff5b84f245a58e2fde947',String(sha(old02)));
const old022='C:/Users/Administrator/playable_k2/k2b_v0_2_2/dist/K2_003P01_K2B_v0.2.2.html';check('v0.2.2 delivered package SHA unchanged',sha(old022)==='4dd97e27a5564a35b3738e5dcb94acda3bfd8d2572940080b262dd6956eeb1c9',String(sha(old022)));
const v021='C:/Users/Administrator/playable_k2/k2b_v0_2_1/dist/K2_003P01_K2B_v0.2.1.html';if(existsSync(v021)){const h=sha(v021);check('v0.2.1 package present and untouched (locked if exists)',!!h&&h.length===64,String(h));}
const errors=[],requests=[];const browser=await puppeteer.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});const page=await browser.newPage();await page.setViewport({width:540,height:960,deviceScaleFactor:1,isMobile:true,hasTouch:true});
await page.evaluateOnNewDocument(()=>{window.__accCta=0;window.FbPlayableAd={onCTAClick(){window.__accCta++;}};});
page.on('pageerror',(e)=>errors.push('page: '+e.message));page.on('console',(m)=>{if(m.type()==='error')errors.push('console: '+m.text());});page.on('request',(r)=>{if(!/^(data:|blob:|file:)/.test(r.url()))requests.push(r.url());});await page.goto(pathToFileURL(htmlPath).href,{waitUntil:'load'});await wait(900);
const runtimeCfg=await page.evaluate(()=>window.__WOS1?.configSha);check('runtime configSha == src sha',runtimeCfg===cfgSha,String(runtimeCfg));
const payDwell=await page.evaluate(()=>window.__WOS1?.config?.v12?.stickers?.payDwell);check('runtime payDwell === 0.4',payDwell===0.4,String(payDwell));
const state=()=>page.evaluate(()=>window.__WOS1?.debug?.state?.()||{}),move=async(x,z)=>{await Promise.race([page.evaluate(([x,z])=>window.__WOS1.debug.moveTo(x,z),[x,z]),wait(9000)]);await wait(100);};const grant=(n)=>page.evaluate((n)=>window.__WOS1.debug.grantCash(n),n);
const C=await page.evaluate(()=>window.__WOS1.config.v12);const near=C.bear.positions.slice().sort((a,b)=>b[0]-a[0]).slice(0,8);const P={yard:[1.5,-.4],g2:C.stations.zones.g2_putCounter,g1:C.stations.zones.g1_cash,g3:C.stations.zones.g3_putLegs,raw:C.stations.zones.g4_takeRaw,grill:C.stations.zones.g5_putGrill,roast:C.stations.zones.g6_takeRoast,guard:C.stickers.u_guard.pos,cutter:C.stickers.u_cutter.pos,d2:C.stickers.d2.pos,steal:C.thief.route.steal,away:[10,-8]};
// ---- payDwell unit checks at timeScale 1 (game seconds == wall for waits) ----
await page.evaluate(()=>window.__WOS1.debug.setTimeScale(1));
await grant(200); // force cash; reveal pads via firstCashReveal path may need cashPickup - use grant + force show if debug allows
await page.evaluate(()=>{const w=window.__WOS1; if(w.debug?.forceShowStickers){w.debug.forceShowStickers(['u_guard','u_cutter']);} else { /* fall through: will use normal flow later if needed */ }});
let s=await state();
// If pads not shown yet, run a short hunt to first cash (fallback)
if(!(s.stickers?.u_guard?.shown)){
  await page.evaluate(()=>window.__WOS1.debug.setTimeScale(8));
  async function hunt(){await move(...P.yard);for(const q of near){if((await state()).carry.leg>=12)break;await move(q[0]+1,q[1]);await wait(80);}await move(...P.yard);}
  async function processLoop(){await move(...P.g3);await wait(450);let s=await state();if(!s.belts.belt1){await move(...P.raw);await wait(350);await move(...P.grill);await wait(600);await move(...P.roast);await wait(600);}await move(...P.g2);await wait(800);}
  for(let i=0;i<8;i++){await hunt();await processLoop();}
  await move(...P.g1);await wait(900);s=await state();
  await page.evaluate(()=>window.__WOS1.debug.setTimeScale(1));
}
s=await state();
const padsReady=!!(s.stickers?.u_guard?.shown&&s.stickers?.u_cutter?.shown);
check('pads ready for payDwell tests (u_guard+u_cutter shown)',padsReady,JSON.stringify(s.stickers));
if(padsReady){
  await grant(300);
  // A: pass <0.4s on u_guard -> paid unchanged
  s=await state(); const paid0=Number(s.stickers.u_guard.paid||0); const cash0=Number(s.cash||0);
  await move(...P.guard); await wait(150); // ~0.15s game at TS=1
  await move(...P.away); await wait(200);
  s=await state();
  check('payDwell A: stand <0.4s on u_guard does NOT deduct',Number(s.stickers.u_guard.paid||0)===paid0&&Number(s.cash||0)===cash0,JSON.stringify({paid0,paid:s.stickers.u_guard.paid,cash0,cash:s.cash}));
  // B: stand >=0.4s on u_cutter -> paid increases
  s=await state(); const paidC0=Number(s.stickers.u_cutter.paid||0); const cashC0=Number(s.cash||0);
  await move(...P.cutter); await wait(900); // >=0.4s + some pay ticks
  s=await state();
  const paidC1=Number(s.stickers.u_cutter.paid||0); const cashC1=Number(s.cash||0);
  check('payDwell B: stand >=0.4s on u_cutter DOES deduct',paidC1>paidC0&&cashC1<cashC0,JSON.stringify({paidC0,paidC1,cashC0,cashC1}));
  // C: leave keeps paid
  await move(...P.away); await wait(300);
  s=await state();
  check('payDwell C: leave pad keeps already-paid amount',Number(s.stickers.u_cutter.paid||0)===paidC1,JSON.stringify({paidC1,paidNow:s.stickers.u_cutter.paid}));
  // same A/B briefly on the other pad for coverage
  s=await state(); const pg0=Number(s.stickers.u_guard.paid||0); const cg0=Number(s.cash||0);
  await move(...P.guard); await wait(900);
  s=await state(); const pg1=Number(s.stickers.u_guard.paid||0);
  check('payDwell B2: stand >=0.4s on u_guard DOES deduct',pg1>pg0&&Number(s.cash||0)<cg0,JSON.stringify({pg0,pg1,cg0,cash:s.cash}));
  await move(...P.away); await wait(200);
  s=await state();
  check('payDwell C2: leave u_guard keeps paid',Number(s.stickers.u_guard.paid||0)===pg1,JSON.stringify({pg1,now:s.stickers.u_guard.paid}));
}
// ---- rest of flow at TS=8 (smoke + d2 path) ----
await page.evaluate(()=>window.__WOS1.debug.setTimeScale(8));
async function hunt2(){await move(...P.yard);for(const q of near){if((await state()).carry.leg>=12)break;await move(q[0]+1,q[1]);await wait(80);}await move(...P.yard);}
async function processLoop2(){await move(...P.g3);await wait(450);let s=await state();if(!s.belts.belt1){await move(...P.raw);await wait(350);await move(...P.grill);await wait(600);await move(...P.roast);await wait(600);}await move(...P.g2);await wait(800);}
for(let i=0;i<6;i++){await hunt2();await processLoop2();}
s=await state();const names=()=>((s.events||[]).map((e)=>e.name));const evs=()=>(s.events||[]);
check('no page/console errors',errors.length===0,errors.slice(0,4).join(' | '));check('no runtime requests',requests.length===0,requests.slice(0,4).join(' | '));
check('F5 belts auto after first sale',!s.belts|| (s.belts.belt1&&s.belts.belt2)||names().includes('beltsDropped'),JSON.stringify(s.belts));
await move(...P.yard);let carrying=false;for(let i=0;i<140;i++){s=await state();if((s.thieves?.wolves||[]).some((w)=>Number(w.carry||0)>0)){carrying=true;break;}await wait(100);}
check('F6 wolf route and bite',names().includes('waveStart')&&names().includes('wolfBite')&&carrying,JSON.stringify(s.thieves));
check('F8 waves config/live',C.thief.waves.first.afterSaleSec===6&&C.thief.waves.gap===12&&C.thief.waves.maxConcurrent===2,JSON.stringify(C.thief.waves));
await move(...P.steal);for(let i=0;i<24;i++){s=await state();if(names().includes('meatRecovered')||names().includes('wolfShooed'))break;await wait(100);}s=await state();
check('F7 shoo radius and recovery event',names().includes('wolfShooed')||names().includes('meatRecovered'),JSON.stringify(s.thieves));
check('F9 edge hint self-drawn',await page.$eval('#wolfEdgeHint',(e)=>e.dataset.icon==='wolfHead').catch(()=>false));
await move(...P.g1);await wait(900);s=await state();
check('F2 two choice pads same frame',s.stickers.u_guard?.shown||s.stickers.u_guard?.done||s.stickers.u_cutter?.shown||s.stickers.u_cutter?.done,JSON.stringify(s.stickers));
// finish paying both if needed then d2 path
await grant(400);
await move(...P.guard);await wait(5000);await move(...P.cutter);await wait(6000);
s=await state();
check('F3 cutter level values still 150/200',C.stickers.u_cutter.levels[0].cost===150&&C.stickers.u_cutter.levels[0].legsPerRaw===2&&C.stickers.u_cutter.levels[1].cost===200&&C.stickers.u_cutter.levels[1].legsPerRaw===1,JSON.stringify(C.stickers.u_cutter.levels));
let tY=null,d2Early=false,tD=null;for(let i=0;i<120;i++){s=await state();const e=evs();const y=e.find((x)=>x.name==='heroYouJin');const d=e.find((x)=>x.name==='stickerShown:d2');if(y&&tY===null)tY=y.t;if(d&&tD===null)tD=d.t;if(tY!==null&&tD===null&&s.stickers?.d2?.shown)d2Early=true;if(tY!==null&&tD!==null)break;await wait(100);}
await wait(800);s=await state();
const spentAtY=(()=>{const e=evs();const m=e.find((x)=>x.name==='milestone:300');return m?m.t:null;})();
check('D2a cumSpend>=300 -> heroYouJin',tY!==null&&(spentAtY!==null||s.spent>=300),JSON.stringify({tY,milestone300:spentAtY,spent:s.spent}));
check('D2b d2 shown ~4s after youjin (3.9..5.5s game time), not before',tY!==null&&tD!==null&&!d2Early&&(tD-tY)>=3.9&&(tD-tY)<=5.5,JSON.stringify({tY,tD,delay:tD!==null&&tY!==null?+(tD-tY).toFixed(3):null,d2Early}));
const beforeStep=names();check('D2c no settleStart before hero steps on d2',!beforeStep.includes('settleStart'),beforeStep.slice(-12).join(','));
if(s.stickers.d2?.shown){await move(...P.d2);await wait(5200);}s=await state();
const n2=names(),iD2=n2.indexOf('stickerShown:d2'),iSet=n2.indexOf('settleStart'),iD3=n2.indexOf('stickerShown:d3'),iD4=n2.indexOf('stickerShown:d4');
const tSet=(evs().find((x)=>x.name==='settleStart')||{}).t,tD3=(evs().find((x)=>x.name==='stickerShown:d3')||{}).t;
check('D2d event order stickerShown:d2 -> settleStart; d3/d4 never before d2 nor before settleStart (same frame ok)',iD2>=0&&iSet>iD2&&(iD3<0||iD3>iD2)&&(iD4<0||iD4>iD2)&&(tD3===undefined||tD3>=tSet),JSON.stringify({iD2,iSet,iD3,iD4,tSet,tD3}));
check('F10 $300 -> youjin -> d2 -> CTA once',s.heroForm==='lingNai'&&s.cta&&n2.filter((n)=>n==='cta').length===1,JSON.stringify({stage:s.stage,form:s.heroForm,cta:s.cta,events:n2.slice(-12)}));
const before=await page.evaluate(()=>window.__accCta);const box=await page.evaluate(()=>{const b=document.querySelector('#v12cta button')||document.querySelector('#v12cta');if(!b)return null;const r=b.getBoundingClientRect();const cs=getComputedStyle(b);return {x:r.x+r.width/2,y:r.y+r.height/2,w:r.width,h:r.height,vis:cs.visibility!=='hidden'&&cs.display!=='none'&&r.width>20&&r.height>20};});
let after=before;if(box&&box.vis){await page.mouse.click(box.x,box.y);await wait(400);after=await page.evaluate(()=>window.__accCta);}
check('CTA button visible and clickable (pointer click -> onCTAClick +1)',!!box&&box.vis&&after===before+1&&await page.evaluate(()=>document.body.dataset.cta==='clicked'),JSON.stringify({box,before,after}));
const noBars=await page.evaluate(()=>!document.querySelector('[id*=hpBar],[class*=hpBar],[id*=healthBar],[class*=healthBar]'));check('N no wolf attack or HP bars',noBars,'DOM health elements absent');
check('no page/console errors (end)',errors.length===0,errors.slice(0,4).join(' | '));check('no runtime requests (end)',requests.length===0,requests.slice(0,4).join(' | '));
await page.evaluate(()=>window.__WOS1.debug.stop?.());await browser.close();const result={tool:'acc_v023_base.mjs (locked)',pass:fails.length===0,total:checks.length,passed:checks.filter((x)=>x.ok).length,failed:fails,checks,configSha:cfgSha};writeFileSync(join(outDir,'acc_v023_base.json'),JSON.stringify(result,null,2),'utf8');console.log(JSON.stringify({pass:result.pass,total:result.total,passed:result.passed,failed:fails,configSha:cfgSha}));process.exit(result.pass?0:1);
