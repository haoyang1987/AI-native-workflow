// K2B v0.2.12 runner gate (ASCII). Exit bits: 1 acc_base NG, 2 acc_new NG, 4 bot NG (PC 1x PAR=1 run), 8 cta_slow (avg>180; gap only)
const fs=require('fs'),path=require('path'); const d=process.argv[2]; let code=0; const ACC_NEW_MIN=20;
const rd=(f)=>JSON.parse(fs.readFileSync(path.join(d,f),'utf8').replace(/^\uFEFF/,''));
function acc(f,bit,tag,min){ try{ const a=rd(f); const failed=Array.isArray(a.failed)?a.failed:null; const ok=(a.pass===true)&&failed!==null&&failed.length===0&&Number(a.total)>=min&&Number(a.passed)===Number(a.total);
  console.log(tag+' '+(ok?'OK':'NG')+' pass='+a.pass+' total='+a.total+' min='+min+' passed='+a.passed+' failed='+(failed?failed.length:'NA')+(failed&&failed.length?' ['+failed.slice(0,8).join('|')+']':'')); if(!ok)code|=bit; }
  catch(e){ console.log(tag+' NG ERR '+String(e.message||e).slice(0,120)); code|=bit; } }
acc('acc_v0212_base.json',1,'ACC_BASE',41); acc('acc_v0212.json',2,'ACC_NEW',ACC_NEW_MIN);
try{ const b=rd('bot_v0212.json'); const runs=Array.isArray(b.runs)?b.runs:[]; const fin=(x)=>typeof x==='number'&&isFinite(x);
  const good=(r)=>r&&r.reachedCta===true&&r.d2ToSettle===true&&r.configOk===true&&fin(r.ctaSec)&&r.ctaSec>0;
  const g=runs.filter(r=>r&&r.branch==='guard'), c=runs.filter(r=>r&&r.branch==='cutter'); const gg=g.filter(good).length, cg=c.filter(good).length; const ok=gg>=5&&cg>=5;
  const avg=(a,k)=>a.length?(a.reduce((s,r)=>s+(fin(r[k])?r[k]:0),0)/a.length):NaN; const f1=(x)=>isNaN(x)?'NA':x.toFixed(1);
  const slow=avg(g,'ctaSec')>180||avg(c,'ctaSec')>180;
  console.log('BOT '+(ok?'OK':'NG')+' par='+b.par+' guard='+gg+'/'+g.length+' cutter='+cg+'/'+c.length);
  for(const [n,a] of [['guard',g],['cutter',c]]) console.log('BOT_'+n+' cta_avg='+f1(avg(a,'ctaSec'))+' t300_avg='+f1(avg(a,'tMilestone300'))+' lost_avg='+f1(avg(a,'lostMeat'))+' shoo_avg='+f1(avg(a,'shooGameSec'))+' d2ToSettle='+a.filter(r=>r.d2ToSettle).length+'/'+a.length);
  console.log('CTA_SPEED '+(slow?'SLOW(>180s avg; gap only, not FAIL)':'OK')); if(!ok)code|=4; if(slow)code|=8;
}catch(e){ console.log('BOT NG ERR '+String(e.message||e).slice(0,120)); code|=4; }
process.exit(code);
