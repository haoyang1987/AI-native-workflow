import R from "../vendor/rapier/rapier.mjs";
import {LINK_RADIUS, SCALE, worldParts, shedParts, rackPosition} from "./geometry.mjs";

const v=(x=0,y=0,z=0)=>({x,y,z}), identity={x:0,y:0,z:0,w:1};
const clamp=(value,lo,hi)=>Math.max(lo,Math.min(hi,value));
const planar=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z);
const difference=(a,b)=>Math.atan2(Math.sin(a-b),Math.cos(a-b));
const length=p=>Math.hypot(p.x,p.y,p.z);
const SOLID=1, PERSON=2, BALL=4, CHAIN=8, ENEMY=16, DEBRIS=32;
const mask=(member,filter)=>(member<<16)|filter;
const environment=mask(SOLID,PERSON|BALL|CHAIN|DEBRIS);
const characterMask=mask(PERSON,SOLID);
export const DRIVE=Object.freeze({links:8,linkMass:.18,handIdle:.63,handSwing:.88,
  spinRate:4.8, acceleration:12, workingLead:1.25, baseHits:2, heavyHits:1});

export function quantize(x,z,swing) {
  const norm=Math.max(1,Math.hypot(x,z));
  return {x:Math.round(32767*x/norm),z:Math.round(32767*z/norm),swing:swing?1:0};
}

export function initializePhysics() {return R.init();}

export class RescueSimulation {
  constructor(doc,config) {
    this.cfg=config; this.dt=config.fixed_dt_seconds;
    const old=config.base_old_values;
    this.world=new R.World(v(0,old.gravity_y,0));
    this.world.timestep=this.dt;
    this.world.numSolverIterations=old.solver_iterations;
    this.world.numInternalPgsIterations=3;
    this.world.integrationParameters.maxCcdSubsteps=old.max_ccd_substeps;
    this.controller=this.world.createCharacterController(.014);
    this.controller.setSlideEnabled(true);
    this.controller.setApplyImpulsesToDynamicBodies(false);
    this.tick=0; this.angle=0; this.omega=0; this.effort=0; this.walk=0;
    this.cameraZ=doc.start.z-2; this.ballIndex=0; this.shedTier=0; this.bank=0;
    this.spentCoins=0; this.rescued=0; this.spentBricks=[]; this.bag=[]; this.rack=[]; this.pledged=new Set();
    this.loot=new Map(); this.coins=new Map(); this.walls=new Map(); this.enemies=new Map();
    this.people=new Map(); this.colliderIds=new Map(); this.solids=new Map();
    this.objects=new Map(doc.objects.map(o=>[o.id,o]));
    this.events=[]; this.recentContacts=new Set(); this.paidContacts=new Set();
    this.zone={id:null,ticks:0,used:false}; this.message=null;
    this.parts=worldParts(doc);
    for (const part of this.parts) this.addSolid(part);
    this.refreshShed();
    for (const o of doc.objects) {
      if (o.role==="wall") this.walls.set(o.id,{...o,hits:0,broken:false});
      if (o.role==="enemy") {
        const col=this.world.createCollider(R.ColliderDesc.capsule(.32,.27)
          .setTranslation(o.x,.61,o.z).setCollisionGroups(mask(ENEMY,BALL)).setRestitution(.38));
        this.colliderIds.set(col.handle,o.id); this.enemies.set(o.id,{...o,collider:col,alive:true});
      }
      if (o.role==="survivor") this.people.set(o.id,{...o,phase:"waiting",
        ...this.character(o,.19,.43),route:[],trailLength:0,ordinal:0});
    }
    this.hero=this.character(doc.start,.29,.63);
    this.hero.speed=0; this.grip=this.world.createRigidBody(R.RigidBodyDesc.kinematicPositionBased()
      .setTranslation(...this.handValues(doc.start)));
    this.createWeapon();
    this.world.propagateModifiedBodyPositionsToColliders();
  }
  emit(kind,id,detail={}) {this.events.push({tick:this.tick,kind,id,detail});}
  notify(text) {this.message={text,until:this.tick+115};}
  sceneryInFrontOf(at) {
    const angle=SCALE.pitch*Math.PI/180,dir=v(0,Math.sin(angle),Math.cos(angle));
    return [.45,1.15,1.72].some(y=>this.world.castRay(new R.Ray(v(at.x,y,at.z),dir),22,true,
      undefined,characterMask,undefined,undefined,c=>this.colliderIds.get(c.handle)!=="ground"));
  }
  dispose() {this.world.free();}
  character(at,r,half) {
    const body=this.world.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(at.x,r+half+.018,at.z));
    const col=this.world.createCollider(R.ColliderDesc.capsule(half,r).setCollisionGroups(characterMask),body);
    return {body,collider:col};
  }
  addSolid(p) {
    if (p.visualOnly) return;
    let desc;
    if (p.vertices) desc=R.ColliderDesc.convexHull(p.vertices);
    else {
      const {size:s,center:c}=p;
      desc=R.ColliderDesc.cuboid(s.x/2,s.y/2,s.z/2).setTranslation(c.x,c.y,c.z);
    }
    if (!desc) throw Error("无法建立碰撞形体 "+p.owner);
    const ground=p.owner==="ground";
    desc.setCollisionGroups(environment).setFriction(ground?.40:.55).setRestitution(ground?.06:.23);
    const c=this.world.createCollider(desc);
    if (!this.solids.has(p.owner)) this.solids.set(p.owner,[]);
    this.solids.get(p.owner).push(c); this.colliderIds.set(c.handle,p.owner);
  }
  removeSolids(id) {
    for (const c of this.solids.get(id)||[]) {
      this.colliderIds.delete(c.handle); this.world.removeCollider(c,false);
    }
    this.solids.delete(id);
  }
  refreshShed() {
    this.removeSolids("shed");
    this.shedShapes=shedParts(this.objects.get("shed"),this.shedTier);
    for (const p of this.shedShapes) this.addSolid(p);
  }
  handValues(at) {
    const arm=DRIVE.handIdle+(DRIVE.handSwing-DRIVE.handIdle)*this.effort;
    const yaw=this.angle, fore=-.20-.09*this.effort;
    return [at.x+arm*Math.cos(yaw)+fore*Math.sin(yaw),
      1.16+.22*this.effort+.10*this.effort*Math.sin(yaw*2+.5),
      at.z-arm*Math.sin(yaw)+fore*Math.cos(yaw)];
  }
  createWeapon() {
    const start=this.grip.translation(), n=DRIVE.links, len=this.cfg.effective_chain_length_m/n;
    const fall=(start.y-this.cfg.ball_radii_m[0]-.024)/(len*n);
    // Rest the unloaded chain on open paving ahead of the right hand.
    const side=Math.sqrt(1-fall*fall), dx=side*.55, dz=-side*Math.sqrt(1-.55*.55);
    // Local +Y points to the distal end of each link.
    const denom=Math.sqrt(2*(1-fall));
    const rotation={x:dz/denom,y:0,z:-dx/denom,w:denom/2};
    let parent=this.grip, end=v(); this.links=[];
    const joint=(before,after,p,q)=>{
      const j=this.world.createImpulseJoint(R.JointData.spherical(p,q),before,after,true);
      j.setContactsEnabled(false);
    };
    for (let i=0;i<n;++i) {
      const at=(i+.5)*len;
      const body=this.world.createRigidBody(R.RigidBodyDesc.dynamic()
        .setTranslation(start.x+at*dx,start.y-at*fall,start.z+at*dz).setRotation(rotation)
        .setLinearDamping(.45).setAngularDamping(2).setCcdEnabled(true).setCanSleep(false));
      this.world.createCollider(R.ColliderDesc.capsule(len/2-LINK_RADIUS,LINK_RADIUS)
        .setMassProperties(DRIVE.linkMass,v(),v(.005,.005,.005),identity)
        .setCollisionGroups(mask(CHAIN,SOLID)).setFriction(.32),body);
      joint(parent,body,end,v(0,-len/2,0)); this.links.push(body); parent=body; end=v(0,len/2,0);
    }
    this.ball=this.world.createRigidBody(R.RigidBodyDesc.dynamic()
      .setTranslation(start.x+n*len*dx,start.y-n*len*fall,start.z+n*len*dz).setCanSleep(false)
      .setLinearDamping(.5).setAngularDamping(.18).setCcdEnabled(this.cfg.base_old_values.ball_ccd));
    this.ballCol=this.world.createCollider(R.ColliderDesc.ball(this.cfg.ball_radii_m[0])
      .setMass(this.cfg.ball_mass_kg_per_level[0]).setCollisionGroups(mask(BALL,SOLID|ENEMY))
      .setFriction(.38).setRestitution(.37),this.ball);
    joint(parent,this.ball,end,v());
    // Redundant upper bounds equal the existing serial arc length. They only
    // resist numerical stretching under load; folded links are free to bend.
    for (let i=1;i<n;++i) this.world.createImpulseJoint(R.JointData.rope((i+.5)*len,v(),v()),this.grip,this.links[i],true);
    this.world.createImpulseJoint(R.JointData.rope(n*len,v(),v()),this.grip,this.ball,true);
  }
  move(actor,dx,dz) {
    const from=actor.body.translation();
    if (dx===0&&dz===0) return from;
    this.controller.computeColliderMovement(actor.collider,v(dx,0,dz),undefined,characterMask,
      c=>this.colliderIds.get(c.handle)!=="ground");
    const mv=this.controller.computedMovement(), to=v(from.x+mv.x,from.y,from.z+mv.z);
    actor.body.setNextKinematicTranslation(to);
    return to;
  }
  aim(input,to) {
    const dt=this.dt, ball=this.ball.translation();
    if (input.swing) {
      const dx=ball.x-to.x,dz=ball.z-to.z;
      const phase=Math.atan2(-dz,dx);
      const error=difference(DRIVE.workingLead,difference(this.angle,phase));
      const goal=planar(to,ball)>1.1?DRIVE.spinRate+clamp(1.45*error,-1.5,1.5):DRIVE.spinRate;
      this.omega+=clamp(goal-this.omega,-DRIVE.acceleration*dt,DRIVE.acceleration*dt);
      this.angle+=this.omega*dt;
    } else {
      this.omega=0;
      if (input.x||input.z) {
        const target=Math.atan2(-input.x,-input.z);
        this.angle+=clamp(difference(target,this.angle),-9*dt,9*dt);
      }
    }
    this.effort+=(Number(Boolean(input.swing))-this.effort)*(input.swing?.10:.12);
    const hand=v(...this.handValues(to));
    const center=v(to.x,hand.y,to.z),reach=v(hand.x-to.x,0,hand.z-to.z);
    const obstacle=this.world.castShape(center,identity,reach,new R.Ball(.075),.008,1,true,
      undefined,characterMask,undefined,undefined,c=>this.colliderIds.get(c.handle)!=="ground");
    const fraction=obstacle?clamp(obstacle.time_of_impact,0,1):1;
    this.grip.setNextKinematicTranslation(v(to.x+reach.x*fraction,hand.y,to.z+reach.z*fraction));
  }
  guideFollowers(heroTo) {
    for (const p of this.people.values()) {
      if (p.phase==="home") {
        const base=this.objects.get("home"),i=p.room.charCodeAt(0)-65,here=p.body.translation();
        const tx=base.x+(i-1)*base.width*.34,tz=base.z-base.depth*(i===1?.28:.14);
        const d=Math.hypot(tx-here.x,tz-here.z);
        if (d>.035) {const step=Math.min(1,1.35*this.dt/d);this.move(p,(tx-here.x)*step,(tz-here.z)*step);}
        continue;
      }
      if (p.phase!=="following") continue;
      const route=p.route, tail=route.at(-1), gap=planar(tail,heroTo);
      if (gap>=.055) {route.push(v(heroTo.x,0,heroTo.z));p.trailLength+=gap;}
      const here=p.body.translation(), next=route[0];
      const total=planar(here,next)+p.trailLength;
      const movement=Math.min(this.cfg.base_old_values.hero_speed_mps*1.22*this.dt,
        Math.max(0,total-this.cfg.follower_distance_m*p.ordinal));
      const toward=planar(here,next);
      if (toward<.065 && route.length>1) {
        p.trailLength=Math.max(0,p.trailLength-planar(route[0],route[1]));route.shift();
      }
      const aim=route[0], d=planar(here,aim);
      if (d>.001 && movement>0) {
        const step=Math.min(d,movement)/d;
        this.move(p,(aim.x-here.x)*step,(aim.z-here.z)*step);
        p.facing=Math.atan2(here.x-aim.x,here.z-aim.z);
      }
    }
  }
  update(input) {
    this.tick++;
    const dt=this.dt, old=this.hero.body.translation(), norm=Math.max(32767,Math.hypot(input.x,input.z));
    const step=dt*this.cfg.base_old_values.hero_speed_mps/norm;
    const to=this.move(this.hero,input.x*step,input.z*step);
    this.aim(input,to); this.guideFollowers(to);
    const speed=length(this.ball.linvel());
    this.world.step();
    const hero=this.hero.body.translation();
    this.hero.speed=planar(old,hero)/dt; this.walk+=planar(old,hero);
    this.cameraZ+=(hero.z-2-this.cameraZ)/12;
    this.resolveContacts(speed);
    this.collect(hero); this.trade(hero,input); this.rescue(hero);
  }
  resolveContacts(speed) {
    const now=new Map();
    this.world.contactPairsWith(this.ballCol,other=>{
      const id=this.colliderIds.get(other.handle);
      if (!this.walls.has(id)&&!this.enemies.has(id)) return;
      this.world.contactPair(this.ballCol,other,manifold=>{
        let impulse=0,active=false;
        for (let k=0;k<manifold.numContacts();++k) {
          const force=manifold.contactImpulse(k);
          if (manifold.contactDist(k)<=.001 || force>0) active=true;
          if (force>0) impulse+=force;
        }
        if (active) {
          const event=now.get(id)||{impulse:0,point:this.ball.translation()};
          event.impulse+=impulse;
          if (manifold.numSolverContacts()>0) event.point=manifold.solverContactPoint(0);
          now.set(id,event);
        }
      });
    });
    for (const id of this.paidContacts) if (!now.has(id)) this.paidContacts.delete(id);
    for (const id of [...now.keys()].sort()) {
      const hit=now.get(id),wall=this.walls.get(id),old=this.cfg.base_old_values;
      const usable=wall?speed>=old.ball_speed_gate_mps && hit.impulse>=old.old_wall_impulse_gate_Ns:
        speed>=2.7 && hit.impulse>=.36;
      if (!this.recentContacts.has(id) || (usable&&!this.paidContacts.has(id))) {
        this.emit("weapon-contact",id,{relative_speed:speed,impulse_Ns:hit.impulse,usable,point:hit.point});
      }
      if (!usable||this.paidContacts.has(id)) continue;
      this.paidContacts.add(id);
      if (wall&&!wall.broken) {
        wall.hits++; wall.lastHit=this.tick; wall.lastPoint=hit.point;
        if (wall.hits>=(this.ballIndex===2?DRIVE.heavyHits:DRIVE.baseHits)) this.breakWall(wall,hit.point);
        else this.emit("wall-cracked",id,{hits:wall.hits,point:hit.point});
      } else if (this.enemies.get(id)?.alive) this.clearEnemy(this.enemies.get(id));
    }
    this.recentContacts=new Set(now.keys());
  }
  breakWall(wall,point) {
    wall.broken=true;this.removeSolids(wall.id);
    const side=wall.side==="left"||wall.side==="right", ids=[];
    for (let i=0;i<this.cfg.brick_per_wall_unit;++i) {
      const variance=(i-1)*.47;
      const x=side?wall.x+variance*.42:clamp(point.x,wall.x-wall.span/2+.9,wall.x+wall.span/2-.9)+variance;
      const z=side?clamp(point.z,wall.z-wall.span/2+.9,wall.z+wall.span/2-.9)+variance:wall.z+variance*.42;
      const body=this.world.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(x,.43+i*.035,z)
        .setLinvel((i-1)*.44,.40,side?.36:.47).setLinearDamping(1.45).setAngularDamping(2));
      const [w,h,d]=SCALE.brick;
      this.world.createCollider(R.ColliderDesc.cuboid(w/2,h/2,d/2).setMass(.9)
        .setFriction(.82).setCollisionGroups(mask(DEBRIS,SOLID)),body);
      const id=wall.id+"/brick/"+(i+1); this.loot.set(id,{id,body,born:this.tick}); ids.push(id);
    }
    this.emit("wall-broken",wall.id,{hits:wall.hits,brick_ids:ids,point});
  }
  clearEnemy(enemy) {
    enemy.alive=false; this.colliderIds.delete(enemy.collider.handle); this.world.removeCollider(enemy.collider,false);
    for (let i=0;i<this.cfg.coin_per_skeleton;++i) {
      const a=2*Math.PI*i/this.cfg.coin_per_skeleton, id=enemy.id+"/coin/"+(i+1);
      this.coins.set(id,{id,x:enemy.x+.32*Math.cos(a),z:enemy.z+.32*Math.sin(a),born:this.tick});
    }
    this.emit("skeleton-cleared",enemy.id,{coins:this.cfg.coin_per_skeleton,point:v(enemy.x,.72,enemy.z)});
  }
  collect(hero) {
    for (const [id,m] of this.loot) {
      if (this.tick-m.born<Math.round(this.cfg.debris_pickable_after_seconds/this.dt)||
          planar(hero,m.body.translation())>this.cfg.pickup_radius_m) continue;
      this.world.removeRigidBody(m.body); this.loot.delete(id); this.bag.push(id);
      this.emit("brick-carried",id);
    }
    for (const [id,c] of this.coins) if (c.born<this.tick && planar(hero,c)<=this.cfg.pickup_radius_m) {
      this.coins.delete(id); this.bank++;this.emit("coin-collected",id);
    }
    if (!this.bag.length||planar(hero,this.objects.get("unload"))>SCALE.padRadius) return;
    const limit=this.cfg.brick_capacities[this.shedTier];
    while (this.bag.length && this.rack.length<limit) {
      const id=this.bag.shift(), center=rackPosition(this.objects.get("shed"),this.rack.length);
      this.rack.push(id); this.addSolid({owner:"rack-"+id,material:"stone2",center,size:v(...SCALE.brick)});
      this.emit("brick-stored",id);
    }
  }
  trade(hero,input) {
    const pad=["shed-pad","ball-pad"].find(id=>planar(hero,this.objects.get(id))<=SCALE.padRadius);
    if (this.zone.id!==pad) this.zone={id:pad,ticks:0,used:false};
    if (!pad||this.zone.used) return;
    if (input.x||input.z||this.hero.speed>.02) {this.zone.ticks=0;return;}
    if (++this.zone.ticks<Math.round(this.cfg.pad_confirmation_seconds/this.dt)) return;
    this.zone.used=true;
    if (pad==="ball-pad") {
      const cost=this.cfg.ball_upgrade_coin_costs[this.ballIndex];
      if (cost===undefined) {this.notify("铁球已满档");return;}
      if (this.bank<cost) {this.notify("升球还差 "+(cost-this.bank)+" 金币");return;}
      if (!this.canGrow()) {this.notify("球旁空间不足，移开后再进圈");return;}
      this.bank-=cost;this.spentCoins+=cost;this.ballIndex++;
      this.emit("ball-upgraded",pad,{cost,level:this.ballIndex+1,mass:this.ball.mass()});
      this.notify("铁球升至 "+(this.ballIndex+1)+" 档");return;
    }
    const cost=this.cfg.warehouse_upgrade_brick_costs[this.shedTier];
    if (cost===undefined) {this.notify("仓棚已满级");return;}
    for (const id of this.rack) if (!this.pledged.has(id)&&this.pledged.size<cost) {
      this.pledged.add(id);this.emit("brick-pledged",id);
    }
    if (this.pledged.size<cost) {this.notify("升棚还差 "+(cost-this.pledged.size)+" 砖");return;}
    for (const id of this.pledged) {this.removeSolids("rack-"+id);this.spentBricks.push(id);}
    this.rack=this.rack.filter(id=>!this.pledged.has(id));this.pledged.clear();
    this.shedTier++;this.refreshShed();
    this.emit("shed-upgraded",pad,{cost,tier:this.shedTier});this.notify("仓棚扩容至 "+this.cfg.brick_capacities[this.shedTier]+" 格");
  }
  canGrow() {
    const r=this.cfg.ball_radii_m[this.ballIndex],next=this.cfg.ball_radii_m[this.ballIndex+1];
    const p=this.ball.translation(), up=p.y<=r+.045?Math.max(0,next-p.y):0;
    const at=v(p.x,p.y+up,p.z), hand=this.grip.translation();
    if (Math.hypot(at.x-hand.x,at.y-hand.y,at.z-hand.z)>this.cfg.effective_chain_length_m+.025) return false;
    // The growing spheres in this vertical lift are nested (lift <= delta radius on a
    // tangent floor). If penetration adds a little lift, test intermediate sections too.
    for (const f of [.25,.5,.75,1]) {
      const c=v(p.x,p.y+f*up,p.z);
      const blocked=this.world.intersectionWithShape(c,identity,new R.Ball(r+(next-r)*f-.001),
        undefined,this.ballCol.collisionGroups(),this.ballCol,this.ball,
        col=>this.colliderIds.get(col.handle)!=="ground");
      if (blocked) return false;
    }
    this.ball.setTranslation(at,true);this.ballCol.setRadius(next);this.ballCol.setMass(this.cfg.ball_mass_kg_per_level[this.ballIndex+1]);
    return true;
  }
  rescue(hero) {
    const home=this.objects.get("home");
    for (const p of this.people.values()) {
      const here=p.body.translation();
      if (p.phase==="following" && Math.abs(here.x-home.x)<=home.width/2 && Math.abs(here.z-home.z)<=home.depth/2) {
        p.phase="home";this.rescued++;
        this.emit("rescued-at-base",p.id,{count:this.rescued});this.notify(this.rescued===3?"三人已归营":"已归营 "+this.rescued+" / 3");
      }
      if (p.phase!=="waiting"||planar(here,hero)>this.cfg.rescue_trigger_radius_m||
          [...this.enemies.values()].some(e=>e.room===p.room&&e.alive)) continue;
      const delta=v(hero.x-here.x,0,hero.z-here.z),d=length(delta);
      const ray=new R.Ray(v(here.x,.65,here.z),v(delta.x/(d||1),0,delta.z/(d||1)));
      if (d>.01 && this.world.castRay(ray,d,true,undefined,characterMask,undefined,undefined,
        c=>this.colliderIds.get(c.handle)!=="ground")) continue;
      p.ordinal=1+[...this.people.values()].filter(person=>person.phase==="following").length;
      p.phase="following";p.route=[v(hero.x,0,hero.z)];p.trailLength=0;
      this.emit("following",p.id);this.notify("有人跟上了，带他沿破口回营");
    }
  }
  summary() {
    const walls=[...this.walls.values()].filter(w=>w.broken).map(w=>w.id);
    const defeated=[...this.enemies.values()].filter(e=>!e.alive).length;
    return {tick:this.tick,hero:this.hero.body.translation(),body_yaw:this.angle,ball:this.ball.translation(),
      grip:this.grip.translation(),ball_radius:this.ballCol.radius(),ball_mass:this.ball.mass(),walls_broken:walls,
      skeletons_defeated:defeated,rescued_at_base:this.rescued,ball_level:this.ballIndex+1,warehouse_tier:this.shedTier,
      coins_ground:this.coins.size,coins_collected:this.bank+this.spentCoins,coins_spent:this.spentCoins,coins_balance:this.bank,
      bricks_ground:this.loot.size,bricks_carried:this.bag.length,bricks_stored:this.rack.length-this.pledged.size,
      bricks_pledged:this.pledged.size,bricks_spent:this.spentBricks.length};
  }
}
