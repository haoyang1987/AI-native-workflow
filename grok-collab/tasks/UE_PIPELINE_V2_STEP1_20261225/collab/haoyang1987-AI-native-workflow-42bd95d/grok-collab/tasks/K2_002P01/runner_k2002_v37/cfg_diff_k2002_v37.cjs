#!/usr/bin/env node
// Compare base config.ts vs new: only allow added top-level knockback (+ nested). ASCII.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
function sha(p){return crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex').toUpperCase()}
function loadTs(p){
  let s = fs.readFileSync(p,'utf8');
  // strip imports/exports noise: take from 'export const CONFIG' or 'const CONFIG'
  const m = s.match(/(?:export\s+)?const\s+CONFIG\s*=\s*(\{[\s\S]*\})\s*as\s+const\s*;?/);
  if(!m) throw new Error('CONFIG object not found in '+p);
  // eval-safe-ish: Function with as const removed already
  const obj = Function('"use strict"; return ('+m[1]+');')();
  return obj;
}
function flat(o,prefix,out){
  if(o===null || typeof o!=='object'){ out[prefix]=o; return; }
  if(Array.isArray(o)){ out[prefix]=JSON.stringify(o); return; }
  const keys=Object.keys(o);
  if(keys.length===0){ out[prefix]='{}'; return; }
  for(const k of keys) flat(o[k], prefix?prefix+'.'+k:k, out);
}
const base = process.argv[2];
const neu = process.argv[3];
const outPath = process.argv[4] || 'cfg_diff_k2002_v37.json';
const b = loadTs(base); const n = loadTs(neu);
const fb={}, fn={}; flat(b,'',fb); flat(n,'',fn);
const changed=[], added=[], removed=[];
for(const k of Object.keys(fb)){
  if(!(k in fn)) removed.push(k);
  else if(JSON.stringify(fb[k])!==JSON.stringify(fn[k])) changed.push({k, from:fb[k], to:fn[k]});
}
for(const k of Object.keys(fn)) if(!(k in fb)) added.push({k, to:fn[k]});
const allowedAdd = added.every(x=>x.k==='knockback' || x.k.startsWith('knockback.'));
const kb = n.knockback || {};
const kbOk = kb && kb.dist && kb.dist.grunt===16 && kb.dist.heavy===8 && kb.dist.boss===0
  && kb.duration===0.10 && kb.cooldown===0.12 && kb.interruptAttack===false && kb.flashWhite===0.08
  && Array.isArray(kb.sources) && kb.sources.includes('soldier') && kb.sources.includes('mg') && kb.sources.includes('cannon');
const pass = allowedAdd && changed.length===0 && removed.length===0 && kbOk;
const report = {
  pass, allowedAdd, kbOk,
  baseSha: sha(base), newSha: sha(neu),
  added, changed, removed,
  knockback: kb
};
fs.writeFileSync(outPath, JSON.stringify(report,null,2));
console.log(JSON.stringify({pass, baseSha:report.baseSha, newSha:report.newSha, added:added.map(x=>x.k), changed:changed.map(x=>x.k), removed, kbOk}));
process.exit(pass?0:2);
