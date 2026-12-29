import './style.css';
import RAPIER from '@dimforge/rapier3d-compat';
import { Controls } from './Controls';
import { GameEngine } from './game/GameEngine';
import { FIXED_DT, type InputFrame, type Mode, type RunLog } from './game/InputLog';
async function start(){
  await RAPIER.init();
  const game=new GameEngine(),canvas=document.getElementById('world') as HTMLCanvasElement;
  let clock=performance.now(),bank=0;
  const syncClock=()=>{clock=performance.now();bank=0;};
  function takeOver(){if(game.mode==='autoplay'){game.setMode('manual');controls.toast('已切回手动接管');}}
  function draw(){controls.paint(game.ui());game.scene.draw(game.physics,game.refugees.people,game.log.ticks);controls.present(game.scene.renderer.domElement);}
  function restart(){game.restart();controls.reset();syncClock();draw();}
  function startReplay(log:RunLog|string){game.startReplay(log);controls.reset();syncClock();draw();}
  function setMode(mode:Mode){if(mode==='replay'){startReplay(game.replaySource());return;}game.setMode(mode);controls.reset();draw();}
  const controls:Controls=new Controls(canvas,{takeOver,toggleMode:()=>setMode(game.mode==='autoplay'?'manual':'autoplay'),replay:()=>startReplay(game.replaySource()),restart,exportLog:()=>game.exportLog()});
  const input=()=>controls.frame();
  function stepFixed(ticks:number){if(!Number.isSafeInteger(ticks)||ticks<0)throw Error('ticks 必须是非负整数');for(let i=0;i<ticks;i++){if(!game.step(input))break;}syncClock();draw();return game.getState();}
  const debug={getScaleReport:()=>game.getScaleReport(),getState:()=>game.getState(),setBallTier:(n:number)=>{game.setLevel('ball',n);draw();},setShedLevel:(n:number)=>{game.setLevel('shed',n);draw();},setMode,restart,exportLog:()=>game.exportLog(),startReplay,setExternalInput:(frame:InputFrame|null)=>{if(frame&&(frame.moveX||frame.moveZ||frame.confirm))takeOver();game.setExternalInput(frame);},stepFixed,startCanvasRecording:()=>{controls.startCanvasRecording();draw();},stopCanvasRecording:()=>controls.stopCanvasRecording()};
  Object.assign(window,{__GAME_DEBUG__:debug});draw();
  function animate(now:number){bank+=Math.min(.2,Math.max(0,(now-clock)/1000));clock=now;while(bank>=FIXED_DT){bank-=FIXED_DT;if(!game.step(input)){bank=0;break;}}draw();requestAnimationFrame(animate);}
  document.addEventListener('visibilitychange',syncClock);requestAnimationFrame(animate);
}
void start().catch(error=>{const e=document.getElementById('toast');if(e)e.textContent='游戏初始化失败 · '+String(error instanceof Error?error.message:error);console.error(error);});
