// One approved local upgrade; no task, lease, account or model writes.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
const out=path.dirname(fileURLToPath(import.meta.url));
const packages=path.resolve(out,'../20260912-taskboard-display-account-skills');
const root='/Users/zhaohaoyang/.local/share/ai-codex-taskboard';
const configPath='/Users/zhaohaoyang/.local/state/ai-codex-taskboard/launcher.json';
const hash=b=>createHash('sha256').update(b).digest('hex');
const fail=s=>{throw Error(s)};
const run=(f,a)=>execFileSync(f,a,{encoding:'utf8',stdio:['ignore','pipe','ignore'],timeout:30000});
const rec=(name,v)=>fs.writeFileSync(path.join(out,name),JSON.stringify(v,null,2)+'\n',{flag:'wx',mode:0o600});
const files=(d,p='')=>fs.readdirSync(path.join(d,p),{withFileTypes:true}).flatMap(e=>{
 if(e.isSymbolicLink())fail('SOURCE_SYMLINK');
 const rel=path.join(p,e.name);return e.isDirectory()?files(d,rel):e.isFile()?[rel]:fail('SOURCE_SPECIAL_FILE');
});
async function main(){
 if(fs.existsSync(path.join(out,'preparation.json')))fail('PREPARATION_EXISTS');
 const c=JSON.parse(fs.readFileSync(configPath));
 const controller=await import(pathToFileURL(path.join(root,'source/launcher/runtime.mjs')));
 const oldManifest=await controller.preflight(c);
 if(oldManifest.runtimeVersion!=='1.1.22+personal-compat.4')fail('BASELINE_CHANGED');
 const db=path.join(c.dataDirectory,'taskboard.sqlite');
 const q=s=>JSON.parse(run('/usr/bin/sqlite3',['-readonly','-json',db,s])||'[]');
 if(q('SELECT task_id FROM serial_dispatch_leases').length||q('SELECT task_id FROM serial_dispatch_queue').length||q('SELECT data FROM worker_executions').some(x=>{const v=JSON.parse(x.data);return v.phase!=='released'||v.pending}))fail('EXECUTION_OCCUPIED');
 const cli=JSON.parse(run('/Applications/Codex Taskboard.app/Contents/Resources/bin/taskctl',['issue','list','--archived','all','--json']));
 if((cli.tasks??cli.items??[]).some(x=>x.status==='todo'))fail('ISSUE_QUEUED');
 const codex=run('/bin/ps',['-axo','pid=,comm=']).split('\n').flatMap(s=>{const m=s.trim().match(/^(\d+)\s+(.+)$/);return m&&m[2]==='/Applications/ChatGPT.app/Contents/MacOS/ChatGPT'?[+m[1]]:[]});
 if(codex.length!==1)fail('CODEX_COUNT_CHANGED');
 const backup=path.join(c.controlDirectory,'backups','display-compat5-'+new Date().toISOString().replace(/[:.]/g,'-'));
 fs.mkdirSync(backup,{mode:0o700});
 for(const f of [configPath,c.worker20xConfigPath,path.join(c.controlDirectory,'process.json')]){const dest=path.join(backup,path.basename(f));fs.copyFileSync(f,dest,fs.constants.COPYFILE_EXCL);fs.chmodSync(dest,0o600);}
 const copy=path.join(backup,'taskboard.sqlite');
 run('/usr/bin/sqlite3',['-cmd','.timeout 5000',db,`.backup '${copy.replaceAll("'","''")}'`]);fs.chmodSync(copy,0o600);
 if(fs.existsSync(copy+'-wal')||run('/usr/bin/sqlite3',['-readonly','file:'+copy+'?immutable=1','PRAGMA integrity_check;']).trim()!=='ok')fail('BACKUP_INVALID');
 run('/usr/bin/tar',['--exclude=.git','--exclude=node_modules','-czf',path.join(backup,'controller-source.tar.gz'),'-C',path.join(root,'source'),'.']);fs.chmodSync(path.join(backup,'controller-source.tar.gz'),0o600);
 const runtimeRoot=path.join(root,'releases/1.1.22-personal-compat.5');
 const controllerRoot=path.join(root,'prepared/display-compat5-20260912');
 for(const [dest,name,digest] of [
  [runtimeRoot,'runtime-personal-compat.5.tar.gz','eb3ff9401ead5607a646a32f286dba2f34e428962e50c6783e356c98af5aa021'],
  [controllerRoot,'maintenance-source.tar.gz','4296e777f261236876edc26d288341e1d3d17159411c85abe61b8fc72737db84']]){
  const archive=path.join(packages,name);if(hash(fs.readFileSync(archive))!==digest)fail('PACKAGE_CHANGED');
  const names=run('/usr/bin/tar',['-tzf',archive]).split('\n').filter(Boolean);
  if(names.some(n=>n.startsWith('/')||n.split('/').some(s=>['..','.git'].includes(s))))fail('ARCHIVE_PATH_REJECTED');
  if(run('/usr/bin/tar',['-tvzf',archive]).split('\n').filter(Boolean).some(s=>!['-','d'].includes(s[0])))fail('ARCHIVE_SPECIAL_ENTRY');
  if(fs.existsSync(dest))fail('TARGET_EXISTS');fs.mkdirSync(dest,{recursive:true,mode:0o700});run('/usr/bin/tar',['-xzf',archive,'-C',dest]);
 }
 const next={...c,runtimeRoot,approvedManifestSha256:hash(fs.readFileSync(path.join(runtimeRoot,'compat-manifest.json')))};
 const staged=await import(pathToFileURL(path.join(controllerRoot,'launcher/runtime.mjs')));
 const manifest=await staged.preflight(next);
 const changed=files(controllerRoot).flatMap(rel=>{
  const target=path.join(root,'source',rel),nextHash=hash(fs.readFileSync(path.join(controllerRoot,rel)));
  if(fs.existsSync(target)&&!fs.lstatSync(target).isFile())fail('SOURCE_TARGET_NOT_FILE');
  const oldHash=fs.existsSync(target)?hash(fs.readFileSync(target)):null;
  return oldHash===nextHash?[]:[{path:rel,oldHash,nextHash}];
 });
 const result={at:new Date().toISOString(),backupDirectory:backup,runtimeRoot,controllerRoot,approvedManifestSha256:next.approvedManifestSha256,oldManifestSha256:c.approvedManifestSha256,oldRuntimeRoot:c.runtimeRoot,oldConfigHash:hash(fs.readFileSync(configPath)),workerConfigHash:hash(fs.readFileSync(c.worker20xConfigPath)),codexPid:codex[0],version:manifest.runtimeVersion,fileCount:Object.keys(manifest.files).length,changedSourceFiles:changed,serviceStopped:false};
 rec('preparation.json',result);console.log(JSON.stringify(result));
}
main().catch(e=>{console.error(/^[A-Z_0-9]+$/.test(e.message)?e.message:'PREPARE_FAILED_NO_SENSITIVE_OUTPUT');process.exitCode=1});
