// Reusable hard-surface scenery and articulated silhouettes. A model is one
// indexed, vertex-coloured mesh even when it contains dozens of pieces.
export const rgb = value => {
  if (Array.isArray(value)) return value;
  const n = Number.parseInt(String(value || '#ffffff').replace('#',''),16);
  return [n>>16&255,n>>8&255,n&255].map(x=>x/255);
};
const norm = a => { const m=Math.hypot(...a)||1; return a.map(n=>n/m) };
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const sub=(a,b)=>a.map((v,i)=>v-b[i]);
export class Model {
  constructor() { this.vertices=[]; this.indices=[]; this.joint=0 }
  face(points,col) {
    const n=norm(cross(sub(points[1],points[0]),sub(points[2],points[0])));
    const first=this.vertices.length/12, color=rgb(col);
    points.forEach(p=>this.vertices.push(...p,...n,...color,0,0,this.joint));
    for(let i=1;i<points.length-1;i++) this.indices.push(first,first+i,first+i+1);
  }
  box(x,y,z,w,h,d,color,bevel=.06) {
    // Octagonal horizontal section catches rim light around external edges.
    const a=w/2,b=d/2,c=Math.min(a,b)*bevel;
    const shape=[[-a+c,-b],[a-c,-b],[a,-b+c],[a,b-c],[a-c,b],[-a+c,b],[-a,b-c],[-a,-b+c]];
    const ring=dy=>shape.map(([u,v])=>[x+u,y+dy,z+v]);
    const lo=ring(-h/2),hi=ring(h/2);
    for(let i=0;i<8;i++){const j=(i+1)%8;this.face([lo[j],lo[i],hi[i],hi[j]],color)}
    this.face([...hi].reverse(),color); this.face(lo,color);
  }
  limb(a,b,ra,rb,color,sides=6) {
    const axis=norm(sub(b,a));
    const u=norm(cross(axis,Math.abs(axis[1])>.85?[1,0,0]:[0,1,0]));
    const v=cross(axis,u);
    const section=(p,r)=>Array.from({length:sides},(_,i)=>{
      const t=i*Math.PI*2/sides;return p.map((k,j)=>k+r*(Math.cos(t)*u[j]+Math.sin(t)*v[j]))});
    const lo=section(a,ra),hi=section(b,rb);
    for(let i=0;i<sides;i++){const j=(i+1)%sides;this.face([lo[i],lo[j],hi[j],hi[i]],color)}
    if(ra) this.face([...lo].reverse(),color);
    if(rb) this.face(hi,color);
  }
  gem(x,y,z,w,h,d,col,n=8) {
    const ring=(yy,r)=>Array.from({length:n},(_,i)=>[x+Math.cos(i*2*Math.PI/n)*r*w/2, yy,z+Math.sin(i*2*Math.PI/n)*r*d/2]);
    const bot=ring(y-.22*h,.86),mid=ring(y+.20*h,1);
    for(let i=0;i<n;i++){const j=(i+1)%n;
      this.face([bot[j],bot[i],[x,y-h/2,z]],col);
      this.face([bot[j],mid[j],mid[i],bot[i]],col);
      this.face([mid[i],[x,y+h/2,z],mid[j]],col);
    }
  }
}
const bone='#e2e0cd',ivory='#fff2c9',metal='#364154',dark='#1d2537',aqua='#68ffda',gold='#e5ac55';
function skull(m,x,y,z,w,h,d,boss=false) {
  m.gem(x,y,z,w,h,d,boss?'#d4bbae':ivory);
  for(const s of [-1,1]){m.box(x+s*w*.22,y+h*.01,z+d*.43,w*.24,h*.26,d*.06,dark);
    m.box(x+s*w*.22,y+h*.01,z+d*.474,w*.10,h*.11,d*.04,boss?'#ff4028':aqua)}
  m.box(x,y-h*.32,z+d*.15,w*.54,h*.19,d*.58,bone);
  m.box(x,y-h*.27,z+d*.45,w*.36,h*.07,d*.05,metal);
}
function monster(boss,mutated) {
  const m=new Model(), joint=(a,b,r,col=bone)=>m.limb(a,b,r,r*.76,col,5);
  const hip=.43,shoulder=.74,ws=boss?.26:.29;
  m.gem(0,hip,0,.4,.15,.45,metal); joint([0,hip,0],[0,.78,0],.043);
  for(let i=0;i<4;i++) {
    const y=.53+i*.055, reach=.16+i*.02;
    for(const s of [-1,1]) {
      joint([0,y+.02,0],[s*reach,y+.036,.025],.024);
      joint([s*reach,y+.036,.025],[s*.07,y-.008,.19],.021,ivory);
    }
  }
  skull(m,0,.888,.045,boss?.34:.50,.22,.44,boss);
  for(const s of [-1,1]){
    m.joint=s;
    joint([s*.12,hip,0],[s*.16,.25,.08],.05);
    m.gem(s*.16,.25,.08,.11,.08,.13,metal);
    joint([s*.16,.23,.07],[s*.19,.055,-.035],.038);
    m.box(s*.19,.037,.06,.155,.072,.30,dark);
    m.joint=-s;
    for(let i=0;i<(boss?3:1);i++){
      const y=shoulder-i*.074, spread=(boss?.41:.46)-i*.046;
      const handY=y-(boss?.095+i*.018:.21);
      joint([s*ws,y,-.02],[s*spread,y-.055,-.08+i*.06],i?.034:.046);
      joint([s*spread,y-.055,-.08+i*.06],[s*(spread+.06),handY,.19+i*.10],.039);
      m.gem(s*(spread+.06),handY,.19+i*.10,.10,.07,.12,ivory);
    }
    if(boss) {
      m.joint=0; m.gem(s*.24,.755,0,.23,.16,.62,mutated?'#a13d36':metal);
      m.limb([s*.22,.79,0],[s*.39,.98,-.03],.066,.007,mutated?'#ff7440':gold);
      if(mutated)m.limb([s*.21,.66,-.11],[s*.48,.79,-.23],.045,.002,'#ff5137');
    }
  }
  m.joint=0;
  if(boss) m.gem(0,.63,.13,.16,.17,.18,mutated?'#ff563b':'#f2a860');
  return m;
}
function ranger(style) {
  const bright=style==='arcade';
  const m=new Model();
  for(const s of [-1,1]){
    m.joint=s;
    m.limb([s*.17,.49,0],[s*.23,.24,0],.107,.073,metal);
    m.box(s*.23,.135,0,.20,.22,.25,'#2d4960');
    m.box(s*.23,.047,-.04,.23,.09,.34,dark);
  }
  m.joint=0; m.gem(0,.65,0,.68,.40,.49,bright?'#1484ff':'#488d94');
  m.box(0,.66,.195,.42,.29,.12,'#254b54'); m.box(0,.74,.26,.26,.035,.035,aqua);
  m.box(0,.50,0,.49,.066,.4,'#ba824d');
  m.gem(0,.886,-.01,.405,.226,.43,'#d8a678');
  m.gem(0,.935,.018,bright?.66:.475,bright?.24:.158,bright?.71:.51,bright?'#44cfff':metal);
  if(bright) m.box(0,.992,.10,.11,.05,.54,'#fff5bf');
  m.box(0,.907,-.21,.34,.052,.074,aqua);
  for(const s of [-1,1]){
    m.gem(s*.27,.75,0,.23,.115,.31, gold);
    m.limb([s*.28,.72,0],[s*.31,.56,-.10],.064,.049,'#47838b');
    m.limb([s*.31,.56,-.10],[s*(s>0?.17:.09),.61,-.30],.057,.046,'#d8a678');
  }
  m.box(.16,.63,-.29,.115,.102,.57,dark); m.box(.16,.65,-.53,.074,.066,.26,'#799f9e');
  m.box(.16,.55,-.28,.089,.112,.09,'#906a4b');return m;
}
function sceneModule(kind) {
  const m=new Model();
  if(kind==='road'){
    m.box(0,-.033,0,1,.055,1,'#697978',0);
    for(const s of [-1,1]){
      m.box(s*.477,.001,0,.013,.008,1,'#d2b467',0);
      m.box(s*.46,.003,0,.005,.008,1,'#f3d597',0);
    }
    for(let i=0;i<4;i++)m.box(0,.003,(i-1.5)*.23,.009,.009,.095,'#b4bfb4',0);
  }else if(kind==='building'){
    m.box(0,.43,0,.9,.86,.92,'#516a76'); m.box(0,.82,0,.98,.09,1,'#9ca899');
    m.box(0,.89,0,.89,.075,.88,'#788c88');
    for(let i=0;i<4;i++)m.box(.22,.952,(i-1.5)*.12,.21,.03,.056,'#a1b5ae');
    m.box(-.26,.875,.26,.25,.085,.14,'#e29f61');
    m.box(0,.51,.48,.96,.06,.16,'#bc8057');
    m.box(-.19,.96,-.15,.30,.15,.25,'#475a60');
    for(let j=0;j<3;j++)for(const s of [-1,1]){
      m.box(s*.454,.21+j*.2,0,.022,.122,.69,'#283a4c');
      for(let i=0;i<3;i++)m.box(s*.472,.21+j*.2,(i-1)*.219,.018,.079,.13,i===1?'#edbe72':'#92b9b3');
    }
    m.box(0,.12,.465,.72,.18,.018,'#34545a');
    m.box(0,.27,.48,.83,.055,.07,'#b67f51');
    for(let i=0;i<3;i++)m.box((i-1)*.26,.55,.48,.16,.12,.035,'#acc8bc');
  }else if(kind==='masonry'){
    m.box(0,.50,0,.995,.998,.93,'#6d6664');
    for(let row=0;row<6;row++){
      const step=1/12, shift=(row%2)*step*.5;
      for(let j=-1;j<12;j++){
        const l=Math.max(-.5,-.5+j*step+shift),r=Math.min(.5,-.5+(j+1)*step+shift);
        if(r-l<.03)continue;
        m.box((l+r)/2,(row+.5)/6,0,r-l-.002,1/6-.013,.95+(row+j+6)%3*.025,
          ['#b6a190','#cfb89a','#a79481','#bea78b'][(j+row+8)%4],.07);
      }
    }
  }else if(kind==='timber'||kind==='brick'){
    m.box(0,.5,0,1,1,1,kind==='brick'?'#cdae8c':'#9c7757',.11);
  }else if(kind==='wall'){
    m.box(0,.46,0,1,.9,1,'#586062');
    for(let row=0;row<3;row++)for(let i=0;i<4;i++){
      const x=(i-1.5)/4;
      m.box(x,.17+row*.28,.005,.237,.251,1.025+(row+i)%3*.014,
        ['#ab8a6c','#bfa083','#a6937c','#c7ab84'][(row+i*3)%4]);
    }m.box(0,.94,0,1.04,.116,1.07,'#d7c29a');
    for(const side of [-1,1]){
      m.box(side*.43,.50,.53,.038,.9,.04,'#68696b');
      m.box(side*.43,.95,0,.052,.12,1.09,'#7c827b');
    }
  }else if(kind==='barricade'){
    for(const s of [-1,1])m.box(s*.37,.20,0,.15,.40,.7,metal);
    m.box(0,.61,0,.97,.53,.48,'#c39044');
    for(let i=0;i<3;i++)m.box((i-1)*.29,.60,.248,.12,.50,.065,dark);
    m.box(0,.93,0,1,.075,.56,gold);
  }else if(kind==='field'){
    m.face([[-.5,0,0],[.5,0,0],[.5,1,0],[-.5,1,0]],'#ffffff');
  }else if(kind==='flare'){
    for(let i=0;i<8;i++){
      const a=i*Math.PI/4,r=i%2?.18:.53;
      const b=a+Math.PI/4,rb=i%2?.53:.18;
      m.face([[0,0,0],[r*Math.cos(a),0,r*Math.sin(a)],[rb*Math.cos(b),0,rb*Math.sin(b)]],'#ffffff');
    }
  }else if(kind==='gate'){
    for(const s of [-1,1]){
      m.box(s*.468,.47,0,.064,.94,.55,'#315464');
      m.box(s*.462,.48,.28,.035,.88,.10,aqua);
      m.box(s*.467,.075,0,.1,.15,1,metal);
    }m.box(0,.957,0,1,.086,.62,'#3e7c7b');
    m.box(0,.926,.34,.88,.023,.08,aqua);
    m.box(0,.78,0,.82,.36,.4,'#23565c');
  }else if(kind==='weapon'){
    m.gem(0,.49,0,.93,.94,.58,'#448f9c');
    m.box(0,.55,.30,.70,.13,.12,'#ffd889');m.box(-.16,.43,.32,.13,.22,.10,ivory);
    m.box(.32,.57,.30,.20,.073,.12,ivory);
  }else if(kind==='lamp'){
    m.limb([0,0,0],[0,.86,0],.055,.032,'#394e55',6);
    m.box(0,.14,0,.19,.26,.2,'#adb3a0');
    m.box(.16,.86,0,.40,.052,.07,'#587273');
    m.box(.33,.85,0,.30,.084,.16,'#e0a455');
    m.box(.33,.81,0,.24,.027,.13,'#fff3b1');
  }else if(kind==='crate'){
    m.box(0,.48,0,.93,.87,.93,'#97735d');
    for(const side of [-1,1]){
      m.box(side*.31,.49,0,.083,.94,.99,'#576d71');
      m.box(0,.49,side*.32,.99,.94,.067,'#617b79');
    }
    m.box(.12,.49,.476,.26,.22,.017,'#d5be8d');
  }else if(kind==='chain'){
    for(let j=0;j<8;j++){const a=j*Math.PI/4,b=a+Math.PI/4;
      m.limb([.40*Math.cos(a),.5,.37*Math.sin(a)],[.40*Math.cos(b),.5,.37*Math.sin(b)],.10,.10,'#c7a777',5)}
  }else if(kind==='ground'){
    m.box(0,-.05,0,1,.1,1,'#738073',0);
  }else if(kind==='ball'){
    m.gem(0,.5,0,.85,.85,.85,metal,10);
    for(let i=0;i<8;i++){
      const x=Math.cos(i*Math.PI/4),z=Math.sin(i*Math.PI/4);
      m.limb([x*.35,.50,z*.35],[x*.54,.5,z*.54],.075,0,gold);
    }m.limb([0,.85,0],[0,1.03,0],.1,0,gold);
  }else if(kind==='coin'){
    m.limb([0,.25,0],[0,.75,0],.48,.48,gold,12);m.limb([0,.76,0],[0,.82,0],.34,.34,'#ffe39b',10);
  }else if(kind==='debris'){
    m.gem(0,.48,0,1,.95,.93,'#e4ccb0',6);
  }else if(kind==='shadow'||kind==='tracer'){
    m.face([[-.5,0,-.5],[-.5,0,.5],[.5,0,.5],[.5,0,-.5]],'#ffffff');
  }else{ m.box(0,.5,0,1,1,1,'#eeeeee'); }
  return m;
}
export function makeModel(kind,style){
  let m;
  if(kind==='hero'||kind==='survivor')m=ranger(style);
  else if(kind==='enemy'||kind==='boss'||kind==='mutant')m=monster(kind!=='enemy',kind==='mutant');
  else m=sceneModule(kind);
  if(style==='arcade' && kind==='gate'){
    m=new Model();
    for(const side of [-1,1]){
      m.box(side*.474,.50,0,.06,.96,.65,'#f9ffff');
      m.box(side*.474,.10,0,.13,.20,.98,'#48536e');
      m.box(side*.474,.94,0,.10,.12,.82,'#efffff');
    }
    m.box(0,.98,0,1,.055,.58,'#ddfaff');
    m.box(0,.018,0,.95,.027,.7,'#ffffff');
  }
  if(style==='frost'){
    // Alternate silhouettes inside the same physical envelope.
    m.joint=0;
    if(kind==='hero'||kind==='enemy'){
      m.box(0,.93,0,.41,.12,.4,'#92c7df');
      for(const side of [-1,1])
        m.limb([side*.17,.91,.01],[side*.37,.99,-.04],.085,.006,'#ceeaf3');
    }else if(kind==='boss'||kind==='mutant'){
      for(let i=-2;i<=2;i++)m.limb([i*.07,.88,0],[i*.13,.994,-.14],.053,.002,'#87cedb');
    }else if(kind==='building'){
      m.gem(0,.88,0,.96,.22,.91,'#b8d8df',4);
      m.limb([.22,.86,.12],[.22,1.06,.12],.07,.02,'#7cb3be');
    }
  }
  if(['hero','survivor','enemy','boss','mutant'].includes(kind)){
    const lo=[Infinity,Infinity,Infinity], hi=[-Infinity,-Infinity,-Infinity];
    for(let i=0;i<m.vertices.length;i+=12) for(let k=0;k<3;k++){
      lo[k]=Math.min(lo[k],m.vertices[i+k]);hi[k]=Math.max(hi[k],m.vertices[i+k]);
    }
    for(let i=0;i<m.vertices.length;i+=12) for(let k=0;k<3;k++){
      m.vertices[i+k]=(m.vertices[i+k]-(k===1?lo[k]:(hi[k]+lo[k])/2))/(hi[k]-lo[k]);
      m.vertices[i+3+k]*=hi[k]-lo[k];
    }
  }
  return m;
}
