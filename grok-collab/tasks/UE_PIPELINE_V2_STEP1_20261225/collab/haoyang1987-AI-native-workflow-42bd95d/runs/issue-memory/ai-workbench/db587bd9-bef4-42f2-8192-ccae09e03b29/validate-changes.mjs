// Bounded, read-only checks and comparable UTF-8 measurement for this issue.
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
const root=path.resolve(here,'../../../..');
const read=p=>fs.readFileSync(p,'utf8');
const at=p=>path.join(root,p);
const base=p=>path.join(here,'baseline',p);
const sha=s=>createHash('sha256').update(s).digest('hex');
assert.equal(sha(read(at('docs/model-routing-pilot-v1.md'))),'5c52fec0e28e2c72cd25d7a8c4b4033440b26e5b8151b23af47fcd68785d5969');
assert.equal(read(at('AGENTS.md')),read(base('AGENTS.md')));
const sk='.agents/skills/personal-material-learning-loop/';
const oldSkill=read(base('skill/SKILL.md')),newSkill=read(at(sk+'SKILL.md'));
assert.equal(oldSkill.split('\n---\n')[0],newSkill.split('\n---\n')[0]);
const project=oldSkill.slice(oldSkill.indexOf('## Start project execution safely'),oldSkill.indexOf('## Completion by mode')).trim();
assert.ok(read(at(sk+'references/project-execution.md')).replaceAll('../../../../','../../../').includes(project));
assert.equal(read(at(sk+'references/run-contract.md')),read(base('skill/references/run-contract.md')));
const oldMemory=read(base('docs/taskboard-issue-memory.md')),ops=read(at('docs/history/taskboard-issue-memory-operations.md'));
assert.ok(ops.includes(oldMemory.slice(oldMemory.indexOf('## 安装与验证边界')).trim()));
assert.ok(ops.includes(oldMemory.slice(oldMemory.indexOf('本机安装白名单'),oldMemory.indexOf('## 来源与处理记录')).trim()));
const files=['docs/taskboard-issue-memory.md','docs/task-contract.md','docs/history/taskboard-issue-memory-operations.md',sk+'SKILL.md',sk+'references/project-execution.md'];
const slug=s=>s.toLowerCase().replace(/[\p{P}\p{S}]/gu,c=>c==='-'||c==='_'?c:'').replaceAll(' ','-');
let links=0;
for(const f of files){
 const content=read(at(f));
 for(const m of content.matchAll(/\[[^\]]*\]\(([^)]+)\)/g)){
  const link=m[1].replace(/^<|>$/g,'');if(/^[a-z]+:\/\//i.test(link))continue;
  const [target,anchor]=link.split('#');const abs=target?path.resolve(path.dirname(at(f)),target):at(f);
  assert.ok(fs.existsSync(abs),'Missing local reference: '+f+' -> '+link);
  if(anchor){const headings=[...read(abs).matchAll(/^#{1,6} (.+)$/gm)].map(x=>slug(x[1]));assert.ok(headings.includes(decodeURIComponent(anchor)),'Missing heading: '+link)}links++;
 }
 assert.ok(!/^\s*\[TODO:[^\n]*\]\s*$/m.test(content));
}
const metrics=[['议题记忆执行契约','docs/taskboard-issue-memory.md','docs/taskboard-issue-memory.md'],['共享 Skill 入口','skill/SKILL.md',sk+'SKILL.md'],['共享任务契约','docs/task-contract.md','docs/task-contract.md']].map(([name,b,f])=>{const before=Buffer.byteLength(read(base(b))),after=Buffer.byteLength(read(at(f)));return{name,beforeBytes:before,afterBytes:after,reducedBytes:before-after,reductionPercent:+((1-after/before)*100).toFixed(1)}});
const sum=k=>metrics.reduce((n,r)=>n+r[k],0);
const projectBefore=Buffer.byteLength(oldSkill)+Buffer.byteLength(read(base('skill/references/run-contract.md')));
const projectAfter=Buffer.byteLength(newSkill)+Buffer.byteLength(read(at(sk+'references/project-execution.md')))+Buffer.byteLength(read(at(sk+'references/run-contract.md')));
console.log(JSON.stringify({checks:{policyUnchanged:true,projectAGENTSUnchanged:true,skillDiscoveryUnchanged:true,projectInstructionsPreserved:true,runContractUnchanged:true,historyAndMigrationPreserved:true,localLinksValid:links},metrics,entrypointTotal:{beforeBytes:sum('beforeBytes'),afterBytes:sum('afterBytes'),reductionPercent:+((1-sum('afterBytes')/sum('beforeBytes'))*100).toFixed(1)},projectSkillPath:{beforeBytes:projectBefore,afterBytes:projectAfter,increaseBytes:projectAfter-projectBefore},actualTokenUsage:'unknown',actualCost:'unknown',actualLatencySavings:'unknown',note:'Static UTF-8 file sizes, not observed model requests or token savings. No production code change or service restart in AI-19.'},null,2));
