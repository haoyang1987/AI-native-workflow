import {C,rooms,dist,safe,pads,obstructed,posts} from './layout.js';
const stop={x:0,z:0,swing:false};

// Visibility graph used only to choose a direction. Rapier handles every movement and hit.
function nextCorner(start,goal,walls) {
  const clear=(a,b)=>!obstructed(a,b,walls,.34);
  if(clear(start,goal))return goal;
  const nodes=[start,goal];
  for(const w of walls){
    for(const ix of [-1,1])for(const iz of [-1,1]){
      const p={x:w.x+ix*(w.width/2+.40),z:w.z+iz*(w.depth/2+.40)};
      if(clear(p,p))nodes.push(p);
    }
  }
  const cost=nodes.map(()=>Infinity),prev=nodes.map(()=>-1),visited=new Set();cost[0]=0;
  for(;;){
    let i=-1;
    for(let j=0;j<nodes.length;j++)if(!visited.has(j)&&Number.isFinite(cost[j])&&(i<0||cost[j]<cost[i]))i=j;
    if(i<0)return goal;
    if(i===1){while(prev[i]>0)i=prev[i];return nodes[i];}
    visited.add(i);
    for(let j=1;j<nodes.length;j++){
      if(visited.has(j))continue;
      const candidate=cost[i]+dist(nodes[i],nodes[j]);
      if(candidate<cost[j]&&clear(nodes[i],nodes[j])){cost[j]=candidate;prev[j]=i;}
    }
  }
}
export class AutoBot {
  constructor({upgrades=true}={}) {this.upgrades=upgrades;this.room=0;this.phase='field';this.retry=0;}
  sample(s){
    if(this.room>=rooms.length)return stop;
    const room=rooms[this.room],hero=s.hero;
    const obstacles=[...s.targets.filter(t=>t.kind==='wall'),...posts];
    const go=(goal,swing=false)=>{
      // Keep a waypoint until reached. A hit or a moved goal invalidates the route.
      const key=obstacles.map(v=>v.id).join('|');
      if(!this.path||this.path.key!==key||dist(this.path.goal,goal)>.35||dist(hero,this.path.next)<.12||s.tick-this.path.tick>=24){
        this.path={key,goal:{...goal},next:nextCorner(hero,goal,obstacles),tick:s.tick};
      }
      const next=this.path.next;
      const dest=dist(next,this.path.goal)<.01?goal:next;
      const dx=dest.x-hero.x,dz=dest.z-hero.z,scale=Math.max(.20,Math.hypot(dx,dz));
      return {x:dx/scale,z:dz/scale,swing};
    };
    if(this.phase==='field'){
      const targets=s.targets.filter(t=>t.room===room.id);
      const front=targets.find(t=>t.side==='front');
      const target=front || targets.find(t=>t.id===this.targetId) ||
        targets.sort((a,b)=>dist(hero,a)-dist(hero,b))[0];
      if(target){
        if(target.id!==this.targetId){this.targetId=target.id;this.since=s.tick;}
        const age=s.tick-this.since,cycle=age%240;
        const offset=cycle<120?1.3:cycle<172?.80:1.65;
        let x=target.x,z=target.z;
        const tangent=.56*Math.sin(age*.037);
        if(target.kind==='wall'){
          if(target.width>target.depth){x+=tangent;z+=(hero.z>=z?1:-1)*(target.depth/2+offset);}
          else{x+=(hero.x>=x?1:-1)*(target.width/2+offset);z+=tangent;}
        }else{
          const a=age*.012;
          x+=Math.cos(a)*offset;z+=Math.sin(a)*offset;
        }
        return go({x,z},true);
      }
      const r=s.refugees.find(r=>r.room===room.id);
      if(r.state==='waiting')return go(r);
      const loot=s.resources.filter(i=>i.owner==='ground' && i.room===room.id &&
        (i.kind==='coin'||s.bricks<s.capacity)).sort((a,b)=>dist(hero,a)-dist(hero,b))[0];
      if(loot)return go(loot);
      this.phase='return';
    }
    if(this.phase==='return'){
      if(s.refugees.find(r=>r.room===room.id).state!=='safe'||dist(hero,safe)>.28)return go(safe);
      this.phase=this.upgrades?'coin':'next';
    }
    if(this.phase==='coin'||this.phase==='brick'){
      const kind=this.phase;
      if(this.retry){
        const away={x:pads[kind].x,z:pads[kind].z-1.35};
        if(dist(hero,away)>.18)return go(away,true);
        this.retry=0;
      }
      if(s.pad.kind!==kind||!s.pad.done)return go(pads[kind],kind==='coin');
      if(kind==='coin'&&s.pad.message.includes('空间不足')){this.retry=1;return go(safe,true);}
      this.phase=kind==='coin'?'brick':'next';
    }
    if(this.phase==='next'){this.room++;this.phase='field';this.path=null;return stop;}
    return go(pads.brick);
  }
}

