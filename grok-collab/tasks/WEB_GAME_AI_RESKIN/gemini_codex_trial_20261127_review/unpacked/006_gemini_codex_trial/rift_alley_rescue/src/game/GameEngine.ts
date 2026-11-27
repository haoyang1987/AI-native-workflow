import { PhysicsWorld } from '../physics/PhysicsWorld';
import { SceneBuilder } from '../world/SceneBuilder';
import { AutoplayAgent, type AutoView } from './AutoplayAgent';
import { PadController, padAt, type Wallet } from './PadController';
import { RefugeeSystem } from './RefugeeSystem';
import { InputLog, ReplayCursor, cleanFrame, type InputFrame, type Mode, type RunLog, type Edit } from './InputLog';
import { BRICK_PAD, CAPS, COIN_PAD, ROOFS, area, tier } from './Layout';
const initialSeed=60427;
const wallet=():Wallet=>({coins:0,bricks:0,ballTier:0,shedLevel:0});
export class GameEngine {
  readonly scene=new SceneBuilder();
  physics=new PhysicsWorld(initialSeed);
  log=new InputLog(initialSeed);
  pads=new PadController();
  refugees=new RefugeeSystem();
  wallet=wallet();
  mode:Mode='manual';
  victory=false;
  wallsBroken=0;
  furnitureBroken=0;
  skeletonsKilled=0;
  coinsCollected=0;
  bricksCollected=0;
  replayFinished=false;
  private auto=new AutoplayAgent();
  private replay:ReplayCursor|null=null;
  private external:InputFrame|null=null;
  private fresh(seed:number) {
    this.physics.dispose();this.physics=new PhysicsWorld(seed);this.scene.reset();this.log=new InputLog(seed);
    this.pads=new PadController();this.refugees=new RefugeeSystem();this.wallet=wallet();this.auto=new AutoplayAgent();this.replay=null;this.external=null;
    this.replayFinished=false;this.victory=false;this.wallsBroken=0;this.furnitureBroken=0;this.skeletonsKilled=0;this.coinsCollected=0;this.bricksCollected=0;
  }
  restart(){this.fresh(initialSeed);this.mode='manual';}
  exportLog(){return this.log.export();}
  replaySource(){return this.replay?.log??this.exportLog();}
  startReplay(source:RunLog|string){const cursor=new ReplayCursor(source);this.fresh(cursor.log.seed);this.replay=cursor;this.mode='replay';this.applyEdits();this.replayFinished=cursor.log.ticks===0;}
  setMode(mode:Mode){
    if(mode==='replay'){this.startReplay(this.replaySource());return;}
    if(mode!=='manual'&&mode!=='autoplay')throw Error('未知控制模式');
    if(mode!==this.mode && mode==='autoplay')this.auto=new AutoplayAgent();
    this.mode=mode;this.replay=null;this.replayFinished=false;this.external=null;
  }
  setExternalInput(frame:InputFrame|null){this.external=frame?cleanFrame(frame):null;}
  private level(target:Edit['target'],n:number){const value=tier(n);if(target==='ball'){if(this.wallet.ballTier!==value)this.physics.setBallTier(value);this.wallet.ballTier=value;}else{this.wallet.shedLevel=value;this.scene.setShedLevel(value);}}
  setLevel(target:Edit['target'],n:number){const value=tier(n);if(this.mode==='replay')this.setMode('manual');this.level(target,value);this.log.edit(target,value);}
  private applyEdits(){for(const e of this.replay?.edits()??[]){this.level(e.target,e.level);this.log.edit(e.target,e.level);}}
  private observe():AutoView {const h=this.physics.hero.translation();return {x:h.x,z:h.z,speed:this.physics.speed,...this.wallet,cap:CAPS[this.wallet.shedLevel],victory:this.victory,targets:this.physics.observeTargets(),pickups:this.physics.observeDrops(),blocks:this.physics.blocks,refugees:this.refugees.people};}
  step(manual:()=>InputFrame):boolean {
    if(this.victory||this.replayFinished)return false;
    let raw:InputFrame|null;
    if(this.replay)raw=this.replay.next();else if(this.mode==='autoplay')raw=this.auto.next(this.observe());else raw=this.external??manual();
    if(!raw){this.replayFinished=true;return false;}
    const f=this.log.record(raw),tick=this.log.ticks,p=this.physics,oldPad=padAt(p.hero.translation());
    for(const hit of p.step(f,tick)){
      if(hit.kind==='wall')this.wallsBroken++;else if(hit.kind==='skeleton')this.skeletonsKilled++;else this.furnitureBroken++;
      this.log.event(hit.kind==='wall'?'wall_broken':hit.kind==='skeleton'?'skeleton_killed':'furniture_broken',{id:hit.id,room:hit.room,impactSpeed:hit.speed,ballTier:this.wallet.ballTier,shedLevel:this.wallet.shedLevel});
      p.scatter(hit,tick);this.scene.burst(hit,tick);
    }
    const hero=p.hero.translation();
    for(const d of p.drops.values()){
      if(d.kind==='brick'&&this.wallet.bricks>=CAPS[this.wallet.shedLevel])continue;
      if(!p.nearbyDrop(d,tick))continue;
      if(d.kind==='coin'){this.wallet.coins++;this.coinsCollected++;}else{this.wallet.bricks++;this.bricksCollected++;}
      this.log.event(d.kind==='coin'?'coin_collected':'brick_collected',{id:d.id,room:d.room,coins:this.wallet.coins,bricks:this.wallet.bricks});
      this.scene.flight(d.kind,d.body.translation(),hero,tick,1);p.removeDrop(d);
    }
    this.pads.update(oldPad,hero,p.speed,f.confirm,this.wallet,this.log.event,pad=>{
      const coin=pad==='coin';this.level(coin?'ball':'shed',(coin?this.wallet.ballTier:this.wallet.shedLevel)+1);
      this.scene.flight(coin?'coin':'brick',hero,coin?p.ball.translation():{x:3.55,z:10.45},tick,6);
    },()=>p.swing());
    this.refugees.step(hero,p.blocks,tick,this.log.event);
    if(this.refugees.rescued===3){this.victory=true;this.log.event('victory',{refugeesRescued:3,wallsBroken:this.wallsBroken,coins:this.wallet.coins,bricks:this.wallet.bricks});}
    this.applyEdits();if(this.replay && tick===this.replay.log.ticks)this.replayFinished=true;
    return true;
  }
  ui(){return {...this.wallet,mode:this.mode,cap:CAPS[this.wallet.shedLevel],refugeesRescued:this.refugees.rescued,wallsBroken:this.wallsBroken,victory:this.victory,area:area(this.physics.hero.translation()),preview:this.pads.preview(this.wallet,this.physics.speed)};}
  getState(){const p=this.physics;return {...this.ui(),tick:this.log.ticks,seed:this.log.seed,hero:{...p.hero.translation(),speed:p.speed},ball:{...p.ball.translation(),radius:p.ballCollider.radius(),mass:p.ball.mass()},ballRadius:p.ballCollider.radius(),shedRoofHeight:ROOFS[this.wallet.shedLevel],carryCap:CAPS[this.wallet.shedLevel],brickCap:CAPS[this.wallet.shedLevel],skeletonsKilled:this.skeletonsKilled,furnitureBroken:this.furnitureBroken,coinsCollected:this.coinsCollected,bricksCollected:this.bricksCollected,refugees:this.refugees.people.map(r=>({id:r.id,room:r.room,state:r.state,x:r.x,z:r.z})),targets:p.observeTargets(),pickups:p.observeDrops(),pad:this.pads.active,pads:{coin:{...COIN_PAD},brick:{...BRICK_PAD}},padWalkBysWithoutSpend:this.pads.walkBys,telemetry:{padWalkBysWithoutSpend:this.pads.walkBys},replayFinished:this.replayFinished};}
  getScaleReport(){return this.scene.getScaleReport(this.physics);}
}
