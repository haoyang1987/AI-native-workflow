import * as T from 'three';
import * as OriginalModels from './Models';
import { BASE_SAFE_ZONE, BOUNDS, BRICK_PAD, COIN_PAD, HERO_HEIGHT, REFUGEES, ROOFS, ROOMS, TARGETS, type Point, type Target, type Resource } from '../game/Layout';
import type { PhysicsWorld, Impact } from '../physics/PhysicsWorld';
import type { Refugee } from '../game/RefugeeSystem';
const cube=new T.BoxGeometry(1,1,1), sphere=new T.SphereGeometry(1,14,10), cylinder=new T.CylinderGeometry(1,1,1,14), link=new T.TorusGeometry(.065,.017,5,10);
const roof=new T.BufferGeometry();
roof.setAttribute('position',new T.Float32BufferAttribute([-.5,0,-.5,.5,0,-.5,0,1,-.5,-.5,0,.5,0,1,.5,.5,0,.5,-.5,0,-.5,0,1,-.5,0,1,.5,-.5,0,-.5,0,1,.5,-.5,0,.5,.5,0,-.5,.5,0,.5,0,1,.5,.5,0,-.5,0,1,.5,0,1,-.5],3)); roof.computeVertexNormals();
const materials=new Map<number,T.MeshStandardMaterial>();
function mat(color:number) { let m=materials.get(color); if (!m) { m=new T.MeshStandardMaterial({color,roughness:.8,flatShading:true,side:T.DoubleSide}); materials.set(color,m); } return m; }
function piece(root:T.Object3D,geo:T.BufferGeometry,color:number,x:number,y:number,z:number,w:number,h:number,d:number) {
  const m=new T.Mesh(geo,mat(color)); m.position.set(x,y,z); m.scale.set(w,h,d); m.castShadow=true; m.receiveShadow=true; root.add(m); return m;
}
const box=(root:T.Object3D,color:number,x:number,y:number,z:number,w:number,h:number,d:number)=>piece(root,cube,color,x,y,z,w,h,d);
function group(parent:T.Object3D,x=0,y=0,z=0) { const g=new T.Group(); g.position.set(x,y,z); parent.add(g); return g; }
function height(g:T.Object3D) { g.updateWorldMatrix(true,true); return new T.Box3().setFromObject(g).getSize(new T.Vector3()).y; }
function fit(model:T.Object3D,h:number) { const size=height(model); if (size>.001) model.scale.multiplyScalar(h/size); model.updateWorldMatrix(true,true); const bb=new T.Box3().setFromObject(model); model.position.y-=bb.min.y; }
function stockPerson(kind:'hero'|'skeleton'|'refugee'):T.Object3D|null {
  const exports=OriginalModels as unknown as Record<string,unknown>, name=kind.charAt(0).toUpperCase()+kind.slice(1);
  for (const key of ['create'+name,'make'+name,'build'+name,'create'+name+'Model','make'+name+'Model','build'+name+'Model']) {
    const f=exports[key]; if (typeof f!=='function'||f.length!==0) continue;
    try { const v=f(); const o=v?.isObject3D?v:v?.root??v?.group??v?.mesh; if (o?.isObject3D && height(o)>.01) return o; } catch { continue; }
  }
  return null;
}
function person(kind:'hero'|'skeleton'|'refugee',color:number,h:number) {
  const holder=new T.Group(), stock=stockPerson(kind);
  if (stock) { fit(stock,h); holder.add(stock); return holder; }
  const skin=kind==='skeleton'?0xe8d9ac:0xcb9674, dark=0x344044;
  for (const side of [-1,1]) {
    box(holder,kind==='skeleton'?skin:dark,side*.15,.30,0,.16,.57,.20); box(holder,dark,side*.15,.09,.055,.23,.18,.34);
    const arm=box(holder,kind==='skeleton'?skin:color,side*.34,.99,.035,.135,.55,.18); arm.rotation.z=side*.17;
    piece(holder,sphere,skin,side*.385,.73,.055,.095,.105,.095);
  }
  if (kind==='skeleton') {
    box(holder,skin,0,.88,0,.12,.64,.13);
    for (let i=0;i<4;i++) box(holder,skin,0,.86+i*.105,.015,.47-i*.016,.055,.23);
  } else {
    box(holder,color,0,.93,0,.55,.72,.37); box(holder,0x765038,0,.73,.015,.57,.10,.39);
    box(holder,kind==='hero'?0xe6a456:0xcbb079,0,1.26,.03,.56,.13,.42); box(holder,0xaf703d,.16,1.12,.215,.10,.28,.045);
  }
  piece(holder,sphere,skin,0,1.54,.015,.245,.27,.23);
  for (const side of [-1,1]) box(holder,dark,side*.092,1.57,.218,.068,.068,.03);
  if (kind!=='skeleton') { piece(holder,sphere,kind==='hero'?0xa95c3a:color,0,1.72,-.015,.26,.145,.24); box(holder,kind==='hero'?0x754430:color,0,1.69,.12,.52,.06,.34); }
  else box(holder,skin,0,1.34,.09,.27,.11,.20);
  fit(holder,h); return holder;
}
function building(parent:T.Object3D,x:number,z:number,h:number,color:number) {
  const g=group(parent,x,0,z), wall=h-.68;
  box(g,0xd0b78f,0,wall/2,0,2.22,wall,2.05); piece(g,roof,color,0,wall,0,2.56,.68,2.34);
  box(g,0x665140,0,.65,1.04,.57,1.30,.08); box(g,0x998066,0,.08,1.14,.77,.16,.29);
  for (const sign of [-1,1]) { box(g,0x5c6762,sign*.76,1.20,1.05,.40,.52,.08); box(g,0x967856,sign*.76,1.2,1.10,.055,.55,.035); box(g,0x917555,sign*1.03,wall/2,1.055,.10,wall,.06); }
  return g;
}
function barrier(s:Target) {
  const g=new T.Group(), w=s.halfX*2,d=s.halfZ*2;
  if (s.kind==='wall') {
    box(g,0x8d7967,0,1.19,0,w*.97,2.38,d*.97);
    const wide=w>=d, length=wide?w:d, n=Math.max(1,Math.ceil(length/.81));
    for (let j=0;j<5;j++) {
      const shift=(j%2)*.5;
      for (let i=-1;i<n;i++) {
        const a=Math.max(0,(i+shift)*length/n), b=Math.min(length,(i+1+shift)*length/n); if (b-a<.045) continue;
        const p=(a+b-length)/2, col=[0xc5aa87,0xbda17e,0xd3b997,0xb69b7e][(i+j+5)%4]!;
        box(g,col,wide?p:0,j*.48+.24,wide?0:p,wide?b-a-.022:w,.48-(j===4?0:.022),wide?d:b-a-.022);
      }
    }
  } else {
    const wood=0xa87648; box(g,wood,0,s.height*.78,0,w,s.height*.44,d);
    for (const x of [-1,1]) for (const z of [-1,1]) box(g,0x785336,x*s.halfX*.77,s.height*.30,z*s.halfZ*.72,.11,s.height*.6,.11);
    box(g,0xd29b5d,0,s.height-.04,0,w,.08,d); box(g,0x545c54,0,s.height*.79,s.halfZ+.008,w*.13,.10,.035);
  }
  return g;
}
function sign(parent:T.Object3D,p:Point,text:string,color:string) {
  const c=document.createElement('canvas'); c.width=320;c.height=72; const ctx=c.getContext('2d')!;
  ctx.fillStyle='#243a36';ctx.fillRect(0,0,c.width,c.height);ctx.strokeStyle=color;ctx.lineWidth=5;ctx.strokeRect(4,4,312,64);ctx.fillStyle=color;ctx.font='bold 39px sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(text,160,39);
  const tex=new T.CanvasTexture(c), m=new T.Mesh(new T.PlaneGeometry(1.82,.46),new T.MeshBasicMaterial({map:tex,side:T.DoubleSide}));m.position.set(p.x,.53,p.z-.9);m.rotation.x=-.35;parent.add(m);
}
interface Fx { mesh:T.Mesh; start:number; life:number; x:number; y:number; z:number; vx:number; vy:number; vz:number; fly:Point|null }
const round=(x:number)=>Math.round(x*10000)/10000;
export class SceneBuilder {
  readonly scene=new T.Scene();
  readonly renderer=new T.WebGLRenderer({antialias:true,alpha:false,powerPreference:'high-performance'});
  readonly camera=new T.OrthographicCamera(-6.4,6.4,6.4*16/9,-6.4*16/9,.1,160);
  private hero=person('hero',0x3f7771,HERO_HEIGHT);
  private ball=new T.Group();
  private chain:T.Mesh[]=[];
  private actors=new Map<string,T.Object3D>();
  private residents=new Map<string,T.Object3D>();
  private items=new Map<string,T.Mesh>();
  private fx:Fx[]=[];
  private shed=new T.Group();
  private arch=new T.Group();
  private houses:T.Group[]=[];
  private roofLevel=-1;
  private aimZ=NaN;
  private look=new T.Vector3();
  private up=new T.Vector3(0,1,0);
  private a=new T.Vector3(); private b=new T.Vector3(); private dir=new T.Vector3();
  constructor() {
    this.renderer.setSize(540,960,false);this.renderer.setClearColor(0xadc1b6);this.renderer.shadowMap.enabled=true;this.renderer.shadowMap.type=T.PCFSoftShadowMap;
    this.scene.background=new T.Color(0xb7c7b8); this.scene.fog=new T.Fog(0xb7c7b8,35,77);
    this.scene.add(new T.HemisphereLight(0xffedd2,0x87998d,1.85));
    const sun=new T.DirectionalLight(0xffe4bd,2.15);sun.position.set(-9,22,9);sun.castShadow=true;sun.shadow.mapSize.set(1536,1536);sun.shadow.camera.left=-26;sun.shadow.camera.right=26;sun.shadow.camera.top=27;sun.shadow.camera.bottom=-27;sun.shadow.camera.far=100;sun.shadow.bias=-.0004;sun.target.position.set(0,0,(BOUNDS.north+BOUNDS.south)/2);this.scene.add(sun,sun.target);
    const floor=group(this.scene), cz=(BOUNDS.north+BOUNDS.south)/2, length=BOUNDS.south-BOUNDS.north;
    box(floor,0x929c87,0,-.19,cz,70,.32,length+40);
    const nx=Math.ceil((BOUNDS.right-BOUNDS.left+3)/1.18), nz=Math.ceil((length+3)/.83);
    const tiles=new T.InstancedMesh(cube,new T.MeshStandardMaterial({roughness:.98}),nx*nz), transform=new T.Object3D();
    for(let z=0;z<nz;z++) for(let x=0;x<nx;x++) {const idx=z*nx+x;transform.position.set(BOUNDS.left-1+(x+(z%2)*.5)*1.18,-.052,BOUNDS.north-1+z*.83);transform.scale.set(1.155,.1,.805);transform.updateMatrix();tiles.setMatrixAt(idx,transform.matrix);tiles.setColorAt(idx,new T.Color([0xc5b99c,0xbfb59d,0xc8bea5,0xc1b69c][(x*7+z*13+x*z)%4]!));}tiles.receiveShadow=true;floor.add(tiles);
    for(let i=0;i<Math.ceil(length/4.1);i++) for(const side of [-1,1]) {const z=BOUNDS.south-2-i*4.1, house=building(floor,side===1?BOUNDS.right+1.0:BOUNDS.left-1.0,z,i%2?2.74:2.56,i%2?0x8b7662:0x9e7158);house.rotation.y=side*Math.PI*-.5;this.houses.push(house);}
    for(const r of ROOMS) {box(floor,0xa99779,r.x,.003,r.z-3.25,8.3,.018,.14);box(floor,0xa99779,r.x,.003,r.z+3.25,8.3,.018,.14);}
    const pad=(p:Point & {radius:number},color:number)=>{piece(floor,cylinder,0x657266,p.x,.035,p.z,p.radius*1.06,.07,p.radius*1.06);piece(floor,cylinder,color,p.x,.081,p.z,p.radius,.04,p.radius);piece(floor,cylinder,0x747f6b,p.x,.106,p.z,p.radius*.80,.015,p.radius*.80);};
    pad(BASE_SAFE_ZONE,0xa7c7a0);pad(COIN_PAD,0xe5b252);pad(BRICK_PAD,0xc28763);sign(floor,COIN_PAD,'铁球锻台','#f2ce7c');sign(floor,BRICK_PAD,'营地棚屋','#e9ba93');
    this.arch.position.set(0,0,2.6);this.scene.add(this.arch);for(const s of [-1,1]) {box(this.arch,0x826c52,s*2.5,1.25,0,.40,2.5,.52);box(this.arch,0xb19a74,s*2.5,.24,0,.68,.48,.71);}box(this.arch,0x79664d,0,2.72,0,5.54,.44,.52);box(this.arch,0xc4a771,0,2.70,.28,1.23,.32,.08);
    this.shed.position.set(3.55,0,10.45);this.scene.add(this.shed);this.setShedLevel(0);
    this.scene.add(this.hero,this.ball);piece(this.ball,sphere,0x394955,0,0,0,1,1,1);const band=piece(this.ball,new T.TorusGeometry(.974,.026,6,32),0x899597,0,0,0,1,1,1);band.rotation.x=.5;
    for(let i=0;i<15;i++) this.chain.push(piece(this.scene,link,i%2?0x4d5454:0x80867b,0,0,0,.73,1.1,.76));
    for(const s of TARGETS){const obj=s.kind==='skeleton'?person('skeleton',0xd7cca8,s.height):barrier(s);obj.position.set(s.x,0,s.z);this.scene.add(obj);this.actors.set(s.id,obj);}
    for(const r of REFUGEES){const obj=person('refugee',[0x966b55,0x747e98,0x698761][r.room-1]!,1.55);this.scene.add(obj);this.residents.set(r.id,obj);}
  }
  setShedLevel(level:0|1|2) {
    if(this.roofLevel===level)return;this.roofLevel=level;this.shed.clear();const wall=ROOFS[level]-.70;
    box(this.shed,0xa39776,0,.10,0,2.60,.2,2.04);
    for(const x of [-1,1])for(const z of [-1,1])box(this.shed,0x856648,x*1.04,wall/2,z*.76,.20,wall,.22);
    box(this.shed,0xb19a70,0,wall*.53,-.77,2.25,wall*.86,.13);box(this.shed,0x765e46,0,wall-.12,.77,2.44,.24,.25);
    piece(this.shed,roof,level===2?0x557e79:0x82785b,0,wall,0,2.85,.7,2.2);
    for(let i=0;i<level;i++){const beam=box(this.shed,0xc39c68,-.76+i*1.51,wall-.48,.77,.13,.94,.17);beam.rotation.z=(i?1:-1)*.69;box(this.shed,0xb37a46,-.56+i*.75,.36,.08,.66,.47,.61);}
  }
  reset(){for(const f of this.fx)this.scene.remove(f.mesh);this.fx=[];for(const m of this.items.values())this.scene.remove(m);this.items.clear();this.aimZ=NaN;this.hero.rotation.set(0,0,0);this.setShedLevel(0);}
  private effect(geo:T.BufferGeometry,col:number,size:number,x:number,y:number,z:number,tick:number,life:number,vx:number,vy:number,vz:number,fly:Point|null){const m=piece(this.scene,geo,col,x,y,z,size,size*.72,size);this.fx.push({mesh:m,start:tick,life,x,y,z,vx,vy,vz,fly});}
  burst(hit:Impact,tick:number){const bone=hit.kind==='skeleton',wood=hit.kind==='furniture';for(let i=0;i<12;i++){const a=i*2.39996+tick*.07,s=.8+(i%4)*.43;this.effect(cube,bone?0xe8dcbd:wood?0xb38558:0xcfb38e,.10+(i%3)*.055,hit.x,hit.height*.50,hit.z,tick,33+i%9,Math.cos(a)*s,1.1+(i%5)*.47,Math.sin(a)*s,null);}}
  flight(kind:Resource,from:Point,to:Point,tick:number,count:number){for(let i=0;i<count;i++) {const a=i*2.4;this.effect(kind==='coin'?cylinder:cube,kind==='coin'?0xf0bc4a:0xbc7650,.17,from.x+Math.sin(a)*i*.07,.31,from.z+Math.cos(a)*i*.07,tick,16+i,0,0,0,{x:to.x,z:to.z});}}
  private drawChain(p:PhysicsWorld){
    const h=p.hero.translation(),b=p.ball.translation(), dx=b.x-h.x,dy=b.y-1.12,dz=b.z-h.z,flat=Math.hypot(dx,dz)||1;
    const point=(t:number,bow:number,out:T.Vector3)=>out.set(h.x+dx*t-dz/flat*Math.sin(Math.PI*t)*bow,1.12+dy*t,h.z+dz*t+dx/flat*Math.sin(Math.PI*t)*bow);
    let lo=0,hi=1.45;
    for(let k=0;k<8;k++){const bow=(lo+hi)/2;let len=0;point(0,bow,this.a);for(let i=1;i<=15;i++){point(i/15,bow,this.b);len+=this.a.distanceTo(this.b);this.a.copy(this.b);}if(len>p.chainLength)hi=bow;else lo=bow;}
    this.chain.forEach((m,i)=>{point(i/15,lo,this.a);point((i+1)/15,lo,this.b);m.position.copy(this.a).lerp(this.b,.5);this.dir.subVectors(this.b,this.a).normalize();m.quaternion.setFromUnitVectors(this.up,this.dir);m.rotateY(i%2?1.4:.12);});
  }
  draw(p:PhysicsWorld,people:readonly Refugee[],tick:number){
    const h=p.hero.translation(),v=p.hero.linvel(),b=p.ball.translation();this.hero.position.set(h.x,0,h.z);if(Math.hypot(v.x,v.z)>.15)this.hero.rotation.y=Math.atan2(v.x,v.z);
    this.ball.position.set(b.x,b.y,b.z);const q=p.ball.rotation();this.ball.quaternion.set(q.x,q.y,q.z,q.w);this.ball.scale.setScalar(p.ballCollider.radius());this.drawChain(p);
    for(const [id,o] of this.actors){const t=p.targets.get(id);o.visible=!!t;if(t?.spec.kind==='skeleton'){const pos=t.body.translation();o.position.set(pos.x,0,pos.z);o.rotation.y=Math.atan2(h.x-pos.x,h.z-pos.z);o.rotation.z=Math.sin(tick*.055+t.index)*.035;}}
    for(const r of people){const o=this.residents.get(r.id)!;const cheer=r.state==='following'?Math.max(0,1-(tick-r.joined)/36):0;o.scale.y=r.state==='trapped'?.74:1;o.position.set(r.x,cheer*Math.abs(Math.sin((tick-r.joined)*.17))*.30,r.z);o.rotation.y=r.heading;o.rotation.z=cheer*Math.sin(tick*.24)*.12;}
    for(const [id,m] of this.items)if(!p.drops.has(id)){this.scene.remove(m);this.items.delete(id);}
    for(const d of p.drops.values()){const coin=d.kind==='coin';let m=this.items.get(d.id);if(!m){m=piece(this.scene,coin?cylinder:cube,coin?0xeaba4e:0xad6545,0,0,0,coin?.145:.38,coin?.075:.17,coin?.145:.22);this.items.set(d.id,m);}const pos=d.body.translation(),rot=d.body.rotation();m.position.set(pos.x,pos.y+.018,pos.z);m.quaternion.set(rot.x,rot.y,rot.z,rot.w);if(coin){m.rotateZ(.28);m.rotateOnWorldAxis(this.up,(tick-d.born)*.055);}}
    for(let i=this.fx.length-1;i>=0;i--){const f=this.fx[i]!,age=tick-f.start;if(age>=f.life){this.scene.remove(f.mesh);this.fx.splice(i,1);continue;}const t=age/60,u=age/f.life;if(f.fly){f.mesh.position.set(f.x+(f.fly.x-f.x)*u,f.y+Math.sin(u*Math.PI)*.88+u*.62,f.z+(f.fly.z-f.z)*u);}else f.mesh.position.set(f.x+f.vx*t,Math.max(.06,f.y+f.vy*t-5.8*t*t),f.z+f.vz*t);f.mesh.rotation.set(t*4.1,t*5.3,t*3.2);}
    this.aimZ=Number.isFinite(this.aimZ)?this.aimZ+(h.z-this.aimZ)*.18:h.z;const x=h.x*.36;this.camera.position.set(x,15.2,this.aimZ+10.6);this.look.set(x,0,this.aimZ-1.45);this.camera.lookAt(this.look);this.renderer.render(this.scene,this.camera);
  }
  getScaleReport(p:PhysicsWorld){
    const wallSegments=TARGETS.filter(s=>s.kind==='wall').map(s=>({id:s.id,visualTop:round(new T.Box3().setFromObject(this.actors.get(s.id)!).max.y),colliderTop:round(p.wallTops.get(s.id)!)}));
    const heroHeight=round(height(this.hero)), radius=round(p.ballCollider.radius()), mass=round(p.ball.mass()), shedRoofHeight=round(height(this.shed)), archwayHeight=round(height(this.arch)), houseHeights=Array.from(new Set(this.houses.map(h=>round(height(h))))).sort();
    return {units:'m',heroHeight,chainLength:p.chainLength,ballRadius:radius,ballMass:mass,shedRoofHeight,archwayHeight,wallCount:wallSegments.length,streetHouseHeights:houseHeights,hero:{height:heroHeight,colliderHeight:round(2*(p.heroCollider.halfHeight()+p.heroCollider.radius()))},chain:{length:p.chainLength},ball:{radius,colliderRadius:radius,mass,radii:[.34,.425,.51],ccd:p.ball.isCcdEnabled()},walls:wallSegments,shed:{level:this.roofLevel,roofHeight:shedRoofHeight,roofHeights:[3,3.42,3.84]},archway:{height:archwayHeight},streetHouses:{heights:houseHeights,colliding:false}};
  }
}
