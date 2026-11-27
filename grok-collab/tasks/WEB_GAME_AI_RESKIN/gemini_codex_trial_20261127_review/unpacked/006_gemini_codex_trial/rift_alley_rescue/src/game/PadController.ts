import { BALL_RADII, BRICK_PAD, COIN_PAD, ROOFS, dist, type Point } from './Layout';
import type { Emit } from './InputLog';
export type Pad = 'coin' | 'brick';
export interface Wallet { coins:number; bricks:number; ballTier:0|1|2; shedLevel:0|1|2 }
export interface PadPreview { name:string; current:string; next:string; cost:number; resource:'金币'|'砖块'; enough:boolean; stopped:boolean; max:boolean }
export function padAt(p:Point): Pad|null { return dist(p,COIN_PAD)<=COIN_PAD.radius ? 'coin' : dist(p,BRICK_PAD)<=BRICK_PAD.radius ? 'brick' : null; }
const costs = { coin:[10,12], brick:[8,12] };
const labels = ['小','中','大'];
export class PadController {
  active:Pad|null=null;
  walkBys=0;
  private spent=false;
  private prevConfirm=false;
  preview(w:Wallet,speed:number):PadPreview|null {
    if (!this.active) return null;
    const coin=this.active==='coin', level=coin?w.ballTier:w.shedLevel, max=level===2, cost=costs[this.active][level]??0;
    const label=(n:number)=>coin ? `${labels[n]}球 ${BALL_RADII[n]}m` : `Lv.${n} ${ROOFS[n]!.toFixed(2)}m`;
    return {name:coin?'铁球锻台':'营地棚屋',current:label(level),next:label(Math.min(2,level+1)),cost,resource:coin?'金币':'砖块',enough:(coin?w.coins:w.bricks)>=cost,stopped:speed<.75,max};
  }
  update(before:Pad|null,p:Point,speed:number,confirm:boolean,w:Wallet,emit:Emit,upgrade:(pad:Pad)=>void,swing:()=>void) {
    const now=padAt(p), edge=confirm&&!this.prevConfirm; this.prevConfirm=confirm;
    if (now!==this.active) {
      if (this.active && !this.spent) { this.walkBys++; emit('pad_walkby_no_spend',{pad:this.active,coins:w.coins,bricks:w.bricks}); }
      this.active=now; this.spent=false;
      if (now) emit('pad_preview_enter',{pad:now,coins:w.coins,bricks:w.bricks});
    }
    if (!edge) return;
    if (!now) { if (!before) swing(); return; }
    const offer=this.preview(w,speed)!;
    if (offer.max || !offer.enough || !offer.stopped) return;
    if (now==='coin') w.coins-=offer.cost; else w.bricks-=offer.cost;
    upgrade(now); this.spent=true;
    emit(now==='coin'?'ball_upgraded':'shed_upgraded',{pad:now,cost:offer.cost,level:now==='coin'?w.ballTier:w.shedLevel,coins:w.coins,bricks:w.bricks,speed,x:p.x,z:p.z});
  }
}
