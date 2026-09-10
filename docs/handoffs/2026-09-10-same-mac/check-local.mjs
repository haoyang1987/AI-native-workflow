// Read-only comparison. Never restore, install, log in, move tasks, or expose service URLs.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {spawnSync} from 'node:child_process';
const dir=path.dirname(fileURLToPath(import.meta.url));
const root='/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台';
const inventory=JSON.parse(fs.readFileSync(path.join(dir,'local-inventory.json'),'utf8'));
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const result={snapshotAt:inventory.capturedAt,checkedAt:new Date().toISOString(),worktrees:[],missingFiles:[],changedFiles:[],rules:[],note:'Changes since the snapshot are not automatically errors; never overwrite newer work.'};
for(const w of inventory.worktrees){
 const r=spawnSync('git',['rev-parse','--verify','HEAD'],{cwd:w.path,encoding:'utf8'});
 const b=spawnSync('git',['branch','--show-current'],{cwd:w.path,encoding:'utf8'});
 result.worktrees.push({path:w.path,exists:fs.existsSync(w.path),head:r.status===0?r.stdout.trim():null,branch:b.status===0?b.stdout.trim():null,snapshotHead:w.head});
}
for(const f of inventory.sharedFiles){const p=path.join(root,f.path);if(!fs.existsSync(p)){result.missingFiles.push(f.path);continue;}if(hash(fs.readFileSync(p))!==f.sha256)result.changedFiles.push(f.path);}
for(const f of inventory.rules) result.rules.push({path:f.path,exists:fs.existsSync(f.path),unchanged:fs.existsSync(f.path)&&hash(fs.readFileSync(f.path))===f.sha256});
result.skillEntries=inventory.skills.length;
result.missingSkillFiles=inventory.skills.filter(s=>!fs.existsSync(s.skillFile)).map(s=>s.skillFile);
if(process.argv.includes('--taskboard')){
 result.taskboard=[];
 for(const project of ['ai-workbench','k1','k2','neo']){
  const r=spawnSync('/Applications/Codex Taskboard.app/Contents/Resources/bin/taskctl',['issue','list','--project',project,'--json'],{encoding:'utf8',timeout:20000,maxBuffer:4*1024*1024});
  if(r.status!==0){let code='unavailable';try{code=JSON.parse(r.stderr||r.stdout).error.code;}catch{}result.taskboard.push({project,error:code});continue;}
  const d=JSON.parse(r.stdout);result.taskboard.push({project,tasks:(d.tasks??[]).map(t=>({id:t.id,identifier:t.identifier,status:t.status,version:t.version,threadBinding:t.threadBinding,developmentContext:t.developmentContext}))});
 }
 result.safeToSignOutFromBoardPerspective=result.taskboard.every(p=>!p.error && p.tasks.every(t=>!['todo','in_progress'].includes(t.status)));
}
console.log(JSON.stringify(result,null,2));
