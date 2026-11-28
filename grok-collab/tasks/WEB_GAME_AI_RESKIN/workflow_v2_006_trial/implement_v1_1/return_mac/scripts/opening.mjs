import { readFile, writeFile, mkdir } from "node:fs/promises";
import { createRequire } from "node:module";
import { resolve } from "node:path";
import { SVGRenderer } from "three/addons/renderers/SVGRenderer.js";
import * as T from "three";
import R from "@dimforge/rapier3d-compat";
import { start } from "../src/main.ts";
import { jsonLines } from "../src/run/record.ts";

const canvasPackage=process.env.OPENING_CANVAS_PACKAGE ?? "@napi-rs/canvas";
const {createCanvas,loadImage,GlobalFonts}=createRequire(import.meta.url)(canvasPackage);
GlobalFonts.loadSystemFonts();
const width=1080,height=1920;
const frames=new Set([0,36,72,108,180]);

class SvgNode {
  constructor(name){
    this.name=name;
    this.attributes={};
    this.style={};
    this.childNodes=[];
  }
  setAttribute(key,value){this.attributes[key]=String(value)}
  appendChild(node){this.childNodes.push(node)}
  removeChild(node){this.childNodes.splice(this.childNodes.indexOf(node),1)}
  xml(){
    const attrs=Object.entries(this.attributes).map(([k,v])=>" "+k+'="'+v+'"').join("");
    return "<"+this.name+attrs+">"+this.childNodes.map(node=>node.xml()).join("")+"</"+this.name+">";
  }
}
globalThis.document={createElementNS:(_ns,name)=>new SvgNode(name)};
const svg=new SVGRenderer();
svg.setQuality("high");
svg.setPrecision(2);
svg.domElement.setAttribute("xmlns","http://www.w3.org/2000/svg");
const hud=createCanvas(width,height);
let enabled=true;
let last;
let renderChecks=0;
const backend={
  setSize:(w,h)=>svg.setSize(w,h),
  render(scene,camera){
    last={scene,camera};
    renderChecks++;
    svg.render(scene,camera);
  },
};
const game=await start({read:readFile,mode:"manual",view:{backend,overlay:hud,skin:"default",width,height}});
const output=resolve("evidence/opening");
await mkdir(output,{recursive:true});

async function saveFrame(tick){
  const canvas=createCanvas(width,height);
  const ctx=canvas.getContext("2d");
  ctx.fillStyle=svg.domElement.style.backgroundColor??"#43504d";
  ctx.fillRect(0,0,width,height);
  const markup=svg.domElement.xml();
  const pic=await loadImage(Buffer.from(markup));
  ctx.drawImage(pic,0,0);
  ctx.drawImage(hud,0,0);
  const filename="frame-"+String(tick).padStart(3,"0")+".png";
  await writeFile(resolve(output,filename),canvas.toBuffer("image/png"));
}
const { view,sim }=game;
const plan=sim.inputs.layout;
const pad=sim.pads.get("warehouse-upgrade");
const midRay=new T.Raycaster();
const circlePoints=[[0,0]];
for(const r of [0.34,0.68,1]){
  for(let i=0;i<16;i++){
    const angle=Math.PI*2*i/16;
    circlePoints.push([pad.radius*r*Math.cos(angle),pad.radius*r*Math.sin(angle)]);
  }
}
const rows=[];
const directRapier=[];
const south=sim.entities.get("boundary/south");
const northFaceZ=south.origin.z-sim.inputs.scale.wall.brick[2]/2;
const southFaceZ=south.origin.z+sim.inputs.scale.wall.brick[2]/2;
const padVisual=view.visuals.get(pad.id);
const padTop=new T.Box3().setFromObject(padVisual).max.y;
let firstHitCount=0;
let viewportCount=0;
let probeCount=0;
let maxNorthCrossY=-Infinity;
let maxSouthCrossY=-Infinity;
let silhouetteBounds={};
let cameraProof;

for(let tick=0;tick<=180;tick++){
  enabled=frames.has(tick);
  game.clock.frame(tick*1000/60);
  if(game.sim.tick!==tick) throw new Error("预览跳 tick "+[game.sim.tick,tick]);

  const camera=last.camera;
  const direction=camera.getWorldDirection(new T.Vector3());
  const slope=direction.y/direction.z;
  const visible=[];
  last.scene.traverseVisible(object=>{if(object.isMesh) visible.push(object)});
  const interceptions={};
  let minNorthY=Infinity,maxNorthY=-Infinity,minSouthY=Infinity,maxSouthY=-Infinity;
  for(const [i,[dx,dz]] of circlePoints.entries()){
    const endpoint=new T.Vector3(pad.x+dx,padTop,pad.z+dz);
    const projected=endpoint.clone().project(camera);
    if(Math.abs(projected.x)<=1&&Math.abs(projected.y)<=1&&Math.abs(projected.z)<=1) viewportCount++;
    probeCount++;
    midRay.setFromCamera(projected,camera);
    const hit=midRay.intersectObjects(visible,false)[0];
    const label=hit?view.idOf(hit.object):null;
    interceptions[label??"none"]=(interceptions[label??"none"]??0)+1;
    if(label===south.id) firstHitCount++;
    const northCrossY=endpoint.y+(northFaceZ-endpoint.z)*slope;
    const southCrossY=endpoint.y+(southFaceZ-endpoint.z)*slope;
    minNorthY=Math.min(minNorthY,northCrossY);
    maxNorthY=Math.max(maxNorthY,northCrossY);
    minSouthY=Math.min(minSouthY,southCrossY);
    maxSouthY=Math.max(maxSouthY,southCrossY);
    if(enabled&&[0,33,37,41,45].includes(i)){
      const ray=new R.Ray(midRay.ray.origin,midRay.ray.direction);
      const maximum=midRay.ray.origin.distanceTo(endpoint);
      const distances=south.colliders.map(c=>c.castRay(ray,maximum,true)).filter(n=>n>=0);
      directRapier.push({tick,point:endpoint.toArray(),first_hit:label,ray_distance_m:distances.length?Math.min(...distances):null});
    }
  }
  maxNorthCrossY=Math.max(maxNorthCrossY,maxNorthY);
  maxSouthCrossY=Math.max(maxSouthCrossY,maxSouthY);
  const actorProof={};
  for(const id of ["A-skeleton-1","A-refugee"]){
    const node=view.visuals.get(id);
    const actor=sim.actors.get(id);
    const box=new T.Box3().setFromObject(node);
    const data={
      full_model_max_z:box.max.z,
      capsule_max_z:actor.collider.translation().z+actor.collider.radius(),
    };
    actorProof[id]=data;
    if(!silhouetteBounds[id])silhouetteBounds[id]={full_model_max_z:-Infinity,capsule_max_z:-Infinity};
    for(const [key,val] of Object.entries(data))silhouetteBounds[id][key]=Math.max(silhouetteBounds[id][key],val);
  }
  const hand=view.fingers.get("A-refugee");
  const q=hand.y-hand.z*slope;
  rows.push({
    tick,first_hits:interceptions,north_face_y:[minNorthY,maxNorthY],south_face_y:[minSouthY,maxSouthY],
    actor_north_bounds:actorProof,refugee_hand_tip:hand.toArray(),refugee_hand_q:q,
  });
  if(enabled){
    await saveFrame(tick);
    const capture={
      tick,position:camera.position.toArray(),direction:direction.toArray(),
      pitch_deg:T.MathUtils.radToDeg(Math.atan2(-direction.y,Math.hypot(direction.x,direction.z))),
      ortho:[camera.left,camera.right,camera.bottom,camera.top],zoom:camera.zoom,
    };
    if(!cameraProof)cameraProof=capture;
  }
}
if(firstHitCount!==probeCount||viewportCount!==probeCount||directRapier.some(cast=>cast.ray_distance_m===null)){
  throw new Error("首屏冻结遮挡复核与预期证据不一致");
}
const run=await game.evidence();
const slope=cameraProof.direction[1]/cameraProof.direction[2];
const wholeDiskMaxAtNorth=padTop+(northFaceZ-(pad.z-pad.radius))*slope;
const wholeDiskMaxAtSouth=padTop+(southFaceZ-(pad.z-pad.radius))*slope;
const wholeDiskMinAtNorth=(northFaceZ-(pad.z+pad.radius))*slope;
const report={
  check:"frozen_warehouse_upgrade_pad_occluded",
  source:["CREATIVE_PLAN.md:48","TECH_PLAN.md:73","TECH_PLAN.md:75","TECH_PLAN.md:129"],
  renderer:"Three.js SVGRenderer with the runtime render scene and orthographic camera; sampled PNGs composed with the runtime HUD",
  camera:cameraProof,
  measurement:"Raycaster through actual warehouse-upgrade pad footprint on each submitted tick frame; sample rays checked against Rapier wall pieces",
  wall:{
    entity:south.id,north_face_z:northFaceZ,south_face_z:southFaceZ,wall_top:sim.inputs.scale.wall.top,
    runtime_colliders:south.colliders.length,
  },
  pad:{entity:pad.id,center:[pad.x,0,pad.z],radius:pad.radius,actual_geometry_top:padTop},
  whole_pad_ray_bounds:{
    formula:"Y_at_Z = Y_pad + (Z_wall - Z_pad) * (camera_direction_y / camera_direction_z)",
    north_face_min_y:wholeDiskMinAtNorth,north_face_max_y:wholeDiskMaxAtNorth,
    south_face_max_y:wholeDiskMaxAtSouth,shortfall_below_wall_top_at_north:sim.inputs.scale.wall.top-wholeDiskMaxAtNorth,
  },
  sample_ticks:[0,180],png_ticks:[...frames],per_tick:circlePoints.length,ray_count:probeCount,
  in_camera_viewport_count:viewportCount,first_hit_south_wall_count:firstHitCount,
  sampled_max_north_cross_y:maxNorthCrossY,sampled_max_south_cross_y:maxSouthCrossY,
  checked_rapier_rays:directRapier,actual_npc_north_bounds:silhouetteBounds,
  ticks:rows,
};
await writeFile(resolve(output,"geometry.json"),JSON.stringify(report,null,2)+"\n");
await writeFile(resolve(output,"runtime.json"),JSON.stringify({...run.runtime,render_backend:"Three.js SVGRenderer",png_ticks:[...frames]},null,2)+"\n");
await writeFile(resolve(output,"gameplay.json"),game.assembled.gameplayBytes);
await writeFile(resolve(output,"input.jsonl"),run.inputs);
await writeFile(resolve(output,"ticks.jsonl"),jsonLines(run.ticks));
console.log(JSON.stringify({
  tick:sim.tick,rendered:renderChecks,pitch:cameraProof.pitch_deg,
  viewportCount,probeCount,firstHitCount,wholeDiskMaxAtNorth,wholeDiskMaxAtSouth,
  rapierSamples:directRapier.length,silhouetteBounds,
}));
