// INC_B_P01 v0.2.4 gate: CONFIG must stay identical to lock C8ACDEC0 (no changes).
// Usage: node cfg_diff_incb024_gate.cjs <lock_base.ts> <project_config.ts> <out.json>
const fs=require('fs');
const [oldP,newP,outP]=process.argv.slice(2);
function load(p){
  let t=fs.readFileSync(p,'utf8').replace(/^\uFEFF/,'');
  const m=t.match(/export\s+const\s+CONFIG\s*(?::[^=]+)?=\s*/);
  if(!m) throw new Error('no export const CONFIG in '+p);
  let body=t.slice(m.index+m[0].length);
  body=body.replace(/\}\)\s*as\s+const\s*;?\s*$/,'})').replace(/;\s*$/,'');
  return { text:t, obj:(new Function('return ('+body+');'))() };
}
function flat(o,pre,out){ out=out||{}; if(o!==null&&typeof o==='object'){ const ks=Object.keys(o); if(ks.length===0) out[pre||'(root)']=Array.isArray(o)?'[]':'{}'; for(const k of ks) flat(o[k],pre?pre+'.'+k:k,out);} else out[pre]=o; return out; }
const R={pass:false,old:oldP,new:newP,changes:[],disallowed:[],mode:'identity_lock'};
try{
  const A=load(oldP),B=load(newP); const fa=flat(A.obj),fb=flat(B.obj);
  const keys=new Set([...Object.keys(fa),...Object.keys(fb)]);
  for(const k of [...keys].sort()){
    const ina=k in fa, inb=k in fb;
    if(!ina||!inb||fa[k]!==fb[k]){
      R.changes.push({key:k,old:ina?fa[k]:null,neu:inb?fb[k]:null});
      R.disallowed.push(k);
    }
  }
  R.pass = R.changes.length===0;
}catch(e){ R.error=String(e&&e.stack||e); R.pass=false; }
fs.writeFileSync(outP, JSON.stringify(R,null,2));
console.log(R.pass?'CFGDIFF PASS identity':'CFGDIFF FAIL changes='+R.changes.length+(R.error?' error='+String(R.error).split('\n')[0]:''));
process.exit(R.pass?0:1);
