// Approved local package preparation; no model turns, task writes or service stop.
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
const out = path.dirname(new URL(import.meta.url).pathname);
const bundle = decodeURIComponent(out);
const root = '/Users/zhaohaoyang/.local/share/ai-codex-taskboard';
const cfgPath = '/Users/zhaohaoyang/.local/state/ai-codex-taskboard/launcher.json';
const id = 'db587bd9-bef4-42f2-8192-ccae09e03b29';
const hash = b => createHash('sha256').update(b).digest('hex');
const run = (p,a) => execFileSync(p,a,{encoding:'utf8',stdio:['ignore','pipe','ignore'],timeout:20000});
const fail = c => {throw Error(c)};
const writeRecord = (p,v) => fs.writeFileSync(p,JSON.stringify(v,null,2)+'\n',{flag:'wx',mode:0o600});
async function main() {
  if (fs.existsSync(path.join(bundle,'preparation.json'))) fail('PREPARATION_EXISTS');
  for (const [file,h] of [['controller-source.tar.gz','42dea277649ca0d00c7802d33248320cd053b2f04234b79ed0c0f370367979ff'],['runtime-compat.4.tar.gz','0c2edc5cee99e27ab67333822f489b5fbe9d96c459ee898d1d721eb81894e948']]) {
    if (hash(fs.readFileSync(path.join(bundle,file)))!==h) fail('PACKAGE_CHANGED');
    const names=run('/usr/bin/tar',['-tzf',path.join(bundle,file)]).split('\n').filter(Boolean);
    if(names.some(n=>n.startsWith('/')||n.split('/').includes('..')||n.split('/').includes('.git'))) fail('ARCHIVE_UNSAFE');
  }
  const c=JSON.parse(fs.readFileSync(cfgPath));
  const w=JSON.parse(fs.readFileSync(c.worker20xConfigPath));
  const controller=await import(path.join(root,'source/launcher/runtime.mjs'));
  const manifest=await controller.preflight(c);
  if(manifest.runtimeVersion!=='1.1.22+personal-compat.2') fail('BASELINE_CHANGED');
  const db=path.join(c.dataDirectory,'taskboard.sqlite');
  const q=s=>JSON.parse(run('/usr/bin/sqlite3',['-readonly','-json',db,s])||'[]');
  const rows=q('SELECT data FROM worker_executions').map(r=>JSON.parse(r.data));
  const row=rows.find(r=>r.taskId===id);
  if(!row||row.pending||row.turnId!=='01a095aa-e614-7880-af3b-765356bc58e4'||rows.some(r=>r.taskId!==id&&!['released','blocked'].includes(r.phase))) fail('WORKER_CHANGED');
  const leases=q('SELECT task_id,turn_id FROM serial_dispatch_leases');
  if(leases.length!==1||leases[0].task_id!==id||leases[0].turn_id!==row.turnId||q('SELECT * FROM serial_dispatch_queue').length) fail('OCCUPANCY_CHANGED');
  const {WorkerAppServer,verifyWorkerIdentity}=await import(path.join(c.runtimeRoot,'server/worker-app-server.mjs'));
  const rpc=new WorkerAppServer(w); let observed;
  try {
    await rpc.initialize(); await verifyWorkerIdentity(rpc,w);
    const {thread}=await rpc.request('thread/read',{threadId:row.threadId,includeTurns:true});
    const turn=thread?.turns?.find(t=>t.id===row.turnId);
    if(thread?.id!==row.threadId||thread.cwd!==row.workspace||!['idle','notLoaded'].includes(thread.status?.type)||!['completed','failed','interrupted'].includes(turn?.status)||thread.turns.some(t=>t.status==='inProgress')) fail('OLD_TURN_NOT_TERMINAL');
    observed={threadStatus:thread.status.type,turnStatus:turn.status,at:new Date().toISOString()};
  } finally {await rpc.close();}
  const backup=path.join(c.controlDirectory,'backups','checkpoint-routing-'+new Date().toISOString().replace(/[:.]/g,'-'));
  fs.mkdirSync(backup,{mode:0o700});
  for(const f of [cfgPath,c.worker20xConfigPath,path.join(c.controlDirectory,'process.json')]) fs.copyFileSync(f,path.join(backup,path.basename(f)),fs.constants.COPYFILE_EXCL);
  const copy=path.join(backup,'taskboard.sqlite');
  run('/usr/bin/sqlite3',['-cmd','.timeout 5000',db,`.backup '${copy.replaceAll("'","''")}'`]);fs.chmodSync(copy,0o600);
  if(fs.existsSync(copy+'-wal')||run('/usr/bin/sqlite3',['-readonly','file:'+copy+'?immutable=1','PRAGMA integrity_check;']).trim()!=='ok') fail('BACKUP_INVALID');
  run('/usr/bin/tar',['--exclude=.git','--exclude=node_modules','-czf',path.join(backup,'controller-source.tar.gz'),'-C',path.join(root,'source'),'.']);
  const runtimeRoot=path.join(root,'releases/1.1.22-personal-compat.4');
  const controllerRoot=path.join(root,'prepared/checkpoint-routing-20260912');
  for(const [dest,archive] of [[runtimeRoot,'runtime-compat.4.tar.gz'],[controllerRoot,'controller-source.tar.gz']]) {
    if(fs.existsSync(dest)) fail('TARGET_EXISTS');fs.mkdirSync(dest,{recursive:true,mode:0o700});run('/usr/bin/tar',['-xzf',path.join(bundle,archive),'-C',dest]);
  }
  const approvedManifestSha256=hash(fs.readFileSync(path.join(runtimeRoot,'compat-manifest.json')));
  const next={...c,runtimeRoot,approvedManifestSha256};
  const staged=await import(path.join(controllerRoot,'launcher/runtime.mjs'));
  const checked=await staged.preflight(next);
  const codex=run('/bin/ps',['-axo','pid=,comm=']).split('\n').flatMap(s=>{const m=s.trim().match(/^(\d+)\s+(.+)$/);return m&&m[2]==='/Applications/ChatGPT.app/Contents/MacOS/ChatGPT'?[Number(m[1])]:[]});
  if(codex.length!==1) fail('CODEX_COUNT_CHANGED');
  const report={preparedAt:new Date().toISOString(),backupDirectory:backup,runtimeRoot,controllerRoot,approvedManifestSha256,oldRuntimeRoot:c.runtimeRoot,oldConfigHash:hash(fs.readFileSync(cfgPath)),oldWorkerConfigHash:hash(fs.readFileSync(c.worker20xConfigPath)),version:checked.runtimeVersion,observed,codexPid:codex[0],health:await controller.health(c.port),serviceStopped:false};
  writeRecord(path.join(bundle,'preparation.json'),report);console.log(JSON.stringify(report));
}
main().catch(e=>{console.error(/^[A-Z_]+$/.test(e.message)?e.message:'PREPARATION_FAILED_NO_SENSITIVE_OUTPUT');process.exitCode=1;});
