// INC_B_P01 v0.2.2 CONFIG diff gate: vs baseline A92B1D3B, ONLY portions-related keys may change;
// semantic: first order portions=2, second order portions=4. Usage:
//   node cfg_diff_incb022.cjs <baseline_config.ts> <new_config.ts> <out.json>
const fs=require('fs');
const [oldP,newP,outP]=process.argv.slice(2);
function load(p){
  let t=fs.readFileSync(p,'utf8').replace(/^\uFEFF/,'');
  const m=t.match(/export\s+const\s+CONFIG\s*(?::[^=]+)?=\s*/);
  if(!m) throw new Error('no export const CONFIG in '+p);
  let body=t.slice(m.index+m[0].length);
  const rest=t.slice(0,m.index);
  if(/\S/.test(rest.replace(/\/\/[^\n]*|\/\*[\s\S]*?\*\//g,''))) throw new Error('unexpected code before CONFIG in '+p);
  body=body.replace(/\}\)\s*as\s+const\s*;?\s*$/,'})').replace(/;\s*$/,'');
  return { text:t, obj:(new Function('return ('+body+');'))() };
}
function flat(o,pre,out){ out=out||{}; if(o!==null&&typeof o==='object'){ const ks=Object.keys(o); if(ks.length===0) out[pre||'(root)']=Array.isArray(o)?'[]':'{}'; for(const k of ks) flat(o[k],pre?pre+'.'+k:k,out);} else out[pre]=o; return out; }
function isPortionsKey(k){
  const leaf=k.split('.').pop();
  if(/portion/i.test(leaf)) return true;
  if(/portion/i.test(k)) return true;
  return false;
}
function extractPortionsSemantics(obj){
  const order=(obj&&obj.v12&&obj.v12.incB&&obj.v12.incB.order)||null;
  if(!order) return {ok:false,reason:'missing v12.incB.order'};
  let first=null, second=null;
  const p=order.portions;
  if(typeof p==='number') first=p;
  else if(Array.isArray(p) && p.length>=2){ first=p[0]; second=p[1]; }
  else if(p && typeof p==='object'){
    if(typeof p.first==='number') first=p.first;
    if(typeof p.order1==='number') first=p.order1;
    if(typeof p[0]==='number') first=p[0];
    if(typeof p.second==='number') second=p.second;
    if(typeof p.order2==='number') second=p.order2;
    if(typeof p[1]==='number') second=p[1];
  }
  for(const k of Object.keys(order)){
    if(!/portion/i.test(k)) continue;
    const v=order[k];
    if(typeof v!=='number') continue;
    if(/order2|second|2$/i.test(k)) second=v;
    else if(/order1|first|^portions1$/i.test(k)) first=v;
    else if(k==='portions' && first==null) first=v;
  }
  if(second==null){
    for(const k of Object.keys(order)){
      if(/portion/i.test(k) && typeof order[k]==='number' && order[k]===4 && k!=='portions') second=4;
    }
  }
  if(first===2 && second===4) return {ok:true,first,second};
  return {ok:false,reason:'want first=2 second=4 (explicit portions-related keys)',first,second,orderKeys:Object.keys(order)};
}
const R={pass:false,old:oldP,new:newP,changes:[],disallowed:[],portions:null,lineDiff:[]};
try{
  const A=load(oldP),B=load(newP); const fa=flat(A.obj),fb=flat(B.obj);
  const keys=new Set([...Object.keys(fa),...Object.keys(fb)]);
  for(const k of [...keys].sort()){
    const a=fa[k],b=fb[k]; const ina=k in fa, inb=k in fb;
    if(ina&&inb&&Object.is(a,b)) continue;
    const ch={key:k,old:ina?a:'<absent>',new:inb?b:'<absent>'};
    R.changes.push(ch);
    if(!isPortionsKey(k)) R.disallowed.push(ch);
  }
  R.portions=extractPortionsSemantics(B.obj);
  const la=A.text.replace(/\r/g,'').split('\n'), lb=B.text.replace(/\r/g,'').split('\n');
  const n=la.length,m=lb.length; const L=Array.from({length:n+1},()=>new Int32Array(m+1));
  for(let i=n-1;i>=0;i--) for(let j=m-1;j>=0;j--) L[i][j]=la[i]===lb[j]?L[i+1][j+1]+1:Math.max(L[i+1][j],L[i][j+1]);
  let i=0,j=0; while(i<n||j<m){ if(i<n&&j<m&&la[i]===lb[j]){i++;j++;} else if(j<m&&(i>=n||L[i][j+1]>=L[i+1][j])){R.lineDiff.push('+'+(j+1)+': '+lb[j]);j++;} else {R.lineDiff.push('-'+(i+1)+': '+la[i]);i++;} }
  R.pass = R.disallowed.length===0 && R.changes.length>0 && R.portions && R.portions.ok===true;
}catch(e){ R.error=String(e&&e.stack||e); }
fs.writeFileSync(outP,JSON.stringify(R,null,1),'utf8');
console.log('CFG_DIFF pass='+R.pass+' changes='+R.changes.length+' disallowed='+R.disallowed.length+' portions='+JSON.stringify(R.portions)+(R.error?' error='+R.error.split('\n')[0]:''));
process.exit(R.pass?0:1);
