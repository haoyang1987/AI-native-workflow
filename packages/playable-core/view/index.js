import {cameraFor, project} from './camera.js';
import {makeModel,rgb} from './geometry.js';
import {readActor} from './glb.js';
import {attr,buffer,environment,program} from './gl.js';
import {createHud} from './hud.js';
import {vertex,fragment} from './shaders.js';

const cachedColors=new Map();
function tint(value,full=false) {
  const key=String(value)+'/'+full;
  if(!cachedColors.has(key))cachedColors.set(key,rgb(value).map(n=>full?n:.48+.52*n));
  return cachedColors.get(key);
}
class InstancedMesh {
  constructor(gl,mesh) {
    this.gl=gl;this.vao=gl.createVertexArray();gl.bindVertexArray(this.vao);
    buffer(gl,Float32Array.from(mesh.vertices));
    for(const [i,n,off] of [[0,3,0],[1,3,12],[2,3,24],[3,2,36],[4,1,44]])attr(gl,i,n,48,off);
    this.indices=mesh.indices.length;
    const indices=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,indices);
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,Uint16Array.from(mesh.indices),gl.STATIC_DRAW);
    if(mesh.joints){
      buffer(gl,mesh.joints);attr(gl,8,4,0,0);
      buffer(gl,mesh.weights);attr(gl,9,4,0,0);
    }
    this.instances=new Float32Array(2048*12);
    this.stream=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,this.stream);
    gl.bufferData(gl.ARRAY_BUFFER,this.instances.byteLength,gl.DYNAMIC_DRAW);
    for(let i=0;i<3;i++)attr(gl,5+i,4,48,i*16,true);
    this.count=0;this.clips=mesh.clips;
  }
  add(x,y,z,w,h,d,yaw,color,phase=0,flash=0) {
    const i=this.count*12,a=this.instances;
    if(i>=a.length)throw Error('Instance pool exhausted');
    a[i]=x;a[i+1]=y;a[i+2]=z;a[i+3]=yaw;
    a[i+4]=w;a[i+5]=h;a[i+6]=d;a[i+7]=phase;
    a[i+8]=color[0];a[i+9]=color[1];a[i+10]=color[2];a[i+11]=flash;
    this.count++;
  }
  draw() {
    if(!this.count)return 0;
    const gl=this.gl;gl.bindVertexArray(this.vao);gl.bindBuffer(gl.ARRAY_BUFFER,this.stream);
    gl.bufferSubData(gl.ARRAY_BUFFER,0,this.instances,0,this.count*12);
    gl.drawElementsInstanced(gl.TRIANGLES,this.indices,gl.UNSIGNED_SHORT,0,this.count);
    return 1;
  }
}
function percentile(arr,p) {
  if(!arr.length)return null;
  return [...arr].sort((a,b)=>a-b)[Math.ceil(p*arr.length)-1];
}
const solid=new Set(['hero','survivor','enemy','boss','ball','coin','wall','weapon','gate','building','barricade','masonry']);
const white=[1,1,1];
export async function createView(canvas,spec,assets={},options={}) {
  const gl=canvas.getContext('webgl2',{alpha:false,antialias:false,depth:true,stencil:false,
    preserveDrawingBuffer:!!options.preserveDrawingBuffer,powerPreference:'high-performance'});
  if(!gl)throw Error('WebGL2 unavailable');
  const shader=program(gl,vertex,fragment),drawHud=createHud(gl),env=environment(gl);
  const names=['camera','framing','tick','actor','bones[0]','envmap','atlas','mode','travel','roadTint'];
  const u=Object.fromEntries(names.map(name=>[name,gl.getUniformLocation(shader,name)]));
  const roadTint=spec.skin?.roadTint||spec.skin?.road?rgb(spec.skin.roadTint||spec.skin.road):[.52,.63,.66];
  gl.useProgram(shader);gl.uniform1i(u.envmap,0);gl.uniform1i(u.atlas,1);gl.uniform3fv(u.roadTint,roadTint);
  let c=cameraFor(canvas.width,canvas.height,spec);
  const pools=new Map(),actorInfo={};
  const mesh=(kind)=>{
    if(!pools.has(kind))pools.set(kind,new InstancedMesh(gl,makeModel(kind,spec.skin?.style)));
    return pools.get(kind);
  };
  for(const kind of ['road','building','barricade','wall','gate','weapon','ball','coin','debris','tracer','chain','hero','survivor','enemy','boss','mutant','shadow','ground','lamp','crate','masonry','brick','timber'])mesh(kind);
  for(const [key,src] of Object.entries(assets)){
    if(!['hero','survivor'].includes(key))continue;
    if(!src?.startsWith('data:'))throw Error('Expected embedded GLB: '+key);
    const bytes=Uint8Array.from(atob(src.slice(src.indexOf(',')+1)),c=>c.charCodeAt(0));
    const actor=readActor(bytes.buffer),image=await createImageBitmap(actor.image,{colorSpaceConversion:'none'});
    const texture=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,texture);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,image);gl.generateMipmap(gl.TEXTURE_2D);
    image.close();
    const batch=new InstancedMesh(gl,actor);batch.texture=texture;
    pools.set('glb:'+key,batch);
    actorInfo[key]={joints:actor.joints.length?actor.clips.run[0].length/16:0,clips:Object.keys(actor.clips)};
  }
  let lastTick=-1,holdThrough=-1,heldScene=null,lastImpact=-100,impactTick=-100;
  let maxCalls=0,calls=0,frames=0,holdFrames=0,shakeFrames=0,squashFrames=0;
  const times=[],gpu=[],pending=[];
  const ext=gl.getExtension('EXT_disjoint_timer_query_webgl2');
  const effect=Object.assign({hold:2,shake:.006,squash:.10},spec.juice);
  function resize(w,h,rig) {
    if(canvas.width!==w)canvas.width=w;
    if(canvas.height!==h)canvas.height=h;
    gl.viewport(0,0,w,h);c=cameraFor(w,h,spec,rig);
  }
  function render(scene,events=[],tick=0) {
    const start=performance.now();
    if(tick<lastTick){holdThrough=-1;heldScene=null;impactTick=lastImpact=-100}
    lastTick=tick;
    const impact=events.some(e=>['wall-break','wall-hit','wall_break','break','rescue','boss-mutated','boss-recover','boss-swing','wipe','node','upgrade','hero-down'].includes(e.kind));
    if(impact && tick-lastImpact>=8){
      holdThrough=tick+effect.hold;heldScene=scene;lastImpact=impactTick=tick;
    }
    let poseTick=tick;
    if(tick<holdThrough && heldScene){scene=heldScene;poseTick=lastImpact;holdFrames++}
    const strength=Math.max(0,1-(tick-impactTick)/9);
    const shake=[Math.sin((tick-impactTick)*3.3)*strength*effect.shake,
      Math.cos((tick-impactTick)*2.7)*strength*effect.shake];
    if(strength){shakeFrames++;squashFrames++}
    const focus=scene.focusZ||0, labels=[];
    for(const p of pools.values())p.count=0;
    // Beyond the playable curbs, a second block of cargo depots fills the
    // wider camera rigs. Their street coordinates scroll with the same world.
    const travel=scene.travel||0, chunk=Math.floor(travel/5);
    mesh('ground').add(0,-.12,focus,c.spanX+8,.075,c.spanY/c.pitchSin*2,0,white);
    for(let j=-5;j<=2;j++){
      const index=chunk+j,z=index*5-travel;
      for(const sign of [-1,1]){
        mesh('lamp').add(sign*4.92,.01,z,1.02,2.25,.82,sign>0?Math.PI:0,white);
        if(Math.abs(index+sign)%3===0)mesh('crate').add(sign*5.40,0,z-1,.80,.66,.83,0.15,white);
      }
    }
    for(const sign of [-1,1]){
      for(let lane=0;7.5+lane*3.4<c.spanX/2+2;lane++){
        for(let j=-5;j<=2;j++){
          const k=j+chunk, fac=Math.abs(k+lane*5)%4, z=k*5-travel;
          mesh('building').add(sign*(8.2+lane*3.4),-.03,z,2.65,1.4+fac*.64,4.3,
            (k%2)*Math.PI,tint(['#cbae8f','#799899','#aaa4a0','#777f95'][fac]));
        }
      }
    }
    for(const i of scene.items){
      const x=i.x||0,z=i.z||0,y=i.y||0;
      let w=i.w||.5,h=i.h||1,d=i.d||.5,rot=i.rot||0;
      const p=project(c,x,y,z,focus);
      if(p.x< -w/c.spanX*c.width || p.x>c.width*(1+w/c.spanX) ||
        p.y < -d/c.spanY*c.height || p.y > c.height*(1+(h+d)/c.spanY))continue;
      let kind=i.asset && assets[i.asset]?'glb:'+i.asset:i.kind;
      if(i.mutated && kind==='boss')kind='mutant';
      if(i.label)labels.push(i);
      if(i.kind==='impact-number')continue;
      if(solid.has(i.kind)){
        const sw=Math.max(.3,i.w||.5),sd=Math.max(.32,i.d||.5);
        mesh('shadow').add(x+.065,.014,z+.065,sw*1.34,1,sd*1.65,rot,white);
      }
      const color=tint(i.color,['tracer','chain','field','flare'].includes(kind));
      const seed=typeof i.id==='number'?i.id*1.721:x*3.3+z*.94;
      if(kind==='tracer'){
        const tx=i.x2??x,tz=i.z2??z,dx=tx-x,dz=tz-z;
        mesh(kind).add(x+dx/2,y,z+dz/2,Math.max(.032,w),1,Math.max(.05,Math.hypot(dx,dz)),
          Math.atan2(dx,dz),color);
        continue;
      }
      if(kind.startsWith('glb:')){w=d=h=h/1.75}
      if(i.kind==='hero'&&strength>0){w*=1+effect.squash*strength;h*=1-effect.squash*strength;}
      if(i.kind==='boss')rot+=Math.sin((i.arm||0)*Math.PI*2)*.18;
      mesh(kind).add(x,y,z,w,h,d,rot,kind.startsWith('glb:')?white:color,seed,(i.hit||0)*(i.kind==='boss'?.24:.62));
    }
    if(ext && pending.length && gl.getQueryParameter(pending[0],gl.QUERY_RESULT_AVAILABLE)){
      const disjoint=gl.getParameter(ext.GPU_DISJOINT_EXT);
      if(disjoint){for(const q of pending)gl.deleteQuery(q);pending.length=0}
      else{const q=pending.shift();gpu.push(gl.getQueryParameter(q,gl.QUERY_RESULT)/1e6);gl.deleteQuery(q)}
    }
    let query=null;
    if(ext&&pending.length<8){query=gl.createQuery();gl.beginQuery(ext.TIME_ELAPSED_EXT,query)}
    gl.clearColor(.235,.302,.321,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);gl.depthMask(true);gl.disable(gl.BLEND);
    gl.useProgram(shader);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,env);
    gl.uniform4f(u.camera,c.spanX,c.spanY,c.pitchSin,c.pitchCos);
    gl.uniform4f(u.framing,2*c.heroBottom-1,focus,...shake);
    gl.uniform1f(u.tick,poseTick);gl.uniform1f(u.travel,travel);calls=0;
    for(const [key,p] of pools){
      if(!p.count||key==='shadow'||key==='field')continue;
      const actor=!!p.clips;
      gl.uniform1i(u.actor,actor);
      gl.uniform1i(u.mode,actor?2:key==='road'&&spec.skin?.lookdev?6:(key==='road'||key==='ground')?3:(key==='tracer'||key==='flare')?4:0);
      if(actor){
        const clip=p.clips.run || p.clips.idle;
        gl.uniformMatrix4fv(u['bones[0]'],false,clip[Math.floor(poseTick/2)%clip.length]);
        gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,p.texture);
      }
      calls+=p.draw();
    }
    gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);
    gl.uniform1i(u.actor,0);gl.uniform1i(u.mode,1);calls+=mesh('shadow').draw();
    if(pools.has('field')){gl.uniform1i(u.mode,5);calls+=mesh('field').draw();}
    gl.disable(gl.DEPTH_TEST);
    calls+=drawHud(scene,c,tick,labels,shake);gl.depthMask(true);
    if(query){gl.endQuery(ext.TIME_ELAPSED_EXT);pending.push(query)}
    maxCalls=Math.max(maxCalls,calls);frames++;times.push(performance.now()-start);
    if(times.length>3600)times.shift();
    if(gpu.length>3600)gpu.shift();
  }
  return {resize,render,metrics:()=>({drawCalls:calls,maxDrawCalls:maxCalls,frames,
    cpuRenderP99Ms:percentile(times,.99),gpuRenderP99Ms:percentile(gpu,.99),gpuSamples:gpu.length,
    renderBackend:'webgl2-instanced',contextAttributes:gl.getContextAttributes(),glbActors:actorInfo,
    holdFrames,shakeFrames,squashFrames})};
}
