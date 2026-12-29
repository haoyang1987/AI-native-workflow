/**
 * Local end-to-end run. Inputs are Playwright keyboard/click events on the shipped UI.
 * The page is opened from disk. Simulation state is observed only.
 * Run: FFMPEG=/path/to/ffmpeg node tests/browser.mjs
 * Optional: BROWSER_EXE, QA_ENGINE=firefox, QA_OUTPUT, or QA_CDP (loopback only).
 */
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { spawnSync } from 'node:child_process';
import { chromium, firefox } from 'playwright-core';

const project = fileURLToPath(new URL('../', import.meta.url));
const target = path.join(project, 'index.html');
const dir = process.env.QA_OUTPUT || path.resolve(project, '../evidence/browser');
const snapshot = name => path.join(dir, name);
const sha = buffer => createHash('sha256').update(buffer).digest('hex');
const save = (file, object) => fs.writeFile(snapshot(file), JSON.stringify(object, null, 2) + '\n');
await fs.mkdir(dir, {recursive:true});
const report = {
  startedAt: new Date().toISOString(),
  packageSha256: sha(await fs.readFile(target)),
  method: '从磁盘打开便携 HTML，通过界面按钮与 Playwright 键盘/指针事件操作。读取状态作观测，从浏览器下载事件保存样例。',
  steps: [], errors: [], network: [], videos: {}
};
const touchOnly = process.env.QA_ONLY_TOUCH === '1';
if (touchOnly) {
  const previous=JSON.parse(await fs.readFile(snapshot('report.json'),'utf8'));
  assert.equal(previous.packageSha256,report.packageSha256);
  assert.ok(previous.steps.some(s=>s.check.includes('脚本中途由键盘')));
  for(const video of Object.values(previous.videos)) assert.equal(sha(await fs.readFile(snapshot(video.file))),video.sha256);
  Object.assign(report,previous);
  report.previousTouchAttempt={finishedAt:previous.finishedAt,diagnostic:previous.failure,context:'在已跑完桌面检查的同一标签页改为窄视口，直行等待获救超时。该次未保存终点状态，原因未确认。'};
  delete report.finishedAt;delete report.result;delete report.failure;
}
const checkpoint = async (check, evidence) => {
  report.steps.push({check, evidence});
  await save('report.json', report);
  console.log(check);
};
let browser, context, page;
const f = process.env.FFMPEG || 'ffmpeg';
function ff(args) {
  const out = spawnSync(f, ['-hide_banner', '-nostdin', ...args], {encoding:'utf8',maxBuffer:64*1024*1024});
  if(out.error || out.status !== 0) throw new Error('ffmpeg '+(out.error?.message || out.stderr.slice(-1800)));
  return out;
}
function verifyVideo(base) {
  const file = snapshot(base+'.webm');
  const decoded = ff(['-i',file,'-map','0:v:0','-fps_mode','passthrough','-f','framemd5','-']);
  const rows = decoded.stdout.split('\n').filter(row=>/^\d+,/.test(row)).map(row=>row.split(',').map(x=>x.trim()));
  const dims = /#dimensions 0: (\d+)x(\d+)/.exec(decoded.stdout);
  const time = /#tb 0: (\d+)\/(\d+)/.exec(decoded.stdout);
  const codec = /Video: ([^,]+)/.exec(decoded.stderr)?.[1];
  assert.ok(rows.length>=5,'WebM 解码不足五帧');
  const unique = new Set(rows.map(row=>row.at(-1))).size;
  assert.ok(unique>=3,'WebM 缺少画面变化');
  const [w,h] = dims.slice(1).map(Number);
  assert.equal(w*16,h*9,'WebM 画幅必须为9:16');
  const last = rows.at(-1);
  const durationSeconds = ((Number(last[2])+Number(last[3]))-Number(rows[0][2]))*Number(time[1])/Number(time[2]);
  assert.ok(durationSeconds>1,'录制少于1秒');
  ff(['-y','-loglevel','error','-i',file,'-map','0:v:0','-vf','fps=30,format=yuv420p','-c:v','libx264','-crf','23','-movflags','+faststart',snapshot(base+'.mp4')]);
  return {codec,width:w,height:h,decodedFrames:rows.length,distinctFrameHashes:unique,durationSeconds,first:rows[0].at(-1),last:last.at(-1),preview:base+'.mp4'};
}
const slim = async () => page.evaluate(() => {
  const s=window.demo.state();
  return {tick:s.tick,seed:s.seed,hero:s.hero,ball:s.ball,links:s.links,hand:s.hand,survivor:s.survivor,events:s.events,mode:window.demo.mode()};
});
const atTick = async (value) => page.waitForFunction(n=>window.demo.state().tick>=n,value,{timeout:90000,polling:'raf'});
const onEvent = async (name) => page.waitForFunction(n=>window.demo.state().events.some(x=>x.type===n),name,{timeout:90000,polling:'raf'});
const click = id=>page.locator('#'+id).click();
const stepReset = async () => {
  await click('reset');
  await page.waitForFunction(()=>window.demo.mode()==='manual' && window.demo.state().tick<90 && !window.demo.state().survivor.rescued,null,{timeout:10000});
};
const download = async (id,file) => {
  const promise=page.waitForEvent('download',{timeout:15000});
  await click(id);
  const d=await promise;
  await d.saveAs(snapshot(file));
  assert.equal(await d.failure(),null);
  const bytes=await fs.readFile(snapshot(file));
  assert.ok(bytes.length>0);
  return {file,bytes:bytes.length,sha256:sha(bytes),suggestedName:d.suggestedFilename()};
};
const recording = async (base) => {
  await click('record');
  await page.locator('#download-video:enabled').waitFor();
  const video=await download('download-video',base+'.webm');
  const log=await download('download-log',base+'-inputs.json');
  const input=JSON.parse(await fs.readFile(snapshot(log.file),'utf8'));
  assert.ok(Array.isArray(input.inputs) && input.inputs.length>0,'真实日志缺少输入');
  assert.equal(input.recording.source,base,'录制起点的输入通道不符');
  assert.ok(input.recording.endTick>input.recording.startTick);
  return {video,log,input};
};
async function watchFrames() {
  // Read the frame and positions after a render. Stored PNGs are browser canvas captures.
  await page.evaluate(()=>{
    window.qaFrames={};window.qaPaths=[];window.qaWatch=true;
    const canvas=document.querySelector('#game');
    let lastTick=-1;
    const next=()=>{
      if(!window.qaWatch) return;
      const s=window.demo.state();
      if(s.tick!==lastTick) {
        lastTick=s.tick;
        const dx=s.ball.x-s.hand.x,dz=s.ball.z-s.hand.z;
        window.qaPaths.push({tick:s.tick,hero:s.hero,hand:s.hand,ball:s.ball,horizontal:Math.hypot(dx,dz),drop:s.hand.y-s.ball.y});
        const events=s.events.filter(e=>['wall','furniture','rescue'].includes(e.type));
        for(const name of ['wall','furniture','rescue']) {
          const e=events.find(e=>e.type===name);
          const age=e ? s.tick-e.tick : -1;
          const delay=name==='rescue'?14:3;
          if(e && age>=delay && !window.qaFrames[name]) window.qaFrames[name]={tick:s.tick,event:e,png:canvas.toDataURL('image/png')};
        }
      }
      requestAnimationFrame(next);
    };
    requestAnimationFrame(next);
  });
}
async function saveFrames() {
  const frames=await page.evaluate(()=>{window.qaWatch=false;return window.qaFrames;});
  const list=[];
  for(const name of ['wall','furniture','rescue']) {
    assert.ok(frames[name],name+' 截图未捕获');
    const {png,...state}=frames[name];
    const bin=Buffer.from(png.split(',')[1],'base64');
    assert.ok(bin.length>2000,name+' 截图过小');
    await fs.writeFile(snapshot(name+'.png'),bin);
    list.push({file:name+'.png',bytes:bin.length,...state});
  }
  return list;
}
const horizontal=(s)=>Math.hypot(s.ball.x-s.hand.x,s.ball.z-s.hand.z);
const waitRescue=async()=>{await onEvent('rescue');const s=await slim();await atTick(s.tick+40);};
function major(events) {
  return events.filter(e=>['wall','furniture','rescue'].includes(e.type));
}
function diffEvents(original,replay) {
  const a=major(original),b=major(replay);
  const key=e=>String(e.id ?? e.target ?? e.targetId ?? e.entity ?? '');
  const countMatch=a.length===b.length;
  const identitiesMatch=countMatch&&a.every((e,i)=>e.type===b[i].type && key(e)===key(b[i]));
  let maxTickDrift=null;
  if(identitiesMatch) maxTickDrift=Math.max(0,...a.map((e,i)=>Math.abs(e.tick-b[i].tick)));
  return {countMatch,identitiesMatch,maxTickDrift,sameFullEventObjects:JSON.stringify(a)===JSON.stringify(b),original:a,replay:b};
}
try {
  let exe=process.env.BROWSER_EXE;
  const engine=process.env.QA_ENGINE==='firefox'?firefox:chromium;
  if(process.env.QA_CDP) {
    const u=new URL(process.env.QA_CDP);
    assert.ok(['127.0.0.1','localhost','[::1]'].includes(u.hostname));
    browser=await chromium.connectOverCDP(u.href);
  } else {
    if(!exe && process.platform==='darwin' && engine===chromium) exe='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
    const softwareFlags=['--single-process','--no-zygote','--in-process-gpu','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader','--disable-gpu','--disable-gpu-compositing','--disable-gpu-rasterization','--enable-webgl','--ignore-gpu-blocklist'];
    const args=engine===chromium?(process.env.QA_SOFTWARE==='1'?softwareFlags:['--enable-unsafe-swiftshader']):[];
    report.launch={engine:engine.name(),executable:exe||'Playwright',args};
    browser=await engine.launch({executablePath:exe,headless:true,args,timeout:30000});
  }
  context=await browser.newContext({acceptDownloads:true,viewport:{width:1250,height:880},deviceScaleFactor:1});
  page=await context.newPage();
  page.on('pageerror',err=>report.errors.push(err.message));
  page.on('request',r=>{const u=new URL(r.url());if(/^https?:$/.test(u.protocol)&&!['127.0.0.1','localhost','[::1]'].includes(u.hostname))report.network.push(u.origin)});
  const url=new URL(process.env.QA_URL || pathToFileURL(target).href);
  assert.ok(url.protocol==='file:'||(['http:','https:'].includes(url.protocol)&&['127.0.0.1','localhost','[::1]'].includes(url.hostname)));
  if (!touchOnly) {
  await page.goto(url.href,{waitUntil:'load'});
  await page.waitForFunction(()=>window.demo?.state()?.tick>=3,null,{timeout:45000});
  const environment=await page.evaluate(()=>{
    const c=document.querySelector('#game');const gl=c.getContext('webgl2');
    const ext=gl?.getExtension('WEBGL_debug_renderer_info');
    return {ua:navigator.userAgent,href:location.href,glRenderer:ext?gl.getParameter(ext.UNMASKED_RENDERER_WEBGL):null,webgl:gl?.getParameter(gl.VERSION),canvas:[c.width,c.height],captureStream:typeof c.captureStream,mediaRecorder:typeof MediaRecorder};
  });
  report.browser={version:await browser.version(),...environment};
  await page.screenshot({path:snapshot('hud.png')});
  await checkpoint((url.protocol==='file:'?'磁盘直接打开':'本地 HTTP 打开')+'、HUD 与真实 WebGL 运行',report.browser);
  await click('clean');
  const clean=await page.evaluate(()=>{
    const rect=document.querySelector('#game').getBoundingClientRect();
    const hidden=e=>{for(;e;e=e.parentElement){const style=getComputedStyle(e);if(style.display==='none'||style.visibility==='hidden'||Number(style.opacity)===0)return true}return false};
    return {w:rect.width,h:rect.height,hudHidden:hidden(document.querySelector('#hud')),toolsHidden:hidden(document.querySelector('.controls'))};
  });
  assert.ok(clean.hudHidden && clean.toolsHidden,'清洁界面仍显示 HUD 或控制台');
  assert.ok(Math.abs(clean.w/clean.h-9/16)<0.002,'清洁视图比例错误');
  await page.locator('#game').screenshot({path:snapshot('clean.png')});
  await page.keyboard.press('c');
  await checkpoint('清洁视图无 HUD，以 C 返回',clean);

  await stepReset();await atTick(240);
  const idle=await slim();
  assert.equal(major(idle.events).length,0);
  assert.ok(idle.hand.y>idle.ball.y+0.2);
  await page.locator('#game').screenshot({path:snapshot('idle.png')});

  await stepReset();await page.keyboard.down('w');await atTick(230);await page.keyboard.up('w');
  const walkOnly=await slim();
  assert.ok(walkOnly.hero.z<idle.hero.z-0.5 && walkOnly.hero.z>0,'未破墙时应止步在墙外');
  assert.equal(major(walkOnly.events).length,0,'受控直走对照产生了破坏');
  await stepReset();
  await click('record');
  await watchFrames();
  await page.keyboard.down('Space');
  let start=await slim();
  await atTick(start.tick+48);
  const swing=await slim();
  await page.locator('#game').screenshot({path:snapshot('swing.png')});
  await page.keyboard.down('w');
  await waitRescue();
  await page.keyboard.up('w');await page.keyboard.up('Space');
  const manual=await recording('manual');
  const m=await slim();
  assert.ok(m.survivor.rescued);
  const frames=await saveFrames();
  const paths=await page.evaluate(()=>window.qaPaths);
  const maxRadius=Math.max(...paths.filter(p=>p.tick<=swing.tick).map(p=>p.horizontal));
  assert.ok(maxRadius>horizontal(idle)+0.2,'甩动时水平半径变化不足');
  for(const e of m.events.filter(e=>['wall','furniture'].includes(e.type))) {
    assert.ok(e.speed+0.0001>=e.minSpeed && e.impulse+0.0001>=e.threshold,'破碎事件低于冲击阈值');
  }
  const causal={idle,noInputTicks:idle.tick,walkOnly,spin:swing,maxSpinRadius:maxRadius,idleRadius:horizontal(idle),manualEvents:major(m.events),swingSamples:paths.filter(p=>p.tick<=swing.tick)};
  await save('input-causality.json',causal);
  await checkpoint('空闲对照、甩动轨迹、键盘手动破墙碎柜并救援',{eventFrames:frames,inputs:manual.log,video:manual.video,causality:'input-causality.json'});
  report.videos.manual={...manual.video,...verifyVideo('manual')};
  await checkpoint('手动 WebM 全帧解码与 H.264 预览',report.videos.manual);

  await stepReset();const reset=await slim();
  assert.equal(reset.seed,idle.seed);assert.equal(major(reset.events).length,0);
  await click('auto');await click('record');await waitRescue();
  const auto=await recording('auto');
  const a=await slim();
  assert.ok(a.survivor.rescued);
  await checkpoint('同种子重置、脚本自主通关并下载对应日志',{seed:reset.seed,events:major(a.events),log:auto.log,video:auto.video});
  report.videos.auto={...auto.video,...verifyVideo('auto')};
  await checkpoint('自动 WebM 全帧解码与 H.264 预览',report.videos.auto);

  const original=await page.evaluate(()=>window.demo.log());
  await click('replay');
  await page.waitForFunction(()=>window.demo.mode()==='replay',null,{timeout:4000});
  await onEvent('rescue');
  const replay=await slim();
  const drift=diffEvents(original.events,replay.events);
  drift.boundary='同一便携 HTML、相同种子、同一台机器及浏览器，比较所有破坏与救援事件的顺序、对象及发生 tick。对下载日志另从新页面载入，核对结束 tick 与英雄、铁球、幸存者的空间位置。渲染帧与下载时刻未锁定。跨平台、不同构建均未验证。';
  assert.ok(drift.identitiesMatch && drift.maxTickDrift<=1);
  drift.downloadedLogs={};
  for(const [base,input] of [['manual',manual.input],['auto',auto.input]]) {
    await page.reload({waitUntil:'load'});
    await page.waitForFunction(()=>window.demo?.state()?.tick>1);
    await page.locator('#file-log').setInputFiles(snapshot(base+'-inputs.json'));
    await page.waitForFunction(()=>window.demo.finished(),null,{timeout:90000,polling:'raf'});
    const end=await page.evaluate(()=>window.demo.log());
    const detail=diffEvents(input.events,end.events);
    const posError={};
    for(const label of ['hero','ball','survivor']) {
      posError[label]=Math.hypot(...['x','y','z'].map(k=>end.final[label][k]-input.final[label][k]));
    }
    assert.ok(end.ticks===input.ticks && end.seed===input.seed && detail.identitiesMatch && detail.maxTickDrift===0);
    assert.ok(Object.values(posError).every(n=>n<1e-5));
    drift.downloadedLogs[base]={source:base+'-inputs.json',ticks:end.ticks,seed:end.seed,events:detail.original.length,maxTickDrift:detail.maxTickDrift,sameFullEventObjects:detail.sameFullEventObjects,finalPositionError:posError};
  }
  await save('replay-drift.json',drift);
  await checkpoint('当前局回放与两份下载日志重载；同 tick 位移与事件漂移',{file:'replay-drift.json',count:drift.original.length,maxTickDrift:drift.maxTickDrift,downloads:drift.downloadedLogs});

  await stepReset();await click('auto');await atTick(45);
  const before=await slim();
  await page.keyboard.down('d');await atTick(before.tick+27);await page.keyboard.up('d');
  const after=await slim();
  const takeoverLog=await page.evaluate(()=>window.demo.log());
  assert.equal(before.mode,'auto');assert.equal(after.mode,'manual');
  assert.equal(before.seed,after.seed);assert.ok(after.tick>before.tick);
  assert.ok(after.hero.x>before.hero.x+0.05,'向右接管未导致英雄横移');
  await save('takeover.json',{before,after,inputs:takeoverLog.inputs});
  await checkpoint('脚本中途由键盘无重置接管',{beforeTick:before.tick,afterTick:after.tick,deltaX:after.hero.x-before.hero.x,file:'takeover.json'});

  }
  if (engine===chromium) {
    const desktop=page;
    page=await context.newPage();
    await desktop.close();
    page.on('pageerror',err=>report.errors.push(err.message));
    page.on('request',r=>{const u=new URL(r.url());if(/^https?:$/.test(u.protocol)&&!['127.0.0.1','localhost','[::1]'].includes(u.hostname))report.network.push(u.origin)});
    await page.setViewportSize({width:390,height:844});
    const touchSession=await context.newCDPSession(page);
    await touchSession.send('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
    await touchSession.send('Emulation.setTouchEmulationEnabled',{enabled:true,maxTouchPoints:3});
    await page.goto(url.href,{waitUntil:'load'});
    await page.waitForFunction(()=>window.demo?.state()?.tick>1);
    const newPageStart=await slim();
    await page.locator('#stage').scrollIntoViewIfNeeded();
    await page.locator('#touch-swing:visible').waitFor({timeout:5000});
    const field=await page.locator('#stage').boundingBox();
    const key=await page.locator('#touch-swing').boundingBox();
    const finger={x:field.x+field.width*0.34,y:field.y+field.height*0.61,id:1};
    const attack={x:key.x+key.width/2,y:key.y+key.height/2,id:2};
    await touchSession.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[finger]});
    await touchSession.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[finger,attack]});
    const guide=[];
    const deadline=Date.now()+22000;
    while(Date.now()<deadline) {
      const current=await slim();
      if(current.survivor.rescued) break;
      const cabinetBroken=current.events.some(e=>e.type==='furniture');
      const destination=cabinetBroken?current.survivor:{x:-0.15,z:-2.5};
      const dx=destination.x-current.hero.x,dz=destination.z-current.hero.z,d=Math.hypot(dx,dz)||1;
      const pos={...finger,x:finger.x+dx/d*68,y:finger.y+dz/d*68};
      await touchSession.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[pos,attack]});
      guide.push({tick:current.tick,hero:current.hero,target:{x:destination.x,z:destination.z}});
      await atTick(current.tick+18);
    }
    assert.ok((await slim()).survivor.rescued,'触摸操作在22秒内未获救');
    const atRescue=await slim();await atTick(atRescue.tick+24);
    await touchSession.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
    const result=await slim();
    assert.ok(result.survivor.rescued);
    await page.screenshot({path:snapshot('touch.png')});
    await save('touch-inputs.json',await page.evaluate(()=>window.demo.log()));
    await checkpoint('390×844 触屏模拟中双指移动和甩球完成救援',{file:'touch-inputs.json',screenshot:'touch.png',events:major(result.events).length,realDevice:false,method:'从全新手机视口标签页打开原包，CDP 发送双指触摸，一指按住甩球，另一指根据当前目标位置调整方向。',start:newPageStart.tick,end:result.tick,guide});
    await touchSession.detach();
  }
  assert.equal(report.errors.length,0);assert.equal(report.network.length,0);
  report.result='PASS';
} catch(e) {
  report.result='PARTIAL';
  report.failure=e.stack??String(e);
  if(page) try{report.failureState=await slim();report.failureInputs=await page.evaluate(()=>window.demo.log().inputs);}catch{}
  console.error(report.failure);
  process.exitCode=1;
} finally {
  report.finishedAt=new Date().toISOString();
  await save('report.json',report);
  if(context) await context.close().catch(()=>{});
  if(browser && !process.env.QA_CDP) await browser.close().catch(()=>{});
}
