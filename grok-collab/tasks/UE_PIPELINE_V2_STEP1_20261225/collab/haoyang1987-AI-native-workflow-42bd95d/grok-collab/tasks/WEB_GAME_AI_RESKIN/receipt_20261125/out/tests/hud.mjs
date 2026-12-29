// Verify the optional in-video HUD and its clean-view switch using actual decoded frames.
// BROWSER_EXE, SOFTWARE_GL=1 and FFMPEG can select an isolated test runtime.
import assert from 'node:assert/strict';
import { chromium } from 'playwright-core';
import { spawnSync } from 'node:child_process';
import { mkdtemp, mkdir, readFile, rm, writeFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { tmpdir } from 'node:os';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = fileURLToPath(new URL('../../',import.meta.url));
const proof = path.join(root,'evidence','record-hud');
const scratch = await mkdtemp(path.join(tmpdir(),'rift006-hud-'));
await mkdir(proof,{recursive:true});
const args = process.env.SOFTWARE_GL ? ['--single-process','--no-zygote','--in-process-gpu','--enable-unsafe-swiftshader',
  '--use-gl=angle','--use-angle=swiftshader','--disable-gpu','--disable-gpu-compositing','--disable-gpu-rasterization','--enable-webgl','--ignore-gpu-blocklist'] : [];
const browser = await chromium.launch({executablePath:process.env.BROWSER_EXE,headless:true,args});
function ffmpeg(args) {
  const r = spawnSync(process.env.FFMPEG || 'ffmpeg',['-v','error','-nostdin',...args],{maxBuffer:8000000});
  if(r.status !== 0) throw Error(r.stderr.toString().slice(-1800));
  return r.stdout;
}
try {
  const page = await browser.newPage({acceptDownloads:true,viewport:{width:1180,height:880}});
  await page.goto(pathToFileURL(path.join(root,'out','index.html')).href);
  await page.waitForFunction(() => window.demo?.state().tick >= 5);
  await page.locator('#record-hud').evaluate(el=>el.click());
  await page.locator('#record').click();
  const wait = () => page.waitForTimeout(1350);
  const start = Date.now(), boundaries = [0];
  await wait(); await page.keyboard.press('c'); boundaries.push((Date.now()-start)/1000);
  await wait(); await page.keyboard.press('c'); boundaries.push((Date.now()-start)/1000);
  await wait(); await page.keyboard.press('v'); boundaries.push((Date.now()-start)/1000);
  await page.locator('#download-video:enabled').waitFor();
  const download = async (button,filename) => {
    const next = page.waitForEvent('download'); await page.locator(button).click();
    await (await next).saveAs(filename);
  };
  const webm = path.join(scratch,'hud.webm'), json = path.join(scratch,'hud.json');
  await download('#download-video',webm); await download('#download-log',json);
  const log = JSON.parse(await readFile(json,'utf8'));
  assert.deepEqual(log.recording.changes.map(e=>e.hud),[true,false,true]);
  const times=boundaries.slice(1).map((v,i)=>(v+boundaries[i])/2);
  const frames=[],averagePanelRed=[];
  for (const [i,t] of times.entries()) {
    const out = path.join(scratch,i+'.png');
    ffmpeg(['-i',webm,'-ss',String(t),'-frames:v','1','-y',out]);
    frames.push(out);
    const pixels=ffmpeg(['-i',out,'-vf','crop=98:5:20:18','-frames:v','1','-pixel_format','rgb24','-pix_fmt','rgb24','-f','rawvideo','pipe:1']);
    let sum=0;
    for(let c=0;c<pixels.length;c+=3) sum+=pixels[c];
    averagePanelRed.push(Number((sum/(pixels.length/3)).toFixed(2)));
  }
  // The same static rooftop occupies this patch across the three samples.
  assert.ok(averagePanelRed[1]>averagePanelRed[0]+15 && averagePanelRed[1]>averagePanelRed[2]+15);
  const inputs=frames.flatMap(f=>['-i',f]);
  ffmpeg([...inputs,'-filter_complex','[0:v]crop=540:145:0:0[a];[1:v]crop=540:145:0:0[b];[2:v]crop=540:145:0:0[c];[a][b][c]vstack=inputs=3',
    '-frames:v','1','-y',path.join(proof,'video-hud-on-off-on.png')]);
  const report={result:'PASS',browser:await browser.version(),build:log.build,
    packageSha256:createHash('sha256').update(await readFile(path.join(root,'out','index.html'))).digest('hex'),
    check:'在同一次浏览器录制中按 C 进入并退出清洁画面，从下载的 WebM 各抽一帧，核对画面左上角同一片屋顶及 HUD 色块。',
    videoSha256:createHash('sha256').update(await readFile(webm)).digest('hex'),
    requested:log.recording.hudRequested,recordedChanges:log.recording.changes,sampleSeconds:times,
    redChannelMeans:averagePanelRed,frames:'video-hud-on-off-on.png',order:['录入 HUD','清洁视图','恢复 HUD']};
  await writeFile(path.join(proof,'report.json'),JSON.stringify(report,null,2)+'\n'); console.log(JSON.stringify(report));
} finally { await browser.close(); await rm(scratch,{force:true,recursive:true}); }
