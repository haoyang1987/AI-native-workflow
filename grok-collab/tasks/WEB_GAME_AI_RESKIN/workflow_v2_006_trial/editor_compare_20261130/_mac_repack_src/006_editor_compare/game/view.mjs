import * as T from "three";
import {HeroRig, civilianGeometry, makeSkeleton} from "./characters.mjs";
import {SCALE,rackPosition} from "./geometry.mjs";

const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
const I=new T.Quaternion();
const xyz=p=>V(p.x,p.y,p.z);
const matrix=(p,s,q=I)=>new T.Matrix4().compose(xyz(p),q,xyz(s));
const shade=(color,roughness=.82,metalness=0)=>new T.MeshStandardMaterial({color,roughness,metalness});
export async function loadSurfaces() {
  const names=["stone.jpg","timber.jpg","paving.jpg","gate.png","shed-0.png","shed-1.png","shed-2.png","ball-0.png","ball-1.png","ball-2.png"];
  const entries=await Promise.all(names.map(async name=>{
    const response=await fetch(new URL("../assets/surfaces/"+name,import.meta.url));
    if(!response.ok)throw Error("场景材质加载失败 "+name);
    const image=await createImageBitmap(await response.blob(),{imageOrientation:"flipY",premultiplyAlpha:"none"});
    return [name,image];
  }));
  return Object.fromEntries(entries);
}
function texture(image) {
  const map=new T.Texture(image);map.flipY=false;map.colorSpace=T.SRGBColorSpace;map.anisotropy=4;map.needsUpdate=true;return map;
}
export async function createRenderer(canvas) {
  const renderer=new T.WebGPURenderer({canvas,antialias:true,alpha:false,stencil:true,powerPreference:"high-performance"});
  await renderer.init();
  return renderer;
}
function random(seed) {
  let n=seed;return ()=>{n=(Math.imul(n,1664525)+1013904223)>>>0;return n/4294967296;};
}
function surfaces(images) {
  const stone=texture(images["stone.jpg"]),paving=texture(images["paving.jpg"]),wood=texture(images["timber.jpg"]);
  paving.wrapS=paving.wrapT=T.RepeatWrapping;
  const m={stone:shade(0xffffff),mortar:shade(0x605d55),coping:shade(0xa39780),perimeter:shade(0x67747a),
    ground:shade(0xc9c0a6),timber:shade(0x54463c),wood:shade(0x967753),
    roof:shade(0x547570,.66,.20),roofLight:shade(0x688a80,.66,.20),foundation:shade(0x838681),
    redwood:shade(0x8e4530),brass:shade(0xd0a25a,.48,.55),tile:shade(0x425c5c,.55,.22),
    iron:shade(0x485056,.55,.57), chain:shade(0xabb3ac,.32,.73),ball:shade(0x394854,.36,.63),
    bone:shade(0xdfd4b3),socket:shade(0x393d3d),ember:shade(0xe99846,.45),wrap:shade(0x766150),
    gold:shade(0xffbd4f,.33,.60),fracture:shade(0x4c4037), chip:shade(0xbeb49e)};
  for(const k of ["stone","coping","perimeter","foundation","mortar"]) m[k].map=stone;
  for(const k of ["timber","wood","redwood"]) m[k].map=wood;
  m.ground.map=paving;m.ember.emissive.setHex(0xb54c16);m.ember.emissiveIntensity=.42;
  return m;
}
const stones=[0xc1b49e,0xc7b8a1,0xb0a28f,0xd2c0a6,0xc3af99];
function baseMaterial(key) {return key.startsWith("stone")?"stone":key;}

function padMap(images,id,tier) {
  return texture(images[(id==="ball-pad"?"ball-":"shed-")+tier+".png"]);
}

function readPose(sim) {
  const body=b=>({p:xyz(b.translation()),q:new T.Quaternion().copy(b.rotation())});
  return {hero:xyz(sim.hero.body.translation()),yaw:sim.angle,grip:xyz(sim.grip.translation()),
    cameraZ:sim.cameraZ,ball:body(sim.ball),links:sim.links.map(body)};
}

export class RescueView {
  constructor(canvas,sim,assets,renderer) {
    this.canvas=canvas;this.sim=sim;this.scene=new T.Scene();this.assets=assets;
    this.renderer=renderer;
    this.renderer.setPixelRatio(Math.min(globalThis.devicePixelRatio||1,1.6));
    this.renderer.shadowMap.enabled=true;this.renderer.shadowMap.type=T.PCFSoftShadowMap;
    this.renderer.outputColorSpace=T.SRGBColorSpace;this.renderer.toneMapping=T.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure=1.10;
    this.scene.background=new T.Color(0x697672);
    this.camera=new T.OrthographicCamera(-5.4,5.4,9.6,-9.6,.1,85);
    this.scene.add(new T.HemisphereLight(0xfff0d2,0x798b8c,2.0));
    this.sun=new T.DirectionalLight(0xffe3ab,3.25);this.sun.castShadow=true;
    this.sun.shadow.mapSize.set(1024,1536);
    Object.assign(this.sun.shadow.camera,{left:-10,right:10,top:16,bottom:-16,near:.2,far:48});
    this.sun.shadow.normalBias=.022;this.sun.shadow.bias=-.00045;
    this.scene.add(this.sun,this.sun.target);
    this.materials=surfaces(assets.surfaces);this.unit=new T.BoxGeometry(1,1,1);
    this.groups=new Map();this.enemies=new Map();this.people=new Map();this.drops=new Map();
    this.particles=[];this.cracks=new Map();this.padMeshes={};this.rackVersion="";this.shedTier=-1;
    this.brickMat=this.materials.stone.clone();this.brickMat.color.setHex(stones[1]);
    this.brickGeo=new T.BoxGeometry(...SCALE.brick);
    this.dustGeo=new T.IcosahedronGeometry(1,0);this.rng=random(197);
    this.addParts(sim.parts);this.syncShed();this.addMarkers();
    this.hero=new HeroRig(this.scene,assets);
    this.crowdGeometry=civilianGeometry(assets.civilian);
    for(const enemy of sim.enemies.values()) {
      const skeleton=makeSkeleton(this.materials);skeleton.root.name=enemy.id;
      skeleton.root.position.set(enemy.x,0,enemy.z);skeleton.root.rotation.y=enemy.room==="A"?.1:-.14;
      if(enemy.id==="A-skel-1")skeleton.moving.scale.set(1,.86,.95);
      this.scene.add(skeleton.root);this.enemies.set(enemy.id,skeleton);
    }
    for(const p of sim.people.values()) {
      const mesh=new T.Mesh(this.crowdGeometry,assets.civilian.material);
      mesh.castShadow=true;mesh.receiveShadow=true;mesh.name=p.id+" / K2_SKIN";mesh.frustumCulled=false;
      this.scene.add(mesh);this.people.set(p.id,mesh);
    }
    const linkGeo=new T.TorusGeometry(.077,.021,7,16);
    this.chain=sim.links.map((_,i)=>{
      const link=new T.Group(), ring=new T.Mesh(linkGeo,this.materials.chain);
      ring.scale.set(.83,1.43,.95);ring.rotation.y=i%2?Math.PI/2:0;
      ring.castShadow=true;link.add(ring);this.scene.add(link);return link;
    });
    this.handle=new T.Mesh(new T.CylinderGeometry(.051,.065,.20,10),this.materials.brass);
    this.scene.add(this.handle);
    this.ball=new T.Group();this.scene.add(this.ball);
    const orb=new T.Mesh(new T.SphereGeometry(1,26,18),this.materials.ball);orb.castShadow=true;this.ball.add(orb);
    const bandGeo=new T.TorusGeometry(.976,.041,7,32);
    for(const ang of [0,Math.PI/2]) {
      const band=new T.Mesh(bandGeo,this.materials.iron);band.rotation.y=ang;this.ball.add(band);
    }
    for(const s of [-1,1]) {
      const rivet=new T.Mesh(new T.CylinderGeometry(.13,.18,.085,8),this.materials.brass);
      rivet.position.y=s*.96;this.ball.add(rivet);
    }
    this.trailPoints=[];this.trailGeo=new T.BufferGeometry();this.trailData=new Float32Array(8*6*3);
    this.trailGeo.setAttribute("position",new T.BufferAttribute(this.trailData,3).setUsage(T.DynamicDrawUsage));
    const trailNormals=new Float32Array(this.trailData.length);
    for(let i=2;i<trailNormals.length;i+=3)trailNormals[i]=1;
    this.trailGeo.setAttribute("normal",new T.BufferAttribute(trailNormals,3));
    this.trailGeo.setDrawRange(0,0);
    this.trail=new T.Mesh(this.trailGeo,new T.MeshBasicMaterial({color:0xffda95,transparent:true,opacity:.30,
      depthWrite:false,side:T.DoubleSide}));this.trail.frustumCulled=false;this.scene.add(this.trail);
    this.last=this.current=readPose(sim);this.eventIndex=0;
    if(typeof ResizeObserver!=="undefined"){this.resize=new ResizeObserver(()=>this.size());this.resize.observe(canvas);}
    this.size();this.draw(1);
  }
  size() {
    const r=this.canvas.getBoundingClientRect?.()??this.canvas;
    this.renderer.setSize(Math.max(1,Math.round(r.width)),Math.max(1,Math.round(r.height)),false);
  }
  group(id) {
    if(!this.groups.has(id)) {
      const group=new T.Group();group.name=id;this.groups.set(id,group);this.scene.add(group);
    }
    return this.groups.get(id);
  }
  addParts(parts) {
    const sets=new Map();
    for(const p of parts) {
      if(p.collisionOnly) continue;
      const key=p.owner+"|"+baseMaterial(p.material)+(p.triangles?"|cut":"|box");
      if(!sets.has(key)) sets.set(key,[]);
      sets.get(key).push(p);
    }
    for(const arr of sets.values()) {
      const first=arr[0], mat=this.materials[baseMaterial(first.material)];
      let mesh;
      if(first.triangles) {
        const pos=[],colors=[],uv=[];
        for(const p of arr) {
          const tint=new T.Color(p.material.startsWith("stone")?stones[Number(p.material.slice(-1))]:0xffffff);
          for(let i=0;i<p.triangles.length;i+=3) {
            const [x,y,z]=p.triangles.subarray(i,i+3);
            pos.push(x,y,z);colors.push(tint.r,tint.g,tint.b);uv.push((x*.8+z*.6)%1,y%1);
          }
        }
        const geom=new T.BufferGeometry();geom.setAttribute("position",new T.Float32BufferAttribute(pos,3));
        geom.setAttribute("color",new T.Float32BufferAttribute(colors,3));geom.setAttribute("uv",new T.Float32BufferAttribute(uv,2));
        geom.computeVertexNormals();const colorMat=mat.clone();colorMat.vertexColors=true;
        mesh=new T.Mesh(geom,colorMat);
      } else if(arr.length===1) {
        mesh=new T.Mesh(this.unit,mat);mesh.position.copy(first.center);mesh.scale.copy(first.size);
        if(first.material==="ground")mat.map.repeat.set(first.size.x/4.1,first.size.z/4.1);
      } else {
        mesh=new T.InstancedMesh(this.unit,mat,arr.length);
        arr.forEach((p,i)=>{
          mesh.setMatrixAt(i,matrix(p.center,p.size));
          if(p.material.startsWith("stone")) mesh.setColorAt(i,new T.Color(stones[Number(p.material.slice(-1))]));
          if(p.material==="ground") mat.map.repeat.set(p.size.x/4.1,p.size.z/4.1);
        });
        mesh.instanceMatrix.needsUpdate=true;if(mesh.instanceColor)mesh.instanceColor.needsUpdate=true;
        mesh.computeBoundingSphere();
      }
      mesh.castShadow=first.owner!=="ground";mesh.receiveShadow=true;this.group(first.owner).add(mesh);
    }
  }
  refreshPad(id,tier) {
    const mat=this.padMeshes[id]?.material;
    if(mat) {mat.map.dispose();mat.map=padMap(this.assets.surfaces,id,tier);mat.needsUpdate=true;}
  }
  addMarkers() {
    const s=this.sim;
    for(const id of ["shed-pad","ball-pad"]) {
      const at=s.objects.get(id);
      const mesh=new T.Mesh(new T.PlaneGeometry(1.30,1.30),
        new T.MeshBasicMaterial({map:padMap(this.assets.surfaces,id,0),transparent:true,depthWrite:false}));
      mesh.rotation.x=-Math.PI/2;mesh.position.set(at.x,.019,at.z);this.scene.add(mesh);this.padMeshes[id]=mesh;
    }
    const gate=s.objects.get("gate"), plaque=new T.Mesh(new T.PlaneGeometry(.89,.25),new T.MeshBasicMaterial({map:texture(this.assets.surfaces["gate.png"])}));
    plaque.position.set(gate.x,2.49,gate.z+.245);this.scene.add(plaque);
    const unload=s.objects.get("unload");
    const ring=new T.Mesh(new T.RingGeometry(.57,.606,40),new T.MeshBasicMaterial({color:0xc1b793,transparent:true,opacity:.65}));
    ring.rotation.x=-Math.PI/2;ring.position.set(unload.x,.014,unload.z);this.scene.add(ring);
  }
  syncShed() {
    const s=this.sim;
    if(this.shedTier!==s.shedTier) {
      const old=this.groups.get("shed");if(old){old.traverse(o=>{if(o.isInstancedMesh)o.dispose();});old.clear();}
      this.addParts(s.shedShapes);this.shedTier=s.shedTier;
      if(this.padMeshes["shed-pad"])this.refreshPad("shed-pad",s.shedTier);
    }
    const key=s.rack.join("|")+"#"+s.pledged.size;
    if(key===this.rackVersion)return;
    this.rackVersion=key;const group=this.group("stored-bricks");group.clear();
    s.rack.forEach((id,i)=>{
      const p=rackPosition(s.objects.get("shed"),i),mesh=this.newBrick();
      mesh.position.copy(p);mesh.name=id;group.add(mesh);
    });
  }
  newBrick() {
    const mesh=new T.Mesh(this.brickGeo,this.brickMat);mesh.castShadow=true;mesh.receiveShadow=true;return mesh;
  }
  syncResources() {
    const s=this.sim;
    for(const [id,mesh] of this.drops) if(!s.loot.has(id)&&!s.coins.has(id)) {
      mesh.removeFromParent();this.drops.delete(id);
    }
    for(const [id,drop] of s.loot) {
      if(!this.drops.has(id)){const m=this.newBrick();m.name=id;this.scene.add(m);this.drops.set(id,m);}
      const m=this.drops.get(id);m.position.copy(drop.body.translation());m.quaternion.copy(drop.body.rotation());
    }
    this.coinGeo??=new T.CylinderGeometry(.105,.105,.048,14);
    for(const [id,c] of s.coins) {
      if(!this.drops.has(id)) {const m=new T.Mesh(this.coinGeo,this.materials.gold);m.castShadow=true;this.scene.add(m);this.drops.set(id,m);}
      const m=this.drops.get(id),t=(s.tick-c.born)*s.dt,phase=Number(id.slice(-1));
      m.rotation.set(1.07,(t+phase)*1.8,.1);m.position.set(c.x,.14+Math.abs(Math.sin(t*6+phase))*.09+
        Math.max(0,1-t/.55)*.47,c.z);
    }
    const count=Math.min(s.cfg.visible_brick_layers_max,s.bag.length);
    if(this.hero.bag.children.length!==count) {
      this.hero.bag.clear();
      for(let i=0;i<count;++i) {
        const m=this.newBrick();m.position.set(0,.274+i*.366,-.35);this.hero.bag.add(m);
      }
    }
    this.syncShed();
  }
  impact(point,heavy) {
    for(let i=0;i<(heavy?16:6);++i) {
      const m=new T.Mesh(this.dustGeo,i%3?this.materials.chip:this.materials.mortar),r=this.rng;
      m.position.copy(point);m.scale.setScalar(.026+r()*(heavy?.115:.06));
      this.scene.add(m);this.particles.push({m,start:m.position.clone(),born:this.sim.tick,
        life:22+Math.floor(r()*13),velocity:V((r()-.5)*3.5,1.0+r()*2.4,(r()-.5)*3.5)});
    }
  }
  shatter(id,point) {
    const s=this.sim,dir=s.ball.linvel(),denom=Math.max(1,Math.hypot(dir.x,dir.z));
    const pieces=s.parts.filter(p=>p.owner===id&&p.center&&p.material.startsWith("stone"));
    pieces.sort((a,b)=>Math.hypot(a.center.x-point.x,a.center.z-point.z)-
      Math.hypot(b.center.x-point.x,b.center.z-point.z));
    // Cosmetic pieces come from the old wall's positions and have no material IDs.
    const stride=Math.max(1,Math.floor(pieces.length/16));
    for(let i=0;i<pieces.length;i+=stride) {
      const p=pieces[i],r=this.rng,mesh=new T.Mesh(this.unit,this.brickMat);
      mesh.position.copy(p.center);mesh.scale.set(p.size.x*.78,p.size.y*.8,p.size.z*.71);mesh.castShadow=true;
      this.scene.add(mesh);this.particles.push({m:mesh,start:mesh.position.clone(),born:s.tick,life:24+Math.floor(r()*10),
        spin:.6+r()*4,velocity:V(dir.x/denom*(.45+r()*.6)+(r()-.5)*1.2,r()*1.25,dir.z/denom*.62+(r()-.5)*1.2)});
    }
  }
  crack(wall,point) {
    const vertical=wall.side==="left"||wall.side==="right",pos=[];
    const along=vertical?Math.max(-wall.span/2+.4,Math.min(wall.span/2-.4,point.z-wall.z)):
      Math.max(-wall.span/2+.4,Math.min(wall.span/2-.4,point.x-wall.x));
    const y0=Math.max(.45,Math.min(1.75,point.y));
    const cross=vertical?Math.sign(point.x-wall.x)||1:Math.sign(point.z-wall.z)||1;
    const surface=.213*cross;
    for(const [a,b] of [[-.24,.47],[-.05,.25],[-.14,.10],[.11,-.05],[-.02,-.3],[.16,-.53]]) {
      pos.push(vertical?wall.x+surface:wall.x+along+a,y0+b,vertical?wall.z+along+a:wall.z+surface);
    }
    const geom=new T.BufferGeometry();geom.setAttribute("position",new T.Float32BufferAttribute(pos,3));
    const line=new T.Line(geom,new T.LineBasicMaterial({color:0x46372d}));this.group(wall.id).add(line);
  }
  afterTick() {
    const s=this.sim;this.last=this.current;this.current=readPose(s);
    this.trailPoints.push(this.current.ball.p.clone());if(this.trailPoints.length>9)this.trailPoints.shift();
    for(;this.eventIndex<s.events.length;++this.eventIndex) {
      const e=s.events[this.eventIndex];
      if(e.kind==="wall-cracked"){this.impact(e.detail.point,false);this.crack(s.walls.get(e.id),e.detail.point);}
      if(e.kind==="wall-broken"){this.group(e.id).visible=false;this.shatter(e.id,e.detail.point);this.impact(e.detail.point,true);}
      if(e.kind==="skeleton-cleared"){this.enemies.get(e.id).root.visible=false;this.impact(e.detail.point,false);}
      if(e.kind==="ball-upgraded")this.refreshPad("ball-pad",s.ballIndex);
    }
  }
  draw(alpha) {
    const s=this.sim,a=this.last,b=this.current;
    const blend=(x,y)=>x.clone().lerp(y,alpha);
    const hero=blend(a.hero,b.hero),hand=blend(a.grip,b.grip),yaw=a.yaw+(b.yaw-a.yaw)*alpha;
    this.hero.pose(hero,hand,yaw,s);
    this.hero.overlay.visible=s.sceneryInFrontOf(hero);
    this.ball.position.copy(blend(a.ball.p,b.ball.p));this.ball.quaternion.slerpQuaternions(a.ball.q,b.ball.q,alpha);
    this.ball.scale.setScalar(s.cfg.ball_radii_m[s.ballIndex]);
    for(let i=0;i<this.chain.length;i++) {
      this.chain[i].position.copy(blend(a.links[i].p,b.links[i].p));
      this.chain[i].quaternion.slerpQuaternions(a.links[i].q,b.links[i].q,alpha);
    }
    this.handle.position.copy(hand);this.handle.quaternion.copy(this.chain[0].quaternion);
    this.syncResources();
    const time=s.tick*s.dt;
    for(const [id,doll] of this.enemies) if(doll.root.visible) {
      const wave=Math.sin(time*2.4+id.charCodeAt(0));doll.moving.rotation.z=.065*wave;
      doll.moving.position.x=.065*wave;
    }
    for(const [id,mesh] of this.people) {
      const p=s.people.get(id),waiting=p.phase==="waiting",phase=time*4.5+p.room.charCodeAt(0);
      const pos=p.body.translation();mesh.position.set(pos.x,0,pos.z);
      mesh.rotation.y=waiting?.08*Math.sin(phase):p.phase==="home"?.23:(p.facing??0)+Math.PI;
      mesh.morphTargetInfluences[0]=waiting&&p.room==="A"?1:0;
      mesh.morphTargetInfluences[1]=waiting?.65+.34*Math.sin(phase):p.phase==="home"?.60:.05;
    }
    let k=0;
    for(let i=1;i<this.trailPoints.length;++i) {
      const p=this.trailPoints[i-1],q=i===this.trailPoints.length-1?this.ball.position:this.trailPoints[i];
      const w=.055*i/this.trailPoints.length;
      if(p.distanceToSquared(q)<.009)continue;
      for(const [point,dy] of [[p,-w],[q,-w],[p,w],[p,w],[q,-w],[q,w]]) {
        this.trailData[k++]=point.x;this.trailData[k++]=point.y+dy;this.trailData[k++]=point.z;
      }
    }
    this.trailGeo.attributes.position.needsUpdate=true;this.trailGeo.setDrawRange(0,k/3);
    this.particles=this.particles.filter(p=>{
      const age=s.tick-p.born;if(age>=p.life){p.m.removeFromParent();return false;}
      const t=age*s.dt;p.m.position.copy(p.start).addScaledVector(p.velocity,t);p.m.position.y=Math.max(.035,p.m.position.y-5.8*t*t);
      p.m.rotation.set(t*(p.spin??3),t*(p.spin??4),0);return true;
    });
    const target=a.cameraZ+(b.cameraZ-a.cameraZ)*alpha,offset=16*Math.tan(SCALE.pitch*Math.PI/180);
    this.camera.position.set(0,offset,target+16);this.camera.lookAt(0,0,target);
    this.sun.position.set(-7,16,target+8);this.sun.target.position.set(0,0,target-1);
    this.renderer.render(this.scene,this.camera);
  }
  dispose() {
    this.resize?.disconnect();this.hero.release();
    const geometries=new Set(),materials=new Set(),maps=new Set();
    this.scene.traverse(o=>{if(o.isInstancedMesh)o.dispose();if(o.geometry)geometries.add(o.geometry);
      if(o.material)materials.add(o.material);});
    for(const g of geometries)g.dispose();
    for(const m of materials) {
      if(m===this.assets.civilian.material)continue;
      if(m.map)maps.add(m.map);m.dispose();
    }
    for(const t of maps)t.dispose();
  }
}
