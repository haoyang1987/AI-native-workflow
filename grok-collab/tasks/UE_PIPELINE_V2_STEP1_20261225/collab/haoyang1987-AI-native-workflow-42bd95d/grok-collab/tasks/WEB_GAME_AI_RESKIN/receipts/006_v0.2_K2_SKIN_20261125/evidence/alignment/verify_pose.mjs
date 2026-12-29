// Run from any directory with Node 24 and python3 + Pillow.
// Optional first argument: an input-v1 recording, relative to the task directory.
import * as T from '../../out/node_modules/three/build/three.module.js';
import {readFile,writeFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {createK2Skin} from '../../out/src/k2-skin.js';
import {streetFloorHeight} from '../../out/src/art.js';
import {createSimulation,DT} from '../../out/src/sim.js';
import {AutoBot} from '../../out/src/bot.js';
import {ReplayPlayer} from '../../out/src/input.js';

const task = new URL('../../',import.meta.url);
const localFile = name => new URL(name,task);
const read = name => readFile(localFile(name));
const sha = buffer => createHash('sha256').update(buffer).digest('hex');
const inputPath=process.argv[2] || 'evidence/browser/k2-record-inputs.json';
const manualPath='evidence/browser/manual-inputs.json';
const files={};
for (const name of [
  'out/assets/k2/hero.glb','out/assets/k2/survivor.glb','out/src/k2-skin.js',
  'out/src/art.js','out/src/sim.js','out/src/bot.js','out/src/input.js','out/index.html',inputPath,manualPath
]) files[name]=sha(await read(name));
const input=JSON.parse(await read(inputPath)), manual=JSON.parse(await read(manualPath));

// GLTFLoader's browser APIs are backed by local files/Blob URLs. Decode the
// two embedded JPEGs with Pillow. This probe measures geometry without WebGL.
const NativeRequest=globalThis.Request, nativeFetch=globalThis.fetch;
globalThis.Request=class extends NativeRequest {
  constructor(resource,options) {
    super(typeof resource==='string' && !URL.canParse(resource) ? new URL(resource,'http://alignment.invalid/') : resource,options);
  }
};
globalThis.fetch=async (request,...rest) => {
  const url=new URL(request.url ?? request);
  if (url.protocol==='blob:') return nativeFetch(request,...rest);
  if (url.host!=='alignment.invalid' || !/^\/assets\/k2\/(hero|survivor)\.glb$/.test(url.pathname)) throw Error('非本地白名单资源');
  return new Response(await read('out'+url.pathname));
};
globalThis.self=globalThis;
globalThis.ProgressEvent=class {constructor(type,options){this.type=type;Object.assign(this,options);}};
globalThis.createImageBitmap=async blob => {
  const decode=spawnSync('python3',['-c',[
    'import io,sys,json','from PIL import Image','im=Image.open(io.BytesIO(sys.stdin.buffer.read()))',
    'im.load()','print(json.dumps(dict(width=im.width,height=im.height)))'
  ].join('\n')],{input:Buffer.from(await blob.arrayBuffer()),encoding:'utf8'});
  if (decode.status!==0) throw Error(decode.stderr);
  return {...JSON.parse(decode.stdout), close(){}};
};

const scene=new T.Scene(), camera=new T.OrthographicCamera(-4.41,4.41,7.84,-7.84,.1,75);
const focus=new T.Vector3(.12,.36,-.11);
camera.position.copy(focus).add(new T.Vector3(4,16.4,13.1));camera.lookAt(focus);camera.updateMatrixWorld();
const skin=createK2Skin(scene,camera,{width:540,height:960},streetFloorHeight);
const ready=await skin.select('k2');
if (ready.active!=='k2') throw Error(ready.error);
let hero,civilian;
scene.traverse(o => {if (o.isSkinnedMesh) hero=o; else if (o.isMesh) civilian=o;});

// Keep the actual indexed surface triangles whose vertices are influenced
// chiefly by the right wrist / thumbs / fingers. Measure surface and bone grip independently.
const handJoints=new Set(hero.skeleton.bones.flatMap((b,i)=>/^(?:Wrist|.*Finger[0-9]+)_R$/.test(b.name) ? [i] : []));
const {skinWeight,skinIndex}=hero.geometry.attributes, index=hero.geometry.index;
const handVertex=i=>{
  let sum=0;
  for(let k=0;k<4;k++) if(handJoints.has(skinIndex.getComponent(i,k))) sum+=skinWeight.getComponent(i,k);
  return sum>=.5;
};
const handFaces=[];
for(let t=0;t<index.count;t+=3) {
  const a=index.getX(t),b=index.getX(t+1),c=index.getX(t+2);
  if(handVertex(a)||handVertex(b)||handVertex(c)) handFaces.push([a,b,c]);
}
if(!handFaces.length) throw Error('未找到右手表面三角形');
const heroWorld=Array.from({length:hero.geometry.attributes.position.count},()=>new T.Vector3());
const p=new T.Vector3(),tri=new T.Triangle(),closest=new T.Vector3(),anchor=new T.Vector3(),normal=new T.Vector3();
function geometryMeasures(state) {
  let heroGap=Infinity,survivorGap=Infinity,surfaceDistance=Infinity,signedSurface=0;
  for(let i=0;i<heroWorld.length;i++) {
    const v=hero.getVertexPosition(i,heroWorld[i]).applyMatrix4(hero.matrixWorld);
    heroGap=Math.min(heroGap,v.y-streetFloorHeight(v.x,v.z));
  }
  for(let i=0;i<civilian.geometry.attributes.position.count;i++) {
    civilian.getVertexPosition(i,p).applyMatrix4(civilian.matrixWorld);
    survivorGap=Math.min(survivorGap,p.y-streetFloorHeight(p.x,p.z));
  }
  anchor.copy(state.hand);
  for(const [a,b,c] of handFaces) {
    tri.set(heroWorld[a],heroWorld[b],heroWorld[c]).closestPointToPoint(anchor,closest);
    const distance=closest.distanceTo(anchor);
    if(distance < surfaceDistance) {
      surfaceDistance=distance;
      signedSurface=distance*Math.sign(tri.getNormal(normal).dot(p.copy(anchor).sub(closest)));
    }
  }
  return {heroGap,survivorGap,surfaceDistance,signedSurface};
}
function peaks(rows) {
  const peak=key=>{
    const worst=rows.reduce((best,r)=>Math.abs(r[key])>Math.abs(best[key]) ? r : best);
    return {meters:worst[key],tick:worst.tick,motion:worst.motion};
  };
  const grip=rows.map(r=>r.gripErrorM).sort((a,b)=>a-b);
  return {ticks:rows.length,palmAnchorMedianM:grip[Math.floor(grip.length/2)],palmAnchorPeak:peak('gripErrorM'),
    rightHandSurfaceToAnchorPeak:peak('surfaceDistance'),
    rightHandSurfaceSignedRange:[Math.min(...rows.map(r=>r.signedSurface)),Math.max(...rows.map(r=>r.signedSurface))],
    rightHandOutsideFacingFrames:rows.filter(r=>r.signedSurface>0).length,heroContactToFloorPeak:peak('heroGap'),
    survivorContactToFloorPeak:peak('survivorGap'),minHeroSoleY:Math.min(...rows.map(r=>r.heroSoleY)),
    maxHeroSoleY:Math.max(...rows.map(r=>r.heroSoleY)),minSurvivorSoleY:Math.min(...rows.map(r=>r.survivorSoleY)),
    maxSurvivorSoleY:Math.max(...rows.map(r=>r.survivorSoleY))};
}
async function run(source,seed,ticks,sample) {
  const sim=await createSimulation(seed),rows=[];
  for(let n=0;n<ticks;n++) {
    const state=sim.getState();
    skin.draw(state);
    const pose=skin.info().pose;
    rows.push({tick:state.tick,motion:pose.motion,gripErrorM:pose.gripErrorM,
      heroSoleY:pose.heroSoleY,survivorSoleY:pose.survivorSoleY,...geometryMeasures(state)});
    if(n+1<ticks) {sim.applyInput(sample(state));sim.step(DT);}
  }
  const all=peaks(rows),byMotion={};
  for(const motion of ['Idle','Run']) {const group=rows.filter(r=>r.motion===motion);if(group.length) byMotion[motion]=peaks(group);}
  const state=sim.getState();
  const firstEvents={};
  for(const {type,tick} of state.events) if(firstEvents[type]===undefined) firstEvents[type]=tick;
  sim.dispose();
  return {source,seed,firstEvents,all,byMotion};
}
const bot=new AutoBot(),replay=new ReplayPlayer(input),manualReplay=new ReplayPlayer(manual);
const cases=[
  await run('AutoBot 先跑 600 tick，随后持续原地甩链，总计 900 帧',606,900,state=>
    state.tick<600 ? bot.sample(state) : {x:0,z:0,swing:true}),
  await run('浏览器清洁录制下载的逐键输入，从 tick 0 验到最后一帧',input.seed,input.ticks+1,
    state=>replay.sample(state)),
  await run('浏览器手动键盘记录，从 tick 0 验到最后一帧',manual.seed,manual.ticks+1,
    state=>manualReplay.sample(state))
];
skin.dispose();
const result=cases.every(c=>Math.abs(c.all.heroContactToFloorPeak.meters)<1e-5 &&
  Math.abs(c.all.survivorContactToFloorPeak.meters)<1e-5 && c.all.palmAnchorPeak.meters<.035);
const output={stage:'K2_SKIN',result:result?'PASS':'PARTIAL',utc:new Date().toISOString(),
  method:'同一运行时 Three.js GLTFLoader、AnimationMixer、肩肘 IK 及冻结物理。逐帧全量蒙皮顶点重算英雄/幸存者到可见地坪的最小间隙。右手表面距离直接由右腕、手指加权的三角面求最近点。表面带符号距离采用最近三角面的外法向，负值表示锚点在该面内侧。数值探针无 WebGL，实际像素与视频见 evidence/browser/。',
  units:'米',sourceHashes:files,handTriangleCount:handFaces.length,assets:ready.assets,cases,
  limits:'掌锚误差测量腕褶至中指根之间的掌握点。表面最近点距离受手掌厚度和源文件的握持姿态影响，不能表明每根手指扣住链环。地坪按冻结场景铺面顶高并对边缘过渡；未模拟每道砖缝及倒角。静态幸存者保留原网格斜垂双臂，无走路骨骼。'};
await writeFile(new URL('pose-audit.json',import.meta.url),JSON.stringify(output,null,2)+'\n');
console.log(JSON.stringify(cases.map(c=>c.all),null,2));
if(!result) process.exitCode=1;
