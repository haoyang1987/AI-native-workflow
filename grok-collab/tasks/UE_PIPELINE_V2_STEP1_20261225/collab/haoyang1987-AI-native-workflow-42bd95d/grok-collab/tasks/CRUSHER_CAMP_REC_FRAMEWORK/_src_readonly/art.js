import * as T from '../vendor/three.module.min.js';
const cache=new Map(), materials=new Map();
export const group=(owner)=>{const g=new T.Group(); owner?.add(g); return g;};
function geo(id,build){if(!cache.has(id))cache.set(id,build());return cache.get(id);}
function paint(c){if(!materials.has(c))materials.set(c,new T.MeshStandardMaterial({color:c,roughness:.85,flatShading:true}));return materials.get(c);}
function piece(parent,g,c,x,y,z,w,h,d){
  const m=new T.Mesh(g,paint(c)); m.position.set(x,y,z);m.scale.set(w,h,d);m.castShadow=m.receiveShadow=true;parent.add(m);return m;
}
export function box(p,c,x,y,z,w,h,d){return piece(p,geo('cube',()=>new T.BoxGeometry()),c,x,y,z,w,h,d);}
export function cyl(p,c,x,y,z,r,h,n=8,top=r){const ratio=top/r;return piece(p,geo('c'+n+'/'+ratio,()=>new T.CylinderGeometry(ratio,1,1,n)),c,x,y,z,r,h,r);}
export function rock(p,c,x,y,z,w,h,d){return piece(p,geo('rock',()=>new T.IcosahedronGeometry(1,0)),c,x,y,z,w,h,d);}
export function ring(p,c,x,y,z,r,width){const m=piece(p,geo('ring'+width/r,()=>new T.RingGeometry(1-width/r,1,48)),c,x,y,z,r,r,r);m.rotation.x=-Math.PI/2;m.castShadow=false;return m;}
export function beam(p,c,a,b,w,d=w){const v=new T.Vector3(...b).sub(new T.Vector3(...a)),m=box(p,c,(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2,w,v.length(),d);m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),v.normalize());return m;}
const mergedMat=new T.MeshStandardMaterial({vertexColors:true,roughness:.87,flatShading:true});
// Bake rigid assemblies into one draw call, retaining the parent transform for growth and movement.
export function fuse(p){
  const pos=[],norm=[],colors=[];p.updateWorldMatrix(true,true);const inv=p.matrixWorld.clone().invert(),v=new T.Vector3();
  p.traverse(m=>{if(!m.isMesh)return;const g=m.geometry,mat=inv.clone().multiply(m.matrixWorld),nm=new T.Matrix3().getNormalMatrix(mat),c=m.material.color;
    for(let i=0;i<(g.index?.count??g.attributes.position.count);i++){const k=g.index?g.index.getX(i):i;
      v.fromBufferAttribute(g.attributes.position,k).applyMatrix4(mat);pos.push(v.x,v.y,v.z);v.fromBufferAttribute(g.attributes.normal,k).applyMatrix3(nm).normalize();norm.push(v.x,v.y,v.z);
      if(g.attributes.color){v.fromBufferAttribute(g.attributes.color,k);colors.push(v.x*c.r,v.y*c.g,v.z*c.b);}else colors.push(c.r,c.g,c.b);
    }});
  const g=new T.BufferGeometry();for(const [key,arr] of [['position',pos],['normal',norm],['color',colors]])g.setAttribute(key,new T.Float32BufferAttribute(arr,3));
  p.clear();const m=new T.Mesh(g,mergedMat);m.castShadow=m.receiveShadow=true;p.add(m);return p;
}
export function label(p,txt,x,y,z,size=1.1,bg='#344b40'){
 const c=document.createElement('canvas');c.width=384;c.height=92;const a=c.getContext('2d');a.fillStyle=bg;a.beginPath();a.roundRect(4,5,376,78,18);a.fill();a.strokeStyle='#fff3cfaa';a.lineWidth=3;a.stroke();a.fillStyle='#fff6da';a.font='bold 43px sans-serif';a.textAlign='center';a.textBaseline='middle';a.fillText(txt,192,46);
 const tex=new T.CanvasTexture(c);tex.colorSpace=T.SRGBColorSpace;const s=new T.Sprite(new T.SpriteMaterial({map:tex,depthWrite:false}));s.position.set(x,y,z);s.scale.set(4.17*size,size,1);p.add(s);return s;
}
const blue=0x2380ae, dark=0x284450, white=0xffeac0, wood=0x9b6236;
export function house(p,x,z,s=1,gold=false,work=false){
 const g=group(p);g.position.set(x,0,z);g.scale.setScalar(s);
 box(g,0xa69f82,0,.21,0,4.7,.42,3.9);box(g,white,0,1.55,0,4,2.75,3.3);
 for(const a of [-1,1])for(const b of [-1,1])box(g,wood,a*1.97,1.55,b*1.64,.21,2.8,.21);
 for(const side of [-1,1]){
 const shade=gold?0xf1a72f:work?0x38798b:blue;
 const slab=box(g,shade,0,3.37,side*.94,4.85,.28,2.31);slab.rotation.x=side*.54;
 for(let j=-2.2;j<2.4;j+=.55){const seam=box(g,gold?0xffcf5a:0x4397bf,j,3.53,side*.93,.075,.075,2.27);seam.rotation.x=side*.54;}
 }
 box(g,gold?0xd99027:dark,0,3.99,0,4.94,.18,.22);
 for(const a of [-1.4,1.4]){box(g,wood,a,1.62,1.69,.83,.98,.1);box(g,0x67acba,a,1.65,1.76,.64,.73,.07);box(g,white,a,1.65,1.81,.07,.75,.05);box(g,white,a,1.65,1.8,.69,.07,.05);}
 box(g,wood,0,1.13,1.71,.96,1.92,.16);box(g,0xdbba7e,0,.22,2.03,1.8,.26,.72);
 for(const a of [-1.05,1.05])box(g,wood,a,1.1,2.46,.13,2.1,.13);box(g,gold?0xf4bd48:0x427e99,0,2.18,2.15,2.5,.2,1.17);
 box(g,0xb87857,1.34,3.9,-.62,.56,1.54,.62);box(g,0x855745,1.34,4.69,-.62,.75,.2,.8);
 return fuse(g);
}
export function flag(p,x,z,h=4){cyl(p,0x715439,x,h/2,z,.09,h);box(p,0xffbc42,x+.59,h-.48,z,1.2,.76,.075);box(p,white,x+.28,h-.48,z+.05,.13,.76,.04);}
export function pine(p,x,z,s){
 const g=group(p);g.position.set(x,0,z);g.scale.setScalar(s);cyl(g,wood,0,.9,0,.24,1.8);
 for(const [y,r,h,c] of [[1.9,1.23,2.3,0x378255],[2.75,1,2,0x469661],[3.4,.71,1.6,0x64a65e]])cyl(g,c,0,y,0,r,h,7,0);
}
function tire(p,x,y,z,r){const g=group(p);g.position.set(x,y,z);cyl(g,0x28383a,0,0,0,r,.46,12).rotation.z=Math.PI/2;
 for(const side of [-1,1]){cyl(g,0x84979b,side*.242,0,0,r*.56,.05,10).rotation.z=Math.PI/2;cyl(g,0x425862,side*.28,0,0,r*.29,.06,6).rotation.z=Math.PI/2;}
 for(let i=0;i<12;i++){const a=i*Math.PI/6;box(g,0x364448,0,Math.cos(a)*r,Math.sin(a)*r,.48,.09,r*.28).rotation.x=a;}return fuse(g);}
export function truckModel(level){
 const root=group(),body=group(root),wheels=[],tools=[];const azure=0x1879be,trim=0x51b5dd;
 box(body,dark,0,.66,0,2.12,.38,3.85);box(body,azure,0,1,0,2.24,.45,3.7);
 box(body,0x374c53,0,1.24,-.96,1.98,.16,1.88);
 for(const a of [-1,1]){box(body,azure,a*1.04,1.52,-.98,.18,.57,1.98);box(body,trim,a*1.04,1.83,-.98,.22,.09,2.02);}
 box(body,azure,0,1.51,-1.88,2.18,.55,.15);box(body,trim,0,1.81,-1.88,2.19,.08,.17);
 box(body,0x244b5f,0,1.84,.49,1.98,1,1.22);box(body,0x8dd5e3,0,1.97,1.105,1.75,.54,.06);
 for(const a of [-1,1]){box(body,0x70bacd,a*1.003,1.96,.5,.05,.54,.91);box(body,azure,a*.95,1.92,1.14,.11,.81,.1);}
 box(body,azure,0,2.43,.48,2.2,.22,1.46);box(body,trim,0,2.56,.48,1.84,.05,1.14);box(body,azure,0,1.4,1.48,2.15,.5,.86);
 box(body,dark,0,1.24,1.94,1.13,.35,.09);for(const a of [-1,1]){box(body,0xffdc80,a*.82,1.43,1.94,.42,.27,.12);box(body,white,a*.83,1.54,-1.99,.28,.14,.08);}
 box(body,0x8ea4ac,0,.93,2,2.41,.23,.32);
 for(const a of [-1,1])for(const z of [-1.19,1.22])wheels.push(tire(root,a*1.1,.61,z,.59));
 if(level===3){for(const a of [-1,1])box(body,0xf4b73c,a*1.17,1.24,.3,.22,.79,2.1);box(body,0xf4c754,0,2.63,.48,1.15,.12,1.1);}
 const gold=level===3,metal=gold?0xe9aa29:0xa8bac1;
 if(level===1){
  // 液压横梁与双伸缩导轨，清晰表现左右带刺夹板水平向内合拢夹紧
  box(body,0x38505c,0,.92,2.14,4.2,.34,.36);
  box(body,0xc8d9dc,0,.92,2.34,3.7,.16,.16);
  for(const side of [-1,1])cyl(body,0x55717e,side*1.68,.92,2.34,.22,.65,8).rotation.z=Math.PI/2;
 }
 for(const side of [-1,1]){
 const g=group(root);g.position.set(side*(level===1?1.62:level===2?1.52:1.74),.96,2.23);
 g.userData.baseX=g.position.x;g.userData.side=side;
 if(level>1)beam(body,0x41555e,[side*.83,.9,1.45],[g.position.x,.9,2.86],.26);
 if(level===1){
  box(g,azure,0,.08,.96,.44,1.16,2.24);box(g,trim,0,.69,.96,.48,.1,2.28);
  cyl(g,0xd6e4e6,side*.46,.02,.28,.12,.92,8).rotation.z=Math.PI/2;
  for(let row=0;row<2;row++)for(let j=0;j<4;j++){cyl(g,0xd9e8ea,-side*.36,-.18+row*.46,j*.52+.18,.18,.52,4,0).rotation.z=side*Math.PI/2;}
  const f=fuse(g);f.userData.baseX=g.position.x;f.userData.side=side;tools.push(f);
 }else{
  for(let row=0;row<(gold?2:1);row++){
  const roll=group(g);roll.position.set(0,row*.98,.69);cyl(roll,metal,0,0,0,.55,2.5,12).rotation.x=Math.PI/2;
  for(let j=0;j<5;j++)for(let k=0;k<6;k++){const a=k*Math.PI/3+j*.32;const spike=cyl(roll,gold?0xffdb63:0xe0e8e5,Math.cos(a)*.64,Math.sin(a)*.64,j*.48-.96,.16,.46,5,0);spike.rotation.z=a-Math.PI/2;}
  const f=fuse(roll);f.userData.baseX=0;f.userData.side=side;f.userData.arm=g;tools.push(f);}
 }}
 fuse(body);return {root,wheels,tools};
}
export function humanoid(p,skin,shirt,pants){
 for(const side of [-1,1]){box(p,pants,side*.24,.43,0,.4,.83,.47);box(p,0x434744,side*.24,.16,.09,.45,.26,.62);box(p,shirt,side*.58,1.29,.06,.34,.52,.44).rotation.x=-.28;box(p,skin,side*.6,1.08,.31,.3,.33,.48);}
 box(p,shirt,0,1.23,0,.89,.91,.59);box(p,skin,0,2.02,.04,.73,.72,.66);box(p,0x353c38,0,2.39,0,.76,.14,.65);
 for(const a of [-1,1])box(p,0xffe18a,a*.19,2.05,.38,.14,.09,.035);
}
export function crate(p,x,y,z,s){box(p,0xbd8649,x,y,z,s,s,s);for(const a of [-1,1]){box(p,0xe2ad68,x+a*s*.38,y,z,s*.12,s*1.04,s*1.04);box(p,0xe2ad68,x,y+a*s*.39,z,s*1.02,s*.12,s*1.03);}box(p,0x936636,x,y,z+s*.52,s*1.18,s*.11,.06).rotation.z=.75;}
export function targetModel(type,variant=0){
 const g=group();if(['zombie','elite','boss'].includes(type)){
 const big=type==='boss',elite=type==='elite';humanoid(g,big?0xd54432:elite?0xa04d78:0x96ae79,big?0xb94735:elite?0x593e60:variant?0x477695:0xa05346,big?0x345483:0x49545c);
 if(elite||big)ring(g,big?0xf14f35:0xd57cac,0,.09,0,big?1.1:1.02,.12);
 g.scale.setScalar(big?3.3:elite?1.55:.91);
 }else if(type==='crate'){crate(g,0,.66,0,1.3);crate(g,.94,.4,.1,.76);}
 else if(type==='pickup'||type==='wreck'){let c=type==='pickup'?0xe6b642:0x65756a;box(g,c,0,.79,0,1.65,.57,3.05);box(g,c,0,1.32,.48,1.55,.85,1.23);box(g,0x63858b,0,1.45,1.11,1.3,.43,.05);box(g,0x5e5943,0,1.09,-.88,1.4,.08,.99);
 for(const a of [-1,1])for(const z of [-.96,.95])cyl(g,0x414a44,a*.82,.43,z,.42,.26).rotation.z=Math.PI/2;
 if(type==='wreck'){box(g,c,0,1.91,.28,1.13,.46,.93);box(g,dark,0,1.95,1.36,.24,.24,1.45);g.scale.setScalar(1.3);}
 }else if(type==='tanker'){box(g,0x595651,0,.57,0,1.95,.43,3.7);cyl(g,0xb06544,0,1.5,0,.93,3.45,12).rotation.x=Math.PI/2;for(const z of [-1.15,1.15])cyl(g,0x6e675d,0,1.5,z,.98,.21,12).rotation.x=Math.PI/2;cyl(g,0x736454,0,2.43,0,.38,.22);}
 else {for(let i=0;i<3;i++){box(g,0xa28a69,i*.7-.7,.48,i%2*.42,1.1,.96,1.4).rotation.y=i*.18;beam(g,0x705646,[i*.7-.7,.6,0],[i*.87-.8,2+i*.12,.2],.13);}}
 return fuse(g);
}

export function heroModel(level=1){
 const root=group(),body=group(root);
 // 战术底座与主力英雄角色（站在车顶射击位，自动 360° 转向索敌）
 cyl(body,0x334750,0,.08,0,.62,.16,12);
 for(const s of [-1,1])box(body,0x2f4352,s*.16,.44,0,.22,.56,.26);
 box(body,level===3?0xd97706:level===2?0x2563eb:0x1f6f54,0,.92,0,.58,.58,.38);
 box(body,0xf1c29b,0,1.42,.02,.42,.42,.4);
 // 战术头盔 + 护目镜
 box(body,level===3?0xf59e0b:0x2b3e47,0,1.62,0,.48,.22,.46);
 box(body,0x7dd3fc,0,1.44,.22,.36,.12,.06);
 // 双臂前伸持枪
 for(const s of [-1,1])box(body,0xf1c29b,s*.34,1.02,.28,.16,.18,.48);
 // 武器随等级进化：Lv.1 突击步枪 / Lv.2 双联重机枪 / Lv.3 爆裂散弹炮
 const gunMetal=0x263238,accent=level===3?0xffc13b:level===2?0x60a5fa:0xb0bec5;
 if(level===1){
  box(body,gunMetal,0,1.02,.72,.16,.18,.92);
  box(body,accent,0,1.08,.56,.12,.08,.45);
  cyl(body,0x90a4ae,0,1.02,1.26,.045,.36,8).rotation.x=Math.PI/2;
 }else if(level===2){
  box(body,gunMetal,0,1.02,.65,.44,.26,.78);
  box(body,accent,0,1.16,.58,.32,.1,.48);
  for(const s of [-1,1])cyl(body,0xcfd8dc,s*.13,1.02,1.22,.065,.62,8).rotation.x=Math.PI/2;
 }else{
  box(body,gunMetal,0,1.04,.66,.46,.34,.82);
  box(body,accent,0,1.22,.62,.42,.12,.56);
  cyl(body,0xffb703,0,1.04,1.26,.16,.52,10).rotation.x=Math.PI/2;
  cyl(body,0x1e293b,0,1.04,1.5,.11,.1,10).rotation.x=Math.PI/2;
 }
 fuse(body);
 const flash=new T.Mesh(new T.OctahedronGeometry(.26,0),new T.MeshBasicMaterial({color:0xffe066}));
 flash.position.set(0,1.02,1.58);flash.visible=false;root.add(flash);
 return {root,flash};
}
