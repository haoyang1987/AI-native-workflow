// Approved compat.4 -> compat.5 maintenance, never a task rerun or database restore.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {execFileSync,spawn} from 'node:child_process';
import {createHash} from 'node:crypto';
const out=path.dirname(fileURLToPath(import.meta.url));
const p=JSON.parse(fs.readFileSync(path.join(out,'preparation.json')));
const source='/Users/zhaohaoyang/.local/share/ai-codex-taskboard/source';
const cfgPath='/Users/zhaohaoyang/.local/state/ai-codex-taskboard/launcher.json';
const hash=b=>createHash('sha256').update(b).digest('hex');
const fail=s=>{throw Error(s)};
const run=(f,a)=>execFileSync(f,a,{encoding:'utf8',stdio:['ignore','pipe','ignore'],timeout:55000});
const rec=(n,v)=>fs.writeFileSync(path.join(out,n),JSON.stringify(v,null,2)+'\n',{flag:'wx',mode:0o600});
const pause=ms=>new Promise(r=>setTimeout(r,ms));
const processes=()=>run('/bin/ps',['-axo','pid=,ppid=,comm=']).split('\n').flatMap(s=>{const m=s.trim().match(/^(\d+)\s+(\d+)\s+(.+)$/);return m?[{pid:+m[1],ppid:+m[2],exe:m[3]}]:[]});
async function main(){
 const mode=process.argv[2],c=JSON.parse(fs.readFileSync(cfgPath)),db=path.join(c.dataDirectory,'taskboard.sqlite');
 let queryDb=db;
 const q=s=>JSON.parse(run('/usr/bin/sqlite3',['-readonly','-json',queryDb,s])||'[]');
 const empty=()=>{if(q('SELECT task_id FROM serial_dispatch_leases').length||q('SELECT task_id FROM serial_dispatch_queue').length||q('SELECT data FROM worker_executions').some(x=>{const v=JSON.parse(x.data);return v.phase!=='released'||v.pending}))fail('EXECUTION_OCCUPIED');};
 const fingerprints=()=>Object.fromEntries(['projects','tasks','comments','attachments','project_readmes','project_readme_attachments'].map(t=>[t,hash(JSON.stringify(q(`SELECT * FROM ${t} ORDER BY rowid`)))]));
 const codexPresent=()=>processes().some(r=>r.pid===p.codexPid&&r.exe==='/Applications/ChatGPT.app/Contents/MacOS/ChatGPT');
 const dbPids=()=>{try{return run('/usr/sbin/lsof',['-t','--',db]).trim().split('\n').filter(Boolean).map(Number)}catch(e){if(e.status===1)return [];throw e}};
 if(!codexPresent())fail('CODEX_CHANGED');
 if(hash(fs.readFileSync(c.worker20xConfigPath))!==p.workerConfigHash)fail('WORKER_CONFIGURATION_CHANGED');
 if(['stop','finish-stop'].includes(mode)){
  if(fs.existsSync(path.join(out,'stopped.json')))fail('STOP_ALREADY_RECORDED');
  if(hash(fs.readFileSync(cfgPath))!==p.oldConfigHash)fail('CONFIGURATION_CHANGED');
  const record=JSON.parse(fs.readFileSync(path.join(c.controlDirectory,'process.json')));
  if(mode==='stop'){
   empty();
   const cli=JSON.parse(run('/Applications/Codex Taskboard.app/Contents/Resources/bin/taskctl',['issue','list','--archived','all','--json']));
   if((cli.tasks??cli.items??[]).some(x=>x.status==='todo'))fail('ISSUE_QUEUED');
   for(const f of p.changedSourceFiles){const target=path.join(source,f.path);if((fs.existsSync(target)?hash(fs.readFileSync(target)):null)!==f.oldHash)fail('SOURCE_CHANGED');}
   rec('stop-request.json',{at:new Date().toISOString(),sources:fingerprints(),process:record});
   const result=JSON.parse(run(process.execPath,[path.join(source,'launcher/runtime.mjs'),'stop',cfgPath]));
   if(!result.stopped||result.codexStopRequested!==false)fail('STOP_FAILED');
  }else{
   const before=JSON.parse(fs.readFileSync(path.join(out,'stop-request.json')));
   const {health}=await import(pathToFileURL(path.join(source,'launcher/runtime.mjs')));
   const target=processes().find(r=>r.pid===record.watcherPid);
   if(JSON.stringify(record)!==JSON.stringify(before.process)||record.runtimeRoot!==p.oldRuntimeRoot||record.preserveCodex!==true||await health(c.port)||dbPids().length)fail('RESIDUAL_NOT_PROVEN');
   if(target){
    if(target.exe!==path.join(c.appRoot,'Contents/MacOS/node')||target.ppid!==record.supervisorPid)fail('RESIDUAL_IDENTITY_MISMATCH');
    const args=run('/bin/ps',['-ww','-p',String(target.pid),'-o','args=']);
    if(!args.includes(path.join(p.oldRuntimeRoot,'scripts/codex-injector.mjs')))fail('RESIDUAL_IDENTITY_MISMATCH');
    process.kill(target.pid,'SIGKILL');
   }else if(processes().some(r=>r.pid===record.supervisorPid))fail('SUPERVISOR_STILL_PRESENT');
  }
  for(let n=0;n<30&&processes().some(r=>r.pid===record.watcherPid||r.pid===record.supervisorPid);n++)await pause(100);
  if(processes().some(r=>r.pid===record.watcherPid||r.pid===record.supervisorPid)||dbPids().length)fail('SERVICE_STILL_PRESENT');
  // SQLite's read-only WAL open can fail once shutdown has removed sidecars.
  // Copy only a closed, fully checkpointed database; immutable reads use the copy,
  // never the live service database. No task data is written or restored.
  if(fs.existsSync(db+'-wal')||fs.existsSync(db+'-shm'))fail('STOPPED_DATABASE_HAS_SIDECARS');
  const backup=path.join(p.backupDirectory,'stopped-taskboard.sqlite');
  fs.copyFileSync(db,backup,fs.constants.COPYFILE_EXCL);fs.chmodSync(backup,0o600);
  queryDb='file:'+backup+'?immutable=1';
  if(run('/usr/bin/sqlite3',['-readonly',queryDb,'PRAGMA integrity_check;']).trim()!=='ok')fail('BACKUP_INVALID');
  empty();
  const before=JSON.parse(fs.readFileSync(path.join(out,'stop-request.json')));
  if(JSON.stringify(fingerprints())!==JSON.stringify(before.sources))fail('DATA_CHANGED_DURING_STOP');
  for(const f of p.changedSourceFiles){const target=path.join(source,f.path),input=path.join(p.controllerRoot,f.path);if((fs.existsSync(target)?hash(fs.readFileSync(target)):null)!==f.oldHash||hash(fs.readFileSync(input))!==f.nextHash)fail('SOURCE_CHANGED');fs.mkdirSync(path.dirname(target),{recursive:true});fs.copyFileSync(input,target);}
  rec('stopped.json',{at:new Date().toISOString(),sources:before.sources,backup,codexPreserved:codexPresent(),sourceFilesInstalled:p.changedSourceFiles.length});
  console.log(JSON.stringify({stopped:true,codexPreserved:codexPresent(),sourceFilesInstalled:p.changedSourceFiles.length}));return;
 }
 if(mode!=='start'||fs.existsSync(path.join(out,'production.json')))fail('INVALID_START_STATE');
 const stopped=JSON.parse(fs.readFileSync(path.join(out,'stopped.json')));
 const old=JSON.parse(fs.readFileSync(path.join(p.backupDirectory,'launcher.json')));
 const expected={...old,runtimeRoot:p.runtimeRoot,approvedManifestSha256:p.approvedManifestSha256};
 if(JSON.stringify(c)!==JSON.stringify(expected))fail('CONFIG_NOT_EXACT_SWITCH');
 const {preflight,health,runtimeEnvironment}=await import(pathToFileURL(path.join(source,'launcher/runtime.mjs')));
 const manifest=await preflight(c);
 if(await health(c.port)||dbPids().length)fail('SERVICE_ALREADY_PRESENT');
 if(fs.existsSync(db+'-wal')||fs.existsSync(db+'-shm')||hash(fs.readFileSync(db))!==hash(fs.readFileSync(stopped.backup)))fail('DATABASE_CHANGED_AFTER_STOP');
 queryDb='file:'+stopped.backup+'?immutable=1';empty();queryDb=db;
 const node=path.join(c.appRoot,'Contents/MacOS/node');
 const child=spawn('/usr/bin/python3',['-B',path.join(source,'launcher/flock_supervisor.py'),path.join(c.dataDirectory,'launcher.lock'),'--',node,path.join(c.runtimeRoot,'scripts/codex-injector.mjs'),'--launch','--watch','--attach-existing','--port',String(c.codexPort)],{cwd:c.runtimeRoot,env:runtimeEnvironment(c,manifest.runtimeVersion),detached:true,stdio:'ignore'});
 await new Promise((r,j)=>{child.once('spawn',r);child.once('error',j)});child.unref();
 let matches,status;
 for(let n=0;n<80;n++){status=await health(c.port);matches=processes().filter(r=>r.ppid===child.pid&&r.exe===node);if(matches.length===1&&status?.version===manifest.runtimeVersion&&status.serialDispatch&&status.issueMemory)break;await pause(250)}
 if(matches?.length!==1||status?.version!==manifest.runtimeVersion||!status.serialDispatch||!status.issueMemory)fail('START_FAILED_INSPECT_BEFORE_RETRY');
 fs.writeFileSync(path.join(c.controlDirectory,'process.json'),JSON.stringify({supervisorPid:child.pid,watcherPid:matches[0].pid,runtimeRoot:c.runtimeRoot,preserveCodex:true,startedAt:new Date().toISOString()})+'\n',{mode:0o600});
 const unchanged=JSON.stringify(fingerprints())===JSON.stringify(stopped.sources);
 const writers=[...new Set(dbPids())];empty();
 const result={at:new Date().toISOString(),version:status.version,health:status,watcherPid:matches[0].pid,supervisorPid:child.pid,codexPreserved:codexPresent(),dataSourcesUnchanged:unchanged,databaseWriterCount:writers.length,newTables:q("SELECT name FROM sqlite_master WHERE type='table' AND name IN ('issue_execution_choices','comment_presentation')").map(r=>r.name),backupDirectory:p.backupDirectory};
 rec('production.json',result);console.log(JSON.stringify(result));
 if(!unchanged||!codexPresent()||writers.length!==1||result.newTables.length!==2)fail('POSTCHECK_NEEDS_REVIEW');
}
main().catch(e=>{console.error(JSON.stringify({error:/^[A-Z_0-9]+$/.test(e.message)?e.message:e.name,code:e.code??null,status:e.status??null,signal:e.signal??null,line:e.stack?.match(/switch\.mjs:(\d+)/)?.[1]??null,permissionDenied:/permission denied|operation not permitted|EACCES|EPERM/i.test(String(e.stderr??'')+e.message),sqliteLocked:/database is locked/i.test(String(e.stderr??''))}));process.exitCode=1});
