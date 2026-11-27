import R from '../vendor/rapier.mjs';
import {C,vec} from './layout.js';
const identity={x:0,y:0,z:0,w:1};
export function growBall(world,ballBody,ball,endLink,length,solidHandles,tier){
  const radius=C.ball_radii_m[tier],p=ballBody.translation();
  // Support already resting on level ground can lift by the radius difference.
  // Reject an obstructed swept volume or a lift which would pull a taut joint.
  const next=vec(p.x,Math.max(p.y,radius+C.growth.floor_skin),p.z);
  if(next.y-p.y>radius-ball.radius()+C.growth.max_floor_slop)return false;
  const last=endLink.translation();
  if(next.y>p.y && Math.hypot(last.x-next.x,last.y-next.y,last.z-next.z)>length/2+C.growth.max_link_slop)return false;
  const shape=new R.Ball(radius);
  const solid=c=>solidHandles.has(c.handle);
  if(world.intersectionWithShape(p,identity,shape,undefined,undefined,undefined,undefined,solid))return false;
  const lift=next.y-p.y;
  if(lift>0 && world.castShape(p,identity,vec(0,lift,0),shape,0,1,true,
    undefined,undefined,undefined,undefined,solid))return false;
  if(next.y!==p.y)ballBody.setTranslation(next,true);
  ball.setRadius(radius);ball.setMass(C.ball_mass_kg_per_level[tier]);
  ballBody.recomputeMassPropertiesFromColliders();ballBody.wakeUp();
  return true;
}
