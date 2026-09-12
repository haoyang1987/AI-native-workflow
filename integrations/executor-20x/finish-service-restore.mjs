// Resume only the recorded stopped-service handoff. No account or issue writes.
import fs from 'node:fs';
import {execFileSync, spawn} from 'node:child_process';
import {createHash} from 'node:crypto';
import {preflight, health, runtimeEnvironment, validateConfig} from '/Users/zhaohaoyang/.local/share/ai-codex-taskboard/source/launcher/runtime.mjs';
const run=(f,a,timeout=10000)=>execFileSync(f,a,{encoding:'utf8',stdio:['ignore','pipe','ignore'],timeout});
const hash=v=>createHash('sha256').update(JSON.stringify(v)).digest('hex');
const reportPath='/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台/output/20260911-production-service-restore.json';
const cfg='/Users/zhaohaoyang/.local/state/ai-codex-taskboard/launcher.json';
const controller='/Users/zhaohaoyang/.local/share/ai-codex-taskboard/source/launcher/runtime.mjs';
const r=JSON.parse(fs.readFileSync(reportPath)),c=JSON.parse(fs.readFileSync(cfg));
try{
 if(r.success||r.stage!=='official-service-stopped')throw Error('WRONG_RESTORE_STAGE');
 r.recoveredError=r.error;
 // Continuation may happen after the user restarted Codex. Preserve the sole
 // currently running application, never kill/restart it to recover the board.
 const current=run('/bin/ps',['-axo','pid=,ppid=,comm=']).split('\n').flatMap(s=>{
  const m=s.trim().match(/^(\d+)\s+(\d+)\s+(.+)$/);
  return m&&m[3]==='/Applications/ChatGPT.app/Contents/MacOS/ChatGPT'?[{pid:+m[1],ppid:+m[2],executable:m[3]}]:[];
 });
 if(current.length!==1)throw Error('EXPECTED_ONE_CURRENT_CODEX');
 const p=current[0];
 r.resumeCodex=p;r.codexChangedBetweenTurns=p.pid!==r.processes.codex.pid;
 r.resumeStartedAt=new Date().toISOString();
 r.codexHasDebugPort=/--remote-debugging-port[= ]\d+/.test(run('/bin/ps',['-ww','-p',String(p.pid),'-o','args=']));
 const db=c.dataDirectory+'/taskboard.sqlite';
 try{run('/usr/sbin/lsof',['-t','--',db]);throw Error('DATABASE_IN_USE')}catch(e){if(e.status!==1)throw e}
 if(fs.existsSync(db+'-wal'))throw Error('UNREVIEWED_WAL');
 const query="SELECT (SELECT count(*) FROM tasks WHERE status='todo'), (SELECT count(*) FROM serial_dispatch_queue), (SELECT count(*) FROM serial_dispatch_leases), (SELECT count(*) FROM worker_executions); PRAGMA integrity_check;";
 if(run('/usr/bin/sqlite3',['-readonly','file:'+db+'?immutable=1',query]).trim()!=='0|0|0|0\nok')throw Error('DATABASE_OR_QUEUE_CHANGED');
 // Do not use the normal --open path here: without CDP, upstream opens a
 // codex://threads/new browser task. Recovery must not create another task.
 validateConfig(c);const manifest=await preflight(c);
 const statusBefore=JSON.parse(run(process.execPath,[controller,'status',cfg]));
 if(statusBefore.health||statusBefore.matchingWatchers)throw Error('SERVICE_STATE_CHANGED');
 const supervisor=spawn('/usr/bin/python3',['-B','/Users/zhaohaoyang/.local/share/ai-codex-taskboard/source/launcher/flock_supervisor.py',c.dataDirectory+'/launcher.lock','--',c.appRoot+'/Contents/MacOS/node',c.runtimeRoot+'/scripts/codex-injector.mjs','--launch','--watch','--attach-existing','--port',String(c.codexPort)],{cwd:c.runtimeRoot,env:runtimeEnvironment(c,manifest.runtimeVersion),detached:true,stdio:'ignore'});
 let supervisorError=false;supervisor.once('error',()=>{supervisorError=true});
 await new Promise((resolve,reject)=>{supervisor.once('spawn',resolve);supervisor.once('error',reject)});supervisor.unref();
 r.startRequested={supervisorPid:supervisor.pid,openRequested:false};
 fs.writeFileSync(reportPath,JSON.stringify(r,null,2)+'\n',{mode:0o600});
 const deadline=Date.now()+20000;let watcher;
 while(Date.now()<deadline){
  if(supervisorError||supervisor.exitCode!==null)throw Error('LAUNCHER_EXITED');
  const h=await health(c.port);
  const children=run('/bin/ps',['-axo','pid=,ppid=,comm=']).split('\n').flatMap(s=>{const m=s.trim().match(/^(\d+)\s+(\d+)\s+(.+)$/);return m&&+m[2]===supervisor.pid&&m[3]===c.appRoot+'/Contents/MacOS/node'?[+m[1]]:[]});
  if(children.length===1&&h?.version===manifest.runtimeVersion&&h.serialDispatch&&h.issueMemory&&run('/bin/ps',['-ww','-p',String(children[0]),'-o','args=']).includes(c.runtimeRoot+'/scripts/codex-injector.mjs')){watcher=children[0];break}
  await new Promise(resolve=>setTimeout(resolve,250));
 }
 if(!watcher)throw Error('START_NOT_VERIFIED_DO_NOT_RETRY');
 fs.writeFileSync(c.controlDirectory+'/process.json',JSON.stringify({supervisorPid:supervisor.pid,watcherPid:watcher,runtimeRoot:c.runtimeRoot,preserveCodex:true,startedAt:new Date().toISOString()})+'\n',{mode:0o600});
 r.start={started:true,version:manifest.runtimeVersion,pid:watcher};
 r.status=JSON.parse(run(process.execPath,[controller,'status',cfg]));
 if(r.status.health?.version!=='1.1.22+personal-compat.2'||!r.status.health.serialDispatch||!r.status.health.issueMemory||r.status.matchingWatchers!==1)throw Error('SERVICE_CHECK_FAILED');
 const ctl=a=>JSON.parse(run('/Applications/Codex Taskboard.app/Contents/Resources/bin/taskctl',[...a,'--json']));
 const tasks=ctl(['issue','list','--archived','all']).tasks,projects=ctl(['project','list']).projects;
 r.dataPreserved=hash(tasks.sort((a,b)=>a.id.localeCompare(b.id)))===r.before.tasksHash&&hash(projects.sort((a,b)=>a.id.localeCompare(b.id)))===r.before.projectsHash;
 r.codexPreserved=run('/bin/ps',['-p',String(p.pid),'-o','comm=']).trim()===p.executable;
 const writers=run('/usr/sbin/lsof',['-t','--',db]).trim().split(/\s+/);
 const owned=JSON.parse(fs.readFileSync(c.controlDirectory+'/process.json'));
 r.singleDatabaseService=writers.length===1&&run('/bin/ps',['-p',writers[0],'-o','ppid=']).trim()===String(owned.watcherPid)&&run('/bin/ps',['-ww','-p',writers[0],'-o','args=']).includes(c.runtimeRoot+'/server/index.mjs');
 r.noTaskDispatched=run('/usr/bin/sqlite3',['-readonly',db,'SELECT (SELECT count(*) FROM worker_executions), (SELECT count(*) FROM serial_dispatch_leases);']).trim()==='0|0';
 r.ai18Status=tasks.find(t=>t.identifier==='AI-18')?.status;
 const w=JSON.parse(fs.readFileSync(c.worker20xConfigPath));r.workerProjects=Object.keys(w.projects);r.workerEnabled=w.enabled;
 if(!r.dataPreserved||!r.codexPreserved||!r.singleDatabaseService||!r.noTaskDispatched)throw Error('POST_RESTORE_REVIEW_REQUIRED');
 r.success=true;r.stage='restored';delete r.error;
}catch(e){r.error=/^[A-Z][A-Z0-9_]+$/.test(e.message)?e.message:'RESUME_FAILED_INSPECT_STATE'}
r.finishedAt=new Date().toISOString();fs.writeFileSync(reportPath,JSON.stringify(r,null,2)+'\n',{mode:0o600});
console.log(JSON.stringify({success:r.success,stage:r.stage,error:r.error,status:r.status,dataPreserved:r.dataPreserved,codexPreserved:r.codexPreserved,singleDatabaseService:r.singleDatabaseService,noTaskDispatched:r.noTaskDispatched,ai18Status:r.ai18Status,workerEnabled:r.workerEnabled}));if(!r.success)process.exitCode=1;
