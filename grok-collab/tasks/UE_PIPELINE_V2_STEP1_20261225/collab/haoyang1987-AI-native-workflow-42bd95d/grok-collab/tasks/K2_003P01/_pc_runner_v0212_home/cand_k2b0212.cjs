// K2B v0.2.12 05c candidate gate (runner, ASCII). Reads <shotsDir>/shots_log.json; candidate = name ^K2B0212_05c_ AND fleeDisp>=1 AND meatAirborne>=1 AND redMark===false AND png exists & non-empty.
// Prints CAND lines + writes cand_k2b0212.json. Exit 0 if >=2 candidates else 8 (gap only, not hard gate).
const fs=require('fs'),path=require('path');const d=process.argv[2];let log=null;try{log=JSON.parse(fs.readFileSync(path.join(d,'shots_log.json'),'utf8').replace(/^\uFEFF/,''));}catch(e){console.log('CAND ERR '+String(e.message||e).slice(0,120));}
const shots=(log&&Array.isArray(log.shots))?log.shots:[];const seen=new Set();const rows=[];
for(const s of shots){const n=String(s&&s.name||'');if(!/^K2B0212_05c_/.test(n)||seen.has(n))continue;seen.add(n);const p=path.join(d,n);const file=fs.existsSync(p)&&fs.statSync(p).size>0;
 const fd=Number(s.fleeDisp),ma=Number(s.meatAirborne);const ok=file&&typeof s.fleeDisp==='number'&&fd>=1&&Number.isInteger(s.meatAirborne)&&ma>=1&&s.redMark===false;rows.push({name:n,file,fleeDisp:s.fleeDisp,meatAirborne:s.meatAirborne,redMark:s.redMark,candidate:ok});
 console.log('CAND '+n+' fleeDisp='+s.fleeDisp+' meatAirborne='+s.meatAirborne+' redMark='+s.redMark+' file='+file+' -> '+(ok?'OK':'NO'));}
const n=rows.filter(r=>r.candidate).length;console.log('CAND_COUNT '+n+' need>=2 '+(n>=2?'OK':'GAP'));fs.writeFileSync(path.join(d,'cand_k2b0212.json'),JSON.stringify({count:n,need:2,rows},null,2),'utf8');process.exit(n>=2?0:8);
