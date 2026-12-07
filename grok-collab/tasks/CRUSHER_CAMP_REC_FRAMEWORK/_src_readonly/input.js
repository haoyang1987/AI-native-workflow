export function controls(canvas,unlock){
 const stick=document.querySelector('#stick'),knob=stick.firstElementChild,keys=new Set();let id=null,x0=0,y0=0,dx=0,dy=0;
 const clear=()=>{id=null;dx=dy=0;stick.style.display='none';keys.clear();};
 window.addEventListener('blur',clear);document.addEventListener('visibilitychange',()=>{if(document.hidden)clear();});
 window.addEventListener('pointerdown',unlock,{capture:true});window.addEventListener('keydown',unlock,{capture:true});
 window.addEventListener('keydown',e=>{if(!document.querySelector('dialog').open&&['KeyW','KeyA','KeyS','KeyD','ArrowUp','ArrowLeft','ArrowDown','ArrowRight'].includes(e.code)){e.preventDefault();keys.add(e.code);}});
 window.addEventListener('keyup',e=>keys.delete(e.code));
 canvas.addEventListener('pointerdown',e=>{if(id!==null||e.button!==0)return;id=e.pointerId;x0=e.clientX;y0=e.clientY;canvas.setPointerCapture(id);stick.style.cssText='display:block;left:'+(x0-46)+'px;top:'+(y0-46)+'px';knob.style.transform='';});
 canvas.addEventListener('pointermove',e=>{if(id!==e.pointerId)return;const x=(e.clientX-x0)/37,y=(e.clientY-y0)/37,n=Math.max(1,Math.hypot(x,y));dx=x/n;dy=y/n;knob.style.transform='translate('+dx*29+'px,'+dy*29+'px)';});
 for(const event of ['pointerup','pointercancel','lostpointercapture'])canvas.addEventListener(event,e=>{if(id===e.pointerId){id=null;dx=dy=0;stick.style.display='none';}});
 return {clear,read(){const x=dx+Number(keys.has('KeyD')||keys.has('ArrowRight'))-Number(keys.has('KeyA')||keys.has('ArrowLeft')),y=dy+Number(keys.has('KeyS')||keys.has('ArrowDown'))-Number(keys.has('KeyW')||keys.has('ArrowUp')),n=Math.max(1,Math.hypot(x,y));return [x/n,y/n];}};
}
