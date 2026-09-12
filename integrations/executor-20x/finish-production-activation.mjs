// Resume only the recorded maintenance stop after the database writer has exited.
import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
const run=(f,a)=>execFileSync(f,a,{encoding:'utf8',stdio:['ignore','pipe','pipe'],timeout:60000});
const hash=v=>createHash('sha256').update(v).digest('hex');
const base='/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台';
const reportPath=path.join(base,'output/20260911-executor-stage3-activation.json');
const configPath='/Users/zhaohaoyang/.local/state/ai-codex-taskboard/launcher.json';
const source='/Users/zhaohaoyang/.local/share/ai-codex-taskboard/source';
const r=JSON.parse(fs.readFileSync(reportPath)),old=JSON.parse(fs.readFileSync(configPath));
const save=()=>fs.writeFileSync(reportPath,JSON.stringify(r,null,2)+'\n',{mode:0o600});
try{
 if(r.stage!=='backup-ready'||r.success)throw Error('WRONG_RECOVERY_STAGE');
 const processRecord=JSON.parse(fs.readFileSync(path.join(old.controlDirectory,'process.json')));
 if(processRecord.runtimeRoot!==old.runtimeRoot||!processRecord.preserveCodex)throw Error('WRONG_OWNED_PROCESS');
 try{run('/usr/sbin/lsof',['-t','--',path.join(old.dataDirectory,'taskboard.sqlite')]);throw Error('DATABASE_STILL_OPEN');}catch(e){if(e.status!==1)throw e;}
 let record='';try{record=run('/bin/ps',['-p',String(processRecord.watcherPid),'-o','ppid=,comm=']).trim();}catch(e){if(e.status!==1)throw e;}
 if(record){if(!record.startsWith(String(processRecord.supervisorPid)+' ')||!record.endsWith('/Contents/MacOS/node'))throw Error('PROCESS_IDENTITY_CHANGED');const args=run('/bin/ps',['-ww','-p',String(processRecord.watcherPid),'-o','args=']);if(!args.includes(path.join(old.runtimeRoot,'scripts/codex-injector.mjs')))throw Error('PROCESS_IDENTITY_CHANGED');process.kill(processRecord.watcherPid,'SIGKILL');r.hungWatcherStopped=processRecord.watcherPid;}
 for(let i=0;i<20;i++){let alive=true;try{process.kill(processRecord.supervisorPid,0);}catch{alive=false;}if(!alive)break;await new Promise(resolve=>setTimeout(resolve,150));}
 const next=JSON.parse(fs.readFileSync(path.join(r.backupDirectory,'next-launcher.json')));
 if(hash(fs.readFileSync(path.join(next.runtimeRoot,'compat-manifest.json')))!==next.approvedManifestSha256)throw Error('CANDIDATE_CHANGED');
 run('/usr/bin/tar',['-xzf',path.join(base,'output/20260911-executor-stage2/candidate-source-final.tar.gz'),'-C',source]);
 const tmp=configPath+'.activate.tmp';fs.writeFileSync(tmp,JSON.stringify(next,null,2)+'\n',{mode:0o600,flag:'wx'});fs.renameSync(tmp,configPath);r.stage='candidate-installed';save();
 const controller=path.join(source,'launcher/runtime.mjs');
 r.start=JSON.parse(run(process.execPath,[controller,'start',configPath]));r.status=JSON.parse(run(process.execPath,[controller,'status',configPath]));
 if(r.status.health?.version!=='1.1.22+personal-compat.2'||r.status.matchingWatchers!==1)throw Error('NEW_SERVICE_NOT_HEALTHY');
 const tasks=JSON.parse(run('/Applications/Codex Taskboard.app/Contents/Resources/bin/taskctl',['issue','list','--archived','all','--json'])).tasks;
 const summary=tasks.map(t=>({id:t.id,version:t.version,status:t.status,projectId:t.projectId,binding:t.threadBinding})).sort((a,b)=>a.id.localeCompare(b.id));
 r.dataPreserved=hash(JSON.stringify(summary))===r.before.taskBindingHash;r.codexPreserved=r.codexPids.every(id=>{try{process.kill(Number(id),0);return true;}catch{return false;}});
 if(!r.dataPreserved||!r.codexPreserved)throw Error('POST_SWITCH_REVIEW_REQUIRED');
 const w=JSON.parse(fs.readFileSync(next.worker20xConfigPath));r.workerProjects=Object.keys(w.projects);r.k1Scope='Default workspace bff3; specialized K1 workspaces are blocked without fallback';
 r.success=true;r.stage='production-enabled-user-testing-pending';delete r.error;
}catch(e){r.error=/^[A-Z][A-Z0-9_]+$/.test(e.message)?e.message:'RECOVERY_FAILED_REVIEW_REQUIRED';}
r.finishedAt=new Date().toISOString();save();console.log(JSON.stringify({success:r.success,stage:r.stage,error:r.error,status:r.status,dataPreserved:r.dataPreserved,codexPreserved:r.codexPreserved,workerProjects:r.workerProjects}));if(!r.success)process.exitCode=1;
