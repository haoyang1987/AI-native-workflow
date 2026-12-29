import { resolve,join } from 'node:path';
import { readFileSync,existsSync,writeFileSync } from 'node:fs';
const root=resolve(process.cwd()),src=readFileSync(join(root,'src','v12','chain.ts'),'utf8'),logic=readFileSync(join(root,'src','v12','logic.ts'),'utf8'),scene=readFileSync(join(root,'src','v12','scene.ts'),'utf8'),thief=readFileSync(join(root,'src','v12','thief.ts'),'utf8'),view=readFileSync(join(root,'src','v12','upgrade_view.ts'),'utf8'),cfg=readFileSync(join(root,'src','config.ts'),'utf8');
const out=join(root,'shots_v0_2_2'),logPath=join(out,'shots_log.json'),checks=[],fails=[];const check=(name,ok,detail='')=>{checks.push({name,ok:!!ok,detail:String(detail).slice(0,800)});if(!ok)fails.push(name);};
const required=['K2B022_01a_steal_enter.png','K2B022_01b_steal_bite.png','K2B022_01c_steal_escape.png','K2B022_02_guard_vs_cook.png','K2B022_03_choice_two_pads.png','K2B022_04_d2_lit.png'];
check('A2 choiceT and income30Detail state',logic.includes('choiceT:V12ChoiceT')&&logic.includes('income30Detail'),logic.match(/choiceT:V12ChoiceT|income30Detail/g)?.join(','));
check('A2 sale and cashPick detail records',src.includes("kind:'sale'")&&src.includes("kind:'cashPick'"), 'sale/cashPick');
check('A3 wolf scaled/back stripe/exclaim/meat x1.3',thief.includes('wolfBackStripe')&&thief.includes('g.scale.setScalar(1.12)')&&thief.includes('exclaim.visible=true')&&thief.includes('m.scale.setScalar(1.3)'), 'wolf visual source assertions');
check('A4 campfire dog ring and bark bubble',scene.includes('guardCampfire')&&scene.includes('guardCircle')&&thief.includes('guardBark')&&thief.includes('guardBarkBubble'), 'guard visual source assertions');
check('A5 distinct guard/knife upgrade pads',view.includes("id==='u_cutter'?'knife'")&&view.includes("id==='u_guard'?'guard'")&&cfg.includes("u_guard: Object.freeze")&&cfg.includes("u_cutter: Object.freeze"), 'icon and pad source assertions');
let log=null;try{log=JSON.parse(readFileSync(logPath,'utf8'));}catch{}
for(const f of required)check('screenshot '+f,existsSync(join(out,f)),join(out,f));
check('screenshot log exists',!!log&&Array.isArray(log.shots),logPath);
const d2Shot=log?.shots?.find((x)=>x.name==='K2B022_04_d2_lit.png');check('d2 screenshot captured after S5/d2 shown',!!d2Shot&&(d2Shot.state?.stage==='S5'||d2Shot.state?.stickers?.d2?.shown===true),JSON.stringify(d2Shot?.state||{}));
const choiceShot=log?.shots?.find((x)=>x.name==='K2B022_03_choice_two_pads.png');check('choice screenshot captured with u_guard visible',!!choiceShot&&choiceShot.state?.stickers?.u_guard?.shown===true,JSON.stringify(choiceShot?.state||{}));
const result={tool:'acc_v022.mjs',pass:fails.length===0,total:checks.length,passed:checks.filter(x=>x.ok).length,failed:fails,checks,evidenceBoundary:'A2-A5 source assertions plus screenshots_v0_2_2 real-flow log; locked runtime acc/bot remain separate.'};writeFileSync(join(out,'acc_v022.json'),JSON.stringify(result,null,2),'utf8');console.log(JSON.stringify({pass:result.pass,passed:result.passed,total:result.total,failed:fails}));process.exit(result.pass?0:1);
