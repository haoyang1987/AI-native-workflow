// Measure the wall clock across a fresh Node process, including startup and JSON.
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {mkdirSync, writeFileSync} from 'node:fs';
import {basename,resolve,join} from 'node:path';
const cli=fileURLToPath(new URL('./cli.mjs',import.meta.url));
for(const game of process.argv.slice(2)){
  const start=performance.now(),processResult=spawnSync(process.execPath,[cli,resolve(game)],{encoding:'utf8'});
  if(processResult.error)throw processResult.error;
  const external_ms=+(performance.now()-start).toFixed(2);
  const report={...JSON.parse(processResult.stdout),external_ms,exit:processResult.status};
  const out=resolve('renders/evidence');mkdirSync(out,{recursive:true});
  writeFileSync(join(out,'verify-'+basename(game)+'.json'),JSON.stringify(report,null,2)+'\n');
  console.log(JSON.stringify({game,ok:report.ok,external_ms,exit:report.exit}));
  if(!report.ok||report.exit||external_ms>1000)process.exitCode=1;
}
