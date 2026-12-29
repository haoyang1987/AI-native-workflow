// One approved maintenance window. Does not modify any task/lease or Codex login.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {execFileSync,spawn} from 'node:child_process';
import {createHash} from 'node:crypto';
const bundle=path.dirname(fileURLToPath(import.meta.url));
const p=JSON.parse(fs.readFileSync(path.join(bundle,'preparation.json')));
const root='/Users/zhaohaoyang/.local/share/ai-codex-taskboard';
const source=path.join(root,'source');
const cfgPath='/Users/zhaohaoyang/.local/state/ai-codex-taskboard/launcher.json';
const id='db587bd9-bef4-42f2-8192-ccae09e03b29';
const hash=b=>createHash('sha256').update(b).digest('hex');
const run=(f,a)=>execFileSync(f,a,{encoding:'utf8',stdio:['ignore','pipe','ignore'],timeout:55000});
const fail=c=>{throw Error(c)};
const rec=(name,data)=>fs.writeFileSync(path.join(bundle,name),JSON.stringify(data,null,2)+'\n',{flag:'wx',mode:0o600});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const proc=()=>run('/bin/ps',['-axo','pid=,ppid=,comm=']).split('\n').flatMap(s=>{const m=s.trim().match(/^(\d+)\s+(\d+)\s+(.+)$/);return m?[{pid:+m[1],ppid:+m[2],exe:m[3]}]:[]});
async function main(){
 const mode=process.argv[2],c=JSON.parse(fs.readFileSync(cfgPath));
 const db=path.join(c.dataDirectory,'taskboard.sqlite');
 const q=s=>JSON.parse(run('/usr/bin/sqlite3',['-readonly','-json',db,s])||'[]');
 const sources=()=>Object.fromEntries(['projects','tasks','comments','attachments','project_readmes','project_readme_attachments'].map(t=>[t,hash(JSON.stringify(q(`SELECT * FROM ${t} ORDER BY rowid`)))]));
 if(!proc().some(r=>r.pid===p.codexPid&&r.exe==='/Applications/ChatGPT.app/Contents/MacOS/ChatGPT'))fail('CODEX_CHANGED');
 if(['stop','finish-stop'].includes(mode)){
  if(fs.existsSync(path.join(bundle,'stopped.json')))fail('STOP_ALREADY_RECORDED');
  if(hash(fs.readFileSync(cfgPath))!==p.oldConfigHash||hash(fs.readFileSync(c.worker20xConfigPath))!==p.oldWorkerConfigHash)fail('CONFIG_CHANGED');
  const row=q(`SELECT data FROM worker_executions WHERE task_id='${id}'`).map(r=>JSON.parse(r.data))[0];
  const expectedPhase=mode==='finish-stop'?['terminal','uncertain']:['terminal'];
  if(!row||row.pending||!expectedPhase.includes(row.phase)||row.terminalStatus!=='completed'||row.turnId!=='01a095aa-e614-7880-af3b-765356bc58e4'||q('SELECT * FROM serial_dispatch_queue').length)fail('OWNERSHIP_CHANGED');
  const leases=q('SELECT task_id FROM serial_dispatch_leases');if(leases.length!==1||leases[0].task_id!==id)fail('OTHER_EXECUTION_ACTIVE');
  if(Date.now()-Date.parse(p.observed.at)>600000)fail('REVERIFY_OLD_TURN');
  const before=sources();
  if(mode==='stop'){
   const stopped=JSON.parse(run(process.execPath,[path.join(source,'launcher/runtime.mjs'),'stop',cfgPath]));
   if(!stopped.stopped||stopped.codexStopRequested!==false)fail('STOP_FAILED');
  }else{
   // The old server has closed SQLite and its port but its watcher did not exit.
   // End only that exact, previously owned watcher; never signal Codex or groups.
   const {health}=await import(path.join(source,'launcher/runtime.mjs'));
   const r=JSON.parse(fs.readFileSync(path.join(c.controlDirectory,'process.json')));
   const target=proc().find(v=>v.pid===r.watcherPid);
   if(r.runtimeRoot!==p.oldRuntimeRoot||r.preserveCodex!==true||target?.exe!==path.join(c.appRoot,'Contents/MacOS/node')||target.ppid!==r.supervisorPid||await health(c.port))fail('REMAINING_WATCHER_NOT_PROVEN');
   const args=run('/bin/ps',['-ww','-p',String(r.watcherPid),'-o','args=']);
   if(!args.includes(path.join(p.oldRuntimeRoot,'scripts/codex-injector.mjs')))fail('REMAINING_WATCHER_MISMATCH');
   try{run('/usr/sbin/lsof',['-t','--',db]);fail('DATABASE_STILL_OPEN')}catch(e){if(e.status!==1)throw e}
   process.kill(r.watcherPid,'SIGKILL');
   for(let n=0;n<20&&proc().some(v=>v.pid===r.watcherPid||v.pid===r.supervisorPid);n++)await sleep(100);
   if(proc().some(v=>v.pid===r.watcherPid||v.pid===r.supervisorPid))fail('REMAINING_WATCHER_NOT_EXITED');
  }
  const backup=path.join(p.backupDirectory,'stopped-taskboard.sqlite');
  run('/usr/bin/sqlite3',['-cmd','.timeout 5000',db,`.backup '${backup.replaceAll("'","''")}'`]);fs.chmodSync(backup,0o600);
  if(run('/usr/bin/sqlite3',['-readonly','file:'+backup+'?immutable=1','PRAGMA integrity_check;']).trim()!=='ok')fail('STOPPED_BACKUP_INVALID');
  if(JSON.stringify(before)!==JSON.stringify(sources()))fail('SOURCES_CHANGED_DURING_STOP');
  const files=['UPSTREAM.md','patches/checkpoint-desktop-route.patch','patches/environment-economy.patch','scripts/build-compat.mjs','scripts/verify-package.mjs','test/environment-economy-demo.mjs','test/worker-20x-api.test.mjs','test/worker-result.test.mjs','upstream.lock.json'];
  const installed=[];
  for(const f of files){fs.copyFileSync(path.join(p.controllerRoot,f),path.join(source,f));installed.push({path:f,sha256:hash(fs.readFileSync(path.join(source,f)))})}
  rec('stopped.json',{at:new Date().toISOString(),codexPid:p.codexPid,sources:before,installed,backup});
  console.log(JSON.stringify({stopped:true,codexPreserved:true,sourceFilesInstalled:installed.length}));return;
 }
 if(mode!=='start')fail('EXPECTED_STOP_OR_START');
 if(fs.existsSync(path.join(bundle,'production.json')))fail('START_ALREADY_RECORDED');
 const stopped=JSON.parse(fs.readFileSync(path.join(bundle,'stopped.json')));
 if(c.runtimeRoot!==p.runtimeRoot||c.approvedManifestSha256!==p.approvedManifestSha256)fail('CONFIG_NOT_SWITCHED');
 const oldW=JSON.parse(fs.readFileSync(path.join(p.backupDirectory,'worker-20x.json'))),w=JSON.parse(fs.readFileSync(c.worker20xConfigPath));
 delete oldW.projects['ai-workbench'];oldW.desktopProjects=['ai-workbench'];
 if(JSON.stringify(oldW)!==JSON.stringify(w))fail('UNEXPECTED_WORKER_CONFIG_CHANGE');
 const {preflight,health,runtimeEnvironment}=await import(path.join(source,'launcher/runtime.mjs'));
 const manifest=await preflight(c);
 if(await health(c.port))fail('PORT_ALREADY_HEALTHY');
 try{if(run('/usr/sbin/lsof',['-t','--',db]).trim())fail('DATABASE_STILL_OPEN')}catch(e){if(e.message==='DATABASE_STILL_OPEN'||e.status!==1)throw e}
 const node=path.join(c.appRoot,'Contents/MacOS/node');
 // No --open: preserve this active Codex task without opening a new conversation.
 const child=spawn('/usr/bin/python3',['-B',path.join(source,'launcher/flock_supervisor.py'),path.join(c.dataDirectory,'launcher.lock'),'--',node,path.join(c.runtimeRoot,'scripts/codex-injector.mjs'),'--launch','--watch','--attach-existing','--port',String(c.codexPort)],{cwd:c.runtimeRoot,env:runtimeEnvironment(c,manifest.runtimeVersion),detached:true,stdio:'ignore'});
 await new Promise((r,j)=>{child.once('spawn',r);child.once('error',j)});child.unref();
 let matched,status;
 for(let n=0;n<80;n++){status=await health(c.port);matched=proc().filter(r=>r.ppid===child.pid&&r.exe===node);if(matched.length===1&&status?.version===manifest.runtimeVersion&&status.serialDispatch&&status.issueMemory)break;await sleep(250)}
 if(matched?.length!==1||status?.version!==manifest.runtimeVersion)fail('START_NOT_HEALTHY_DO_NOT_RETRY');
 fs.writeFileSync(path.join(c.controlDirectory,'process.json'),JSON.stringify({supervisorPid:child.pid,watcherPid:matched[0].pid,runtimeRoot:c.runtimeRoot,preserveCodex:true,startedAt:new Date().toISOString()})+'\n',{mode:0o600});
 const preserved=JSON.stringify(sources())===JSON.stringify(stopped.sources);
 const sameCodex=proc().some(r=>r.pid===p.codexPid&&r.exe==='/Applications/ChatGPT.app/Contents/MacOS/ChatGPT');
 const writers=run('/usr/sbin/lsof',['-t','--',db]).trim().split('\n').filter(Boolean).map(Number);
 const report={at:new Date().toISOString(),version:status.version,health:status,watcherPid:matched[0].pid,supervisorPid:child.pid,codexPreserved:sameCodex,dataSourcesUnchanged:preserved,databaseWriterCount:new Set(writers).size,desktopProjects:w.desktopProjects,workerProjects:Object.keys(w.projects),ai19Handoff:'pending-user-interface-continue',backupDirectory:p.backupDirectory};
 rec('production.json',report);console.log(JSON.stringify(report));
 if(!preserved||!sameCodex||new Set(writers).size!==1)fail('POSTCHECK_NEEDS_REVIEW');
}
main().catch(e=>{console.error(/^[A-Z_]+$/.test(e.message)?e.message:'SWITCH_FAILED_NO_SENSITIVE_OUTPUT');process.exitCode=1});
