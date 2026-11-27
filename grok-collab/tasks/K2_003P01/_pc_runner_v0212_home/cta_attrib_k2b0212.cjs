// K2B v0.2.12 CTA attribution (runner, report only). Reads shots dir bot_v0212.json (v0.2.12 PC PAR=1) + bot_ctrl_v024_par1.json (v0.2.4 PC PAR=1 control).
// Writes cta_attrib_k2b0212.md (UTF-8 Chinese) and appends it to STATUS. Usage: node cta_attrib_k2b0212.cjs <shotsDir> <statusFile>
const fs=require('fs'),path=require('path'); const d=process.argv[2], st=process.argv[3];
const rd=(f)=>{try{return JSON.parse(fs.readFileSync(path.join(d,f),'utf8').replace(/^\uFEFF/,''));}catch(e){return null;}};
const fin=(x)=>typeof x==='number'&&isFinite(x); const avg=(a,k)=>{const v=a.map(r=>r[k]).filter(fin);return v.length?v.reduce((s,x)=>s+x,0)/v.length:null;}; const f=(x)=>x==null?'待补':x.toFixed(1);
function sum(b){ if(!b||!Array.isArray(b.runs))return null; const o={par:b.par,html:b.html,sha:b.htmlSha}; for(const br of ['guard','cutter']){const a=b.runs.filter(r=>r.branch===br); o[br]={n:a.length,cta:a.filter(r=>r.reachedCta).length,avgCta:avg(a,'ctaSec'),t300:avg(a,'tMilestone300'),lost:avg(a,'lostMeat'),shoo:avg(a,'shooGameSec'),shooN:avg(a,'wolfShooedCount'),realMs:avg(a,'realMs')};} return o; }
const v25=sum(rd('bot_v0212.json')), v24=sum(rd('bot_ctrl_v024_par1.json'));
const BOX24={guard:212.97,cutter:204.81}, BOX22={guard:197.64,cutter:195.08};
const L=['','## bot PAR=1 与 CTA 变慢归因（runner 自动追加，只报不调）','',
'| 来源 | 机器 | PAR | guard CTA 均值(s) | cutter CTA 均值(s) | guard 驱赶耗时均值(游戏s) | cutter 驱赶耗时均值(游戏s) |','|---|---|---|---|---|---|---|',
'| v0.2.2 box 1x（STATUS_K2B_v0.2.2） | box | 待补（脚本默认 2） | '+BOX22.guard+' | '+BOX22.cutter+' | - | - |',
'| v0.2.4 box 1x（STATUS_K2B_v0.2.4） | box | 3 | '+BOX24.guard+' | '+BOX24.cutter+' | - | - |'];
if(v24)L.push('| v0.2.4 对照（同脚本） | PC | '+v24.par+' | '+f(v24.guard.avgCta)+' | '+f(v24.cutter.avgCta)+' | '+f(v24.guard.shoo)+' | '+f(v24.cutter.shoo)+' |'); else L.push('| v0.2.4 对照 | PC | 1 | 待补（对照未跑成） | 待补 | - | - |');
if(v25)L.push('| v0.2.12 本包 | PC | '+v25.par+' | '+f(v25.guard.avgCta)+' | '+f(v25.cutter.avgCta)+' | '+f(v25.guard.shoo)+' | '+f(v25.cutter.shoo)+' |'); else L.push('| v0.2.12 本包 | PC | 1 | 待补（bot 未跑成） | 待补 | - | - |');
L.push('','【事实】上表数字来自各 json；时间口径均为游戏秒（timeScale=1）。');
if(v24){ const m=(v24.guard.avgCta+v24.cutter.avgCta)/2, b3=(BOX24.guard+BOX24.cutter)/2, b2=(BOX22.guard+BOX22.cutter)/2;
  L.push('【推断】v0.2.4 同包 PAR=1 两线均值 '+m.toFixed(1)+'s，对比 box PAR=3 的 '+b3.toFixed(1)+'s 与 v0.2.2 的 '+b2.toFixed(1)+'s：'+
   (Math.abs(m-b2)<=5?'PAR=1 已回到 v0.2.2 水平 → 变慢主要来自 PAR=3 并发（注意 PC 与 box 机器不同，属待验证）。':(Math.abs(m-b3)<=5?'PAR=1 仍与 PAR=3 接近 → 并发不是主因，更可能是驱赶显示/包内逻辑差异（待验证）。':'介于两者之间 → 并发与显示时长可能都有贡献（待验证）。')));
  if(v25)L.push('【推断】v0.2.12 与 v0.2.4 同机同 PAR 差值：guard '+(v25.guard.avgCta-v24.guard.avgCta).toFixed(1)+'s，cutter '+(v25.cutter.avgCta-v24.cutter.avgCta).toFixed(1)+'s（显示层改动对 CTA 的影响）。');
} else L.push('【待补】缺 v0.2.4 PAR=1 对照，无法区分并发与显示时长。');
L.push('');
const md=L.join('\n'); fs.writeFileSync(path.join(d,'cta_attrib_k2b0212.md'),md,'utf8'); if(st&&fs.existsSync(st))fs.appendFileSync(st,md,'utf8'); console.log('CTA_ATTRIB written v25='+!!v25+' v24ctrl='+!!v24);
