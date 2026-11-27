import type { InputFrame, Mode } from './game/InputLog';
import type { PadPreview } from './game/PadController';
export interface UIState { mode:Mode; coins:number; bricks:number; cap:number; refugeesRescued:number; ballTier:number; shedLevel:number; wallsBroken:number; area:string; victory:boolean; preview:PadPreview|null }
interface Commands { takeOver():void; toggleMode():void; replay():void; restart():void; exportLog():unknown }
const el=(id:string)=>document.getElementById(id)!;
const movement=['KeyW','KeyA','KeyS','KeyD','ArrowUp','ArrowLeft','ArrowDown','ArrowRight'];
const action=(k:string)=>k==='Space'||k==='KeyE';
function download(url:string,name:string){const a=document.createElement('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();}
export class Controls {
  private canvas:HTMLCanvasElement;
  private ctx:CanvasRenderingContext2D;
  private keys=new Set<string>(); private pulse=false;
  private pointer:number|null=null;private x=0;private z=0;private timer=0;
  private ui:UIState|null=null;private feed:HTMLCanvasElement|null=null;
  private rec:MediaRecorder|null=null;private result:Promise<string>|null=null;
  constructor(canvas:HTMLCanvasElement,cmd:Commands){
    this.canvas=canvas;const ctx=canvas.getContext('2d',{alpha:false});if(!ctx)throw Error('画布初始化失败');this.ctx=ctx;
    window.addEventListener('keydown',e=>{if(e.altKey||e.metaKey||e.ctrlKey||!(movement.includes(e.code)||action(e.code)))return;if(e.code==='Space'&&e.target instanceof HTMLButtonElement&&e.target.closest('nav,#victory'))return;e.preventDefault();if(e.repeat)return;cmd.takeOver();this.keys.add(e.code);if(action(e.code))this.pulse=true;});
    window.addEventListener('keyup',e=>this.keys.delete(e.code));window.addEventListener('blur',()=>this.reset());document.addEventListener('visibilitychange',()=>{if(document.hidden)this.reset();});
    const stick=el('joystick');
    const drag=(e:PointerEvent)=>{if(e.pointerId!==this.pointer)return;const box=stick.getBoundingClientRect(),radius=box.width/2;const dx=(e.clientX-box.left-radius)/(radius*.7),dz=(e.clientY-box.top-radius)/(radius*.7),n=Math.max(1,Math.hypot(dx,dz));this.x=dx/n;this.z=dz/n;stick.querySelector('i')!.style.transform=`translate(${this.x*radius*.56}px,${this.z*radius*.56}px)`;};
    stick.onpointerdown=e=>{if(this.pointer!==null)return;cmd.takeOver();this.pointer=e.pointerId;stick.setPointerCapture(e.pointerId);drag(e);};stick.onpointermove=drag;stick.onlostpointercapture=e=>{if(e.pointerId===this.pointer)this.releaseStick();};
    const press=()=>{cmd.takeOver();this.pulse=true;};el('action').onclick=press;el('buy').onclick=press;
    el('mode').onclick=()=>{cmd.toggleMode();el('mode').blur();};el('replay').onclick=el('v-replay').onclick=()=>cmd.replay();el('restart').onclick=el('v-restart').onclick=()=>cmd.restart();
    el('export').onclick=()=>{const data=cmd.exportLog(),json=typeof data==='string'?data:JSON.stringify(data);const url=URL.createObjectURL(new Blob([json],{type:'application/json'}));download(url,'rift-alley-input.json');setTimeout(()=>URL.revokeObjectURL(url),5000);};
    el('record').onclick=async()=>{try{if(!this.rec)this.startCanvasRecording();else if(this.rec.state!=='inactive')download(await this.stopCanvasRecording(),'rift-alley-9x16.webm');}catch(e){this.toast(e instanceof Error?e.message:'录屏失败');}};
  }
  private releaseStick(){this.pointer=null;this.x=this.z=0;el('joystick').querySelector('i')!.style.transform='';}
  reset(){this.keys.clear();this.releaseStick();this.pulse=false;}
  frame():InputFrame {const key=(a:string,b:string)=>Number(this.keys.has(a)||this.keys.has(b));const x=this.x+key('KeyD','ArrowRight')-key('KeyA','ArrowLeft'),z=this.z+key('KeyS','ArrowDown')-key('KeyW','ArrowUp'),n=Math.max(1,Math.hypot(x,z));const confirm=this.pulse||this.keys.has('Space')||this.keys.has('KeyE');this.pulse=false;return {moveX:x/n,moveZ:z/n,confirm};}
  toast(s:string){clearTimeout(this.timer);el('toast').textContent=s;this.timer=window.setTimeout(()=>{el('toast').textContent='';},1500);}
  paint(ui:UIState){
    this.ui=ui;const put=(id:string,s:string)=>{const n=el(id);if(n.textContent!==s)n.textContent=s;};
    put('coins',`金币 ${ui.coins}`);put('bricks',`砖块 ${ui.bricks}/${ui.cap}`);put('people',`获救 ${ui.refugeesRescued}/3`);put('area',ui.area);
    put('levels',`铁球 ${['小','中','大'][ui.ballTier]}　棚屋 Lv.${ui.shedLevel}　破墙 ${ui.wallsBroken}/12`);put('mode','模式 · '+({manual:'手动',autoplay:'自动玩',replay:'重播'}[ui.mode]));el('victory').hidden=!ui.victory;
    const p=ui.preview;el('pad-preview').hidden=!p;put('action',p?'确认':'挥击');
    if(p){put('facility',p.name+' · '+p.current+(p.max?'（已满级）':' → '+p.next));put('offer',p.max?'已达最高等级':`${p.cost} ${p.resource} · ${p.enough?'资源充足':'资源不足'}`);put('condition',`${p.stopped?'已停稳':'移动中'} · 停稳后按 E/空格 或点击确认`);}
  }
  present(source:HTMLCanvasElement){
    const c=this.ctx,w=this.canvas.width,h=this.canvas.height;c.drawImage(source,0,0,w,h);
    if(!this.rec||!this.ui)return;
    if(this.feed!==source){this.feed?.remove();this.feed=source;source.classList.add('record-feed');el('stage').insertBefore(source,el('hud'));}
    c.save();c.scale(w/540,h/960);c.textBaseline='middle';
    const panel=(x:number,y:number,width:number,height:number)=>{c.fillStyle='rgba(24,40,37,.94)';c.fillRect(x,y,width,height);c.strokeStyle='#ac9e72';c.strokeRect(x+.5,y+.5,width-1,height-1);};
    const line=(s:string,x:number,y:number,size:number,color='#f3efdf')=>{c.fillStyle=color;c.font=`600 ${size}px system-ui,sans-serif`;c.fillText(s,x,y,465);};
    panel(20,20,500,99);line(this.ui.area,38,43,22,'#efd58d');line(['coins','bricks','people'].map(id=>el(id).textContent).join('      '),38,75,21);line(el('levels').textContent||'',38,103,17,'#c7d4c0');
    if(this.ui.preview&&!this.ui.victory){panel(36,640,468,116);line(el('facility').textContent||'',54,666,21,'#efd58d');line(el('offer').textContent||'',54,700,20);line(el('condition').textContent||'',54,733,16,'#c7d4c0');}
    if(this.ui.victory){panel(48,385,444,166);c.textAlign='center';line('全员获救',270,448,45,'#efd58d');line('3 位居民已抵达安全区',270,506,22);}
    c.restore();
  }
  startCanvasRecording(){
    if(this.rec)return;if(!this.canvas.captureStream||typeof MediaRecorder==='undefined')throw Error('此浏览器不支持画布录屏');
    const mimeType=['video/webm;codecs=vp9','video/webm;codecs=vp8','video/webm'].find(t=>MediaRecorder.isTypeSupported(t));if(!mimeType)throw Error('此浏览器缺少 WebM 编码器');
    const stream=this.canvas.captureStream(60);let recorder:MediaRecorder;
    try{recorder=new MediaRecorder(stream,{mimeType,videoBitsPerSecond:5000000});}catch(e){stream.getTracks().forEach(t=>t.stop());throw e;}
    this.rec=recorder;const chunks:Blob[]=[];
    this.result=new Promise<string>((resolve,reject)=>{
      recorder.ondataavailable=e=>{if(e.data.size)chunks.push(e.data);};recorder.onerror=()=>reject(Error('WebM 编码失败'));
      recorder.onstop=()=>{if(!chunks.length){reject(Error('未捕获视频帧'));return;}const reader=new FileReader();reader.onerror=()=>reject(Error('读取视频失败'));reader.onload=()=>resolve(String(reader.result));reader.readAsDataURL(new Blob(chunks,{type:'video/webm'}));};
      recorder.start(250);el('record').textContent='停止 9:16 录屏';
    }).finally(()=>{stream.getTracks().forEach(t=>t.stop());this.rec=null;this.feed?.remove();this.feed=null;el('record').textContent='开始 9:16 录屏';});
    void this.result.catch(e=>this.toast(e instanceof Error?e.message:'录屏失败'));
  }
  stopCanvasRecording():Promise<string>{if(!this.result)return Promise.reject(Error('尚未开始录屏'));if(this.rec?.state==='recording')this.rec.stop();return this.result;}
}
