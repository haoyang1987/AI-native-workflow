export const FIXED_DT = 1 / 60;
export type Mode = 'manual' | 'autoplay' | 'replay';
export interface InputFrame { moveX: number; moveZ: number; confirm: boolean }
export const idle = (): InputFrame => ({ moveX: 0, moveZ: 0, confirm: false });
export type EventType = 'wall_broken' | 'furniture_broken' | 'skeleton_killed' | 'coin_collected' | 'brick_collected' | 'pad_preview_enter' | 'pad_walkby_no_spend' | 'ball_upgraded' | 'shed_upgraded' | 'refugee_following' | 'refugee_rescued' | 'victory';
export interface GameEvent { type: EventType; tick: number; [key: string]: unknown }
export interface Edit { tick: number; target: 'ball' | 'shed'; level: number }
type Run = [count: number, x: number, z: number, confirm: 0 | 1];
export interface RunLog { version: 1; hz: 60; seed: number; ticks: number; frames: Run[]; events: GameEvent[]; edits: Edit[] }
export type Emit = (type: EventType, details?: Record<string, unknown>) => void;
function axis(v: number) { return Number.isFinite(v) ? Math.round(100 * Math.max(-1, Math.min(1, v))) / 100 : 0; }
export function cleanFrame(f: InputFrame): InputFrame { return { moveX: axis(f.moveX), moveZ: axis(f.moveZ), confirm: f.confirm === true }; }
export class InputLog {
  readonly seed: number;
  ticks = 0;
  private frames: Run[] = [];
  private events: GameEvent[] = [];
  private edits: Edit[] = [];
  constructor(seed: number) { this.seed = seed; }
  record(raw: InputFrame) {
    const f = cleanFrame(raw), bit = f.confirm ? 1 : 0, last = this.frames[this.frames.length - 1];
    if (last && last[1] === f.moveX && last[2] === f.moveZ && last[3] === bit) last[0]++;
    else this.frames.push([1, f.moveX, f.moveZ, bit]);
    this.ticks++;
    return f;
  }
  event: Emit = (type, details = {}) => { this.events.push({ ...details, type, tick: this.ticks }); };
  edit(target: Edit['target'], level: number) { this.edits.push({ tick: this.ticks, target, level }); }
  export(): RunLog { return structuredClone({ version: 1, hz: 60, seed: this.seed, ticks: this.ticks, frames: this.frames, events: this.events, edits: this.edits }); }
}
export class ReplayCursor {
  readonly log: RunLog;
  private index = 0;
  private offset = 0;
  private tick = 0;
  private editIndex = 0;
  constructor(source: RunLog | string) {
    const l: RunLog = typeof source === 'string' ? JSON.parse(source) : structuredClone(source);
    if (!l || l.version !== 1 || l.hz !== 60 || !Number.isSafeInteger(l.seed) || !Number.isSafeInteger(l.ticks) || !Array.isArray(l.frames) || !Array.isArray(l.edits)) throw Error('操作日志格式无效');
    let count = 0;
    for (const r of l.frames) {
      if (!Array.isArray(r) || r.length !== 4 || !Number.isSafeInteger(r[0]) || r[0] < 1 || !Number.isFinite(r[1]) || Math.abs(r[1]) > 1 || !Number.isFinite(r[2]) || Math.abs(r[2]) > 1 || (r[3] !== 0 && r[3] !== 1)) throw Error('操作帧无效');
      count += r[0];
    }
    if (count !== l.ticks) throw Error('操作帧数不匹配');
    let previous = 0;
    for (const e of l.edits) {
      if (!e || !Number.isSafeInteger(e.tick) || e.tick < previous || e.tick > count || (e.target !== 'ball' && e.target !== 'shed') || ![0, 1, 2].includes(e.level)) throw Error('日志中的等级变更无效');
      previous = e.tick;
    }
    this.log = l;
  }
  edits() {
    const out: Edit[] = [];
    while (this.log.edits[this.editIndex]?.tick === this.tick) out.push(this.log.edits[this.editIndex++]!);
    return out;
  }
  next(): InputFrame | null {
    const r = this.log.frames[this.index];
    if (!r) return null;
    this.tick++;
    if (++this.offset === r[0]) { this.offset = 0; this.index++; }
    return { moveX: r[1], moveZ: r[2], confirm: r[3] === 1 };
  }
}
