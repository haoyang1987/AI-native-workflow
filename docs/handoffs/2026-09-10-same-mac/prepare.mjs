// One-off same-Mac handoff snapshot. No auth/config reads, Git writes, or network.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { excludedPath } from '../../../integrations/github-sync/sync.mjs';

const root = '/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台';
const handoff = path.join(root, 'docs/handoffs/2026-09-10-same-mac');
const output = process.argv[2];
if (!output || !path.isAbsolute(output) || fs.existsSync(output)) throw new Error('Use a new absolute snapshot directory; existing paths are never overwritten.');
const git = (cwd, args, optional=false) => {
  const r = spawnSync('git', args, {cwd, encoding:'utf8', maxBuffer:16*1024*1024});
  if(r.status && !optional) throw new Error('Git read failed');
  return r.status ? null : r.stdout;
};
const hash = b => crypto.createHash('sha256').update(b).digest('hex');
const suspected = s => /-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,}|sk-(?:proj-)?[A-Za-z0-9_-]{24,})|\beyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{12,}|https?:\/\/[^\s"'<>]*(?:[?&](?:token|access_token|refresh_token|signature|sig)=|\/api\/cli\/config\?b=|\/config\/[a-f0-9]{24,}\.json)/i.test(s);
const extra = ['docs/github-sync.md','templates/account-handoff.md','integrations/github-sync/sync.mjs','integrations/github-sync/sync.test.mjs',
 'docs/rollouts/2026-09-10-github-sync-v1.md',
 'docs/rollouts/2026-09-09-taskboard-1.1.22-compatibility.md','docs/rollouts/2026-09-09-taskboard-update-recovery.md',
 'integrations/taskboard/build-compat.mjs','integrations/taskboard/compat-1.1.22.patch','integrations/taskboard/flock_supervisor.py',
 'integrations/taskboard/test_flock_supervisor.py','integrations/taskboard/upgrade-compat.test.mjs','integrations/taskboard/verify-compat.mjs','integrations/taskboard/verify-compat.test.mjs',
 'docs/handoffs/2026-09-10-same-mac/START-HERE.md','docs/handoffs/2026-09-10-same-mac/NEW-ACCOUNT-PROMPT.md','docs/handoffs/2026-09-10-same-mac/prepare.mjs','docs/handoffs/2026-09-10-same-mac/check-local.mjs',
 'docs/handoffs/2026-09-10-same-mac/DELIVERY.md','docs/handoffs/2026-09-10-same-mac/app-index.json'];
const paths = [...new Set([...git(root,['ls-files','-z']).split('\0').filter(Boolean),...extra])];
const selected=[], skipped=[];
for(const p of paths) {
  if(excludedPath(p) || p.startsWith('runs/') || !/^(?:\.agents\/skills\/|docs\/|personal\/|templates\/|integrations\/|\.gitignore$|AGENTS\.md$|README\.md$|CONTEXT\.md$)/.test(p)) {skipped.push({path:p,reason:'out_of_shared_scope'});continue;}
  const src=path.join(root,p), st=fs.lstatSync(src);
  if(!st.isFile() || st.size>2*1024*1024) {skipped.push({path:p,reason:'not_small_regular_text'});continue;}
  const data=fs.readFileSync(src);
  if(data.includes(0) || suspected(data.toString('utf8'))) {skipped.push({path:p,reason:'content_requires_separate_review'});continue;}
  selected.push({path:p,bytes:st.size,mode:st.mode & 0o777,sha256:hash(data),data});
}
// Check all outgoing named paths before examining only eligible source blobs.
const commits=git(root,['rev-list','origin/main..main']).trim().split('\n').filter(Boolean), historyFlags=[];
for(const commit of commits) {
  const files=git(root,['diff-tree','--root','-m','--no-commit-id','--name-only','-r','-z',commit]).split('\0').filter(Boolean);
  for(const p of new Set(files)) {
    if(excludedPath(p)) {historyFlags.push({commit,path:p,reason:'excluded_path_not_read'});continue;}
    const text=git(root,['show',`${commit}:${p}`],true);
    if(text!==null && suspected(text)) historyFlags.push({commit,path:p,reason:'content_requires_review'});
  }
}
fs.mkdirSync(output,{recursive:true,mode:0o700});
for(const item of selected){const dst=path.join(output,'shared-snapshot',item.path);fs.mkdirSync(path.dirname(dst),{recursive:true});fs.writeFileSync(dst,item.data,{flag:'wx'});fs.chmodSync(dst,item.mode);delete item.data;}
const worktrees = git(root,['worktree','list','--porcelain']).trim().split('\n\n').map(b=>{
  const lines=b.split('\n'),cwd=lines[0].slice(9);
  const changes=git(cwd,['status','--porcelain=v1','-z','--untracked-files=normal']).split('\0').filter(Boolean);
  return {path:cwd,head:lines.find(l=>l.startsWith('HEAD '))?.slice(5),branch:lines.find(l=>l.startsWith('branch '))?.slice(7)??null,detached:lines.includes('detached'),changes};
});
const skills=[];
for(const dir of ['/Users/zhaohaoyang/.codex/skills','/Users/zhaohaoyang/.agents/skills',path.join(root,'.agents/skills')]){
  for(const e of fs.readdirSync(dir,{withFileTypes:true})) {
    if(e.name.startsWith('.'))continue;
    const entry=path.join(dir,e.name), md=path.join(entry,'SKILL.md');
    if(!fs.existsSync(md))continue;
    const data=fs.readFileSync(md), m=data.toString('utf8').match(/^name:\s*["']?([^\r\n"']+)/m);
    skills.push({entry,name:m?.[1]??e.name,skillFile:md,resolvedSkillFile:fs.realpathSync(md),sha256:hash(data),isLink:fs.lstatSync(entry).isSymbolicLink()});
  }
}
const rules=['/Users/zhaohaoyang/.codex/AGENTS.md','/Users/zhaohaoyang/.codex/instructions/managed-skills.md'].map(p=>({path:p,sha256:hash(fs.readFileSync(p)),copied:false,reason:'authoritative_original_retained'}));
const tools=['git','gh','node','adclaw-cli','datalens','ignis','lark-cli','obsidian','taskctl'].map(name=>{
 const r=spawnSync('/bin/zsh',['-lc',`command -v ${name}`],{encoding:'utf8'});return {name,path:r.status===0?r.stdout.trim():null,login:'not_checked'};
});
const travel='/Users/zhaohaoyang/Documents/ChatGPT/旅游攻略';
const inventory={schema:1,capturedAt:new Date().toISOString(),purpose:'same Mac account switch; original folders remain authoritative',skillInventoryScope:'direct entries in three listed user/project roots; excludes system and plugin-cache skills',worktrees,
 otherProjects:[{path:travel,head:git(travel,['rev-parse','--verify','HEAD'],true)?.trim()??null,changes:git(travel,['status','--porcelain=v1','-z','--untracked-files=normal']).split('\0').filter(Boolean)}],rules,skills,tools,
 excludedFromCopy:['auth and provider configs','native .codex memories/sessions/state','Taskboard database/leases/state.json','project runs/raw attachments/media','travel orders'],
 mainHistoryAudit:{commits:commits.length,flags:historyFlags},sharedFiles:selected,skipped};
fs.writeFileSync(path.join(output,'local-inventory.json'),JSON.stringify(inventory,null,2)+'\n',{flag:'wx'});
fs.writeFileSync(path.join(output,'shared-snapshot','docs/handoffs/2026-09-10-same-mac/local-inventory.json'),JSON.stringify(inventory,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({output,files:selected.length,bytes:selected.reduce((n,f)=>n+f.bytes,0),skipped,worktrees:worktrees.length,skillEntries:skills.length,uniqueSkillFiles:new Set(skills.map(s=>s.resolvedSkillFile)).size,historyAudit:inventory.mainHistoryAudit},null,2));
