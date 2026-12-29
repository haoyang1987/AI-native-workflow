// Each entry applies before advancing from 'tick' to 'tick + 1'.
// Saving only transitions keeps long idle periods small. Input values stay unrounded.
export const neutral = Object.freeze({ x: 0, z: 0, swing: false });

export class InputJournal {
  constructor(seed, build) {
    this.seed = seed;
    this.build = build;
    this.inputs = [];
  }
  append(tick, cmd, source) {
    const last = this.inputs.at(-1);
    if (!last || source !== last.source || cmd.x !== last.x || cmd.z !== last.z || cmd.swing !== last.swing) {
      this.inputs.push({tick, x: cmd.x, z: cmd.z, swing: cmd.swing, source});
    }
  }
  export(state) {
    return {
      format: 'rift-rescue/input-v1', build: this.build, seed: this.seed, hz: 60,
      ticks: state.tick, inputs: this.inputs.map(v => ({...v})),
      events: state.events.map(v => ({...v})),
      final: {hero:{...state.hero},ball:{...state.ball},refugees:state.refugees.map(r=>({...r})),
        rescued:state.rescued,ballTier:state.ballTier,shedTier:state.shedTier,coins:state.coins,bricks:state.bricks,
        resources:state.resources.map(({id,owner})=>({id,owner}))}
    };
  }
}

export class ReplayPlayer {
  constructor(log) { this.log = log; this.index = 0; }
  sample(state) {
    const commands = this.log.inputs;
    while (this.index + 1 < commands.length && commands[this.index + 1].tick <= state.tick) this.index++;
    const active = commands[this.index];
    return active && active.tick <= state.tick ? active : neutral;
  }
}

export function validateLog(data, build) {
  if (!data || data.format !== 'rift-rescue/input-v1' || data.build !== build || data.hz !== 60)
    throw Error('请选择由这个构建导出的 006 操作日志');
  if (!Number.isSafeInteger(data.seed) || data.seed < 0 || data.seed > 0xffffffff ||
      !Number.isSafeInteger(data.ticks) || data.ticks <= 0 || !Array.isArray(data.inputs) || !data.inputs.length)
    throw Error('日志缺少有效的种子、时长或操作');
  let lastTick = -1;
  for (const entry of data.inputs) {
    if (!entry || !Number.isSafeInteger(entry.tick) || entry.tick <= lastTick || entry.tick >= data.ticks ||
        ![entry.x,entry.z].every(v => Number.isFinite(v) && Math.abs(v) <= 1) || typeof entry.swing !== 'boolean')
      throw Error('日志中的操作时间或方向无效');
    lastTick = entry.tick;
  }
  return data;
}

export class ManualControls {
  constructor(stage, swingButton, onUse) {
    this.keys = new Set();
    this.drag = null;
    this.swingPointer = null;
    this.dx = this.dz = 0;
    this.onUse = onUse;
    this.stick = document.querySelector('#joystick i');
    this.swingButton = swingButton;
    const accepted = new Set(['KeyW','KeyA','KeyS','KeyD','ArrowUp','ArrowLeft','ArrowDown','ArrowRight','Space']);
    window.addEventListener('keydown', e => {
      if (!accepted.has(e.code) || e.ctrlKey || e.metaKey || e.altKey || e.target.matches('input,textarea,select,summary')) return;
      // A focused UI button still accepts Space as its native activation key.
      if (e.code === 'Space' && e.target.matches('button') && e.target !== swingButton) return;
      e.preventDefault();
      onUse();
      this.keys.add(e.code);
    });
    window.addEventListener('keyup', e => { this.keys.delete(e.code); });
    window.addEventListener('blur', () => this.clear());
    document.addEventListener('visibilitychange', () => { if (document.hidden) this.clear(); });
    stage.addEventListener('pointerdown', e => {
      if (e.target.closest('button') || e.button !== 0 || this.drag) return;
      e.preventDefault(); onUse(); stage.focus({preventScroll:true});
      this.drag = {id:e.pointerId, x:e.clientX, y:e.clientY};
      stage.setPointerCapture(e.pointerId);
    });
    stage.addEventListener('pointermove', e => {
      if (this.drag?.id !== e.pointerId) return;
      const x = (e.clientX - this.drag.x) / 35, z = (e.clientY - this.drag.y) / 35;
      const scale = Math.max(1, Math.hypot(x,z));
      this.dx = x / scale; this.dz = z / scale;
      this.stick.style.transform = 'translate(' + this.dx*13 + 'px,' + this.dz*13 + 'px)';
    });
    const end = e => {
      if (this.drag?.id === e.pointerId) {
        this.drag = null; this.dx = this.dz = 0; this.stick.style.transform = '';
      }
    };
    for (const name of ['pointerup','pointercancel','lostpointercapture']) stage.addEventListener(name, end);
    swingButton.addEventListener('pointerdown', e => {
      if (this.swingPointer !== null) return;
      e.preventDefault(); e.stopPropagation(); onUse();
      this.swingPointer = e.pointerId; swingButton.setPointerCapture(e.pointerId); swingButton.classList.add('held');
    });
    for (const name of ['pointerup','pointercancel','lostpointercapture']) swingButton.addEventListener(name,e => {
      if (e.pointerId === this.swingPointer) { this.swingPointer = null; swingButton.classList.remove('held'); }
    });
  }
  clear() {
    this.keys.clear(); this.drag = null; this.swingPointer = null;
    this.dx = this.dz = 0; this.stick.style.transform = ''; this.swingButton.classList.remove('held');
  }
  sample() {
    const key = (...codes) => Number(codes.some(c => this.keys.has(c)));
    const x = this.dx + key('ArrowRight','KeyD') - key('ArrowLeft','KeyA');
    const z = this.dz + key('ArrowDown','KeyS') - key('ArrowUp','KeyW');
    const scale = Math.max(1,Math.hypot(x,z));
    return {x:x/scale,z:z/scale,swing:this.keys.has('Space') || this.swingPointer !== null};
  }
}
