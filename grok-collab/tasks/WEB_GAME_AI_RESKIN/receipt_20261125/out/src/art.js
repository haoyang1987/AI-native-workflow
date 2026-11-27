import * as T from 'three';

// All models are built from local geometry. Measurements are world metres.
const UP = new T.Vector3(0, 1, 0);
const I = new T.Matrix4();
const ZERO = new T.Euler();
const v = (x, y, z) => new T.Vector3(x, y, z);
const boxVec = ([x, y, z]) => v(x, y, z);
const pi = Math.PI, tau = 2 * pi;
const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));
const mix = (a, b, f) => (1 - f) * a + f * b;
function rand(index) {
  const n = Math.sin(index * 127.71 + 57.93) * 43758.5453;
  return n - Math.floor(n);
}
function hash(key) {
  let h = 2166136261;
  for (const c of String(key)) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
  return h >>> 0;
}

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
const ROAD=['#59677a','#667386','#606b7c','#647185','#576575','#6b7485','#606c7c'];
const RED=['#b74f3e','#b65b44','#be6247','#a94b3d','#c0694c','#ad5141','#bc5941'];
const COPPER='#d39a61', IRON='#333a48', DARK='#292d3a', BONE='#f4d49c';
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
function lamp(b,m,x,y,z,scale=1) {
  const a=at(m,x,y,z).scale(v(scale,scale,scale));
  b.disc(a,0,-.13,0,.48,.16,.48,IRON);
  b.block(a,0,.07,0,.29,.35,.29,'#ffb95b');
  b.box(a,0,.08,.151,.16,.27,.017,'#ffdf91');
  for(const s of [-1,1])for(const t of [-1,1])b.box(a,.156*s,.08,.156*t,.038,.42,.038,'#5e4943');
  b.disc(a,0,.29,0,.45,.10,.45,'#655344');
  b.cone(a,0,.385,0,.37,.15,.37,'#493e3a');
}
function drain(b,m,x,z,scale=1) {
  const a=at(m,x,.045,z).scale(v(scale,scale,scale));
  b.disc(a,0,.009,0,1.14,.035,1.14,'#879099');
  b.disc(a,0,.029,0,1.02,.036,1.02,'#424955');
  for(let i=-2;i<=2;i++) b.block(a,.16*i,.05,0,.072,.03,.85-Math.abs(i)*.10,'#6b7780');
}
function architecture(b) {
  const identity=I;
  b.box(I,0,-.36,-1,40,.60,43,'#4a5667');
  // Large, individually cut pavers make the street scale legible in motion.
  for(let row=-16;row<=13;row++) for(let col=-8;col<=8;col++) {
    const n=(row+18)*32+col+9;
    const x=col*1.39+(row%2)*.69,z=row*.72;
    if(Math.abs(x)<2.11 && z<-.12 && z>-4.05) continue;
    b.block(I,x,-.051+rand(n)*.007,z,1.372,.13,.704,ROAD[Math.floor(rand(n*3)*ROAD.length)]);
    if(rand(n*5)>.91) b.box(I,x+.22,.019,z+.11,.26,.006,.015,'#84909a',turn(0,rand(n)*.7,0));
  }
  // Raised foundation, floor tiles and sill. No decoration blocks the breach.
  b.block(I,0,.0,-2.14,5.82,.12,4.76,'#47424a');
  for(let r=0;r<5;r++)for(let c=0;c<6;c++){
    const palette=['#8d7873','#8b7470','#918078','#86706f','#948077'];
    b.block(I,(c-2.5)*.844,.072,-.47-r*.82,.833,.055,.806,palette[Math.floor(rand(60+c+6*r)*palette.length)]);
  }
  b.block(I,0,.058,.17,5.88,.08,.28,'#ad8b76');
  for(const s of [-1,1]) {
    // Street gutters and red enamel rescue-lane markings.
    b.box(I,3.48*s,.022,1.5,.21,.028,18,'#3c4756');
    b.box(I,3.48*s,.042,1.5,.028,.022,18,'#a59b8e');
    for(let k=0;k<15;k++) {
      const z=k*.82-7;
      b.block(I,3.78*s,.067,z,.34,.18,.803,k%3?'#8c8582':'#a69a8e');
    }
  }
  for(const [x,z,scale] of [[-2.0,6.2,.75],[4.1,-4.8,.63],[-3.10,-2,.49],[2.47,4,.57]])drain(b,I,x,z,scale);
  // Brick piers behind the room support a permanent carved skull sign.
  for(const side of [-1,1]) {
    const x=side*2.46, z=-4.76;
    b.block(I,x,1.07,z,.69,2.18,.73,'#71483f');
    b.block(I,x,.20,z,.84,.40,.90,'#705950');
    b.block(I,x,1.91,z,.81,.16,.88,'#c28767');
    b.block(I,x,2.17,z,.63,.41,.68,'#945642');
    lamp(b,I,x,2.55,z,.92);
    b.block(I,x,1.12,z+.38,.17,1.35,.08,'#aa7863');
    for(const band of [.42,1.67]) b.block(I,x,band,z+.38,.52,.10,.10,'#5e4944');
  }
  b.block(I,0,1.38,-4.86,4.90,2.8,.48,'#744b48');
  b.block(I,0,2.53,-4.83,4.90,.25,.62,'#bf8565');
  b.block(I,0,2.71,-4.84,4.24,.20,.65,'#78574e');
  b.block(I,0,2.87,-4.84,2.72,.24,.68,'#ac735a');
  for(const side of [-1,1]) {
    b.block(I,side*1.65,2.19,-4.54,1.05,.11,.07,'#e0aa7b');
    for(let i=0;i<3;i++) b.block(I,side*(1.28+i*.22),1.91,-4.56,.09,.26,.08,'#ab7765',turn(0,0,-.44*side));
  }
  const crest=at(I,0,2.67,-4.49).multiply(new T.Matrix4().makeRotationX(-.48));
  b.disc(crest,0,0,.02,1.78,.15,1.78,'#4d3940',turn(pi*.5));
  b.disc(crest,0,.02,.117,1.52,.08,1.52,'#b47b52',turn(pi*.5));
  b.disc(crest,0,.02,.172,1.34,.075,1.34,'#673f40',turn(pi*.5));
  for(const s of [-1,1]){
    b.beam(crest,v(.38*s,.15,.20),v(.72*s,.41,.16),.21,.22,'#d5ad79');
    b.beam(crest,v(.72*s,.41,.16),v(.77*s,.66,.08),.12,.13,'#e7c78d');
    b.cone(crest,.76*s,.69,.08,.13,.24,.12,BONE,turn(0,0,s*.27));
  }
  drawSkull(b,at(crest,0,.07,.28),.94);
  // Repeating silhouettes frame the block behind the target without hiding it.
  for(const [x,z,w,h,d] of [[-4.40,-7.45,3.9,2.8,3.3],[.05,-8.85,4.1,2.25,3.3],[4.5,-7.99,3.1,2.7,3.55],[-6.44,-2.85,3.7,1.50,3.3],[6.8,-2.82,3.15,1.4,4.5],[-5.97,3.33,3.6,.77,3.85],[6.4,4.86,3.33,.74,3.4]]){
    const a=at(identity,x,0,z),roof=z<-6;
    b.block(a,0,.12,0,w+.22,.28,d+.23,'#495262');
    b.block(a,0,h/2,0,w,h,d,roof?'#6e6570':'#726c70');
    b.block(a,0,h-.04,0,w+.23,.17,d+.25,'#9e8b83');
    b.block(a,0,h+.059,0,w+.08,.07,d+.11,'#4f5663');
    for(const s of [-1,1]) {
      b.block(a,w*s*.29,h*.49,d*.5,.59,h*.57,.07,'#424852');
      for(const dx of [-.18,.18]) b.block(a,w*s*.29+dx,h*.49,d*.5+.055,.061,h*.56,.057,'#74757b');
      b.block(a,w*s*.29,h*.40,d*.5+.05,.58,.055,.062,'#8e8180');
    }
    if(roof) {
      for(const side of [-1,1]) b.block(a,w*side*.238,h+.39,0,w*.56,.24,d+.21,side<0?'#536777':'#65798b',turn(0,0,side*-.36));
      b.block(a,0,h+.63,0,.20,.25,d+.35,'#8d9192');
      b.block(a,w*.28,h+.58,-.48,.36,.98,.49,'#735f5c');
      b.block(a,w*.28,h+1.04,-.48,.49,.12,.62,'#a69282');
    }else{
      for(const sx of [-1,1]) b.block(a,w*sx*.46,h+.21,0,.20,.33,d+.15,'#827b7a');
    }
  }
  // Faded approach arrows point from the starting position towards the wall.
  for(const z of [1.46,2.01]) for(const side of [-1,1]) {
    b.block(I,-.30+.115*side,.031,z,.304,.018,.069,'#cdb884',turn(0,-side*.54));
  }
  // A restrained foreground landing apron and chipped safety paint.
  for(let i=-2;i<=2;i++){
    b.block(I,i*.49,.025,7.18,.30,.021,.12,'#c6ac78',turn(0,-.37));
    b.block(I,i*.49,.025,7.48,.30,.021,.12,'#b29973',turn(0,-.37));
  }
  for(const [x,z,yaw] of [[-4.26,4.14,.15],[4.69,-.55,-.10],[-4.41,-3.76,.31]]){
    const a=at(I,x,0,z,yaw); b.block(a,0,.30,0,.85,.62,.65,'#886c59');
    for(const s of [-1,1])b.block(a,.31*s,.30,.337,.09,.64,.07,'#544c4c');
    b.block(a,0,.31,.348,.81,.087,.06,'#bf9b70',turn(0,0,.42));
    b.block(a,0,.63,0,.88,.10,.68,'#a88c68');
  }
}

function furniture(b,m) {
  // Built as a two-door armoire. Top detail stays visible from the high camera.
  b.block(m,0,.02,0,1.56,1.35,.72,'#865135');
  b.block(m,0,-.66,0,1.70,.14,.80,'#674331');
  b.block(m,0,.67,0,1.70,.16,.80,'#d59b57');
  for(let i=-2;i<=2;i++) b.block(m,i*.286,.757,0,.272,.025,.727,i%2?'#d7a164':'#c88d50');
  for(const s of [-1,1]){
    b.block(m,.39*s,-.025,.365,.72,1.10,.076,'#b67640');
    b.block(m,.39*s,.02,.409,.53,.84,.029,'#9a6038');
    for(let j=0;j<3;j++)b.block(m,.39*s+(j-1)*.162,.02,.433,.15,.81,.017,j%2?'#c58d52':'#bd8045');
    b.block(m,.39*s,-.015,.445,.61,.073,.045,'#e0aa67',turn(0,0,s*.75));
    for(const h of [-.46,.50])b.block(m,.63*s,h,.422,.224,.105,.073,'#525356');
    b.block(m,.116*s,.105,.46,.068,.16,.07,'#e7bc72');
    b.block(m,.79*s,0,0,.12,1.35,.78,'#9c683e');
    for(const z of [-.34,.34]) b.block(m,.76*s,-.70,z,.13,.12,.13,'#665044');
  }
}
function walls(b,entities) {
  for(const e of entities) {
    const [w,h,d]=e.size, mat=new T.Matrix4().compose(v(e.x,e.y,e.z),new T.Quaternion(e.q.x,e.q.y,e.q.z,e.q.w),v(1,1,1));
    if(e.kind==='furniture') {furniture(b,mat);continue;}
    const n=hash(e.id)%997;
    if(e.kind==='debris'){
      const shade=e.source==='wall'?RED[n%RED.length]:['#b17a4b','#d39b5f','#8d613e'][n%3];
      b.block(mat,0,0,0,w,h,d,shade);
      if(e.source==='furniture' && Math.max(w,h)>.8) {
        b.block(mat,0,0,d*.50,w*.74,Math.min(.055,h*.6),.012,'#e0ad70');
      }
      continue;
    }
    const side=w<d, length=side?d:w;
    const wallMat=side?mat.clone().multiply(new T.Matrix4().makeRotationY(pi/2)):mat;
    // Mortar, main cut stone and an attached band of coping. The visible brick
    // and all its masonry detail disappear together only on a physics fracture.
    b.box(wallMat,0,0,0,length*.987,h*.994,.33,'#805246');
    b.block(wallMat,0,.003,0,length*.973,h*.965,.365,RED[n%RED.length]);
    if(e.row===1) {
      b.block(wallMat,0,h*.40,0,length*.989,.167,.402,'#d58b62');
      b.block(wallMat,0,h*.476,0,length*.97,.057,.411,'#edaf7e');
      if(length>.64 && n%4===0) {
        b.block(wallMat,length*.19,h*.25,.189,.072,.128,.015,'#a45b47',turn(0,0,-.47));
        b.block(wallMat,length*.16,h*.18,.190,.05,.051,.015,'#b8644b');
      }
    } else if(length>.65 && n%3===0) {
      b.block(wallMat,-length*.17,-h*.19,.185,.18,.024,.012,'#d17152');
    }
  }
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
  const s=state.survivor, t=state.tick/60, m=at(I,s.x,s.y,s.z,.30);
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
  const p=state.ball, r=p.radius||.34, m=at(I,p.x,p.y,p.z,0.2);
  b.put('ironOrb','#384960',m,0,0,0,r*2,r*2,r*2);
  b.put('belt','#a4afad',m,0,0,0,r*1.91,r*1.91,r*.81,turn(1.20,0,.35));
  b.put('belt','#63758b',m,0,0,0,r*1.92,r*1.92,r*.63,turn(.20,.76,.25));
  for(const n of [v(.9,.24,.29),v(-.84,.31,.34),v(.1,.37,.92),v(-.11,.86,-.49),v(.12,-.14,-.98),v(-.18,-.97,.15),v(.81,-.25,-.51)]){
    n.normalize();
    const offset=n.clone().multiplyScalar(r*.955);
    b.put('stud','#94a3ad',m,offset.x,offset.y,offset.z,r*.43,r*.29,r*.43,new T.Quaternion().setFromUnitVectors(UP,n));
  }
}

function effects(b,state) {
  for(let i=state.events.length-1;i>=0;i--){
    const e=state.events[i], age=(state.tick-e.tick)/60;
    if(age>2.1)break;
    const rescue=e.type==='rescue';
    if(!rescue && age>.50)continue;
    const base=hash(e.id)%1024;
    if(rescue) {
      for(let j=0;j<26;j++){
        const t=age-j%4*.075;
        if(t<=0||t>1.65)continue;
        const theta=rand(base+j*7)*tau, distance=(.38+rand(base+j)*.91)*t;
        const h=.85+(2.3+rand(base+3*j)*1.3)*t-2.5*t*t;
        if(h<.08)continue;
        b.block(I,e.x+Math.cos(theta)*distance,h,e.z+Math.sin(theta)*distance,.061,.13,.022,
          ['#ffce68','#66e5c4','#d2f4dc','#f4a355'][j%4],turn(t*6+j,theta+t*3,t*3));
      }
      for(let j=0;j<2;j++){
        const t=age-j*.26;
        if(t<0||t>1)continue;
        const sz=.63+1.9*t;
        b.put('ring',j?'#76dfbb':'#fcd68b',I,e.x,.145,e.z,sz,sz,.55*(1-t),turn(pi/2));
      }
      continue;
    }
    for(let j=0;j<7;j++){
      const angle=rand(base+j*3)*tau, radial=(.66+1.5*rand(base+j*8))*age;
      const y=e.y+.07+age*(1.02+2.1*rand(base+j*6))-4.5*age*age;
      if(y<.03)continue;
      const scale=(1-age*1.75)*(.047+.047*rand(j+base)), c=j%3?'#f9c778':'#fff6c6';
      b.put('stud',c,I,e.x+Math.cos(angle)*radial,y,e.z+Math.sin(angle)*radial,scale,scale*1.65,scale,turn(age*5,angle,age*7));
    }
  }
}
function contactShadows(scene) {
  const board=document.createElement('canvas');board.width=board.height=48;
  const ctx=board.getContext('2d'), grad=ctx.createRadialGradient(24,24,1,24,24,24);
  grad.addColorStop(0,'rgba(35,29,39,.49)');grad.addColorStop(.45,'rgba(34,28,39,.27)');grad.addColorStop(1,'rgba(42,34,41,0)');
  ctx.fillStyle=grad;ctx.fillRect(0,0,48,48);
  const texture=new T.CanvasTexture(board);texture.colorSpace=T.SRGBColorSpace;
  const material=new T.MeshBasicMaterial({map:texture,transparent:true,depthWrite:false});
  const geo=new T.PlaneGeometry(1,1);
  const marks=Array.from({length:5},(_,i)=>{
    const mesh=new T.Mesh(geo,material);mesh.rotation.x=-pi/2;if(i>=3)mesh.rotateZ(.65);mesh.renderOrder=1;mesh.layers.set(1);scene.add(mesh);return mesh;
  });
  function set(i,x,y,z,w,d){marks[i].position.set(x,y,z);marks[i].scale.set(w,d,1);}
  return {draw(s){
    const inRoom=p=>Math.abs(p.x)<2.65&&p.z<.18&&p.z>-4.28;
    set(0,s.hero.x,inRoom(s.hero)?.105:.025,s.hero.z,1.03,.83);
    set(1,s.survivor.x,inRoom(s.survivor)?.11:.029,s.survivor.z,.70,.52);
    set(2,s.ball.x+s.ball.y*.19,inRoom(s.ball)?.107:.027,s.ball.z-s.ball.y*.18,.60+s.ball.y*.12,.54+s.ball.y*.12);
    set(3,s.hero.x+.31,inRoom(s.hero)?.104:.025,s.hero.z-.26,1.74,.69);
    set(4,s.survivor.x+.18,inRoom(s.survivor)?.109:.029,s.survivor.z-.16,1.03,.50);
  },dispose(){material.dispose();texture.dispose();geo.dispose();}};
}
export function createArt(canvas) {
  const renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:false,powerPreference:'high-performance'});
  renderer.setPixelRatio(1); renderer.setSize(540,960,false);
  renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap;
  renderer.shadowMap.autoUpdate=false;renderer.autoClear=false;
  renderer.outputColorSpace=T.SRGBColorSpace;
  const scene=new T.Scene();scene.background=new T.Color('#657687');
  scene.fog=new T.Fog('#a3a4a4',21,45);
  const viewWidth=8.82, viewHeight=viewWidth*16/9;
  const cam=new T.OrthographicCamera(-viewWidth/2,viewWidth/2,viewHeight/2,-viewHeight/2,.1,75);
  const focus=v(.12,.36,-.11);
  cam.position.copy(focus).add(v(4.0,16.4,13.1));cam.lookAt(focus);cam.updateMatrixWorld();
  scene.add(new T.HemisphereLight('#fff0d9','#aaa9b2',1.65));
  const sun=new T.DirectionalLight('#ffedcc',2.37);
  sun.position.set(-5.7,12.0,5.4);sun.target.position.set(0,0,-.8);
  sun.castShadow=true;
  Object.assign(sun.shadow.camera,{left:-8,right:8,bottom:-9,top:9,near:.2,far:33});
  sun.shadow.mapSize.set(1024,1024);sun.shadow.bias=-.00062;sun.shadow.normalBias=.025;
  scene.add(sun,sun.target);
  const fill=new T.DirectionalLight('#bddefa',.70);fill.position.set(3.5,6,-6);scene.add(fill);
  const solid=new T.MeshStandardMaterial({roughness:.86,metalness:.035,flatShading:true});
  const geometries={
    hewn:hewnBox(.085), box:new T.BoxGeometry(1,1,1), cyl:new T.CylinderGeometry(.5,.5,1,10),
    cone:new T.ConeGeometry(.5,1,6), orb:new T.SphereGeometry(.5,8,5),
    ironOrb:new T.IcosahedronGeometry(.5,1),stud:new T.ConeGeometry(.5,1,4),
    ring:new T.TorusGeometry(.5,.016,5,40),ironRing:new T.TorusGeometry(.5,.15,5,10),
    belt:new T.TorusGeometry(.5,.037,5,12)
  };
  // The camera is fixed. Cache the intact street's colour AND depth so moving
  // hands, chain and rubble can still pass in front of or behind each wall.
  // A fracture changes this cache; normal animation doesn't repaint the city.
  for(const light of scene.children.filter(o=>o.isLight))light.layers.enableAll();
  const fixed=shapeBatch(scene,geometries,solid);
  const standing=shapeBatch(scene,geometries,solid);
  const live=shapeBatch(scene,geometries,solid,1);
  const plate=new T.WebGLRenderTarget(canvas.width,canvas.height,{depthBuffer:true});
  plate.samples=2;
  plate.texture.colorSpace=T.SRGBColorSpace;
  plate.depthTexture=new T.DepthTexture(canvas.width,canvas.height,T.UnsignedIntType);
  const cardScene=new T.Scene(), cardCam=new T.Camera();
  const cardMat=new T.ShaderMaterial({
    uniforms:{col:{value:plate.texture},zbuf:{value:plate.depthTexture}},
    vertexShader:`varying vec2 coords;void main(){coords=uv;gl_Position=vec4(position.xy,0.,1.);}`,
    fragmentShader:`uniform sampler2D col;uniform sampler2D zbuf;varying vec2 coords;
    void main(){gl_FragColor=texture2D(col,coords);gl_FragDepth=texture2D(zbuf,coords).r;
    #include <colorspace_fragment>
    }`,
    depthTest:true,depthFunc:T.AlwaysDepth,depthWrite:true,toneMapped:false
  });
  const cardGeo=new T.PlaneGeometry(2,2);
  const card=new T.Mesh(cardGeo,cardMat);card.frustumCulled=false;
  cardScene.add(card);
  const background=scene.background;
  let previousStructure='';
  architecture(fixed);fixed.flush();
  const shadows=contactShadows(scene);
  function render(state) {
    const intact=[],debris=[];
    for(const entity of state.entities)(entity.kind==='debris'?debris:intact).push(entity);
    const structure=state.seed+'|'+intact.map(e=>e.id).join(',');
    if(structure!==previousStructure){
      standing.start();walls(standing,intact);standing.flush();
      cam.layers.set(0);scene.background=background;renderer.setRenderTarget(plate);
      renderer.shadowMap.needsUpdate=true;renderer.clear();renderer.render(scene,cam);
      renderer.setRenderTarget(null);previousStructure=structure;
    }
    live.start();
    walls(live,debris);
    drawHero(live,state);drawSurvivor(live,state);drawIron(live,state);effects(live,state);
    live.flush();shadows.draw(state);
    scene.background=null;cam.layers.set(1);renderer.render(cardScene,cardCam);renderer.render(scene,cam);
  }
  function dispose() {
    fixed.dispose();standing.dispose();live.dispose();shadows.dispose();sun.shadow.dispose();
    plate.dispose();cardGeo.dispose();cardMat.dispose();
    for(const geo of Object.values(geometries)) geo.dispose();
    solid.dispose();renderer.dispose();
  }
  return {render,dispose};
}
