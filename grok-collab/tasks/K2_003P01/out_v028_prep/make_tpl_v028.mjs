// make_tpl_v028.mjs — build run_k2b_v0_2_8.tpl.ps1 from v0.2.7 tpl
import fs from 'fs';
const src='C:\\Users\\Administrator\\k2b_v0_2_7\\run_k2b_v0_2_7.tpl.ps1';
const dst='C:\\Users\\Administrator\\_k2b028_tmp\\run_k2b_v0_2_8.tpl.ps1';
let t=fs.readFileSync(src,'ascii');
const sub=s=>s
  .split('tools_k2b_v027').join('tools_k2b_v028')
  .split('shots_v0_2_7').join('shots_v0_2_8')
  .split('v0.2.7').join('v0.2.8')
  .split('K2B027').join('K2B028')
  .split('k2b027').join('k2b028')
  .split('v027').join('v028')
  .split('k2b_v0_2_7').join('k2b_v0_2_8')
  .split('gpt-6-astra').join('gpt-6.1-sol')
  .split('BRIEF_v028.md').join('BRIEF_v028.md') // no-op after v027->v028 already
  .split('refs_v0_2_8').join('refs_v0_2_5');
t=sub(t);
// restore placeholders that sub may have altered — H tags stay (__H_BUILD__ etc unaffected)
// fix lock line to include stage
t=t.replace(
  "task=K2_003P01_K2B_v0.2.8 phase=shots05c_retiming",
  "task=K2_003P01_K2B_v0.2.8 stage=k2b028_05c phase=shots05c_retiming"
);
// insert v0.2.7 readonly locks before __SRC_LOCKS__
const extra = [
  `  ,@("$base\\k2b_v0_2_7\\src\\config.ts", $CFG_LOCK, 'cfg_v027proj_readonly')`,
  `  ,@("$base\\k2b_v0_2_7\\dist\\K2_003P01_K2B_v0.2.7.html", '562CB19E3B10EBCA97E5AD587F2BC9F12DD5BB9951165046696B0D5A4D6B8072', 'v027')`,
  `  ,@("$base\\k2b_v0_2_7\\tools_k2b_v027\\acc_v027.mjs", '3B1FDE9B4E0BF4A2C77C27576DCEF1F562DE1DFCEC701EA50ADF448DA17C4280', 'v027_acc_new_readonly')`,
  `  ,@("$base\\k2b_v0_2_7\\tools_k2b_v027\\acc_v027_base.mjs", 'F9B5BF515F77F8222EB33533BF03BE92FBCF37A46C6F28B1340A0EE9BFD64E70', 'v027_acc_base_readonly')`,
].join('\n') + '\n';
if (!t.includes('__SRC_LOCKS__')) { console.error('missing __SRC_LOCKS__'); process.exit(2); }
if (!t.includes("model  = 'gpt-6.1-sol'")) { console.error('model not sol'); process.exit(3); }
if (t.includes('gpt-6-astra')) { console.error('astra still present'); process.exit(4); }
if (t.includes('k2b_v0_2_7') && !t.includes('k2b_v0_2_7\\\\src\\\\config')) {
  // after insert we will have k2b_v0_2_7; before insert should be none except maybe comments
}
t=t.replace('__SRC_LOCKS__', extra + '__SRC_LOCKS__');
// header comment fix
t=t.replace('Tier: gpt-6.1-sol / reasoning_effort=max', 'Tier: gpt-6.1-sol / reasoning_effort=max');
fs.writeFileSync(dst, t, 'ascii');
console.log('TPL_OK bytes='+t.length+' model_ok='+(t.includes("model  = 'gpt-6.1-sol'"))+' stage_ok='+(t.includes('stage=k2b028_05c')));
