// Web 2026-11-04: prepare K2B v0.2.9 project + runner from v0.2.7 (no Codex). node prep_k2b029.mjs
import fs from 'fs'; import crypto from 'crypto'; import {execSync, spawnSync} from 'child_process';
const B='C:\\Users\\Administrator\\playable_k2', SRC=B+'\\k2b_v0_2_7', CD=B+'\\k2b_v0_2_9', R5='C:\\Users\\Administrator\\k2b_v0_2_7', RD='C:\\Users\\Administrator\\k2b_v0_2_9';
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex').toUpperCase();
const sub=t=>t
  .split('tools_k2b_v027').join('tools_k2b_v029')
  .split('shots_v0_2_7').join('shots_v0_2_9')
  .split('v0.2.7').join('v0.2.9')
  .split('K2B027').join('K2B029')
  .split('k2b027').join('k2b029')
  .split('v027').join('v029')
  .split('k2b_v0_2_7').join('k2b_v0_2_9')
  .split('gpt-6-astra').join('gpt-6.1-sol')
  .split('refs_v0_2_9').join('refs_v0_2_5');
if (fs.existsSync(CD)) { console.log('ABORT project exists '+CD); process.exit(3); }
if (!fs.existsSync(RD)) { console.log('ABORT runner missing '+RD); process.exit(3); }
if (!fs.existsSync(RD+'\\run_k2b_v0_2_9.tpl.ps1')) { console.log('ABORT tpl missing'); process.exit(3); }
const r=spawnSync('robocopy',[SRC,CD,'/E','/NFL','/NDL','/NJH','/NJS','/XD',SRC+'\\dist',SRC+'\\shots_v0_2_7','/XF','PROGRESS_v027.md','STATUS_K2_003P01_K2B_v0.2.7.md','RUNNING.lock']);
console.log('ROBOCOPY_EXIT='+r.status); if (r.status>=8) process.exit(4);
const T5=CD+'\\tools_k2b_v027', T6=CD+'\\tools_k2b_v029'; fs.mkdirSync(T6,{recursive:true});
for (const [a,b] of [['acc_v027.mjs','acc_v029.mjs'],['acc_v027_base.mjs','acc_v029_base.mjs'],['shots_v027.mjs','shots_v029.mjs']]) fs.writeFileSync(T6+'\\'+b, sub(fs.readFileSync(T5+'\\'+a,'utf8')),'utf8');
for (const f of fs.readdirSync(T5).filter(f=>f.startsWith('cfg_'))) fs.copyFileSync(T5+'\\'+f, T6+'\\'+f);
const bp=CD+'\\tools\\build_v12.mjs'; fs.writeFileSync(bp, fs.readFileSync(bp,'utf8').split('v0.2.7').join('v0.2.9'),'utf8');
for (const [a,b] of [['bot_box1x_v027.mjs','bot_box1x_v029.mjs'],['gate_json_k2b027.cjs','gate_json_k2b029.cjs'],['cta_attrib_k2b027.cjs','cta_attrib_k2b029.cjs']]) fs.writeFileSync(RD+'\\'+b, sub(fs.readFileSync(R5+'\\'+a,'utf8')),'utf8');
let ok=true; try { execSync('npm test',{cwd:CD,stdio:'pipe'}); } catch(e){ ok=false; fs.writeFileSync(RD+'\\prep_npm_test_fail.txt', String(e.stdout||'')+String(e.stderr||'')); }
const d6=CD+'\\dist\\K2_003P01_K2B_v0.2.9.html'; const dsha=fs.existsSync(d6)?sha(d6):'MISSING';
console.log('PREP_NPM_TEST ok='+ok+' dist_v029_sha='+dsha);
if (fs.existsSync(CD+'\\dist')) fs.renameSync(CD+'\\dist', CD+'\\_prep_dist_'+Date.now());
const walk=d=>fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(d+'\\'+e.name):[d+'\\'+e.name]);
const srcL=walk(CD+'\\src').map((p,i)=>`  ,@("${p.replace(CD,'$cd')}", '${sha(p)}', 'lock_src_${i}')`).join('\n');
let t=fs.readFileSync(RD+'\\run_k2b_v0_2_9.tpl.ps1','ascii');
const H={__H_BUILD__:sha(bp),__H_ACCBASE__:sha(T6+'\\acc_v029_base.mjs'),__H_ACCNEW__:sha(T6+'\\acc_v029.mjs'),__H_BOT__:sha(RD+'\\bot_box1x_v029.mjs'),__H_GATE__:sha(RD+'\\gate_json_k2b029.cjs'),__H_ATTR__:sha(RD+'\\cta_attrib_k2b029.cjs'),__H_BRIEF__:sha(RD+'\\BRIEF_v029.md'),__SRC_LOCKS__:srcL};
for (const k in H) t=t.split(k).join(H[k]);
fs.writeFileSync(RD+'\\run_k2b_v0_2_9.ps1', t, 'ascii');
fs.writeFileSync(RD+'\\start_k2b_v0_2_9.ps1', `# Hidden detached start for run_k2b_v0_2_9.ps1 (ASCII). Refuses if RUNNING.lock exists. Prints wrapper PID.
foreach ($lk in @('C:\\Users\\Administrator\\k2b_v0_2_9\\RUNNING.lock','C:\\Users\\Administrator\\playable_k2\\k2b_v0_2_9\\RUNNING.lock')) { if (Test-Path $lk) { 'NOT_STARTED RUNNING.lock exists: ' + $lk + ' :: ' + (Get-Content -Raw $lk).Trim(); exit 9 } }
$p = Start-Process powershell.exe -ArgumentList '-NoProfile','-ExecutionPolicy','Bypass','-WindowStyle','Hidden','-File','C:\\Users\\Administrator\\k2b_v0_2_9\\run_k2b_v0_2_9.ps1' -WorkingDirectory 'C:\\Users\\Administrator\\k2b_v0_2_9' -WindowStyle Hidden -PassThru
'STARTED wrapper_pid=' + $p.Id
`, 'ascii');
console.log('HASHES '+JSON.stringify({__H_BUILD__:H.__H_BUILD__,__H_ACCBASE__:H.__H_ACCBASE__,__H_ACCNEW__:H.__H_ACCNEW__,__H_BOT__:H.__H_BOT__,__H_GATE__:H.__H_GATE__,__H_ATTR__:H.__H_ATTR__,__H_BRIEF__:H.__H_BRIEF__,__SRC_LOCKS__:srcL.split('\n').length+' files'}));
console.log('CFG '+sha(CD+'\\src\\config.ts'));
