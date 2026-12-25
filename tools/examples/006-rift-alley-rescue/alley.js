import {sweepCircle} from '../../packages/playable-core/physics.js';
// Static shapes live outside snapshots. Both the collision queries and view consume these boxes.
const cache=new WeakMap();
function box(id,x,z,w,d,h,kind,color) {
  return {id,x,z,w,d,h,kind,color,minX:x-w/2,maxX:x+w/2,minZ:z-d/2,maxZ:z+d/2};
}
export function scenery(r) {
  if(cache.has(r))return cache.get(r);
  const pieces=[],stone='#696c65',wood='#715741';
  const add=(...args)=>pieces.push(box(...args));
  const perimeter=4.90,thick=r.wallThickness,half=r.wallHalfWidth;
  for(const sign of [-1,1]){
    for(let i=0;i<5;i++)add('curtain'+sign+i,sign*perimeter,-19.45+i*6.1,thick,6.1,r.wallHeight,'masonry',stone);
    add('entry-wing'+sign,sign*3.315,0,3.17,thick,r.wallHeight,'masonry',stone);
    add('entry-post'+sign,sign*1.65,0,0.30,0.46,2.30,'timber','#a55846');
    for(const room of r.rooms)
      add('seal'+room.id+sign,sign*(half+perimeter)/2,room.front,perimeter-half,thick,r.wallHeight,'masonry',stone);
  }
  add('north',0,-22.50,10.2,thick,r.wallHeight,'masonry',stone);
  add('south',0,8,10.2,thick,r.wallHeight,'masonry',stone);
  add('store-rack',-3.25,3.78,2.62,2.79,.22,'timber',wood);
  for(const x of [-4.50,-2.02]) for(const z of [2.16,5.02])
    add('store-post'+x+z,x,z,.19,.19,2.56,'timber',wood);
  for(const room of r.rooms) {
    add(room.id+'-table',-2.1,room.id==='A'?-5.3:room.front-3.3,1.20,.70,.85,'table',wood);
    add(room.id+'-pillar',2.3,room.id==='A'?-3.1:room.front-1.1,.40,.40,2.40,'timber',wood);
  }
  cache.set(r,pieces);return pieces;
}

export function cast(physics,p,dx,dz,radius,solids) {
  let hit=null;
  const mx=Math.min(p.x,p.x+dx)-radius,mz=Math.min(p.z,p.z+dz)-radius;
  const Mx=Math.max(p.x,p.x+dx)+radius,Mz=Math.max(p.z,p.z+dz)+radius;
  for(const w of solids) {
    if(w.hp===0 || w.minX>Mx || w.maxX<mx || w.minZ>Mz || w.maxZ<mz)continue;
    const c=physics.sweepCircle(p.x,p.z,dx,dz,radius,w);
    if(c && (!hit || c.t<hit.t)) hit={...c,solid:w};
  }
  return hit;
}

// Retract along the taut polyline when the final corner leaves insufficient
// room for the ball. This keeps the ball on the same side as the visible tether.
export function fitBall(physics,ball,knots,radius,solids){
  const clear=p=>!cast(physics,p,0,0,radius+.0001,solids);
  if(clear(ball))return;
  for(let i=knots.length-1;i>0;i--){
    const a=knots[i-1],b=knots[i],span=Math.hypot(b.x-a.x,b.z-a.z);
    const steps=Math.max(1,Math.ceil(span/.04));
    for(let j=1;j<=steps;j++){
      const f=j/steps,p={x:b.x+(a.x-b.x)*f,z:b.z+(a.z-b.z)*f};
      if(clear(p)){ball.x=p.x;ball.z=p.z;knots.length=i;knots.push(p);return;}
    }
  }
  const h=knots[0];
  for(let i=0;i<24;i++){
    const p={x:h.x+Math.cos(i*Math.PI/12)*.66,z:h.z+Math.sin(i*Math.PI/12)*.66};
    if(clear(p)&&!cast(physics,h,p.x-h.x,p.z-h.z,.025,solids)){
      ball.x=p.x;ball.z=p.z;knots.length=1;knots.push(p);return;
    }
  }
}

// Find the shortest visible detour around the first body obstructing a taut segment.
// Store the bend points in the fixed-step state, so the visible chain has the same path and reach.
export function bendChain(physics,hand,ball,solids,length) {
  const radius=.025;
  const knots=[{x:hand.x,z:hand.z}],blocked=(a,b)=>cast(physics,a,b.x-a.x,b.z-a.z,radius,solids);
  let tail=hand;
  for(let iteration=0;iteration<3;iteration++){
    const hit=blocked(tail,ball);
    if(!hit)break;
    const w=hit.solid,pad=radius+.018;
    const corners=[[w.minX-pad,w.minZ-pad],[w.maxX+pad,w.minZ-pad],
      [w.maxX+pad,w.maxZ+pad],[w.minX-pad,w.maxZ+pad]].map(([x,z])=>({x,z}));
    let best=null,bestLength=Infinity;
    function consider(path) {
      const points=[tail,...path,ball];
      let span=0;
      for(let i=1;i<points.length;i++){
        if(blocked(points[i-1],points[i]))return;
        span+=Math.hypot(points[i].x-points[i-1].x,points[i].z-points[i-1].z);
      }
      if(span<bestLength){bestLength=span;best=path;}
    }
    for(let i=0;i<4;i++){
      consider([corners[i]]);
      consider([corners[i],corners[(i+1)%4]]);
      consider([corners[i],corners[(i+3)%4]]);
    }
    if(!best){
      // A closed passage leaves the ball on the player's side of the first contact.
      ball.x=tail.x+(ball.x-tail.x)*Math.max(0,hit.t-.025);
      ball.z=tail.z+(ball.z-tail.z)*Math.max(0,hit.t-.025);
      break;
    }
    knots.push(...best);tail=knots.at(-1);
  }
  knots.push({x:ball.x,z:ball.z});
  let used=0;
  for(let i=1;i<knots.length;i++){
    const a=knots[i-1],b=knots[i],span=Math.hypot(b.x-a.x,b.z-a.z);
    if(used+span>length && span>0){
      const f=(length-used)/span;b.x=a.x+(b.x-a.x)*f;b.z=a.z+(b.z-a.z)*f;
      ball.x=b.x;ball.z=b.z;knots.length=i+1;break;
    }
    used+=span;
  }
  return knots;
}

// The demo uses the ordinary stick. Cache a coarse route only while the destination and
// set of passable walls are stable; the route is not part of gameplay or replay state.
const routes=new WeakMap(), step=.36;
const at=(n)=>({x:-4.5+(n%26)*step,z:-21.96+Math.floor(n/26)*step});
const key=(x,z)=>Math.min(25,Math.max(0,Math.round((x+4.5)/step)))+
                 26*Math.min(81,Math.max(0,Math.round((z+21.96)/step)));
function openSegment(p,q,boxes){
  const dx=q.x-p.x,dz=q.z-p.z,pad=.2699;
  const minX=Math.min(p.x,q.x)-pad,maxX=Math.max(p.x,q.x)+pad;
  const minZ=Math.min(p.z,q.z)-pad,maxZ=Math.max(p.z,q.z)+pad;
  for(const b of boxes){
    if(b.hp===0 || b.minX>maxX || b.maxX<minX || b.minZ>maxZ || b.maxZ<minZ)continue;
    if(sweepCircle(p.x,p.z,dx,dz,pad,b))return false;
  }
  return true;
}
export function steer(s,goal,r){
  const p=s.hero,target={x:goal[0],z:goal[1]},solids=[...scenery(r),...s.walls];
  if(openSegment(p,target,solids))return target;
  const goalKey=key(target.x,target.z),wallCount=s.walls.filter(w=>w.hp===0).length;
  let route=routes.get(s);
  if(!route || route.goalKey!==goalKey || route.wallCount!==wallCount || s.tick%180===0){
    const start=key(p.x,p.z),queue=[start],prev=new Map([[start,null]]);
    let closest=start,best=Infinity;
    for(let j=0;j<queue.length;j++){
      const n=queue[j],v=at(n),cost=(v.x-target.x)**2+(v.z-target.z)**2;
      if(cost<best){closest=n;best=cost;}
      if(n===goalKey)break;
      for(const off of [-26,26,-1,1]){
        const k=n+off;
        if(k<0||k>=2132||Math.abs(k%26-n%26)>1||prev.has(k))continue;
        const q=at(k);
        if(!openSegment(j===0?p:v,q,solids))continue;
        prev.set(k,n);queue.push(k);
      }
    }
    const points=[];
    for(let n=closest;n!==start&&n!==null;n=prev.get(n))points.push(at(n));
    route={goalKey,wallCount,points:points.reverse()};
    routes.set(s,route);
  }
  while(route.points.length>1 && openSegment(p,route.points[1],solids))route.points.shift();
  return route.points[0]||target;
}
