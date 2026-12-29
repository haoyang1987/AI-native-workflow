// User-authorized preparation only: no service stop/start, account or task writes.
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
const bundle = '/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台/output/20260912-environment-economy';
const root = '/Users/zhaohaoyang/.local/share/ai-codex-taskboard';
const configPath = '/Users/zhaohaoyang/.local/state/ai-codex-taskboard/launcher.json';
const reportPath = path.join(bundle, 'production-preparation.json');
const hash = value => createHash('sha256').update(value).digest('hex');
const run = (file, args) => execFileSync(file, args, { encoding: 'utf8', stdio: ['ignore','pipe','ignore'], timeout: 15000 });
const json = (file, value) => fs.writeFileSync(file, JSON.stringify(value, null, 2) + '\n', { flag:'wx', mode:0o600 });
const fail = code => { throw Error(code); };
if (fs.existsSync(reportPath)) fail('PREPARATION_EXISTS_REVIEW_BEFORE_RETRY');
for (const [name, expected] of [
  ['candidate-source.tar.gz','9910144d456c6611aefac1c820b4d09bb57d1b9cd1927d777fa36c60f1afeda7'],
  ['runtime-preview.tar.gz','a0ccc46b54b485afa4e2e048f32628eea0c243a68b7c0b41a5674d98dfad57c8'],
]) if (hash(fs.readFileSync(path.join(bundle,name))) !== expected) fail('APPROVED_ARCHIVE_CHANGED');
const c = JSON.parse(fs.readFileSync(configPath));
const { preflight, health } = await import(path.join(root,'source/launcher/runtime.mjs'));
const current = await preflight(c);
if (current.runtimeVersion !== '1.1.22+personal-compat.2') fail('CURRENT_BASELINE_CHANGED');
const runtimeRoot = path.join(root,'releases/1.1.22-personal-compat.3-preview');
const controllerRoot = path.join(root,'prepared/environment-economy-20260912');
if (fs.existsSync(runtimeRoot) || fs.existsSync(controllerRoot)) fail('PREPARED_TARGET_EXISTS');
const backup = path.join(c.controlDirectory,'backups','environment-economy-'+new Date().toISOString().replace(/[:.]/g,'-'));
fs.mkdirSync(backup,{mode:0o700});
fs.copyFileSync(configPath,path.join(backup,'launcher.json'));
fs.chmodSync(path.join(backup,'launcher.json'),0o600);
const db = path.join(c.dataDirectory,'taskboard.sqlite');
const backupDb = path.join(backup,'taskboard.sqlite');
run('/usr/bin/sqlite3',['-cmd','.timeout 5000',db,`.backup '${backupDb.replaceAll("'","''")}'`]);
fs.chmodSync(backupDb,0o600);
// .backup has finished and this newly-created copy has no writer. macOS SQLite
// may refuse a read-only WAL-mode copy without sidecars; immutable is only used
// for this isolated backup, never for the live database.
if (fs.existsSync(backupDb+'-wal')) fail('BACKUP_HAS_UNEXPECTED_WAL');
if (run('/usr/bin/sqlite3',['-readonly','file:'+backupDb+'?immutable=1','PRAGMA integrity_check;']).trim() !== 'ok') fail('BACKUP_CHECK_FAILED');
run('/usr/bin/tar',['--exclude=.git','--exclude=node_modules','-czf',path.join(backup,'controller-source.tar.gz'),'-C',path.join(root,'source'),'.']);
fs.mkdirSync(runtimeRoot,{mode:0o700});
fs.mkdirSync(controllerRoot,{recursive:true,mode:0o700});
run('/usr/bin/tar',['-xzf',path.join(bundle,'runtime-preview.tar.gz'),'-C',runtimeRoot]);
run('/usr/bin/tar',['-xzf',path.join(bundle,'candidate-source.tar.gz'),'-C',controllerRoot]);
const nextConfig = { ...c, runtimeRoot, approvedManifestSha256:hash(fs.readFileSync(path.join(runtimeRoot,'compat-manifest.json'))) };
const nextConfigPath = path.join(backup,'next-launcher.json');
json(nextConfigPath,nextConfig);
const check = JSON.parse(run(process.execPath,[path.join(controllerRoot,'launcher/runtime.mjs'),'check',nextConfigPath]));
if (!check.ready || check.version !== '1.1.22+personal-compat.3-preview') fail('PREPARED_PACKAGE_CHECK_FAILED');
const counts = JSON.parse(run('/usr/bin/sqlite3',['-readonly','-json',db,"SELECT (SELECT count(*) FROM serial_dispatch_queue) AS queued, (SELECT count(*) FROM serial_dispatch_leases) AS leases, (SELECT count(*) FROM worker_executions WHERE json_extract(data,'$.phase') NOT IN ('released','blocked')) AS occupiedWorkers;"]))[0];
const report = { preparedAt:new Date().toISOString(), stage:'prepared-not-switched', userApproved:true, backupDirectory:backup, runtimeRoot, controllerRoot, nextConfigPath, candidateCheck:check, health:await health(c.port), counts, serviceStopped:false, activeConfigurationChanged:false, accountConfigurationChanged:false, taskWrites:false, note:'Recheck live ownership and take a fresh backup before switching; the running Worker currently awaits human file approval. Do not restore this older database over later work.' };
json(reportPath,report);
console.log(JSON.stringify(report));
