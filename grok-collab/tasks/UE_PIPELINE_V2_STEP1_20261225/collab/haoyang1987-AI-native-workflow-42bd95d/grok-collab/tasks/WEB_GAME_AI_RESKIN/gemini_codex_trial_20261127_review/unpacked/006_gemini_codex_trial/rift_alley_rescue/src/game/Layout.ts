import * as stageOne from '../config';
export interface Point { x: number; z: number }
export interface Rect extends Point { halfX: number; halfZ: number }
export type Kind = 'wall' | 'furniture' | 'skeleton';
export interface Target extends Rect { id: string; kind: Kind; room: number; height: number }
export type Resource = 'brick' | 'coin';
export const BALL_RADII = [0.34, 0.425, 0.51] as const;
export const ROOFS = [3, 3.42, 3.84] as const;
export const CAPS = [8, 12, 16] as const;
export const HERO_HEIGHT = 1.97, CHAIN_LENGTH = 2.16, BALL_MASS = 2.8;
export const BRICKS_PER_WALL = 3, COINS_PER_SKELETON = 6;
export const COIN_PAD = { x: -3.4, z: 5.8, radius: 1.35 };
export const BRICK_PAD = { x: 3.4, z: 5.8, radius: 1.35 };
export const BASE_SAFE_ZONE = { x: 0, z: 9.2, radius: 1.8 };
export const dist = (a: Point, b: Point) => Math.hypot(a.x - b.x, a.z - b.z);
export const clamp = (x: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, x));
export function tier(n: number): 0 | 1 | 2 { if (!Number.isFinite(n)) throw Error('等级必须是有限数字'); return clamp(Math.trunc(n), 0, 2) as 0 | 1 | 2; }
type Row = Record<string, unknown>;
const cfg = stageOne as unknown as Row;
const row = (v: unknown): Row => v && typeof v === 'object' ? v as Row : {};
const list = (v: unknown): unknown[] => Array.isArray(v) ? v : [];
function num(v: unknown, fallback: number) { return typeof v === 'number' && Number.isFinite(v) ? v : fallback; }
function point(v: unknown, fallback: Point): Point {
  const r = row(v), p = r.position ?? r.pos ?? r.center ?? v;
  if (Array.isArray(p)) return { x: num(p[0], fallback.x), z: num(p.length >= 3 ? p[2] : p[1], fallback.z) };
  return { x: num(row(p).x ?? r.centerX, fallback.x), z: num(row(p).z ?? r.centerZ, fallback.z) };
}
const refugeeRows = list(cfg.REFUGEES), roomRows = list(cfg.ROOMS);
export const REFUGEES = [0, 1, 2].map(i => ({ ...point(refugeeRows[i], { x: i % 2 ? -1.9 : 1.9, z: -4 - i * 10 }), id: 'refugee-' + (i + 1), room: i + 1 }));
export const ROOMS = REFUGEES.map((r, i) => ({ ...point(roomRows[i], { x: 0, z: r.z + 0.8 }), room: i + 1 }));
export const START = point(cfg.HERO_START ?? cfg.PLAYER_START, { x: 0, z: 7.8 });
function makeTargets(kind: Kind): Target[] {
  const out: Target[] = [], sources = list(kind === 'wall' ? cfg.WALLS : kind === 'skeleton' ? cfg.SKELETONS : cfg.FURNITURE);
  for (const room of ROOMS) {
    const defaults = kind === 'wall' ? [[-3,0,.45,3.25,2.4],[3,0,.45,3.25,2.4],[-1.55,2.25,2.7,.46,2.4],[1.55,-2.25,2.7,.46,2.4]] : kind === 'skeleton' ? [[-1,.75,.64,.64,1.55],[1,-.75,.64,.64,1.55]] : [[-1.6,-.9,1,.65,.95],[1.8,1.15,.82,.76,.84]];
    if (kind === 'furniture' && room.room === 3) defaults.push([0,-1.55,.7,.7,.8]);
    for (const d of defaults) {
      const i = out.length, r = row(sources[i]), size = row(r.size);
      const p = point(r, { x: room.x + d[0]!, z: room.z + d[1]! });
      const w = num(r.width ?? r.w ?? size.x, d[2]!), depth = num(r.depth ?? r.d ?? size.z, d[3]!);
      const angle = num(r.yaw ?? r.rotationY, 0), c = Math.abs(Math.cos(angle)), s = Math.abs(Math.sin(angle));
      out.push({ ...p, id: kind + '-' + (i + 1), kind, room: room.room, halfX: Math.max(.15, (c*w+s*depth)/2), halfZ: Math.max(.15, (s*w+c*depth)/2), height: kind === 'wall' ? 2.4 : Math.max(.4, num(r.height ?? r.h, d[4]!)) });
    }
  }
  return out;
}
export const TARGETS = [...makeTargets('wall'), ...makeTargets('furniture'), ...makeTargets('skeleton')];
export const BOUNDS = { left: Math.min(-6.5, ...TARGETS.map(p => p.x-p.halfX-2)), right: Math.max(6.5, ...TARGETS.map(p => p.x+p.halfX+2)), north: Math.min(...TARGETS.map(p => p.z-p.halfZ), ...REFUGEES.map(p => p.z))-4, south: Math.max(14, START.z+3) };
export function area(p: Point) { if (p.z > (ROOMS[0]!.z + COIN_PAD.z)/2) return '营地 · 安全区'; const r = ROOMS.reduce((a,b) => dist(p,a) < dist(p,b) ? a : b); return ['第一巷 · 石匠街','第二巷 · 木工坊','第三巷 · 旧集市'][r.room-1]!; }
// Slab intersection for the swept centre of a circular walker against expanded solids.
function clear(a: Point, b: Point, blocks: readonly Rect[], radius: number) {
  for (const r of blocks) {
    let low = 0, high = 1;
    for (const axis of ['x','z'] as const) {
      const extent = (axis === 'x' ? r.halfX : r.halfZ) + radius, delta = b[axis]-a[axis], offset = r[axis]-a[axis];
      if (Math.abs(delta) < 1e-8) { if (Math.abs(offset) > extent) { low = 2; break; } }
      else { const m = (offset-extent)/delta, n = (offset+extent)/delta; low = Math.max(low, Math.min(m,n)); high = Math.min(high, Math.max(m,n)); }
    }
    if (low <= high) return false;
  }
  return true;
}
export function waypoint(from: Point, to: Point, blocks: readonly Rect[], radius: number): Point {
  if (clear(from,to,blocks,radius)) return to;
  const nodes: Point[] = [from,to];
  for (const b of blocks) for (const sx of [-1,1]) for (const sz of [-1,1]) {
    const p = { x: b.x+sx*(b.halfX+radius+.06), z: b.z+sz*(b.halfZ+radius+.06) };
    if (p.x > BOUNDS.left && p.x < BOUNDS.right && p.z > BOUNDS.north && p.z < BOUNDS.south && clear(p,p,blocks,radius)) nodes.push(p);
  }
  const cost = nodes.map(() => Infinity), first = nodes.map(() => -1), used = new Set<number>(); cost[0] = 0;
  for (;;) {
    let best = -1, score = Infinity;
    for (let i=0;i<nodes.length;i++) if (!used.has(i) && cost[i]! < score) { best=i; score=cost[i]!; }
    if (best < 0) return from;
    if (best === 1) return nodes[first[1]!]!;
    used.add(best);
    for (let i=1;i<nodes.length;i++) {
      if (used.has(i)) continue;
      const distance = score+dist(nodes[best]!,nodes[i]!);
      if (distance < cost[i]! && clear(nodes[best]!,nodes[i]!,blocks,radius)) { cost[i]=distance; first[i]=best===0 ? i : first[best]!; }
    }
  }
}
