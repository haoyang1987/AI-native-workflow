// Explicit maintenance: preserve Codex and live data; never dispatch or move issues.
import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {preflight, health, validateConfig} from '/Users/zhaohaoyang/.local/share/ai-codex-taskboard/source/launcher/runtime.mjs';

const configPath='/Users/zhaohaoyang/.local/state/ai-codex-taskboard/launcher.json';
const controller='/Users/zhaohaoyang/.local/share/ai-codex-taskboard/source/launcher/runtime.mjs';
const reportPath='/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台/output/20260911-production-service-restore.json';
const run=(f,a)=>execFileSync(f,a,{encoding:'utf8',stdio:['ignore','pipe','ignore'],timeout:10000});
const hash=v=>createHash('sha256').update(JSON.stringify(v)).digest('hex');
const pause=ms=>new Promise(resolve=>setTimeout(resolve,ms));
const fail=code=>{throw Error(code)};
const processes=()=>run('/bin/ps',['-axo','pid=,ppid=,comm=']).split('\n').flatMap(s=>{const m=s.trim().match(/^(\d+)\s+(\d+)\s+(.+)$/);return m?[{pid:+m[1],ppid:+m[2],executable:m[3]}]:[]});
const args=p=>run('/bin/ps',['-ww','-p',String(p.pid),'-o','args=']);
const same=p=>processes().some(q=>q.pid===p.pid&&q.ppid===p.ppid&&q.executable===p.executable);
function signal(p,sig,orphan=false){const q=processes().find(q=>q.pid===p.pid);if(!q) return;if(q.executable!==p.executable||q.ppid!==p.ppid&&!(orphan&&q.ppid===1))fail('PROCESS_IDENTITY_CHANGED');process.kill(p.pid,sig)}
async function exited(p){const end=Date.now()+45000;while(Date.now()<end){if(!processes().some(q=>q.pid===p.pid))return;try{if(run('/bin/ps',['-p',String(p.pid),'-o','stat=']).trim().startsWith('Z'))return}catch{return}await pause(150)}fail('PROCESS_EXIT_TIMEOUT')}
let report={success:false,stage:'preflight',startedAt:new Date().toISOString(),noTaskDispatched:true};
const save=()=>fs.writeFileSync(reportPath,JSON.stringify(report,null,2)+'\n',{mode:0o600});
let pausedWatcher=null;
try{
 const mode=process.argv[2];if(!['check','restore'].includes(mode))fail('USE_CHECK_OR_RESTORE');
 const c=validateConfig(JSON.parse(fs.readFileSync(configPath)));
 const manifest=await preflight(c);if(manifest.runtimeVersion!=='1.1.22+personal-compat.2')fail('UNEXPECTED_RUNTIME');
 const worker=JSON.parse(fs.readFileSync(c.worker20xConfigPath));
 if(worker.enabled!==true||worker.model!=='gpt-6-astra'||worker.projects.k2?.workspacePath!=='/Users/zhaohaoyang/.codex/worktrees/dc87/AI 工作台')fail('WORKER_CONFIG_CHANGED');
 const db=path.join(c.dataDirectory,'taskboard.sqlite');
 const writers=()=>{try{return run('/usr/sbin/lsof',['-t','--',db]).trim().split(/\s+/).map(Number).sort()}catch(e){if(e.status===1)return[];throw e}};
 const ctl=a=>JSON.parse(run(path.join(c.appRoot,'Contents/Resources/bin/taskctl'),[...a,'--json']));
 const snapshot=()=>{
  const tasks=ctl(['issue','list','--archived','all']).tasks;
  if(tasks.some(t=>t.status==='todo'))fail('QUEUED_TASKS_EXIST');
  for(const table of ['serial_dispatch_leases','serial_dispatch_queue','worker_executions'])if(run('/usr/bin/sqlite3',['-readonly',db,`SELECT count(*) FROM ${table};`]).trim()!=='0')fail('EXECUTION_STATE_NOT_EMPTY');
  const projects=ctl(['project','list']).projects;
  return{taskCount:tasks.length,tasksHash:hash(tasks.sort((a,b)=>a.id.localeCompare(b.id))),projectsHash:hash(projects.sort((a,b)=>a.id.localeCompare(b.id))),unchangedActiveCards:tasks.filter(t=>t.status==='in_progress').map(t=>t.identifier)};
 };
 const all=processes(),node=path.join(c.appRoot,'Contents/MacOS/node');
 const official=path.join(c.appRoot,'Contents/Resources/app');
 const watchers=all.filter(p=>p.executable===node&&args(p).includes(path.join(official,'scripts/codex-injector.mjs')));
 if(watchers.length!==1)fail('EXPECTED_ONE_OFFICIAL_WATCHER');
 const watcher=watchers[0];
 const parents=all.filter(p=>p.pid===watcher.ppid&&p.executable===path.join(c.appRoot,'Contents/MacOS/codex-taskboard-launcher'));
 const servers=all.filter(p=>p.ppid===watcher.pid&&p.executable===node&&args(p).includes(path.join(official,'server/index.mjs')));
 if(parents.length!==1||servers.length!==1||hash(writers())!==hash([servers[0].pid]))fail('OFFICIAL_PROCESS_OWNERSHIP_MISMATCH');
 const codex=all.filter(p=>p.executable==='/Applications/ChatGPT.app/Contents/MacOS/ChatGPT'&&new RegExp(`--remote-debugging-port[= ]${c.codexPort}(?:\\s|$)`).test(args(p)));
 if(codex.length!==1)fail('EXPECTED_EXISTING_CODEX');
 const before=snapshot();report.before=before;report.processes={watcher,parent:parents[0],server:servers[0],codex:codex[0]};
 report.healthBefore=await health(c.port);
 if(mode==='check'){console.log(JSON.stringify({ready:true,version:manifest.runtimeVersion,...before,processes:report.processes}));process.exit(0)}
 if(fs.existsSync(reportPath))fail('RESTORE_REPORT_ALREADY_EXISTS');
 const backup=path.join(c.controlDirectory,'backups','restore-'+new Date().toISOString().replace(/[:.]/g,'-'));
 fs.mkdirSync(backup,{mode:0o700});report.backupDirectory=backup;
 fs.copyFileSync(configPath,path.join(backup,'launcher.json'));fs.chmodSync(path.join(backup,'launcher.json'),0o600);
 run('/usr/bin/sqlite3',['-cmd','.timeout 5000',db,`.backup '${path.join(backup,'taskboard.sqlite')}'`]);fs.chmodSync(path.join(backup,'taskboard.sqlite'),0o600);
 if(run('/usr/bin/sqlite3',[path.join(backup,'taskboard.sqlite'),'PRAGMA integrity_check;']).trim()!=='ok')fail('BACKUP_INTEGRITY_FAILED');
 report.stage='backup-ready';save();
 if(hash(snapshot())!==hash(before)||!same(codex[0])||!same(watcher)||!same(parents[0])||hash(writers())!==hash([servers[0].pid]))fail('STATE_CHANGED_BEFORE_STOP');
 // Upstream watcher cleanup may close Codex. Pause it, close only its server
 // gracefully, then remove the exact idle watcher without running that cleanup.
 signal(watcher,'SIGSTOP');pausedWatcher=watcher;
 signal(servers[0],'SIGTERM');await exited(servers[0]);
 if(writers().length||!same(codex[0]))fail('STOP_VERIFICATION_FAILED');
 signal(parents[0],'SIGTERM');await exited(parents[0]);
 signal(watcher,'SIGKILL',true);await exited(watcher);pausedWatcher=null;
 report.stage='official-service-stopped';save();
 // Confirm no queued write arrived between the API snapshot and server shutdown.
 // A clean WAL-mode close removes WAL/SHM. macOS sqlite3 -readonly may then
 // refuse to open; immutable is safe ONLY after verifying no writers or WAL.
 if(writers().length||fs.existsSync(db+'-wal'))fail('DATABASE_NOT_QUIESCENT');
 const stoppedDb='file:'+db+'?immutable=1';
 for(const table of ['serial_dispatch_leases','serial_dispatch_queue','worker_executions'])if(run('/usr/bin/sqlite3',['-readonly',stoppedDb,`SELECT count(*) FROM ${table};`]).trim()!=='0')fail('STATE_CHANGED_DURING_STOP');
 if(run('/usr/bin/sqlite3',['-readonly',stoppedDb,"SELECT count(*) FROM tasks WHERE status='todo';"]).trim()!=='0')fail('QUEUE_CHANGED_DURING_STOP');
 report.start=JSON.parse(execFileSync(process.execPath,[controller,'start',configPath],{encoding:'utf8',stdio:['ignore','pipe','ignore'],timeout:30000}));
 report.healthAfter=await health(c.port);
 report.status=JSON.parse(run(process.execPath,[controller,'status',configPath]));
 const after=snapshot();report.after=after;
 report.dataPreserved=hash(before)===hash(after);report.codexPreserved=same(codex[0]);
 const owned=JSON.parse(fs.readFileSync(path.join(c.controlDirectory,'process.json')));
 const newServers=processes().filter(p=>p.ppid===owned.watcherPid&&p.executable===node&&args(p).includes(path.join(c.runtimeRoot,'server/index.mjs')));
 report.singleDatabaseService=newServers.length===1&&hash(writers())===hash(newServers.map(p=>p.pid));
 if(!report.dataPreserved||!report.codexPreserved||!report.singleDatabaseService||report.status.matchingWatchers!==1||report.healthAfter?.version!==manifest.runtimeVersion||!report.healthAfter.serialDispatch||!report.healthAfter.issueMemory)fail('POST_RESTORE_CHECK_FAILED');
 report.success=true;report.stage='restored';
}catch(e){
 if(pausedWatcher){try{signal(pausedWatcher,'SIGCONT',true);report.officialWatcherResumed=true}catch{report.resumeNeedsInspection=true}}
 report.error=/^[A-Z][A-Z0-9_]+$/.test(e.message)?e.message:'RESTORE_FAILED_INSPECT_CURRENT_STATE';
}
report.finishedAt=new Date().toISOString();save();console.log(JSON.stringify(report));if(!report.success)process.exitCode=1;
