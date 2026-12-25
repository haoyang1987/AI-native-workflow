// A pointer that traces a continuous arc becomes a stationary swing. Store
// normalized coordinates here; only the quantized tick rows enter the game.
function steer(p,x,y,now,allowCircle) {
  const r=Math.hypot(x,y), previous=Math.hypot(p.x,p.y);
  if(r<.22)p.circle=false;
  if(allowCircle && !p.circle){
    const angle=Math.atan2(p.x*y-p.y*x,p.x*x+p.y*y);
    if(Math.min(r,previous)<.35 || now-p.time>170 || Math.abs(angle)>=Math.PI/2) p.arc=null;
    else if(angle){
      const a=p.arc;
      if(a && now-a.start<=450 && Math.abs(r-a.r)<=a.r*.35 &&
         (Math.sign(angle)===Math.sign(a.angle)||Math.abs(angle)<Math.PI/36)){
        a.angle+=angle;a.n++;
      }else p.arc={start:p.time,r:previous,angle,n:1};
      if(p.arc.n>=3 && Math.abs(p.arc.angle)>=Math.PI/4){p.circle=true;p.arc=null;}
    }
  }
  Object.assign(p,{x,y,time:now});
}
export function controls(canvas,options={},onInput,onCTA) {
  const pointers=new Map(),keys=new Set();
  const accepted=new Set(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight','KeyW','KeyS','KeyA','KeyD','Space']);
  const clear=()=>{pointers.clear();keys.clear();};
  canvas.oncontextmenu=e=>e.preventDefault();
  canvas.onpointerdown=e=>{
    const u=e.offsetX/canvas.clientWidth,v=e.offsetY/canvas.clientHeight;
    if(onCTA(u,v)||!onInput()) return;
    e.preventDefault();canvas.setPointerCapture(e.pointerId);
    pointers.set(e.pointerId,{ox:e.clientX,oy:e.clientY,x:0,y:0,time:e.timeStamp,
      swing:options.swing && (e.button===2||u>.57),circle:false,arc:null});
  };
  canvas.onpointermove=e=>{
    const p=pointers.get(e.pointerId);if(!p||p.swing)return;
    const radius=Math.max(26,canvas.clientWidth*.13);
    steer(p,(e.clientX-p.ox)/radius,(e.clientY-p.oy)/radius,e.timeStamp,options.swing);
  };
  canvas.onpointerup=canvas.onlostpointercapture=canvas.onpointercancel=e=>pointers.delete(e.pointerId);
  window.addEventListener('keydown',e=>{
    if(accepted.has(e.code) && onInput()){keys.add(e.code);e.preventDefault();}
  });
  window.addEventListener('keyup',e=>keys.delete(e.code));
  window.addEventListener('blur',clear);
  document.addEventListener('visibilitychange',()=>{if(document.hidden)clear();});
  const has=(a,b)=>keys.has(a)||keys.has(b);
  return {clear,read(tick){
    let x=has('ArrowRight','KeyD')-has('ArrowLeft','KeyA'),y=has('ArrowDown','KeyS')-has('ArrowUp','KeyW');
    let swing=options.swing && keys.has('Space');
    for(const p of pointers.values()){
      if(p.swing || p.circle) swing=true;
      else{x+=p.x;y+=p.y;}
    }
    const scale=127/Math.max(1,Math.hypot(x,y));
    return [tick,x*scale,y*scale,Number(!!swing)];
  }};
}
