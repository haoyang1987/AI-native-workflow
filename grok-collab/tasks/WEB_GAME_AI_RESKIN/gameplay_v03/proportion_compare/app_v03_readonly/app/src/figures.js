import * as T from '../vendor/three.mjs';

// All models are built from local geometry. Measurements are world metres.
const UP = new T.Vector3(0, 1, 0);
const I = new T.Matrix4();
const ZERO = new T.Euler();
const v = (x, y, z) => new T.Vector3(x, y, z);
const boxVec = ([x, y, z]) => v(x, y, z);
const pi = Math.PI;
const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));
function hewnBox(b = .08) {
  const out = [], hi = .5, lo = hi-b;
  function face(points) {
    const p = points.map(boxVec);
    const normal = p[1].clone().sub(p[0]).cross(p[2].clone().sub(p[0]));
    if (normal.dot(p[0]) < 0) p.reverse();
    for (let i=1;i+1<p.length;i++) {
      for (const a of [p[0],p[i],p[i+1]]) out.push(a.x,a.y,a.z);
    }
  }
  const axs=(axis,a,b,c) => axis===0?[a,b,c]:axis===1?[c,a,b]:[b,c,a];
  for(let axis=0;axis<3;axis++) {
    for(const sign of [-1,1]) face([[-1,-1],[-1,1],[1,1],[1,-1]].map(([m,n])=>axs(axis,sign*hi,m*lo,n*lo)));
    for(const a of [-1,1]) for(const b of [-1,1])
      face([axs(axis,-lo,a*hi,b*lo),axs(axis,lo,a*hi,b*lo),axs(axis,lo,a*lo,b*hi),axs(axis,-lo,a*lo,b*hi)]);
  }
  for (const x of [-1,1]) for (const y of [-1,1]) for (const z of [-1,1])
    face([[x*hi,y*lo,z*lo],[x*lo,y*hi,z*lo],[x*lo,y*lo,z*hi]]);
  const geometry=new T.BufferGeometry();
  geometry.setAttribute('position',new T.Float32BufferAttribute(out,3));
  geometry.computeVertexNormals(); return geometry;
}

const turn = (rx=0,ry=0,rz=0) => new T.Quaternion().setFromEuler(new T.Euler(rx,ry,rz));
function at(parent, x,y,z, yaw=0) {
  return new T.Matrix4().multiplyMatrices(parent,new T.Matrix4().compose(v(x,y,z),turn(0,yaw),v(1,1,1)));
}
function shapeBatch(scene, geometries, mat,layer=0) {
  const banks=new Map(), mx=new T.Matrix4(), p=new T.Vector3(), s=new T.Vector3(), col=new T.Color();
  function add(shape,color,parent,x,y,z,w,h,d,q) {
    let bank=banks.get(shape);
    if(!bank) {bank={mesh:null,count:0,items:[]};banks.set(shape,bank);}
    let item=bank.items[bank.count++];
    if(!item) {item={m:new T.Matrix4(),c:new T.Color()};bank.items.push(item);}
    mx.compose(p.set(x,y,z),q||ZERO_Q,s.set(w,h,d));
    item.m.multiplyMatrices(parent,mx);
    item.c.copy(col.set(color));
  }
  return {
    put:add,
    block:(m,x,y,z,w,h,d,c,q)=>add('hewn',c,m,x,y,z,w,h,d,q),
    box:(m,x,y,z,w,h,d,c,q)=>add('box',c,m,x,y,z,w,h,d,q),
    disc:(m,x,y,z,w,h,d,c,q)=>add('cyl',c,m,x,y,z,w,h,d,q),
    ball:(m,x,y,z,w,h,d,c,q)=>add('orb',c,m,x,y,z,w,h,d,q),
    cone:(m,x,y,z,w,h,d,c,q)=>add('cone',c,m,x,y,z,w,h,d,q),
    beam(m,a,b,width,depth,c,shape='hewn') {
      const delta=b.clone().sub(a), len=delta.length();
      if(len<.0001) return;
      const mid=a.clone().addScaledVector(delta,.5);
      add(shape,c,m,mid.x,mid.y,mid.z,width,len,depth,new T.Quaternion().setFromUnitVectors(UP,delta.divideScalar(len)));
    },
    start(){for(const b of banks.values()) b.count=0;},
    flush(){
      for(const [shape,b] of banks) {
        if(!b.mesh||b.count>b.mesh.instanceMatrix.count){
          if (b.mesh) {scene.remove(b.mesh);b.mesh.dispose();}
          b.mesh=new T.InstancedMesh(geometries[shape],mat,Math.max(8,2**Math.ceil(Math.log2(Math.max(1,b.count)))));
          b.mesh.frustumCulled=false; b.mesh.castShadow=layer===0;b.mesh.receiveShadow=true;
          b.mesh.layers.set(layer);
          scene.add(b.mesh);
        }
        b.mesh.count=b.count;
        for(let i=0;i<b.count;i++){b.mesh.setMatrixAt(i,b.items[i].m);b.mesh.setColorAt(i,b.items[i].c);}
        b.mesh.instanceMatrix.needsUpdate=true;
        if(b.mesh.instanceColor)b.mesh.instanceColor.needsUpdate=true;
      }
    },
    dispose(){for(const b of banks.values()) b.mesh?.dispose();}
  };
}
const ZERO_Q = new T.Quaternion().setFromEuler(ZERO);
const BONE='#f4d49c';
function drawSkull(b, m, size=1) {
  const a=m.clone().scale(v(size,size,size));
  b.ball(a,0,0,0,1.05,.89,.52,BONE);
  b.block(a,0,-.24,.086,.665,.45,.34,'#dfb77f');
  for(const s of [-1,1]){
    b.block(a,.207*s,-.018,.290,.275,.235,.075,'#332831',turn(0,0,-s*.16));
    b.block(a,s*.22,.115,.253,.32,.085,.10,'#ffe2a6',turn(0,0,s*.22));
    b.block(a,s*.353,-.165,.244,.128,.085,.092,'#ffdb9c',turn(0,0,s*.26));
  }
  b.cone(a,0,-.188,.31,.13,.15,.062,'#392b33',turn(0,0,pi));
  b.block(a,0,-.342,.268,.476,.123,.059,'#63463f');
  for (const x of [-.163,0,.163]) b.block(a,x,-.358,.317,.100,.167,.079,'#ffe0a2');
}
function drawHero(b,state) {
  const {hero,hand,tick}=state;
  const m=at(I,hero.x,hero.y,hero.z,hero.yaw);
  const stride=clamp(hero.moving/2.25,0,1), step=Math.sin(tick*.2)*stride;
  const bob=.022*Math.abs(step), torso=at(m,0,bob,0);
  const skin='#eab68a', shade='#293c52', trim='#f9b74e', blue='#1966a8', deep='#164577';
  for(const sign of [-1,1]) {
    const advance=sign*step*.16;
    b.block(m,sign*.15,.38+Math.max(advance,.0)*.16,advance*.48,.216,.42,.225,shade,turn(-advance*.7));
    b.block(m,sign*.16,.18+Math.max(advance,.0)*.22,.037+advance,.231,.28,.32,'#443d3e',turn(-advance*.3));
    b.block(m,sign*.16,.275+Math.max(advance,.0)*.22,advance,.236,.081,.264,'#c59362');
    b.block(m,sign*.16,.076+Math.max(advance,.0)*.22,.055+advance,.246,.092,.34,'#343842');
  }
  // Indigo split cape and broad shoulder line read clearly from the rear.
  b.block(torso,0,.90,0,.57,.72,.37,blue);
  b.block(torso,0,1.18,-.012,.70,.23,.41,deep);
  b.block(torso,0,.68,0,.60,.15,.40,'#604330');
  b.block(torso,0,.69,.209,.16,.126,.037,trim);
  b.block(torso,0,.97,.198,.116,.50,.042,'#cb9b60',turn(0,0,-.62));
  b.block(torso,.02,.90,-.248,.50,.73,.102,'#1973bb',turn(.11,0,.07));
  b.block(torso,.015,.566,-.289,.51,.073,.100,'#73b9d4',turn(.12,0,.07));
  // Small rescue emblem sewn to the cape, visible as the knight enters the street.
  b.block(torso,0,.97,-.304,.074,.24,.017,'#d5e6df',turn(.1,0,.06));
  b.block(torso,0,.97,-.303,.23,.077,.018,'#e2eccf',turn(.1,0,.06));
  b.ball(torso,0,1.47,0,.48,.51,.42,skin);
  b.ball(torso,0,1.59,-.01,.62,.51,.52,'#92b4c7');
  b.block(torso,0,1.48,.175,.49,.273,.13,'#32495c');
  b.block(torso,0,1.46,.243,.371,.118,.029,'#483a39');
  for(const sign of [-1,1]){
    b.block(torso,sign*.09,1.48,.260,.057,.032,.016,'#ffd2a1');
    b.block(torso,sign*.21,1.48,.126,.11,.28,.20,'#b1cad3',turn(0,0,sign*-.14));
    b.block(torso,sign*.16,1.575,.190,.27,.074,.15,'#cfe0dd',turn(0,0,sign*.16));
  }
  b.block(torso,0,1.49,.251,.073,.245,.062,'#b7cbd0');
  b.block(torso,0,1.73,-.028,.111,.145,.44,trim);
  b.ball(torso,0,1.837,-.083,.23,.27,.43,'#177ccb',turn(-.33));
  b.cone(torso,0,1.823,-.287,.19,.31,.24,'#0b5799',turn(-1.8));
  const leftElbow=v(.48,1.04,-step*.09), leftPalm=v(.50,1.01,.23-step*.10);
  b.beam(torso,v(.30,1.24,0),leftElbow,.209,.22,blue);
  b.beam(torso,leftElbow,leftPalm,.17,.19,'#886a50');
  b.ball(torso,.34,1.25,0,.32,.29,.37,'#819db0');
  b.ball(torso,leftPalm.x,leftPalm.y,leftPalm.z,.19,.19,.17,skin);
  const palm=v(hand.x,hand.y,hand.z).applyMatrix4(m.clone().invert());
  const elbow=v((-.36+palm.x)*.5-.045,1.28,palm.z*.54-.06);
  b.beam(m,v(-.32,1.25+bob,0),elbow,.222,.23,blue);
  b.beam(m,elbow,palm,.167,.184,'#c4976a');
  b.ball(m,-.34,1.28+bob,0,.36,.28,.36,'#b7cdd1');
  b.disc(m,-.34,1.23+bob,0,.37,.09,.37,trim);
  b.ball(m,palm.x,palm.y,palm.z,.202,.18,.205,'#d7a975');
  b.disc(m,palm.x,palm.y-.03,palm.z,.112,.26,.112,'#684d3f');
  b.disc(m,palm.x,palm.y+.106,palm.z,.15,.045,.15,'#fbcc79');
}
function drawSurvivor(b,state) {
  const s=state.survivor, t=state.tick/60, m=at(I,s.x,s.y,s.z,s.yaw);
  const bob=.015*Math.sin(5*t);
  const lift=s.rescued?1.00:.36+.14*Math.sin(t*5);
  const a=at(m,0,bob+.065,0).scale(v(1.12,1.12,1.12));
  for(const sign of [-1,1]){
    b.block(a,sign*.108,.222,0,.153,.340,.177,'#3c4d59');
    b.block(a,sign*.11,.071,.026,.176,.142,.229,'#534740');
  }
  b.block(a,0,.565,0,.424,.473,.29,s.rescued?'#32998b':'#efaf42');
  b.block(a,0,.402,-.004,.438,.105,.30,'#5a625e');
  b.block(a,0,.713,.122,.38,.104,.105,'#fbd995');
  b.block(a,.088,.618,.149,.075,.211,.047,'#ffe19e',turn(0,0,.24));
  b.ball(a,0,.926,0,.36,.39,.31,'#e7a676');
  b.ball(a,0,1.039,-.023,.396,.258,.347,'#563c36');
  b.block(a,.085,1.047,.118,.196,.103,.094,'#6e4737',turn(0,0,-.26));
  for(const sign of [-1,1]) {
    b.block(a,sign*.076,.946,.152,.034,.041,.015,'#44343a');
    const palm=v(sign*(.37+.04*lift),.65+lift*.35,0);
    b.beam(a,v(sign*.186,.727,0),v(sign*.294,.675+lift*.06,0),.15,.17,s.rescued?'#43ac92':'#e4a447');
    b.beam(a,v(sign*.294,.675+lift*.06,0),palm,.111,.13,'#e7af7b');
    b.ball(a,palm.x,palm.y,palm.z,.139,.156,.13,'#f1bf90');
  }
  // Overhead diamond/pulse and crosses communicate the objective in clean view.
  const flag=at(I,s.x,1.67+.062*Math.sin(t*4.0),s.z,.35);
  const mark=s.rescued?'#78ffd4':'#ffcc62';
  b.block(flag,0,.0,0,.34,.34,.102,s.rescued?'#176f64':'#975736',turn(0,0,pi/4));
  b.block(flag,0,.0,.063,.27,.27,.045,mark,turn(0,0,pi/4));
  if(s.rescued) {
    b.block(flag,-.038,-.020,.094,.105,.042,.023,'#20685a',turn(0,0,-.74));
    b.block(flag,.028,.012,.094,.162,.043,.023,'#20685a',turn(0,0,.80));
  }else{
    b.block(flag,0,0,.093,.060,.19,.02,'#664a3c');
    b.block(flag,0,0,.094,.181,.059,.02,'#664a3c');
  }
  const radius=(s.rescued?.68:.51)+.035*Math.sin(t*5);
  b.put('ring',s.rescued?'#73ecd0':'#f5bb5b',I,s.x,.121,s.z,radius*2,radius*2,.64,turn(pi/2));
}
const ironSilver='#e3e5df', ironGrey='#b0c4d3';
function drawIron(b,state) {
  const parts=[state.hand,...state.links,state.ball].map(p=>v(p.x,p.y,p.z));
  for(let i=0;i+1<parts.length;i++) {
    const a=parts[i], end=parts[i+1];
    let delta=end.clone().sub(a), len=delta.length();
    if(len<1e-5)continue;
    const center=a.clone().lerp(end,.5);
    const face=new T.Quaternion().setFromUnitVectors(UP,delta.divideScalar(len));
    const twist=turn(0,i%2===0?.42:1.61,0);
    b.put('ironRing',i%2?ironGrey:ironSilver,I,center.x,center.y,center.z,.138,len+.079,.158,face.multiply(twist));
  }
  const p=state.ball, r=p.radius, m=at(I,p.x,p.y,p.z,0.2);
  b.put('belt','#a4afad',m,0,0,0,r*1.91,r*1.91,r*.81,turn(1.20,0,.35));
  b.put('belt','#63758b',m,0,0,0,r*1.92,r*1.92,r*.63,turn(.20,.76,.25));
  for(const n of [v(.9,.24,.29),v(-.84,.31,.34),v(.1,.37,.92),v(-.11,.86,-.49),v(.12,-.14,-.98),v(-.18,-.97,.15),v(.81,-.25,-.51)]){
    n.normalize();
    const offset=n.clone().multiplyScalar(r*.85);
    b.put('stud','#94a3ad',m,offset.x,offset.y,offset.z,r*.43,r*.29,r*.43,new T.Quaternion().setFromUnitVectors(UP,n));
  }
}


export {I,UP,v,turn,at,hewnBox,shapeBatch,drawSkull,drawHero,drawSurvivor,drawIron};
