import {growBall} from './growth.js';
import R from '../vendor/rapier.mjs';
import {C,DT,vec,dist,clamp,safe,rooms,walls,posts,obstructed} from './layout.js';
import {createEconomy} from './economy.js';

export { DT };
const ready=R.init();
const rig=C.rig, move=C.hero_motion, guard=C.guard_patrol;
const plain=p=>vec(p.x,p.y,p.z);
const group=(member,mask)=>(member<<16)|mask;
const FLOOR=1, TARGET=2, BALL=4, LINK=8;
const mix=(a,b,t)=>a+(b-a)*t;
const round=n=>Math.round(n*1e5)/1e5;
function handPoint(hero,yaw,power) {
  const reach=mix(rig.grip_reach_rest,rig.grip_reach_active,power);
  return vec(hero.x-Math.cos(yaw)*reach+Math.sin(yaw)*rig.grip_tangent_offset,
    mix(rig.grip_height_rest,rig.grip_height_active+rig.grip_lift*Math.sin(yaw*.25),power),
    hero.z+Math.sin(yaw)*reach+Math.cos(yaw)*rig.grip_tangent_offset);
}
export async function createSimulation(seed=606) {
  await ready;
  const world=new R.World(vec(0,C.base_old_values.gravity_y,0)),queue=new R.EventQueue(true);
  world.timestep=DT;world.numSolverIterations=C.base_old_values.solver_iterations;
  world.integrationParameters.numInternalPgsIterations=C.internal_pgs_iterations;
  world.integrationParameters.maxCcdSubsteps=C.base_old_values.max_ccd_substeps;
  let randomState=seed>>>0;
  const random=()=>{randomState=(Math.imul(randomState,1664525)+1013904223)>>>0;return randomState/4294967296;};
  let tick=0,cached, yaw=Math.PI,facing=yaw,omega=0,vx=0,vz=0, powered=null;
  let cmd={x:0,z:0,swing:false};
  const hero=vec(C.hero_spawn[0],0,C.hero_spawn[1]);
  const events=[], targets=new Map(), solidHandles=new Set();
  const emit=(type,detail)=>{
    if(detail.ids)Object.freeze(detail.ids);
    events.push(Object.freeze({tick,type,...detail}));
  };
  const economy=createEconomy(emit,random);
  const wallBounds=()=>[...targets.values()].filter(t=>t.kind==='wall');
  function fixedBox(x,y,z,w,h,d){
    const body=world.createRigidBody(R.RigidBodyDesc.fixed().setTranslation(x,y,z));
    const collider=world.createCollider(R.ColliderDesc.cuboid(w/2,h/2,d/2).setFriction(.52)
      .setCollisionGroups(group(TARGET,BALL|LINK)),body);
    solidHandles.add(collider.handle);
    return {body,collider};
  }
  const floorLength=C.street_z[1]-C.street_z[0],floorMid=(C.street_z[0]+C.street_z[1])/2;
  world.createCollider(R.ColliderDesc.cuboid(C.street_half_width,.3,floorLength/2)
    .setTranslation(0,-.3,floorMid).setCollisionGroups(group(FLOOR,BALL|LINK)));
  for(const w of walls){
    const t={...w,...fixedBox(w.x,w.y,w.z,w.width,w.height,w.depth),hp:C.wall_hp,lastHit:-Infinity,lastTouch:-Infinity,armed:true};
    targets.set(t.collider.handle,t);
  }
  const shedParts=posts.map(p=>fixedBox(p.x,1,p.z,p.width,2,p.depth));
  const [sx,sz]=C.shed_center;
  const roof=fixedBox(sx,2.1,sz,2.6,.22,2.05);
  let builtTier=0;
  function raiseShed(){
    if(economy.shedTier===builtTier)return;
    builtTier=economy.shedTier;
    const height=2+builtTier*.42;
    shedParts.forEach(({body,collider},i)=>{
      body.setTranslation(vec(posts[i].x,height/2,posts[i].z),true);
      collider.setHalfExtents(vec(posts[i].width/2,height/2,posts[i].depth/2));
    });
    roof.body.setTranslation(vec(sx,height+.1,sz),true);
  }
  const refugees=[];
  for(const room of rooms){
    for(let i=0;i<C.skeletons_per_room;i++){
      const [x,offset]=guard.spawn_offsets[i],z=room.z+offset;
      const body=world.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(x,guard.center_y,z));
      const collider=world.createCollider(R.ColliderDesc.capsule(guard.half_height,guard.radius).setFriction(.5)
        .setCollisionGroups(group(TARGET,BALL|LINK)),body);
      solidHandles.add(collider.handle);
      targets.set(collider.handle,{id:room.id+'-guard-'+(i+1),kind:'skeleton',room:room.id,x,y:guard.center_y,z,
        homeX:x,homeZ:z,phase:random()*Math.PI*2,radius:guard.radius,body,collider,hp:C.enemy_hp,lastHit:-Infinity,lastTouch:-Infinity,armed:true});
    }
    refugees.push({id:room.id+'-civilian',room:room.id,x:.15,y:0,z:room.z-.95,state:'waiting',waypoints:[],yaw:0});
  }
  const heroBody=world.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(hero.x,move.body_center_y,hero.z));
  const heroCollider=world.createCollider(R.ColliderDesc.capsule(move.body_half_height,C.hero_body_radius).setCollisionGroups(0),heroBody);
  const control=world.createCharacterController(move.controller_skin);
  control.setSlideEnabled(true);
  const hand=handPoint(hero,yaw,0);
  const handBody=world.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(hand.x,hand.y,hand.z));
  const links=[], N=C.chain_links, length=C.effective_chain_length_m/N;
  const r0=C.ball_radii_m[0], cos=(hand.y-r0-rig.spawn_floor_gap)/C.effective_chain_length_m, angle=Math.acos(cos),sin=Math.sin(angle);
  const rotation={x:0,y:0,z:Math.sin(angle/2),w:Math.cos(angle/2)};
  let parent=handBody;
  for(let i=0;i<N;i++){
    const distance=(i+.5)*length;
    const body=world.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(hand.x+sin*distance,hand.y-cos*distance,hand.z)
      .setRotation(rotation).setLinearDamping(C.link_swing_damping).setAngularDamping(rig.link_angular_damping)
      .setAdditionalSolverIterations(C.chain_additional_solver_iterations).setCanSleep(false));
    world.createCollider(R.ColliderDesc.capsule(length/2-rig.link_radius,rig.link_radius).setMass(C.link_total_mass_kg/N)
      .setFriction(rig.link_friction).setCollisionGroups(group(LINK,FLOOR|TARGET)),body);
    world.createImpulseJoint(R.JointData.spherical(vec(0,i===0?0:-length/2,0),vec(0,length/2,0)),parent,body,true);
    links.push(body);parent=body;
  }
  const ballBody=world.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(hand.x+sin*N*length,hand.y-cos*N*length,hand.z)
    .setCanSleep(false).setSoftCcdPrediction(C.ball_contact_prediction_m).setCcdEnabled(C.base_old_values.ball_ccd).setLinearDamping(C.ball_swing_damping).setAngularDamping(rig.ball_angular_damping)
    .setAdditionalSolverIterations(C.chain_additional_solver_iterations));
  const ball=world.createCollider(R.ColliderDesc.ball(r0).setMass(C.ball_mass_kg_per_level[0])
    .setRestitution(rig.ball_restitution).setFriction(rig.ball_friction).setCollisionGroups(group(BALL,FLOOR|TARGET))
    .setActiveEvents(R.ActiveEvents.CONTACT_FORCE_EVENTS).setContactForceEventThreshold(0),ballBody);
  world.createImpulseJoint(R.JointData.spherical(vec(0,-length/2,0),vec(0,0,0)),parent,ballBody,true);

  function applyInput(input){
    const axis=v=>Number.isFinite(v)?clamp(v,-1,1):0;
    const x=axis(input?.x),z=axis(input?.z),n=Math.max(1,Math.hypot(x,z));
    cmd={x:x/n,z:z/n,swing:Boolean(input?.swing)};
  }
  function moveHero(){
    const speed=C.base_old_values.hero_speed_mps;
    vx=mix(vx,cmd.x*speed,move.velocity_blend);vz=mix(vz,cmd.z*speed,move.velocity_blend);
    const curb=move.curb_inset;
    const x=clamp(hero.x+vx*DT,-C.street_half_width+curb,C.street_half_width-curb);
    const z=clamp(hero.z+vz*DT,C.street_z[0]+curb,C.street_z[1]-curb);
    control.computeColliderMovement(heroCollider,vec(x-hero.x,0,z-hero.z),undefined,undefined,
      col=>solidHandles.has(col.handle));
    const displacement=control.computedMovement();
    hero.x+=displacement.x;hero.z+=displacement.z;
    heroBody.setNextKinematicTranslation(vec(hero.x,move.body_center_y,hero.z));
    if(Math.hypot(cmd.x,cmd.z)>.1)facing=Math.atan2(cmd.x,cmd.z);
    if(cmd.swing){omega=Math.min(rig.swing_omega,omega+rig.swing_accel*DT);yaw+=omega*DT;}
    else{
      omega=Math.max(0,omega-rig.swing_brake*DT);
      const diff=Math.atan2(Math.sin(facing-yaw),Math.cos(facing-yaw));
      yaw+=omega*DT+diff*Math.min(1,rig.face_return*DT)*(1-omega/rig.swing_omega);
    }
    const next=handPoint(hero,yaw,omega/rig.swing_omega);
    // Retract the grip before it enters an intact face. The ball and rods still collide freely.
    const rayStart=vec(hero.x,next.y,hero.z),dx=next.x-hero.x,dz=next.z-hero.z,d=Math.hypot(dx,dz);
    const hit=world.castRay(new R.Ray(rayStart,vec(dx/d,0,dz/d)),d+rig.grip_clearance,true,undefined,undefined,
      undefined,undefined,c=>solidHandles.has(c.handle));
    if(hit){const clear=clamp((hit.timeOfImpact-rig.grip_clearance)/d,0,1);next.x=hero.x+dx*clear;next.z=hero.z+dz*clear;}
    handBody.setNextKinematicTranslation(next);
  }
  function moveGuards(){
    for(const t of targets.values())if(t.kind==='skeleton'){
      t.x=t.homeX+guard.x_span*Math.sin(t.phase+tick*DT*guard.x_frequency);
      t.z=t.homeZ+guard.z_span*Math.cos(t.phase+tick*DT*guard.z_frequency);
      t.body.setNextKinematicTranslation(vec(t.x,t.y,t.z));
    }
  }
  function resolveContacts(speed){
    const force=new Map();
    queue.drainContactForceEvents(e=>{
      const a=e.collider1(),b=e.collider2(),key=a===ball.handle?b:b===ball.handle?a:null;
      if(targets.has(key))force.set(key,Math.max(force.get(key)||0,e.totalForceMagnitude()*DT));
    });
    for(const [handle,t] of targets){
      const center=ballBody.translation();
      const closest=t.collider.projectPoint(center,true).point;
      const gap=Math.hypot(closest.x-center.x,closest.y-center.y,closest.z-center.z)-ball.radius();
      let touching=gap<=C.contact_distance_tolerance,contactPoint=closest;
      world.contactPair(ball,t.collider,m=>{
        for(let j=0;j<m.numSolverContacts();j++)if(m.solverContactDist(j)<=C.contact_distance_tolerance){
          touching=true;contactPoint=plain(m.solverContactPoint(j));break;
        }
      });
      if(!touching){if(tick-t.lastTouch>=C.release_gap_ticks)t.armed=true;continue;}
      t.lastTouch=tick;
      const impulse=force.get(handle)||0;
      if(!t.armed||tick-t.lastHit<C.hit_rearm_ticks||speed<C.base_old_values.ball_speed_gate_mps||impulse<C.hit_impulse_floor)continue;
      t.armed=false;t.lastHit=tick;
      const double=C.double_damage_impulse_by_level[economy.ballTier];
      const damage=double!==null && impulse>=double?2:1;
      t.hp=Math.max(0,t.hp-damage);
      emit('hit',{id:t.id,room:t.room,...plain(contactPoint),level:economy.ballTier+1,speed:round(speed),impulse:round(impulse),damage,hp:t.hp});
      if(t.hp===0){
        targets.delete(handle);solidHandles.delete(handle);world.removeRigidBody(t.body);
        emit(t.kind==='wall'?'wall_break':'skeleton_defeat',{id:t.id,room:t.room,x:t.x,z:t.z});
        economy.drop(t,tick);
      }
    }
  }
  const tryResize=tier=>growBall(world,ballBody,ball,links.at(-1),length,solidHandles,tier);
  function moveRefugees(obstacles){
    refugees.forEach((r,index)=>{
      if(r.state==='safe')return;
      if(r.state==='waiting'){
        if(dist(hero,r)>C.rescue_trigger_radius_m||obstructed(hero,r,obstacles))return;
        r.state='following';emit('follow',{id:r.id,room:r.room});
      }
      let goal;
      if(r.state==='arriving')goal={x:safe.x+(index-1)*.57,z:safe.z+.48};
      else{
        const trail=r.waypoints;
        if(!trail.length||dist(hero,trail.at(-1))>.14)trail.push({x:hero.x,z:hero.z});
        // Delete only shortcuts the civilian can actually walk through.
        while(trail.length>1 && !obstructed(r,trail[1],obstacles,.14))trail.shift();
        goal=trail[0]||hero;
      }
      const distance=dist(goal,r);
      const stop=r.state==='arriving'||r.waypoints.length>1?0:C.follower_distance_m;
      if(distance>stop && !obstructed(r,goal,obstacles,.06)){
        const move=Math.min(distance-stop,C.follower_speed_mps*DT);
        r.x+=(goal.x-r.x)*move/distance;r.z+=(goal.z-r.z)*move/distance;
        r.yaw=Math.atan2(goal.x-r.x,goal.z-r.z);
      }
      if(r.state==='following' && dist(r,safe)<=C.safe_radius){r.state='arriving';r.waypoints=[];}
      else if(r.state==='arriving' && dist(r,goal)<.065){r.state='safe';emit('rescue',{id:r.id,room:r.room,x:r.x,z:r.z});}
    });
  }
  function step(dt=DT){
    if(!Number.isFinite(dt)||Math.abs(dt-DT)>1e-9)throw Error('物理步长须为 1/60 秒');
    tick++;cached=null;
    if(powered!==cmd.swing){
      powered=cmd.swing;
      for(const link of links)link.setLinearDamping(powered ? C.link_swing_damping : rig.release_damping);
      ballBody.setLinearDamping(powered ? C.ball_swing_damping : rig.release_damping);
    }
    moveGuards();moveHero();
    const v=ballBody.linvel(),speed=Math.hypot(v.x,v.y,v.z);
    world.step(queue);resolveContacts(speed);
    const obstacles=[...wallBounds(),...posts];
    moveRefugees(obstacles);economy.pickup(hero,obstacles,tick);economy.visit(hero,tryResize);raiseShed();
  }
  function getState(){
    if(cached)return cached;
    const {x,y,z}=ballBody.linvel();
    cached={seed,tick,hero:{...hero,yaw,moving:Math.hypot(vx,vz),swing:cmd.swing},hand:plain(handBody.translation()),
      links:links.map(b=>plain(b.translation())),ball:{...plain(ballBody.translation()),radius:ball.radius(),mass:ballBody.mass(),
      inertia:plain(ballBody.principalInertia()),speed:Math.hypot(x,y,z)},...economy.snapshot(),
      targets:[...targets.values()].map(({body,collider,phase,lastHit,lastTouch,armed,...visual})=>({...visual})),
      refugees:refugees.map(({waypoints,...v})=>({...v})),rescued:refugees.filter(r=>r.state==='safe').length,
      events:events.slice()};
    return cached;
  }
  return {applyInput,step,getState,dispose(){queue.free();world.free();}};
}

