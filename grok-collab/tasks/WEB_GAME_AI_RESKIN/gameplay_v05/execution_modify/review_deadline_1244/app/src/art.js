import * as T from '../vendor/three.mjs';
import {C,rooms,pads,safe,posts,shedDimensions,DT,padOffer} from './layout.js';
import {I,v,turn,at,hewnBox,shapeBatch,drawSkull,drawHero,drawSurvivor,drawIron} from './figures.js';
import {createCharacters} from './characters.js';
const green='#78d6a3', gold='#ffce65', clay='#d87c58';
const roomColors=['#827672','#77818a','#788780'];
const tan=['#bb6953','#ca7658','#b8684e','#d78560','#b35f4e'];
function label(scene,width,height,{flat=false,color='#fff5d7',back='',fontSize=64}={}){
  const c=document.createElement('canvas');c.width=512;c.height=128;
  const ctx=c.getContext('2d'),map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;
  const mesh=new T.Mesh(new T.PlaneGeometry(width,height),new T.MeshBasicMaterial({map,transparent:true,depthWrite:false}));
  if(flat)mesh.rotation.x=-Math.PI/2;scene.add(mesh);
  let previous;
  return {mesh,set(text){
    if(text===previous)return;previous=text;ctx.clearRect(0,0,512,128);
    if(back){ctx.fillStyle=back;ctx.fillRect(0,6,512,116);}
    ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle=color;ctx.font='bold '+fontSize+'px "Microsoft YaHei",sans-serif';
    ctx.fillText(text,256,64,500);map.needsUpdate=true;mesh.visible=!!text;
  }};
}
// The two camp buildings sit beyond the playable end of the street.
function streetHouse(b,x,z,width,height,plaster,roof){
  const m=at(I,x,0,z),depth=1.58,front=depth/2;
  b.block(m,0,height/2,0,width,height,depth,plaster);
  b.block(m,0,.13,0,width+.045,.26,depth+.045,'#786857');
  for(const side of [-1,1]){
    b.box(m,side*(width/2-.10),height/2,0,.13,height,depth+.025,'#82715d');
    // A shutter on each gable and a lintel facing the camp.
    b.box(m,side*(width/2+.013),1.53,0,.05,.64,.67,'#536568');
  }
  b.box(m,-width*.21,.79,-front, .60,1.58,.07,'#665448');
  b.block(m,-width*.21,1.63,-front,.75,.12,.10,'#b59a75');
  for(const face of [-1,1]){
    b.box(m,width*.22,1.51,face*(front+.016),.60,.64,.055,'#516264');
    b.box(m,width*.22,1.51,face*(front+.048),.048,.64,.035,'#ae9375');
    b.block(m,width*.22,1.16,face*(front+.045),.70,.075,.12,'#bba181');
  }
  b.block(m,0,height-.10,0,width+.07,.13,depth+.07,'#786958');
  b.block(m,0,height+.06,0,width+.22,.12,depth+.22,roof);
}
function street(b,scene){
  const w=C.street_half_width*2,len=C.street_z[1]-C.street_z[0],mid=(C.street_z[1]+C.street_z[0])/2;
  b.box(I,0,-.18,mid,w,.34,len,'#596878');
  for(let j=0;j<Math.ceil(len/1.4);j++)for(let i=0;i<10;i++){
    const x=(i-4.5)*2.04,z=C.street_z[0]+.75+j*1.36;
    if(z+.64>C.street_z[1])continue;
    const palette=['#627380','#64737b','#6c7b83','#65737c','#65737d'];
    b.box(I,x,-.027,z,2.01,.048,1.326,palette[(7*i+3*j)%5]);
  }
  rooms.forEach((r,i)=>{
    b.box(I,0,.004,r.z,2*C.room_half_width,.024,2*C.room_half_depth,roomColors[i]);
    for(const q of [-1,1]){
      b.box(I,q*(C.room_half_width-.15),.026,r.z,.045,.015,2*C.room_half_depth-.18,'#d3bba0');
      b.box(I,0,.026,r.z+q*(C.room_half_depth-.15),2*C.room_half_width-.25,.015,.045,'#d3bba0');
    }
    const name=label(scene,2.2,.56,{flat:true,color:'#dfd9c9'});name.set('房间 '+r.id);
    name.mesh.position.set(-.8,.055,r.z+1.9);
  });
  b.disc(I,safe.x,.012,safe.z,C.safe_radius*2,.035,C.safe_radius*2,'#467569');
  b.box(I,safe.x,.044,safe.z,.21,.02,.94,'#bbecd2');
  b.box(I,safe.x,.045,safe.z,.92,.02,.21,'#bbecd2');
  for(let z=-20;z<=12;z+=2){
    for(const x of [-7,7])b.box(I,x,.004,z,.05,.012,.65,'#acaba0');
  }
  streetHouse(b,-3.65,14.38,2.50,2.55,'#bda485','#876c5b');
  streetHouse(b,2.10,14.44,2.72,2.68,'#b49a7f','#59797a');
  for(const [kind,p] of Object.entries(pads)){
    b.disc(I,p.x,.018,p.z,2*C.pad_radius,.045,2*C.pad_radius,kind==='coin'?'#a77a3e':'#965e49');
    b.put('ring',kind==='coin'?gold:clay,I,p.x,.05,p.z,2*C.pad_radius,2*C.pad_radius,1,turn(Math.PI/2));
  }
  b.flush();
}
function backWallSign(b,parent){
  const postBaseY=1.80,boardY=2.61,beamY=2.87;
  for(const side of [-1,1]){
    const postHeight=beamY-postBaseY;
    b.block(parent,side*.77,postBaseY+postHeight/2,0,.16,postHeight,.23,'#70543f');
  }
  b.block(parent,0,boardY,0,1.83,.45,.25,'#735646');
  b.block(parent,0,beamY,0,2.08,.14,.33,'#c4a77b');
  drawSkull(b,at(parent,0,boardY,.17),.55);
}
function masonry(b,t){
  const along=t.width>t.depth,span=along?t.width:t.depth,depth=along?t.depth:t.width;
  const parent=at(I,t.x,0,t.z,along?0:Math.PI/2);
  const coping=.12,unit=span/4,h=(t.height-coping)/2;
  for(let row=0;row<2;row++){
    let pos=0;
    for(const units of (row===1?[.5,1,1,1,.5]:[1,1,1,1])){
      const block=unit*units,idx=Math.floor(pos/unit*2+row*7+t.room.charCodeAt(0))%tan.length;
      b.block(parent,-span/2+pos+block/2,(row+.5)*h,0,block-.014,h-.018,depth,t.hp===1&&idx===1?'#70483d':tan[idx]);
      pos+=block;
    }
  }
  for(let i=0;i<4;i++){
    b.block(parent,-span/2+(i+.5)*unit,t.height-coping/2,0,unit-.014,coping,depth+.045,'#c39470');
  }
  if(t.side==='back')backWallSign(b,parent);
  if(t.hp===1){
    for(const sign of [-1,1])for(let i=0;i<3;i++)
      b.box(parent,i*.073-.12,.55+i*.24,sign*(depth/2+.009),.045,.31,.014,'#543c39',turn(0,0,i%2?.48:-.48));
  }
}
function skeleton(b,t,s){
  const m=at(I,t.x,0,t.z,.15*Math.sin(s.tick*.025+t.homeX));
  const pulse=.04*Math.sin(s.tick*.065+t.x*3),bone=t.hp===1?'#d2b48d':'#eee0bd';
  drawSkull(b,at(m,0,1.29+pulse,0),.58);
  b.block(m,0,.83,0,.10,.56,.12,'#aa9075');b.block(m,0,.54,0,.37,.14,.22,bone);
  for(let i=0;i<3;i++)b.block(m,0,.78+i*.115,0,.42-i*.037,.065,.22,bone);
  for(const sign of [-1,1]){
    const sway=sign*pulse;
    b.beam(m,v(sign*.14,.52,0),v(sign*.17,.28,sway),.095,.10,bone);
    b.beam(m,v(sign*.17,.28,sway),v(sign*.17,.08,sway+.025),.086,.09,bone);
    b.block(m,sign*.17,.076,sway+.065,.14,.095,.23,'#9a8067');
    b.beam(m,v(sign*.24,1.04,0),v(sign*.35,.81,sway),.088,.095,bone);
    b.beam(m,v(sign*.35,.81,sway),v(sign*.38,.69,.17),.082,.09,bone);
  }
}
function warehouse(b,tier){
  const {postHeight:h,roofCenterY,roofThickness}=shedDimensions(tier),[x,z]=C.shed_center;
  posts.forEach(p=>{b.block(I,p.x,h/2,p.z,p.width,h,p.depth,'#79583e');});
  b.box(I,x,.04,z,2.34,.08,1.77,'#b38e6a');
  b.block(I,x,roofCenterY,z,2.6,roofThickness,2.05,'#477179');
  for(let i=0;i<5;i++)b.box(I,x-.98+i*.49,h+.22,z,.06,.045,2.07,'#9abfc0');
  b.box(I,x,h-.19,z+.78,2.22,.27,.11,'#d1ae7b');
  for(let i=0;i<tier;i++)for(let k=0;k<3;k++)b.block(I,x-.62+k*.58,.23+i*.39,z+.04,.54,.37,.75,'#c68e62');
}
function carriedBricks(b,s){
  const n=Math.min(s.bricks,C.visible_brick_layers_max),p=at(I,s.hero.x,0,s.hero.z,s.hero.yaw);
  for(let j=0;j<n;j++)b.block(p,0,.65+j*.135,-.32,.48,.13,.24,j%2?'#e5a079':'#c77850',turn(0,j%2?.14:-.11));
}
export function createWorldScene(canvas) {
  const scene=new T.Scene();scene.background=new T.Color('#647583');
  const camera=new T.OrthographicCamera(-5.4,5.4,9.6,-9.6,.1,80);
  const focus=new T.Vector3(),offset=v(...C.camera_offset);
  scene.add(new T.HemisphereLight('#fff2dd','#b5bdc7',1.72));
  const sun=new T.DirectionalLight('#ffebc6',2.1);sun.position.set(-7,15,7);scene.add(sun);
  const rim=new T.DirectionalLight('#c4dbe8',.75);rim.position.set(4,8,-8);scene.add(rim);
  const geom={hewn:hewnBox(.045),box:new T.BoxGeometry(1,1,1),cyl:new T.CylinderGeometry(.5,.5,1,20),
    cone:new T.ConeGeometry(.5,1,8),orb:new T.SphereGeometry(.5,12,8),ironOrb:new T.SphereGeometry(.5,28,18),
    stud:new T.ConeGeometry(.5,1,4),ring:new T.TorusGeometry(.5,.014,5,48),ironRing:new T.TorusGeometry(.5,.14,5,12),
    belt:new T.TorusGeometry(.5,.026,6,28)};
  const material=new T.MeshStandardMaterial({roughness:.76,metalness:.05});
  const ballMesh=new T.Mesh(geom.ironOrb,new T.MeshStandardMaterial({color:'#435a70',metalness:.48,roughness:.44}));
  geom.ironOrb.computeBoundingSphere();scene.add(ballMesh);
  const fixed=shapeBatch(scene,geom,material),structure=shapeBatch(scene,geom,material),live=shapeBatch(scene,geom,material);
  street(fixed,scene);
  const characters=createCharacters(scene);
  const signs=Object.fromEntries(Object.entries(pads).map(([kind,p])=>{
    const tag=label(scene,2.64,.68,{flat:true,color:kind==='coin'?'#fff4b9':'#ffe3d1',back:'#28383bdc',fontSize:64});
    tag.mesh.position.set(p.x,.072,p.z+.01);return [kind,tag];
  }));
  const number=label(scene,.68,.28,{back:'#302821dd',fontSize:96});
  let lastTick=-1,signature='',zoomWidth=C.camera_width;
  function render(s){
    const reset=lastTick<0||s.tick<lastTick;
    const alpha=reset?1:1-Math.exp(-C.camera_follow_rate*DT*Math.max(0,s.tick-lastTick));
    lastTick=s.tick;
    focus.lerp(v(s.hero.x,.55,s.hero.z-.64),alpha);
    zoomWidth+=(C.camera_width+(s.ballTier===2?C.camera_max_level_retreat:0)-zoomWidth)*alpha;
    camera.left=-zoomWidth/2;camera.right=zoomWidth/2;camera.top=zoomWidth*8/9;camera.bottom=-camera.top;
    camera.updateProjectionMatrix();camera.position.copy(focus).add(offset);camera.lookAt(focus);camera.updateMatrixWorld();
    const structures=s.targets.filter(t=>t.kind==='wall');
    const key=s.shedTier+'|'+structures.map(t=>t.id+t.hp).join();
    if(key!==signature){structure.start();structures.forEach(t=>masonry(structure,t));warehouse(structure,s.shedTier);structure.flush();signature=key;}
    live.start();
    function shadow(x,z,w,d){live.disc(I,x+.045,.048,z+.015,w,.009,d,'#545e62');}
    shadow(s.hero.x,s.hero.z,.91,.64);shadow(s.ball.x,s.ball.z,s.ball.radius*1.75,s.ball.radius*1.22);
    for(const t of s.targets)if(t.kind==='skeleton'){shadow(t.x,t.z,.60,.44);skeleton(live,t,s);}
    for(const r of s.refugees)shadow(r.x,r.z,.62,.45);
    if(!characters.draw(s)){
      drawHero(live,s);for(const r of s.refugees)drawSurvivor(live,{tick:s.tick,survivor:{...r,rescued:r.state!=='waiting'}});
    }else for(const r of s.refugees){
      const c=r.state==='waiting'?gold:green;
      live.put('ring',c,I,r.x,.066,r.z,.73,.73,1,turn(Math.PI/2));
      if(r.state==='waiting')live.cone(I,r.x,2.0+.055*Math.sin(s.tick*.06),r.z,.19,.23,.19,c,turn(Math.PI));
    }
    for(const item of s.resources)if(item.owner==='ground'){
      if(item.kind==='brick')live.block(I,item.x,item.y,item.z,.31,.18,.19,clay,turn(0,item.dx*4));
      else{const rot=turn(.82,s.tick*.025+item.dx,0);
        live.disc(I,item.x,item.y+.09,item.z,.255,.064,.255,gold,rot);}
    }
    ballMesh.position.set(s.ball.x,s.ball.y,s.ball.z);ballMesh.scale.setScalar(s.ball.radius*2);
    drawIron(live,s);carriedBricks(live,s);
    for(let i=s.events.length-1;i>=0;i--){
      const e=s.events[i],age=(s.tick-e.tick)*DT;
      if(age>.40)break;
      if(e.type!=='hit')continue;
      for(let j=0;j<6;j++){
        const a=j*2.399+e.tick*.07,travel=age*(1.1+.13*j),size=(1-age/.41)*.092;
        live.block(I,e.x+travel*Math.cos(a),Math.max(.05,e.y+age*(1.2+.19*j)-4.7*age*age),
          e.z+travel*Math.sin(a),size,size*.8,size,e.hp===0?clay:gold,turn(a+age*4));
      }
    }
    for(const [kind,p] of Object.entries(pads)){
      const selected=s.pad.kind===kind,cap=kind==='coin'?C.ball_upgrade_coin_costs[s.ballTier]:C.warehouse_upgrade_brick_costs[s.shedTier];
      const base=kind==='coin'?'铁球':'仓棚';
      const cost=cap===undefined?'满级':kind==='coin'?cap+' 币':s.deposited+'/'+cap+' 砖';
      signs[kind].set(selected ? padOffer(s,kind) : base+' · '+cost);
      if(selected){
        const fraction=Math.min(1,s.pad.ticks*DT/C.pad_confirmation_seconds);
        const n=32;for(let j=0;j<Math.ceil(fraction*n);j++){
          const a=j*2*Math.PI/n;live.ball(I,p.x+Math.sin(a)*C.pad_radius,.09,p.z+Math.cos(a)*C.pad_radius,.09,.055,.09,'#f2f9bd');
        }
      }
    }
    number.set(s.bricks?String(s.bricks):'');
    number.mesh.position.set(s.hero.x+.43,1.65,s.hero.z+.07);number.mesh.quaternion.copy(camera.quaternion);
    live.flush();scene.updateMatrixWorld(true);
  }
  function inspect(s){
    const p=v(s.ball.x,s.ball.y,s.ball.z).project(camera);
    const grip=v(s.hand.x,s.hand.y,s.hand.z).project(camera);
    const meshScale=ballMesh.getWorldScale(v(0,0,0)),center=ballMesh.getWorldPosition(v(0,0,0));
    return {skin:characters.info(),cameraWidth:zoomWidth,ballNdc:[p.x,p.y],gripNdc:[grip.x,grip.y],aspect:canvas.width/canvas.height,
      ballMeshCenter:center.toArray(),ballDiameterRendered:2*meshScale.x*ballMesh.geometry.boundingSphere.radius};
  }
  return {scene,camera,update:render,inspect,selectSkin:characters.select,skin:characters.info};
}
export function createArt(canvas) {
  const renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:false,powerPreference:'high-performance'});
  renderer.setSize(540,960,false);renderer.outputColorSpace=T.SRGBColorSpace;
  const world=createWorldScene(canvas);
  return {inspect:world.inspect,selectSkin:world.selectSkin,skin:world.skin,render(s){
    world.update(s);renderer.render(world.scene,world.camera);
  }};
}

