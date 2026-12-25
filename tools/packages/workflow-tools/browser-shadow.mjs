import {readFile, writeFile} from 'node:fs/promises';
import {join, resolve} from 'node:path';
import {openPage} from '../video-studio/browser.mjs';
const dir=resolve(process.argv[2]);
const report=JSON.parse(await readFile(join(dir,'verify.json')));
const page=await openPage(join(dir,'index.html'),{width:540,height:675,seed:report.seed});
try {
  const run=await page.evaluate(`(async () => {
    for(let i=0;i<${Number(report.replay.ticks)};i++) __STUDIO__.stepFixed(1/60);
    return {stateSha:await __STUDIO__.getStateSha(),metrics:__STUDIO__.getMetrics()};
  })()`);
  const ok=report.replay.stateSha.every(h=>h===run.stateSha)&&run.metrics.tick===report.replay.ticks;
  await writeFile(join(dir,'preview.png'), await page.screenshot());
  console.log(JSON.stringify({ok,...run}));
  if (!ok) process.exitCode=1;
} finally { await page.close(); }
