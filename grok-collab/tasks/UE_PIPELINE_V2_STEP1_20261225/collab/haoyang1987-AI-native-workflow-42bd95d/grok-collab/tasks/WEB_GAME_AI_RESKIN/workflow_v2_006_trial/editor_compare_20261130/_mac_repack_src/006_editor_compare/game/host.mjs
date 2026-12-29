import {initializePhysics,RescueSimulation,quantize} from "./sim.mjs";
import {loadCharacters} from "./characters.mjs";
import {RescueView,createRenderer,loadSurfaces} from "./view.mjs";
import {footprint,inspector} from "./editor.mjs";

const notes=["limits","not_runtime_config","technical_values_to_determine_inside_approved_bounds"];
const enc=new TextEncoder();
async function sha(bytes) {
  return [...new Uint8Array(await crypto.subtle.digest("SHA-256",bytes))].map(n=>n.toString(16).padStart(2,"0")).join("");
}
function sorted(o) {
  if(Array.isArray(o))return o.map(sorted);
  if(o && typeof o==="object")return Object.fromEntries(Object.keys(o).sort().map(k=>[k,sorted(o[k])]));
  return o;
}
async function read(path) {
  const r=await fetch(new URL(path,import.meta.url));if(!r.ok)throw Error(path+" · HTTP "+r.status);
  return r.arrayBuffer();
}
const icon={
  brick:'<path d="m2 8 9-4 11 4-9 5z M2 8v7l11 5 9-5V8 M13 13v7"/>',
  coin:'<circle cx="12" cy="12" r="8"/><path d="m12 8 3 4-3 4-3-4z"/>',
  people:'<circle cx="10" cy="8" r="3"/><path d="M3 20v-2c0-6 14-6 14 0v2 M17 5c4 0 5 6 1 7 M19 15c2 1 2 3 2 5"/>',
  flail:'<path d="m3 4 5 4m0-1 3 4m-1-2 4 4"/><circle cx="17" cy="16" r="5"/>',
  edit:'<path d="M3 18v3h4L20 8l-4-4z M13 7l4 4"/>',
  restart:'<path d="M5 8a8 8 0 1 1-1 7 M5 3v5h5"/>',
  replay:'<path d="M5 8a8 8 0 1 1-1 7 M5 3v5h5 M10 9l6 3-6 3z"/>',
  clean:'<path d="M3 9V4h5 M16 4h5v5 M21 15v5h-5 M8 20H3v-5"/>'
};
const symbol=k=>'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'+icon[k]+'</svg>';
const tool=(id,k,label)=>'<button type="button" data-cmd="'+id+'" title="'+label+'" aria-label="'+label+'">'+symbol(k)+'<span>'+label+'</span></button>';
function markup() {
  return '<div class="r6-frame"><div class="r6-screen"><canvas id="r6-canvas" tabindex="0" aria-label="裂巷救援，按住画面原地甩链"></canvas>'+
    '<div class="r6-hud" aria-label="当前资源"><span title="背砖">'+symbol("brick")+'<b data-stat="bag">0</b></span>'+
    '<span title="金币">'+symbol("coin")+'<b data-stat="bank">0</b></span><span title="归营人数">'+symbol("people")+'<b data-stat="home">0 / 3</b></span></div>'+
    '<div class="r6-notice" role="status"></div><div class="r6-joy" aria-label="拖动摇杆走位，拉到外圈同时甩链"><i></i></div>'+
    '<button type="button" class="r6-swing" aria-label="按住原地甩链">'+symbol("flail")+'<span>甩链</span></button>'+
    '<button type="button" class="r6-menu" data-cmd="menu" aria-label="操作与关卡菜单">☰</button>'+
    '<div class="r6-loading" role="status">正在装载营地与 K2 角色…</div></div></div>'+
    '<aside class="r6-side"><div class="r6-title"><div class="r6-id">关卡 <strong>006</strong></div><h1>裂巷救援</h1></div>'+
    '<div class="r6-order"><h2>当前目标</h2><p data-stat="task">砸开牌楼后的裂墙</p></div>'+
    '<div class="r6-ledger"><div><span>铁球</span><b data-stat="ball">1 档</b></div>'+
    '<div><span>仓棚</span><b data-stat="rack">0 / 8 砖</b></div></div>'+
    '<div class="r6-controls"><h2>操作</h2><p><kbd>WASD</kbd><span>走位</span></p>'+
    '<p><kbd>空格</kbd><span>按住甩链，松手收势</span></p>'+
    '<p class="r6-help">鼠标拖左下摇杆走位，拉到外圈边走边甩。按住场景或右下甩链键，可原地转圈。</p>'+
    '<p class="r6-help">靠近整砖拾取，带回仓棚东侧卸货。在升级地贴内松开摇杆，停稳确认。</p></div>'+
    '<div class="r6-tools">'+tool("restart","restart","重新开始")+tool("replay","replay","重播操作")+
    tool("clean","clean","净画面 · H")+tool("back","edit","返回工坊")+'</div></aside>';
}
function task(sim) {
  if(sim.rescued===3)return "三人已归营，可继续收集和升级";
  if([...sim.people.values()].some(p=>p.phase==="following"))return "带跟上的人，从已开破口回营";
  if(!sim.walls.get("A-front").broken)return "砸开牌楼后的裂墙";
  if(sim.bank>=sim.cfg.ball_upgrade_coin_costs[sim.ballIndex])return "回营，在投币地贴停稳升球";
  for(const room of ["A","B","C"]) {
    const p=sim.people.get(room+"-survivor");
    if(p.phase==="home")continue;
    if(!sim.walls.get(room+"-front").broken)return "砸开 "+room+" 房入口墙，从破口进房";
    if([...sim.enemies.values()].some(e=>e.room===room&&e.alive))return "甩击 "+room+" 房的骷髅，靠近拾币";
    return "靠近 "+room+" 房的待救者";
  }
  return "沿已开巷道回营";
}
export function bindInput(root,onTakeover,command,signal) {
  const keys=new Set(),stick=root.querySelector(".r6-joy"),thumb=stick.firstElementChild;
  let pad=null, vector=[0,0];const held=new Set();
  const listen=(el,name,fn)=>el.addEventListener(name,fn,{signal});
  const clear=()=>{keys.clear();held.clear();pad=null;vector=[0,0];thumb.style.transform="translate(-50%,-50%)";};
  function moveStick(e) {
    const r=stick.getBoundingClientRect(),radius=r.width*.42;
    const dx=(e.clientX-r.left-r.width/2)/radius,dz=(e.clientY-r.top-r.height/2)/radius;
    const mag=Math.hypot(dx,dz), norm=Math.max(1,mag);
    vector=mag<.14?[0,0]:[dx/norm,dz/norm];
    thumb.style.transform="translate(calc(-50% + "+(vector[0]*radius*.64)+"px),calc(-50% + "+(vector[1]*radius*.64)+"px))";
  }
  listen(stick,"pointerdown",e=>{
    if(pad!==null||e.button!==0)return;
    e.preventDefault();onTakeover();pad=e.pointerId;stick.setPointerCapture(pad);moveStick(e);
  });
  listen(stick,"pointermove",e=>{if(e.pointerId===pad)moveStick(e);});
  function drop(e) {
    if(e.pointerId===pad){pad=null;vector=[0,0];thumb.style.transform="translate(-50%,-50%)";}
    held.delete(e.pointerId);
  }
  for(const el of [root.querySelector("canvas"),root.querySelector(".r6-swing")]) {
    listen(el,"pointerdown",e=>{
      if(e.button!==0)return;e.preventDefault();onTakeover();held.add(e.pointerId);el.setPointerCapture(e.pointerId);
    });
  }
  for(const type of ["pointerup","pointercancel","lostpointercapture"])listen(root,type,drop);
  const accepted=["KeyW","KeyA","KeyS","KeyD","ArrowUp","ArrowDown","ArrowLeft","ArrowRight","Space"];
  listen(window,"keydown",e=>{
    if(e.ctrlKey||e.metaKey||e.altKey)return;
    if(e.code==="KeyH"&&!e.repeat){command("clean");return;}
    if(e.code==="Escape"&&!e.repeat){command(root.classList.contains("clean")?"clean":"menu");return;}
    if(!accepted.includes(e.code))return;
    e.preventDefault();onTakeover();keys.add(e.code);
  });
  listen(window,"keyup",e=>{keys.delete(e.code);});
  listen(window,"blur",clear);listen(document,"visibilitychange",()=>{if(document.hidden)clear();});
  listen(root,"click",e=>{const btn=e.target.closest("[data-cmd]");if(btn)command(btn.dataset.cmd);});
  listen(root,"dblclick",()=>{if(root.classList.contains("clean"))command("clean");});
  return {clear,sample(){
    const key=(...codes)=>Number(codes.some(c=>keys.has(c)));
    return quantize(vector[0]+key("KeyD","ArrowRight")-key("KeyA","ArrowLeft"),
      vector[1]+key("KeyS","ArrowDown")-key("KeyW","ArrowUp"),keys.has("Space")||held.size||Math.hypot(...vector)>.82);
  }};
}

export async function prepare() {
  const [levelBytes,configBytes]=await Promise.all([read("../levels/006.json"),read("../inputs/CONFIG_APPROVED_SNAPSHOT.json")]);
  const decode=b=>JSON.parse(new TextDecoder().decode(b)),level=decode(levelBytes),raw=decode(configBytes);
  const cfg=Object.fromEntries(Object.entries(raw).filter(([k])=>!notes.includes(k)));
  if(await sha(configBytes)!=="90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e"||
     Object.keys(cfg).length!==37||await sha(enc.encode(JSON.stringify(sorted(cfg))))!=="6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096")
    throw Error("已批 CONFIG 校验失败");
  let resources=null,active=null;
  const inspect=new URLSearchParams(location.search).has("inspect");
  function issues(doc) {
    const error=text=>[{text}];
    if(doc.rescue?.configSha256!==level.rescue.configSha256||doc.rescue?.revision!==1)return error("关卡的冻结配置引用不符");
    const byId=new Map(doc.objects.map(o=>[o.id,o]));
    for(const o of level.objects) {
      const cur=byId.get(o.id);
      if(!cur||Object.keys(o).some(k=>!["x","z","angle","name","team","kind"].includes(k)&&cur[k]!==o[k]))
        return error("006 缺少必要物件或形体字段不符 · "+o.id);
    }
    if(byId.size!==level.objects.length)return error("006 试玩仅支持本关已登记的物件类型");
    return [];
  }
  function stop() {
    if(!active)return;
    const a=active;active=null;a.abort.abort();cancelAnimationFrame(a.raf);a.view?.dispose();a.sim?.dispose();a.renderer?.dispose();
    a.root.remove();document.body.classList.remove("rescue-playing");
  }
  function start(doc,back) {
    stop();
    const root=document.createElement("main");root.id="rescue006";root.innerHTML=markup();
    document.body.append(root);document.body.classList.add("rescue-playing");
    const a={root,doc,abort:new AbortController(),sim:null,view:null,raf:0,trace:[],replay:null,
      paused:document.hidden,acc:0,previous:null,frames:0,inputs:0,ready:false};
    active=a;
    const label=k=>root.querySelector('[data-stat="'+k+'"]');
    const hud=Object.fromEntries(["bag","bank","home","task","ball","rack"].map(k=>[k,label(k)]));
    const notice=root.querySelector(".r6-notice"), loading=root.querySelector(".r6-loading"),canvas=root.querySelector("canvas");
    const sync=()=>{
      const s=a.sim,values={bag:s.bag.length,bank:s.bank,home:s.rescued+" / 3",task:a.replay?"重播中，触碰场景可接管":task(s),
        ball:(s.ballIndex+1)+" 档",rack:s.rack.length+" / "+cfg.brick_capacities[s.shedTier]+" 砖"};
      for(const [k,x] of Object.entries(values))if(hud[k].textContent!==String(x))hud[k].textContent=x;
      const msg=s.message&&s.message.until>s.tick?s.message.text:"";
      notice.textContent=msg;notice.hidden=!msg;
    };
    let assets;
    function reset(trace=null) {
      a.view?.dispose();a.sim?.dispose();a.view=null;a.sim=null;
      a.sim=new RescueSimulation(doc,cfg);a.view=new RescueView(canvas,a.sim,assets,a.renderer);
      a.trace=[];a.replay=trace;a.frames=0;a.inputs=0;a.acc=0;a.previous=null;a.ready=true;input.clear();
      a.paused=document.hidden;sync();
    }
    function command(cmd) {
      if(cmd==="back"){back();return;}
      if(cmd==="clean"){root.classList.toggle("clean");root.classList.remove("menu-open");return;}
      if(cmd==="menu"){root.classList.toggle("menu-open");return;}
      if(!a.ready)return;
      if(cmd==="restart")reset();
      if(cmd==="replay"&&a.trace.length)reset(a.trace.slice());
      root.classList.remove("menu-open");
    }
    const input=bindInput(root,()=>{if(a.replay){a.replay=null;a.sim.notify("已接管");}},command,a.abort.signal);
    const setPause=on=>{a.paused=on;a.previous=null;a.acc=0;if(on)input.clear();};
    window.addEventListener("blur",()=>setPause(true),{signal:a.abort.signal});
    window.addEventListener("focus",()=>setPause(document.hidden),{signal:a.abort.signal});
    document.addEventListener("visibilitychange",()=>setPause(document.hidden),{signal:a.abort.signal});
    function frame(now) {
      if(active!==a)return;
      try {
        if(!a.paused && a.previous!==null)a.acc+=(now-a.previous)/1000;
        a.previous=now;
        for(let k=0;!a.paused&&a.acc>=cfg.fixed_dt_seconds&&k<18;++k) {
          const q=a.replay?.[a.trace.length]??input.sample();
          a.trace.push(q);if(q.x||q.z||q.swing)a.inputs++;a.sim.update(q);a.view.afterTick();
          if(a.replay && a.trace.length===a.replay.length){a.replay=null;a.sim.notify("重播结束");}
          a.acc-=cfg.fixed_dt_seconds;
        }
        a.view.draw(Math.min(1,a.acc/cfg.fixed_dt_seconds));a.frames++;sync();a.raf=requestAnimationFrame(frame);
      } catch(e) {failed(e);}
    }
    function failed(e) {
      if(active!==a)return;a.ready=false;
      loading.hidden=false;loading.textContent="试玩未启动 · "+e.message;console.error(e);
    }
    resources??=Promise.all([initializePhysics(),loadCharacters(),loadSurfaces()])
      .then(([,k2,surfaces])=>({...k2,surfaces})).catch(e=>{resources=null;throw e;});
    resources.then(async result=>{
      if(active!==a)return;
      const renderer=await createRenderer(canvas);
      if(active!==a){renderer.dispose();return;}
      a.renderer=renderer;assets=result;reset();loading.hidden=true;canvas.focus({preventScroll:true});
      a.raf=requestAnimationFrame(frame);
    }).catch(failed);
  }
  return {level,issues,start,stop,footprint,inspector,get run(){
    const a=active;
    if(!a?.ready)return {ready:false};
    const result={ready:true,...a.sim.summary(),frames:a.frames,active_input_ticks:a.inputs,paused:a.paused};
    if(inspect)Object.assign(result,{events:a.sim.events.slice(),trace:a.trace,skin:{
      hero:a.view.hero.mesh.material.name,hero_model:a.view.hero.model.getObjectByName("SKL-0052")?.name,
      survivors:[...a.view.people.values()].map(m=>m.material.name),hand:a.view.hero.handPosition().toArray(),
      camera:{type:a.view.camera.type,left:a.view.camera.left,right:a.view.camera.right,top:a.view.camera.top,bottom:a.view.camera.bottom}},
      editor_document:a.doc.name,scenario:a.doc.scenario});
    return result;
  }};
}
