import { idle, type InputFrame } from './InputLog';
import { BASE_SAFE_ZONE, BRICK_PAD, COIN_PAD, clamp, dist, waypoint, type Point, type Rect, type Resource, type Target } from './Layout';
import type { Refugee } from './RefugeeSystem';
export interface AutoView extends Point { speed:number; coins:number; bricks:number; cap:number; ballTier:number; shedLevel:number; victory:boolean; targets:readonly Target[]; pickups:ReadonlyArray<Point & {id:string;room:number;kind:Resource}>; refugees:readonly Refugee[]; blocks:readonly Rect[] }
function steer(dx:number,dz:number,confirm=false):InputFrame { const n=Math.max(1,Math.hypot(dx,dz)); return {moveX:dx/n,moveZ:dz/n,confirm}; }
function nearest<T extends Point>(p:Point,list:readonly T[]) { return list.reduce<T|undefined>((a,b)=>!a||dist(p,b)<dist(p,a)?b:a,undefined); }
export class AutoplayAgent {
  private room=1;
  private tick=0;
  private goal='';
  private best=Infinity;
  private lastGain=0;
  private side=1;
  private dodgeUntil=0;
  private dodge=idle();
  private settled=0;
  private walkBy=0;
  private foe='';
  private routeKey='';
  private via:Point|null=null;
  private selectGoal(key:string) {
    if (key===this.goal) return;
    this.goal=key;
    this.settled=0;
    this.best=Infinity;
    this.lastGain=this.tick;
    this.dodgeUntil=0;
  }
  private travel(s:AutoView,key:string,dx:number,dz:number,remaining:number,whip=false) {
    this.selectGoal(key);
    if (remaining<this.best-.14) { this.best=remaining; this.lastGain=this.tick; }
    if (this.tick-this.lastGain>150) {
      this.side*=-1; const d=Math.max(.01,Math.hypot(dx,dz));
      this.dodge=steer((-dz*this.side-.22*dx)/d,(dx*this.side-.22*dz)/d);
      if (Math.hypot(this.dodge.moveX,this.dodge.moveZ)<.3) this.dodge=steer(this.side,0);
      this.dodgeUntil=this.tick+30; this.lastGain=this.tick; this.best=Infinity;
    }
    const confirm=whip && dist(s,COIN_PAD)>1.5 && dist(s,BRICK_PAD)>1.5 && this.tick%29===1;
    return this.tick<this.dodgeUntil?{...this.dodge,confirm}:steer(dx,dz,confirm);
  }
  private go(s:AutoView,key:string,p:Point,blocks=s.blocks) {
    if (this.routeKey!==key || !this.via || this.tick%12===0 || dist(s,this.via)<.16) { this.routeKey=key; this.via=waypoint(s,p,blocks,.30); }
    return this.travel(s,key,(this.via.x-s.x)*2.4,(this.via.z-s.z)*2.4,dist(s,p));
  }
  private fight(s:AutoView,t:Target) {
    const cx=clamp(s.x,t.x-t.halfX,t.x+t.halfX), cz=clamp(s.z,t.z-t.halfZ,t.z+t.halfZ);
    const d=Math.hypot(s.x-cx,s.z-cz), nx=d>.01?(s.x-cx)/d:1, nz=d>.01?(s.z-cz)/d:0;
    if (d>3.25) return this.go(s,'approach/'+t.id,{x:cx+nx*1.55,z:cz+nz*1.55},s.blocks.filter(b=>b.x!==t.x||b.z!==t.z));
    const radial=clamp((1.38-d)*1.5,-1,1), orbit=d<2.7?.78:.25;
    return this.travel(s,'hit/'+t.id,radial*nx-orbit*nz,radial*nz+orbit*nx,d,true);
  }
  private buy(s:AutoView,key:string,p:Point) {
    this.selectGoal(key);
    if (dist(s,p)>.43) {
      this.settled=0;
      return this.go(s,key,p);
    }
    if (s.speed>=.35) {
      this.settled=0;
      return idle();
    }
    this.settled++;
    const confirm=this.settled>=15 && (this.settled-15)%24===0;
    return {...idle(),confirm};
  }
  next(s:AutoView):InputFrame {
    this.tick++; if (s.victory) return idle();
    const r=this.room, targets=s.targets.filter(t=>t.room===r);
    const enemy=targets.find(t=>t.id===this.foe)??nearest(s,targets);
    if (enemy) { this.foe=enemy.id; return this.fight(s,enemy); }

    const brickCost=r===1 ? 8 : 12;
    const needBricks=r<3 && s.shedLevel<r && s.bricks<Math.min(brickCost,s.cap);
    const loot=nearest(s,s.pickups.filter(p=>p.room<=r && (p.kind==='coin' || needBricks)));
    if (loot) return this.go(s,'pickup/'+loot.id,loot);

    const refugee=s.refugees.find(p=>p.room===r)!;
    if (refugee.state==='trapped') return this.go(s,'resident/'+r,refugee);
    if (refugee.state==='following') return this.go(s,'escort/'+r,BASE_SAFE_ZONE);
    if (r===1 && this.walkBy<2 && s.ballTier===0) {
      if (this.walkBy===0) {
        if (dist(s,COIN_PAD)>.24) return this.go(s,'pass/in',COIN_PAD);
        this.walkBy=1;
      }
      const exit={x:COIN_PAD.x,z:COIN_PAD.z+1.82};
      if (dist(s,exit)>.12) return this.go(s,'pass/out',exit);
      this.walkBy=2;
      return idle();
    }
    if (r<3 && s.ballTier<r) return this.buy(s,'forge/'+r,COIN_PAD);
    if (r<3 && s.shedLevel<r) return this.buy(s,'shed/'+r,BRICK_PAD);
    this.room=Math.min(3,r+1); this.settled=0; return idle();
  }
}
