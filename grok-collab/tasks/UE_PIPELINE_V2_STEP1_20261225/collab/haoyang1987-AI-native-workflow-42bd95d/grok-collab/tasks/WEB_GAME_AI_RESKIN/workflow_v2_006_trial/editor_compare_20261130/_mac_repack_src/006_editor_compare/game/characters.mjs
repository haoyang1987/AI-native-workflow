import * as T from "three";
import {GLTFLoader} from "../vendor/three/examples/jsm/loaders/GLTFLoader.js";

const up=new T.Vector3(0,1,0), sat=x=>Math.min(1,Math.max(0,x));
const at=node=>node.getWorldPosition(new T.Vector3());

export async function loadCharacters() {
  const loader=new GLTFLoader();
  const [hero,civilian]=await Promise.all([
    loader.loadAsync(new URL("../assets/k2/hero.glb",import.meta.url).href),
    loader.loadAsync(new URL("../assets/k2/survivor.glb",import.meta.url).href)
  ]);
  const skinned=hero.scene.getObjectByProperty("isSkinnedMesh",true);
  const mesh=civilian.scene.getObjectByProperty("isMesh",true);
  if (!skinned?.material.map || !mesh?.material.map ||
      !hero.scene.getObjectByName("Wrist_R") || !hero.animations.find(a=>a.name==="idle"))
    throw Error("K2_SKIN 的模型、骨骼或贴图不齐");
  skinned.frustumCulled=false;
  return {hero,skinned,civilian:mesh};
}

function turnBone(bone,q) {
  const parent=bone.parent.getWorldQuaternion(new T.Quaternion());
  bone.quaternion.premultiply(parent.clone().invert().multiply(q).multiply(parent));
  bone.updateWorldMatrix(false,true);
}
function align(bone,child,toward) {
  const start=at(bone), a=at(child).sub(start), b=toward.clone().sub(start);
  if (a.lengthSq()<1e-9||b.lengthSq()<1e-9) return;
  turnBone(bone,new T.Quaternion().setFromUnitVectors(a.normalize(),b.normalize()));
}
function solveLimb(upper,lower,end,target,pole) {
  const a=at(upper), b=at(lower), c=at(end), delta=target.clone().sub(a);
  const l1=a.distanceTo(b),l2=b.distanceTo(c),d=Math.min(l1+l2-.0001,
    Math.max(Math.abs(l1-l2)+.0001,delta.length()));
  if (!(d>.001)) return;
  const axis=delta.normalize(), bend=pole.clone().sub(a);
  bend.addScaledVector(axis,-bend.dot(axis));
  if (bend.lengthSq()<.00001) bend.copy(b).sub(a).addScaledVector(axis,-b.clone().sub(a).dot(axis));
  const along=(l1*l1-l2*l2+d*d)/(2*d);
  const hinge=a.clone().addScaledVector(axis,along).addScaledVector(bend.normalize(),Math.sqrt(Math.max(0,l1*l1-along*along)));
  align(upper,lower,hinge);align(lower,end,a.addScaledVector(axis,d));
}

// A second draw of the very same skinned surface, only where solid scenery is
// in front. The plaid shirt and face stay recognizable in a doorway or under a roof.
function occludedSkin(mesh) {
  const m=mesh.material.clone();
  m.depthFunc=T.GreaterDepth;m.depthWrite=false;m.transparent=true;m.opacity=.72;
  m.stencilWrite=true;m.stencilRef=1;m.stencilFunc=T.NotEqualStencilFunc;m.stencilZPass=T.KeepStencilOp;
  const overlay=new T.SkinnedMesh(mesh.geometry,m);
  overlay.bindMode=mesh.bindMode;overlay.bind(mesh.skeleton,mesh.bindMatrix);
  overlay.matrix.copy(mesh.matrix);overlay.matrix.decompose(overlay.position,overlay.quaternion,overlay.scale);
  overlay.renderOrder=18;overlay.frustumCulled=false;overlay.name="K2 · 遮挡时轮廓";
  mesh.parent.add(overlay);return overlay;
}

export class HeroRig {
  constructor(scene,assets) {
    this.root=new T.Group();this.root.name="hero / K2_SKIN";scene.add(this.root);
    this.model=assets.hero.scene;this.model.position.y=-.012; this.root.add(this.model);
    this.mesh=assets.skinned;this.mesh.castShadow=true;this.mesh.receiveShadow=true;
    this.mesh.material.stencilWrite=true;this.mesh.material.stencilRef=1;this.mesh.material.stencilFunc=T.AlwaysStencilFunc;
    this.mesh.material.stencilZPass=T.ReplaceStencilOp;this.mesh.renderOrder=5;
    this.overlay=occludedSkin(this.mesh);
    this.bones=Object.fromEntries(this.mesh.skeleton.bones.map(b=>[b.name,b]));
    this.mixer=new T.AnimationMixer(this.model);
    this.idle=this.mixer.clipAction(assets.hero.animations.find(c=>c.name==="idle")).play();
    this.run=this.mixer.clipAction(assets.hero.animations.find(c=>c.name==="run")).play();
    this.stance={};
    const bones=this.bones;
    this.procedural=["Chest_M","Hip_R","Hip_L","Knee_R","Knee_L","Shoulder_R","Shoulder_L","Elbow_R","Elbow_L"]
      .map(name=>({bone:bones[name],base:bones[name].quaternion.clone()}));
    this.bag=new T.Group();this.bag.name="背砖";this.root.add(this.bag);
  }
  pose(p,hand,yaw,sim) {
    this.root.position.set(p.x,0,p.z);this.root.rotation.y=yaw+Math.PI;
    const active=sim.effort, moving=Math.min(1,sim.hero.speed/2.25);
    const blend=moving*(1-active*.78);
    for (const {bone,base} of this.procedural) bone.quaternion.copy(base);
    this.idle.setEffectiveWeight(1-blend);this.run.setEffectiveWeight(blend);
    this.mixer.setTime(sim.tick*sim.dt*(.95+.08*blend));
    for (const {bone,base} of this.procedural) base.copy(bone.quaternion);
    this.root.updateMatrixWorld(true);
    const B=this.bones;
    const chestTurn=active*(.28+.11*Math.sin(yaw*2));
    turnBone(B.Chest_M,new T.Quaternion().setFromAxisAngle(up,chestTurn));
    const transform=(x,y,z)=>new T.Vector3(x,y,z).applyAxisAngle(up,yaw).add(this.root.position);
    if (active>.05) {
      const steps=yaw*1.5+sim.walk*4.5;
      for (const [side,sign] of [["R",1],["L",-1]]) {
        const phase=steps+(sign<0?Math.PI:0), support=Math.sin(phase)<0;
        const neutral=transform(sign*.245,.149,sign*.045);
        const state=this.stance[side]||{support:false,anchor:neutral};
        if (support&&!state.support) state.anchor=neutral.clone();
        const target=support?state.anchor:transform(sign*.245,.149+.13*Math.max(0,Math.sin(phase)),-.09*Math.sin(phase));
        const ankle=B["Ankle_"+side];
        solveLimb(B["Hip_"+side],B["Knee_"+side],ankle,at(ankle).lerp(target,active),transform(sign*.30,.41,-.72));
        state.support=support;this.stance[side]=state;
      }
      const left=B.Wrist_L;
      const counter=transform(-.64,1.02+.14*Math.sin(yaw),.23);
      solveLimb(B.Shoulder_L,B.Elbow_L,left,at(left).lerp(counter,active),transform(-.70,.84,.26));
    } else this.stance={};
    solveLimb(B.Shoulder_R,B.Elbow_R,B.MiddleFinger1_R,hand,transform(.86,1.04,.23));
    this.root.updateMatrixWorld(true);
  }
  handPosition() {return at(this.bones.MiddleFinger1_R);}
  release() {
    this.mixer.stopAllAction();this.mixer.uncacheRoot(this.model);
    this.overlay.removeFromParent();this.overlay.material.dispose();
    this.model.removeFromParent();
  }
}

export function civilianGeometry(mesh) {
  const g=mesh.geometry.clone(), pos=g.getAttribute("position");
  const kneel=[],wave=[];
  for (let i=0;i<pos.count;++i) {
    const x=pos.getX(i),y=pos.getY(i),z=pos.getZ(i);
    const height=sat(y/.94), knee=Math.sin(Math.PI*sat(y/.79));
    kneel.push(0,-.59*height,.13*knee+.12*height);
    // The source is a single static mesh. Blend the arm about the shoulder,
    // pinning torso vertices and both feet.
    const w=sat((Math.abs(x)-.20)/.19)*sat((y-.64)/.24)*(x>0?1:0);
    const dx=x-.22,dy=y-1.31,a=1.55;
    wave.push(w*(dx*Math.cos(a)-dy*Math.sin(a)-dx),w*(dx*Math.sin(a)+dy*Math.cos(a)-dy),w*.055);
  }
  g.morphTargetsRelative=true;
  g.morphAttributes.position=[new T.Float32BufferAttribute(kneel,3),new T.Float32BufferAttribute(wave,3)];
  return g;
}

export function makeSkeleton(materials) {
  const root=new T.Group(), moving=new T.Group();root.add(moving);
  const sphere=new T.SphereGeometry(1,12,9),cube=new T.BoxGeometry(1,1,1);
  function shape(parent,geo,mat,x,y,z,w,h,d) {
    const o=new T.Mesh(geo,materials[mat]);o.position.set(x,y,z);o.scale.set(w,h,d);
    o.castShadow=true;o.receiveShadow=true;parent.add(o);return o;
  }
  const bone=(x,y,z,w,h,d)=>shape(moving,sphere,"bone",x,y,z,w,h,d);
  bone(0,1.12,.03,.20,.24,.19);bone(0,.949,.04,.15,.075,.14);
  for (const s of [-1,1]) {
    shape(moving,sphere,"socket",s*.086,1.14,.185,.058,.065,.032);
    shape(moving,sphere,"ember",s*.086,1.14,.214,.019,.021,.01);
    bone(s*.21,.79,0,.072,.075,.072);
    const arm=bone(s*.258,.63,.014,.052,.155,.055);arm.rotation.z=s*.24;
    const fore=bone(s*.298,.46,.07,.050,.12,.045);fore.rotation.x=-.45;
    bone(s*.31,.37,.13,.062,.063,.065);
    const femur=bone(s*.093,.31,0,.06,.17,.059);femur.rotation.x=-.16;
    bone(s*.105,.126,.015,.046,.12,.049);bone(s*.104,.045,.064,.065,.042,.11);
  }
  for(let i=0;i<4;++i) {
    const rib=shape(moving,new T.TorusGeometry(.13-i*.009,.021,6,15,Math.PI*1.86),
      "bone",0,.797-i*.062,.019,1.32,1,.78);rib.rotation.x=Math.PI/2;
  }
  bone(0,.61,-.03,.051,.22,.051);bone(0,.443,0,.15,.076,.083);
  shape(moving,cube,"wrap",0,.46,-.01,.26,.065,.16);
  shape(moving,cube,"socket",0,1.055,.197,.046,.040,.022);
  return {root,moving};
}
