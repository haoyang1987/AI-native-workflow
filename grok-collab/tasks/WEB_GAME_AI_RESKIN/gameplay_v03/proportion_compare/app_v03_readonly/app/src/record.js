function buttonPanel(ctx, x, y, width, text) {
  ctx.fillStyle = 'rgba(14,25,19,0.84)';
  ctx.fillRect(x, y, width, 31);
  ctx.fillStyle = '#e8efdf'; ctx.font = '600 17px system-ui,sans-serif';
  ctx.fillText(text, x + 9, y + 22);
}

export function saveBlob(blob, filename) {
  const url = URL.createObjectURL(blob), a = document.createElement('a');
  a.href = url; a.download = filename; document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url),60000);
}

export class Recorder {
  constructor(canvas, update) {
    this.canvas = canvas;
    this.update = update;
    this.active = false;
    this.stopping = false;
    this.latest = null;
    const types = ['video/webm;codecs=vp8','video/webm;codecs=vp9','video/webm'];
    this.codec = window.MediaRecorder && canvas.captureStream && types.find(t => MediaRecorder.isTypeSupported(t));
  }
  start(state, source, includeHud) {
    if (this.active || this.stopping) return;
    if (!this.codec) throw Error('当前浏览器未提供 WebM 录制');
    const output = includeHud ? document.createElement('canvas') : this.canvas;
    if (includeHud) { output.width = 540; output.height = 960; }
    // A clean take streams the WebGL back buffer directly; HUD takes need compositing.
    const ctx = includeHud ? output.getContext('2d', {alpha:false}) : null;
    const stream = output.captureStream(30);
    let media;
    try { media = new MediaRecorder(stream, {mimeType:this.codec, videoBitsPerSecond:4000000}); }
    catch (err) { stream.getTracks().forEach(t => t.stop()); throw err; }
    this.ctx = ctx; this.stream = stream; this.media = media;
    this.meta = {source,startTick:state.tick,endTick:null,width:540,height:960,targetFps:30,
      hudRequested:includeHud, mimeType:media.mimeType, changes:[],
      sourceChanges:[{tick:state.tick,source}]};
    this.wallStart = performance.now();
    const chunks = [];
    media.ondataavailable = e => { if (e.data.size) chunks.push(e.data); };
    media.onstop = () => {
      stream.getTracks().forEach(t => t.stop());
      const blob = new Blob(chunks, {type:media.mimeType});
      this.active = this.stopping = false;
      this.ctx = this.media = this.stream = null;
      if (this.pendingLog && blob.size && !this.mediaError) {
        this.latest = {blob, log:this.pendingLog, filename:'006_v0.3_' + this.meta.source + '_' + this.meta.startTick + '-' + this.meta.endTick};
        this.update('saved');
      } else { this.update('error'); }
      this.pendingLog = null;
    };
    media.onerror = () => { this.mediaError = true; this.update('error'); };
    this.mediaError = false;
    this.active = true;
    try { this.paint(state, document.body.classList.contains('clean')); media.start(250); }
    catch (err) {
      this.active = false; this.ctx = this.media = this.stream = null;
      stream.getTracks().forEach(t => t.stop()); throw err;
    }
    this.update('started');
  }
  noteSource(source,tick) {
    if (!this.active || this.stopping || this.meta.sourceChanges.at(-1).source === source) return;
    this.meta.sourceChanges.push({tick,source});
  }
  paint(state, clean) {
    if (!this.active || this.stopping) return;
    const hud = this.meta.hudRequested && !clean;
    if (this.meta.changes.at(-1)?.hud !== hud) this.meta.changes.push({tick:state.tick,hud});
    const ctx = this.ctx;
    if (!ctx) return;
    ctx.drawImage(this.canvas,0,0,540,960);
    if (hud) {
      buttonPanel(ctx,16,16,261,'币 '+state.coins+'   砖 '+state.bricks+'/'+state.capacity+'   铁球 '+(state.ballTier+1)+' 级');
      buttonPanel(ctx,424,16,101,'获救 '+state.rescued+'/3');
      if(state.pad.kind)buttonPanel(ctx,16,913,260,state.pad.message || '停留确认交付');
    }
  }
  stop(log) {
    if (!this.active || this.stopping) return;
    this.stopping = true;
    this.meta.endTick = log.ticks;
    this.meta.source = [...new Set(this.meta.sourceChanges.map(e => e.source))].join('-');
    this.meta.elapsedMs = Math.round(performance.now()-this.wallStart);
    this.pendingLog = {...log,recording:{...this.meta}};
    this.media.stop(); this.update('stopping');
  }
}
