import {makeSim,stateSha,DT} from './sim.js';
import {createView} from './view/index.js';
import {liveAudio,offlineWav} from './foley.js';
import {controls} from './input.js';
import {adBridge} from './adapters.js';

export async function start(spec,rules,assets) {
  const query=new URLSearchParams(location.search), studio=query.get('studio')==='1';
  const seed=Number(query.get('seed')??spec.seed??1);
  let sim=makeSim(rules,spec,seed), audio, manual=false, active=true, audible=true;
  const canvas=document.querySelector('canvas');
  const view=await createView(canvas,spec,assets,{studio,capture:studio});
  let cta=false, lastScene, lastFrame=0, accumulator=0;
  const openStore=adBridge(window,host=>{
    active=host.ready && host.visible; audible=host.audio;
    if(!active || !audible) audio?.suspend();
    else audio?.unlock();
  });
  function unlock(){if(!studio && audible){audio??=liveAudio(seed);audio.unlock();}}
  function replay(){
    sim=makeSim(rules,spec,seed); manual=false;cta=false;
    input.clear();lastFrame=accumulator=0; draw([]);
  }
  const input=controls(canvas,spec.controls,()=>{
    if(!active)return false;
    manual=true;unlock();return true;
  },(u,v)=>{
    if(!cta || u<.16 || u>.84 || v<.66 || v>.78)return false;
    if(!openStore(window.K2_CLICK_URL||spec.clickUrl)) replay();
    return true;
  });
  function draw(events){
    lastScene=rules.scene(sim.state,spec);
    if(!studio && !manual && sim.state.tick<150 && spec.controls?.hint)
      lastScene.hud={...lastScene.hud,subtitle:spec.controls.hint};
    view.render(lastScene,events,sim.state.tick);
  }
  function stepFixed(dt) {
    const n=sim.events.length,t=sim.state.tick+1;
    sim.step(manual?input.read(t):null,dt);
    const events=sim.events.slice(n);
    if(events.some(e=>e.kind==='cta')) cta=true;
    draw(events);
    if(active && audible) audio?.tick(t,events);
  }
  function setViewport(w,h,rig){
    if(!Number.isInteger(w)||!Number.isInteger(h)||Math.min(w,h)<=0) throw RangeError('invalid viewport');
    view.resize(w,h,rig);draw([]);
  }
  function resize(){setViewport(innerWidth,innerHeight);}
  resize();
  if (!studio) {
    window.addEventListener('resize',resize);
    const frame=now=>{
      if(active && !document.hidden) {
        accumulator+=lastFrame ? Math.min(.1,(now-lastFrame)/1000) : 0;
        while(accumulator>=DT){stepFixed(DT);accumulator-=DT;}
      }
      lastFrame=now;requestAnimationFrame(frame);
    };
    requestAnimationFrame(frame);
  }
  window.__STUDIO__={
    stepFixed,setViewport,exportAudioEvents:()=>structuredClone(sim.events),
    getStateSha:()=>stateSha(sim.state),
    getMetrics:()=>({...view.metrics(),tick:sim.state.tick,manual,audioState:audio?.state()??'locked'})
  };
  if(studio) {
    window.__STUDIO_AUDIO__={renderWav:seconds=>offlineWav(sim.events,seconds,seed)};
    window.__REPLAY__={inputs:()=>structuredClone(sim.track),snapshot:()=>structuredClone(sim.state),
      scene:()=>lastScene};
  }
}
