import type { InputFrame } from './types';

export class Input {
  private readonly held = new Set<string>();
  private readonly events = new AbortController();
  private pending = false;
  private pointer: number | null = null;
  private x = 0;
  private z = 0;

  constructor(private stick: HTMLElement, private knob: HTMLElement, action: HTMLButtonElement) {
    const opts = { signal: this.events.signal };
    const movement = new Set(['KeyW', 'KeyA', 'KeyS', 'KeyD', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight']);
    window.addEventListener('keydown', e => {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      if (movement.has(e.code)) { e.preventDefault(); this.held.add(e.code); }
      if (e.code === 'Space' || e.code === 'KeyE') { e.preventDefault(); if (!e.repeat) this.pending = true; }
    }, opts);
    window.addEventListener('keyup', e => { this.held.delete(e.code); }, opts);
    window.addEventListener('blur', () => this.reset(), opts);
    stick.addEventListener('pointerdown', e => {
      if (this.pointer !== null || e.button !== 0) return;
      this.pointer = e.pointerId; stick.setPointerCapture(e.pointerId); this.drag(e); e.preventDefault();
    }, opts);
    stick.addEventListener('pointermove', e => { if (e.pointerId === this.pointer) this.drag(e); }, opts);
    const release = (e: PointerEvent): void => { if (e.pointerId === this.pointer) this.releaseStick(); };
    stick.addEventListener('pointerup', release, opts); stick.addEventListener('pointercancel', release, opts);
    stick.addEventListener('lostpointercapture', release, opts);
    action.addEventListener('pointerdown', e => { if (e.button === 0) { e.preventDefault(); this.pending = true; } }, opts);
    action.addEventListener('click', e => { if (e.detail === 0) this.pending = true; }, opts);
  }

  private drag(e: PointerEvent): void {
    const rect = this.stick.getBoundingClientRect();
    const radius = Math.max(1, rect.width * 0.34);
    const x = (e.clientX - rect.left - rect.width / 2) / radius;
    const z = (e.clientY - rect.top - rect.height / 2) / radius;
    const mag = Math.hypot(x, z);
    this.x = mag < 0.09 ? 0 : x / Math.max(1, mag);
    this.z = mag < 0.09 ? 0 : z / Math.max(1, mag);
    this.knob.style.transform = `translate(${this.x * radius}px, ${this.z * radius}px)`;
  }

  private releaseStick(): void {
    const id = this.pointer; this.pointer = null;
    if (id !== null && this.stick.hasPointerCapture(id)) this.stick.releasePointerCapture(id);
    this.x = this.z = 0; this.knob.style.transform = '';
  }

  sample(): InputFrame {
    const down = (a: string, b: string): number => Number(this.held.has(a) || this.held.has(b));
    const x = this.x + down('KeyD', 'ArrowRight') - down('KeyA', 'ArrowLeft');
    const z = this.z + down('KeyS', 'ArrowDown') - down('KeyW', 'ArrowUp');
    const divisor = Math.max(1, Math.hypot(x, z));
    const confirm = this.pending; this.pending = false;
    return { moveX: x / divisor, moveZ: z / divisor, confirm };
  }

  reset(): void { this.held.clear(); this.pending = false; this.releaseStick(); }
  dispose(): void { this.events.abort(); this.reset(); }
}
