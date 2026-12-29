import { createSimulation, DT } from './sim.js';
import { AutoBot } from './bot.js';
import { createArt } from './art.js';
import { ManualControls, InputJournal, ReplayPlayer, validateLog } from './input.js';
import { Recorder, saveBlob } from './record.js';

const $ = id => document.getElementById(id);
const BUILD = __BUILD_ID__, DEFAULT_SEED = 606;
const labels = {manual:'手动操作',auto:'自动操作',replay:'输入回放'};
const time = tick => {
  const seconds = Math.floor(tick / 60);
  return String(Math.floor(seconds / 60)).padStart(2,'0') + ':' + String(seconds % 60).padStart(2,'0');
};
let sim, art, recorder, manual, journal, replayPlayer, bot, replaySaved, replayFinished;
let mode = 'manual', clean = false, busy = false, snapshot, lastUiKey, lastSecond = -1;
let accumulator = 0, previous = 0, toastTimer = 0;
const feedEvents = [];
function toast(message) {
  $('toast').textContent = message;
  $('toast').classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => $('toast').classList.remove('show'), 2400);
}
function feed(tick, message) {
  feedEvents.push([tick,message]);
  if (feedEvents.length > 5) feedEvents.shift();
  $('feed').replaceChildren(...feedEvents.slice().reverse().map(([t,msg]) => {
    const li = document.createElement('li'), stamp = document.createElement('time');
    stamp.textContent = time(t); li.append(stamp,document.createTextNode(msg)); return li;
  }));
}
function log() { return journal.export(snapshot); }
function downloadLog(data, name) {
  saveBlob(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}),name + '.json');
}
function setMode(next) {
  if (!sim || busy || mode === next && !replayFinished) return;
  const was = mode;
  if (next === 'auto') bot = new AutoBot();
  mode = next; replayFinished = false;
  recorder?.noteSource(next,snapshot.tick);
  if (next !== 'manual' || was !== 'manual') manual.clear();
  if (next === 'manual' && was !== 'manual') feed(snapshot.tick,'玩家接管');
  if (next === 'auto') feed(snapshot.tick,'自动操作已接入');
  updateUI(true);
}
function updateUI(force=false) {
  const s = snapshot;
  const goals = [s.wallCount > 0,s.cabinetBroken,s.survivor.rescued];
  const key = [mode,...goals,replayFinished].join();
  if (force || key !== lastUiKey) {
    lastUiKey = key;
    $('source-label').textContent = replayFinished ? '回放完成' : labels[mode];
    $('auto').setAttribute('aria-pressed',String(mode === 'auto'));
    $('manual').setAttribute('aria-pressed',String(mode === 'manual'));
    $('progress').textContent = goals.filter(Boolean).length + ' / 3';
    $('rescued').textContent = s.survivor.rescued ? '1/1' : '0/1';
    $('mission-text').textContent = goals[2] ? '救援完成' : goals[1] ? '接应幸存者' : goals[0] ? '击碎木柜' : '突破外墙';
    document.querySelectorAll('.objectives li').forEach((li,i) => {
      li.classList.toggle('done',goals[i]); li.classList.toggle('active',i === goals.indexOf(false));
      li.querySelector('.step').textContent = goals[i] ? '✓' : '0' + (i+1);
    });
    document.querySelectorAll('.mini-bars i').forEach((el,i) => el.classList.toggle('done',goals[i]));
  }
  const second = Math.floor(s.tick/60);
  if (force || second !== lastSecond) {
    $('game-time').textContent = time(s.tick);
    lastSecond = second;
  }
}
function updateRecorder(status) {
  const locked = recorder.active || recorder.stopping;
  $('reset').disabled = $('replay').disabled = $('open-log').disabled = locked;
  $('record-hud').disabled = locked;
  $('download-video').disabled = locked || !recorder.latest;
  $('download-log').disabled = locked;
  $('record').classList.toggle('recording',locked);
  $('record').disabled = recorder.stopping || !recorder.codec;
  $('record').querySelector('span').textContent = recorder.stopping ? '正在封装…' : locked ? '停止录制' : '开始录制';
  const notes = {started:'正在录制。再次点击或按 V 结束。',stopping:'正在封装本次录制…',saved:'视频和配套操作日志已可下载。',error:'此次录制未成功，请重新录制。'};
  if (notes[status]) $('record-note').textContent = notes[status];
  if (!recorder.codec) $('record-note').textContent = '此浏览器未提供 WebM 录制，请使用桌面 Chrome。';
  if (status === 'saved') toast('录制完成，可下载视频和日志');
}
async function reset(seed=DEFAULT_SEED, next='manual', sourceLog=null) {
  if (busy || recorder?.active || recorder?.stopping) return;
  busy = true;
  try {
    const newSim = await createSimulation(seed);
    sim?.dispose(); sim = newSim; snapshot = sim.getState();
    journal = new InputJournal(seed,BUILD);
    mode = next; replayFinished = false; manual?.clear();
    replayPlayer = next === 'replay' ? new ReplayPlayer(sourceLog) : null;
    if (next === 'auto') bot = new AutoBot();
    if (next === 'manual') replaySaved = null;
    accumulator = 0; previous = 0; feedEvents.length = 0;
    feed(0,next === 'replay' ? '开始回放本局输入' : '已进入骷髅街区');
    updateUI(true);
    art.render(snapshot);
  } finally { busy = false; }
}
async function startReplay(data=null) {
  if (!sim || busy || recorder.active || recorder.stopping) return;
  const original = data || (mode === 'replay' && replaySaved ? replaySaved : log());
  if (!original.ticks) { toast('先移动或等待片刻再回放'); return; }
  replaySaved = validateLog(original, BUILD);
  await reset(replaySaved.seed,'replay',replaySaved);
}
function step() {
  if (mode === 'replay' && snapshot.tick >= replayPlayer.log.ticks) {
    if (!replayFinished) {
      replayFinished = true; feed(snapshot.tick,'输入回放结束'); updateUI(true);
    }
    return;
  }
  const cmd = mode === 'auto' ? bot.sample(snapshot) : mode === 'replay' ? replayPlayer.sample(snapshot) : manual.sample();
  journal.append(snapshot.tick,cmd,mode === 'replay' ? cmd.source || 'replay' : mode);
  sim.applyInput(cmd);
  sim.step(DT);
  const before = snapshot;
  snapshot = sim.getState();
  if (!before.wallCount && snapshot.wallCount) feed(snapshot.tick,'外墙已破开');
  if (!before.cabinetBroken && snapshot.cabinetBroken) feed(snapshot.tick,'木柜已击碎');
  if (!before.survivor.rescued && snapshot.survivor.rescued) { feed(snapshot.tick,'幸存者已获救'); toast('救援完成 · 1 名幸存者脱困'); }
}
function frame(stamp) {
  if (!busy && sim && !document.hidden) {
    // Ignore long browser suspensions. Every integrated physics step has exactly the same duration.
    accumulator += previous ? Math.min((stamp-previous)/1000,0.20) : 0;
    while (accumulator + 1e-9 >= DT) { step(); accumulator -= DT; }
    art.render(snapshot); recorder.paint(snapshot,clean); updateUI();
  }
  previous = stamp;
  requestAnimationFrame(frame);
}
function setClean(next) {
  clean = next; document.body.classList.toggle('clean',clean);
  $('clean').setAttribute('aria-pressed',String(clean)); $('stage').focus({preventScroll:true});
}
function changeRecording() {
  if (!sim || busy || recorder.stopping) return;
  try {
    if (recorder.active) recorder.stop(log());
    else { art.render(snapshot); recorder.start(snapshot,mode,$('record-hud').checked); }
  } catch (err) { toast(err.message); $('record-note').textContent = err.message; }
}
function onClick(id,action,refocus=true) {
  $(id).addEventListener('click',async () => {
    try { await action(); }
    catch(err) { toast(err.message); }
    if (refocus) $('stage').focus({preventScroll:true});
  });
}
async function boot() {
  art = createArt($('game'));
  manual = new ManualControls($('stage'),$('touch-swing'),() => { if (mode !== 'manual') setMode('manual'); });
  recorder = new Recorder($('game'),updateRecorder);
  await reset();
  onClick('auto',async () => {
    if (snapshot.survivor.rescued && !recorder.active) await reset(snapshot.seed);
    setMode('auto');
  });
  onClick('manual',() => setMode('manual'));
  onClick('reset',() => reset(snapshot.seed));
  onClick('replay',() => startReplay());
  onClick('record',changeRecording);
  onClick('clean',() => setClean(true));
  onClick('escape-clean',() => setClean(false));
  onClick('download-video',() => { const take = recorder.latest; if (take) saveBlob(take.blob,take.filename + '.webm'); });
  onClick('download-log',() => {
    const take = recorder.latest;
    downloadLog(take?.log || log(),take?.filename || '006_v0.1_' + mode + '_input');
  });
  onClick('run-log',() => downloadLog(log(),'006_v0.1_current_input'));
  onClick('open-log',() => $('file-log').click(),false);
  $('file-log').addEventListener('change',async e => {
    try {
      const file = e.target.files[0];
      if (file) { if (file.size > 32*1024*1024) throw Error('日志超过 32 MB'); await startReplay(JSON.parse(await file.text())); }
    } catch(err) { toast(err.message); } finally { e.target.value = ''; }
  });
  window.addEventListener('keydown',e => {
    if (e.repeat || e.metaKey || e.ctrlKey || e.altKey || e.target.matches('textarea,input,select')) return;
    const handlers = {KeyC:() => setClean(!clean),Escape:() => setClean(false),KeyV:changeRecording,
      KeyR:() => $('reset').click(),KeyB:() => $('auto').click()};
    if (handlers[e.code]) { e.preventDefault(); handlers[e.code](); }
  });
  document.addEventListener('visibilitychange', () => { accumulator = 0; previous = 0; });
  updateRecorder('initial');
  $('loader').hidden = true;
  window.demo = Object.freeze({state:() => structuredClone(snapshot),log,mode:() => mode,finished:() => Boolean(replayFinished),build:BUILD});
  requestAnimationFrame(frame);
}
boot().catch(error => { console.error(error); $('loader').querySelector('span').textContent = '启动失败：' + error.message; });
