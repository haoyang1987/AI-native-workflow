import RAPIER from '@dimforge/rapier3d-compat';
import { FIXED_DT, type InputFrame } from '../game/InputLog';
import { BALL_MASS, BALL_RADII, BOUNDS, BRICKS_PER_WALL, CHAIN_LENGTH, COINS_PER_SKELETON, HERO_HEIGHT, ROOMS, START, TARGETS, clamp, dist, type Point, type Resource, type Target } from '../game/Layout';
const LAND=1, HERO=2, BALL=4, SOLID=8, LOOT=16;
const HAND_HEIGHT = 1.12;
const groups = (own: number, filter: number) => (own << 16) | filter;
export interface LiveTarget { spec: Target; body: RAPIER.RigidBody; collider: RAPIER.Collider; index: number }
export interface Drop { id: string; kind: Resource; room: number; born: number; body: RAPIER.RigidBody }
export interface Impact extends Target { speed: number }
export class PhysicsWorld {
  readonly world = new RAPIER.World({x:0,y:-9.81,z:0});
  private readonly queue = new RAPIER.EventQueue(true);
  readonly hero: RAPIER.RigidBody;
  readonly hand: RAPIER.RigidBody;
  readonly ball: RAPIER.RigidBody;
  readonly heroCollider: RAPIER.Collider;
  ballCollider: RAPIER.Collider;
  readonly chainLength: number;
  readonly targets = new Map<string,LiveTarget>();
  readonly drops = new Map<string,Drop>();
  readonly wallTops = new Map<string,number>();
  private handles = new Map<number,LiveTarget>();
  private seed: number;
  private phase=0;
  private drive=0;
  private whipTicks=0;
  constructor(seed: number) {
    this.seed=seed>>>0; this.world.timestep=FIXED_DT;
    const {left,right,north,south}=BOUNDS, cx=(left+right)/2, cz=(north+south)/2;
    const ground = (x:number,y:number,z:number,hx:number,hy:number,hz:number) => this.world.createCollider(RAPIER.ColliderDesc.cuboid(hx,hy,hz).setTranslation(x,y,z).setFriction(.72).setCollisionGroups(groups(LAND,HERO|BALL|LOOT)));
    ground(cx,-.2,cz,(right-left)/2+1,.2,(south-north)/2+1);
    ground(left-.3,2,cz,.3,2,(south-north)/2+1); ground(right+.3,2,cz,.3,2,(south-north)/2+1);
    ground(cx,2,north-.3,(right-left)/2+1,2,.3); ground(cx,2,south+.3,(right-left)/2+1,2,.3);
    this.hero=this.world.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(START.x,HERO_HEIGHT/2,START.z).lockRotations().setCanSleep(false));
    this.hero.setEnabledTranslations(true,false,true,true);
    this.heroCollider=this.world.createCollider(
      RAPIER.ColliderDesc.capsule(HERO_HEIGHT/2-.33,.33)
        .setMass(55)
        .setFriction(0)
        .setFrictionCombineRule(RAPIER.CoefficientCombineRule.Min)
        .setCollisionGroups(groups(HERO,LAND|SOLID)),
      this.hero
    );
    this.hand=this.world.createRigidBody(RAPIER.RigidBodyDesc.kinematicPositionBased().setTranslation(START.x,HAND_HEIGHT,START.z));
    const reach=Math.sqrt(CHAIN_LENGTH**2-(HAND_HEIGHT-.57)**2);
    this.ball=this.world.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(START.x+reach,.57,START.z).setCcdEnabled(true).setLinearDamping(.32).setAngularDamping(.55).setCanSleep(false));
    this.ballCollider=this.makeBall(BALL_RADII[0]);
    const rope=RAPIER.JointData.rope(CHAIN_LENGTH,{x:0,y:0,z:0},{x:0,y:0,z:0});
    this.chainLength=CHAIN_LENGTH; this.world.createImpulseJoint(rope,this.hand,this.ball,true);
    TARGETS.forEach((s,index) => {
      const skeleton=s.kind==='skeleton';
      const desc=skeleton ? RAPIER.RigidBodyDesc.kinematicPositionBased() : RAPIER.RigidBodyDesc.fixed();
      const body=this.world.createRigidBody(desc.setTranslation(s.x,s.height/2,s.z));
      const rad=Math.min(s.halfX,s.halfZ,s.height/2-.01);
      const shape=skeleton ? RAPIER.ColliderDesc.capsule(s.height/2-rad,rad) : RAPIER.ColliderDesc.cuboid(s.halfX,s.height/2,s.halfZ);
      const collider=this.world.createCollider(shape.setFriction(.12).setCollisionGroups(groups(SOLID,HERO|BALL)).setActiveEvents(RAPIER.ActiveEvents.COLLISION_EVENTS),body);
      const t={spec:s,body,collider,index}; this.targets.set(s.id,t); this.handles.set(collider.handle,t);
      if (s.kind==='wall') this.wallTops.set(s.id,collider.translation().y+collider.halfExtents().y);
    });
  }
  private random() { this.seed=(Math.imul(this.seed,1664525)+1013904223)>>>0; return this.seed/4294967296; }
  private makeBall(r:number) { return this.world.createCollider(RAPIER.ColliderDesc.ball(r).setMass(BALL_MASS).setFriction(.36).setRestitution(.14).setCollisionGroups(groups(BALL,LAND|SOLID)).setActiveEvents(RAPIER.ActiveEvents.COLLISION_EVENTS),this.ball); }
  setBallTier(n:0|1|2) {
    this.world.removeCollider(this.ballCollider,true); this.ballCollider=this.makeBall(BALL_RADII[n]);
    this.ball.recomputeMassPropertiesFromColliders(); this.ball.wakeUp();
  }
  get speed() { const v=this.hero.linvel(); return Math.hypot(v.x,v.z); }
  get blocks() { return Array.from(this.targets.values()).filter(t=>t.spec.kind!=='skeleton').map(t=>t.spec); }
  swing() {
    const h=this.hero.translation(), b=this.ball.translation(); this.phase=Math.atan2(b.z-h.z,b.x-h.x); this.whipTicks=36;
    this.ball.applyImpulse({x:-Math.sin(this.phase)*BALL_MASS*3.8,y:.24,z:Math.cos(this.phase)*BALL_MASS*3.8},true);
  }
  private patrol(tick:number,hero:Point) {
    const blocks=this.blocks;
    for (const t of this.targets.values()) {
      const s=t.spec; if (s.kind!=='skeleton') continue;
      const p=t.body.translation(), room=ROOMS[s.room-1]!, phase=tick*FIXED_DT*.75+t.index*1.7;
      const near=Math.abs(hero.z-room.z)<4 && Math.abs(hero.x-room.x)<5;
      const x=s.x+Math.sin(phase)*.52+(near ? clamp(hero.x-s.x,-1,1)*.64 : 0);
      const z=s.z+Math.cos(phase*.83)*.40+(near ? clamp(hero.z-s.z,-1,1)*.64 : 0);
      const scale=Math.min(1,.74*FIXED_DT/Math.max(.001,Math.hypot(x-p.x,z-p.z)));
      const nx=p.x+(x-p.x)*scale, nz=p.z+(z-p.z)*scale;
      const open=(a:number,b:number)=>!blocks.some(r=>Math.abs(a-r.x)<r.halfX+.27 && Math.abs(b-r.z)<r.halfZ+.27);
      const nextX=open(nx,p.z) ? nx : p.x;
      t.body.setNextKinematicTranslation({x:nextX,y:p.y,z:open(nextX,nz) ? nz : p.z});
    }
  }
  step(frame:InputFrame,tick:number): Impact[] {
    const h=this.hero.translation(), hv=this.hero.linvel(), norm=Math.max(1,Math.hypot(frame.moveX,frame.moveZ));
    const dx=4.8*frame.moveX/norm, dz=4.8*frame.moveZ/norm, active=!!(dx||dz);
    const accel=active ? .30 : .40;
    const vx=hv.x+clamp(dx-hv.x,-accel,accel), vz=hv.z+clamp(dz-hv.z,-accel,accel);
    this.hero.setLinvel({x:vx,y:0,z:vz},true);
    // Give the rope solver the hand's motion during this step.
    this.hand.setTranslation({x:h.x,y:HAND_HEIGHT,z:h.z},true);
    this.hand.setNextKinematicTranslation({x:h.x+vx*FIXED_DT,y:HAND_HEIGHT,z:h.z+vz*FIXED_DT});
    this.patrol(tick,h);
    const b=this.ball.translation(), v=this.ball.linvel(), whipping=this.whipTicks>0;
    const targetDrive=whipping ? 6.5 : active ? 3.4*Math.min(1,Math.hypot(dx,dz)/2.5) : 0;
    if (this.drive<.07 && targetDrive>0) this.phase=Math.atan2(b.z-h.z,b.x-h.x);
    this.drive+=(targetDrive-this.drive)*.14; this.phase+=this.drive*FIXED_DT;
    const height=whipping ? .80 : active ? .64 : this.ballCollider.radius()+.015;
    const reach=Math.sqrt(CHAIN_LENGTH**2-(height-HAND_HEIGHT)**2)*.985;
    const c=Math.cos(this.phase), s=Math.sin(this.phase), driven=active||whipping||this.drive>.35;
    const ax=driven ? (h.x+reach*c-b.x)*66+(dx-reach*s*this.drive-v.x)*11 : -v.x*4;
    const az=driven ? (h.z+reach*s-b.z)*66+(dz+reach*c*this.drive-v.z)*11 : -v.z*4;
    const ay=(height-b.y)*74-v.y*12+9.81, impulse=BALL_MASS*FIXED_DT;
    this.ball.applyImpulse({x:clamp(ax,-110,110)*impulse,y:clamp(ay,-75,75)*impulse,z:clamp(az,-110,110)*impulse},true);
    if (whipping) this.whipTicks--;
    const incoming=this.ball.linvel(), speed=Math.hypot(incoming.x,incoming.y,incoming.z), ballHandle=this.ballCollider.handle;
    this.world.step(this.queue);
    // Hero contacts can change the displacement predicted before the solve.
    const post=this.hero.translation();
    this.hand.setTranslation({x:post.x,y:HAND_HEIGHT,z:post.z},true);
    const hits=new Set<LiveTarget>();
    this.queue.drainCollisionEvents((a,b,started)=>{
      if (!started || (a!==ballHandle && b!==ballHandle)) return;
      const target=this.handles.get(a===ballHandle ? b : a);
      if (target && speed >= (target.spec.kind==='skeleton' ? 1.25 : 1.35)) hits.add(target);
    });
    const impacts:Impact[]=[];
    for (const t of Array.from(hits).sort((a,b)=>a.index-b.index)) {
      const p=t.body.translation(); impacts.push({...t.spec,x:p.x,z:p.z,speed});
      this.handles.delete(t.collider.handle); this.targets.delete(t.spec.id); this.world.removeRigidBody(t.body);
    }
    return impacts;
  }
  scatter(hit:Impact,tick:number) {
    if (hit.kind==='furniture') return;
    const coin=hit.kind==='skeleton', kind:Resource=coin?'coin':'brick', count=coin?COINS_PER_SKELETON:BRICKS_PER_WALL, offset=this.random()*Math.PI*2;
    for (let i=0;i<count;i++) {
      const angle=offset+(i+this.random()*.24)*Math.PI*2/count, c=Math.cos(angle), s=Math.sin(angle), spread=.75+this.random()*.85;
      const x=clamp(hit.x+c*.22,BOUNDS.left+.3,BOUNDS.right-.3), z=clamp(hit.z+s*.22,BOUNDS.north+.3,BOUNDS.south-.3);
      const body=this.world.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(x,.36+this.random()*.32,z).setLinearDamping(1.35).setAngularDamping(2.4).setCcdEnabled(true));
      const shape=coin ? RAPIER.ColliderDesc.cylinder(.045,.14) : RAPIER.ColliderDesc.cuboid(.19,.085,.11);
      this.world.createCollider(shape.setMass(coin ? .08 : .34).setFriction(.78).setRestitution(.24).setCollisionGroups(groups(LOOT,LAND)),body);
      body.setLinvel({x:c*spread,y:1.35+this.random()*1.25,z:s*spread},true); body.setAngvel({x:coin?0:s*3,y:2+c*2,z:coin?0:c*2},true);
      const id=hit.id+'/'+i; this.drops.set(id,{id,kind,room:hit.room,body,born:tick});
    }
  }
  removeDrop(drop:Drop) { this.drops.delete(drop.id); this.world.removeRigidBody(drop.body); }
  observeTargets() { return Array.from(this.targets.values(),t=>{ const p=t.body.translation(); return {...t.spec,x:p.x,z:p.z}; }); }
  observeDrops() { return Array.from(this.drops.values(),d=>({id:d.id,kind:d.kind,room:d.room,...d.body.translation()})); }
  nearbyDrop(drop:Drop,tick:number) { const p=drop.body.translation(); return tick-drop.born>=14 && p.y<.55 && dist(p,this.hero.translation())<1.35; }
  dispose() { this.queue.free(); this.world.free(); }
}
