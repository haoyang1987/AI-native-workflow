import { BASE_SAFE_ZONE, REFUGEES, dist, waypoint, type Point, type Rect } from './Layout';
import { FIXED_DT, type Emit } from './InputLog';
export interface Refugee extends Point { id:string; room:number; state:'trapped'|'following'|'rescued'; joined:number; heading:number; order:number; via:Point|null }
export class RefugeeSystem {
  readonly people:Refugee[]=REFUGEES.map(r=>({...r,state:'trapped',joined:-1,heading:0,order:0,via:null}));
  rescued=0;
  private order=0;
  private trail:Point[]=[];
  private slot(i:number):Point { return {x:BASE_SAFE_ZONE.x+(i-1)*.83,z:BASE_SAFE_ZONE.z+.55+(i%2)*.35}; }
  private behind(hero:Point,spacing:number) {
    let a=hero;
    for (let i=this.trail.length-1;i>=0;i--) {
      const b=this.trail[i]!, length=dist(a,b);
      if (length>=spacing && length>.0001) return {x:a.x+(b.x-a.x)*spacing/length,z:a.z+(b.z-a.z)*spacing/length};
      spacing-=length; a=b;
    }
    return a;
  }
  step(hero:Point,blocks:readonly Rect[],tick:number,emit:Emit) {
    const end=this.trail[this.trail.length-1];
    if (!end || dist(hero,end)>.12) { this.trail.push({x:hero.x,z:hero.z}); if (this.trail.length>160) this.trail.shift(); }
    for (const r of this.people) if (r.state==='trapped' && dist(r,hero)<2.1) {
      r.state='following'; r.joined=tick; r.order=++this.order; emit('refugee_following',{id:r.id,room:r.room});
    }
    const queue=this.people.filter(r=>r.state==='following').sort((a,b)=>a.order-b.order);
    queue.forEach((r,index)=>{
      const atBase=dist(hero,BASE_SAFE_ZONE)<BASE_SAFE_ZONE.radius;
      const goal=atBase?this.slot(r.room-1):this.behind(hero,(index+1)*1.1);
      if (!r.via || tick%8===0 || dist(r,r.via)<.10) r.via=waypoint(r,goal,blocks,.19);
      const dx=r.via.x-r.x, dz=r.via.z-r.z, d=Math.hypot(dx,dz), step=Math.min(d,5.15*FIXED_DT);
      if (d>.001) { r.x+=dx/d*step; r.z+=dz/d*step; r.heading=Math.atan2(dx,dz); }
      if (dist(r,BASE_SAFE_ZONE)<=BASE_SAFE_ZONE.radius) {
        r.state='rescued'; Object.assign(r,this.slot(r.room-1)); r.heading=Math.PI; this.rescued++;
        emit('refugee_rescued',{id:r.id,room:r.room,refugeesRescued:this.rescued,x:r.x,z:r.z});
      }
    });
  }
}
