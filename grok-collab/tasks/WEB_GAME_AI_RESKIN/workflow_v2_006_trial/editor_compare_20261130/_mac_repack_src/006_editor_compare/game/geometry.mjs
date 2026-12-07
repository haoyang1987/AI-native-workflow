// Metres, Y up. Anchors come exclusively from the current workshop document.
export const SCALE = Object.freeze({
  wallHeight: 2.40, brick: [0.561, 0.362, 0.420], course: 0.380, courses: 6,
  cap: 0.120, gateWidth: 3, gateClear: 2.30, gateTop: 2.94,
  shedRoofs: [3.00, 3.42, 3.84], pitch: 43, viewWidth: 10.8, padRadius: 0.65
});
const opening = [[-1.28,1.08],[-.82,1.18],[-.20,1.03],[.38,1.18],[1.20,1.08],
  [1.16,1.49],[1.30,1.77],[1.19,2.063],[-1.19,2.063],[-1.32,1.69],[-1.16,1.43]];
const slope = Math.tan(SCALE.pitch * Math.PI/180);
export const LINK_RADIUS = 0.055;
const vector = (x,y,z) => ({x,y,z});
function box(owner, material, x,y,z, w,h,d, appearance = {}) {
  return {owner, material, center:vector(x,y,z), size:vector(w,h,d), ...appearance};
}

// Decompose the signed (x, q) section at each corner, then clip the sloped
// prisms at the top and bottom of the individual stone. The same resulting
// polygons generate the convex collider and the exposed fracture faces.
function cutHeight(faces, plane, direction) {
  const kept = [], cap = [];
  for (const face of faces) {
    const out = [];
    for (let i=0; i<face.length; ++i) {
      const a=face[i], b=face[(i+1)%face.length];
      const da=(a[1]-plane)*direction, db=(b[1]-plane)*direction;
      if (da>=0) out.push(a);
      if ((da<0 && db>0)||(da>0 && db<0)) {
        const t=da/(da-db);
        const p=[a[0]+(b[0]-a[0])*t,plane,a[2]+(b[2]-a[2])*t];
        out.push(p);
        if (!cap.some(v=>Math.hypot(p[0]-v[0],p[2]-v[2])<1e-8)) cap.push(p);
      }
    }
    if (out.length>=3) kept.push(out);
  }
  if (cap.length>=3) {
    const x=cap.reduce((s,p)=>s+p[0],0)/cap.length, z=cap.reduce((s,p)=>s+p[2],0)/cap.length;
    cap.sort((a,b)=>Math.atan2(a[2]-z,a[0]-x)-Math.atan2(b[2]-z,b[0]-x));
    kept.push(cap);
  }
  return kept;
}

function openingPieces(wall,x0,x1,y0,y1,inside,material) {
  const cuts=[x0,...new Set(opening.map(p=>p[0]).filter(x=>x>x0 && x<x1)),x1].sort((a,b)=>a-b);
  const parts=[];
  for (let i=1; i<cuts.length; ++i) {
    const a=cuts[i-1], b=cuts[i], mid=(a+b)/2;
    const edges=[];
    for (let k=0; k<opening.length; ++k) {
      const l=opening[k], r=opening[(k+1)%opening.length];
      if (mid<=Math.min(l[0],r[0])||mid>=Math.max(l[0],r[0])) continue;
      const y=x=>l[1]+(r[1]-l[1])*(x-l[0])/(r[0]-l[0]);
      edges.push({a:y(a),b:y(b),m:y(mid)});
    }
    edges.sort((u,v)=>u.m-v.m);
    const bounds=[{a:-5,b:-5},...edges,{a:6,b:6}];
    for (let k=inside?1:0; k+1<bounds.length; k+=2) {
      const lo=bounds[k], hi=bounds[k+1];
      const q=[[a,lo.a],[b,lo.b],[b,hi.b],[a,hi.a]];
      const section=z=>q.map(([x,height])=>[wall.x+x,height+z*slope+(wall.z+.48)*-slope,z]);
      const front=section(wall.z+.21),back=section(wall.z-.21);
      let faces=[front,back,...front.map((p,j)=>[p,front[(j+1)%4],back[(j+1)%4],back[j]])];
      faces=cutHeight(cutHeight(faces,y0,1),y1,-1);
      if (faces.length<4) continue;
      const vertices=faces.flat();
      const center=vertices.reduce((s,p)=>[s[0]+p[0],s[1]+p[1],s[2]+p[2]],[0,0,0]).map(v=>v/vertices.length);
      const triangles=[];
      for (const face of faces) {
        for (let j=1; j<face.length-1; ++j) {
          const [p,u,v]=[face[0],face[j],face[j+1]];
          const ux=u[0]-p[0],uy=u[1]-p[1],uz=u[2]-p[2],vx=v[0]-p[0],vy=v[1]-p[1],vz=v[2]-p[2];
          const nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;
          const outward=nx*(p[0]-center[0])+ny*(p[1]-center[1])+nz*(p[2]-center[2]);
          if (Math.abs(outward)>1e-13) triangles.push(...p,...(outward>0?u:v),...(outward>0?v:u));
        }
      }
      if (triangles.length) parts.push({owner:wall.id,material,vertices:new Float32Array(vertices.flat()),
        triangles:new Float32Array(triangles)});
    }
  }
  return parts;
}

function wallParts(wall) {
  const parts=[], vertical=["left","right"].includes(wall.side);
  const count=vertical?9:12, width=SCALE.brick[0]+.008;
  const segment=(start,end,y,h,material,visualOnly)=>{
    const mid=(start+end)/2;
    return box(wall.id,material,wall.x+(vertical?0:mid),y+h/2,wall.z+(vertical?mid:0),
      vertical?.42:end-start,h,vertical?end-start:.42,{visualOnly});
  };
  const pierced=wall.id==="A-front";
  for (let row=0;row<7;++row) {
    const cap=row===6, n=cap?4:count, pitch=cap?wall.span/4:width;
    const y=row*SCALE.course, h=cap?SCALE.cap:SCALE.brick[1];
    // Shift the internal joints between courses while keeping the two cut end stones.
    for (let col=0; col<n; ++col) {
      const trim=(n*pitch-wall.span)/2;
      const shift=cap?0:(row%2?1:-1)*Math.min(trim,.085);
      const a=col===0?-wall.span/2:(col-n/2)*pitch+shift;
      const b=col===n-1?wall.span/2:(col+1-n/2)*pitch+shift;
      const material=cap?"coping":"stone"+((col*7+row*3+wall.room.charCodeAt(0))%5);
      if (pierced && b>-1.32 && a<1.30 && y<2.05 && y+h>.36) {
        parts.push(...openingPieces(wall,a+.004,b-.004,y,y+h,false,material));
      } else parts.push(segment(a+.004,b-.004,y,h,material,!pierced));
    }
    if (!cap) {
      const bottom=y+h, hJoint=SCALE.course-h;
      if (pierced) parts.push(...openingPieces(wall,-wall.span/2,wall.span/2,bottom,bottom+hJoint,false,"mortar"));
      else parts.push(segment(-wall.span/2,wall.span/2,bottom,hJoint,"mortar",true));
    }
  }
  if (pierced) {
    const gap=Math.min(.05,.75*2*LINK_RADIUS), bar=gap/6, period=gap+bar;
    for (let i=-Math.ceil(1.32/period);i<=Math.ceil(1.32/period);++i)
      parts.push(...openingPieces(wall,i*period-bar/2,i*period+bar/2,0,SCALE.wallHeight,true,"iron"));
  } else {
    parts.push({...segment(-wall.span/2,wall.span/2,0,SCALE.wallHeight,"stone0",false),collisionOnly:true});
  }
  return parts;
}

export function shedParts(shed,tier) {
  const w=shed.width,d=shed.depth, x=shed.x,z=shed.z, h=SCALE.shedRoofs[tier], id=shed.id;
  const parts=[];
  for (const dx of [-1,1]) for (const dz of [-1,1])
    parts.push(box(id,"timber",x+dx*(w/2-.18), (h-.28)/2,z+dz*(d/2-.18),.15,h-.28,.15));
  for (const dz of [-1,1]) {
    parts.push(box(id,"wood",x,h-.28,z+dz*(d/2-.18),w-.12,.18,.19));
    parts.push(box(id,"wood",x,.45,z+dz*(d/2-.18),w-.24,.17,.10));
  }
  parts.push(box(id,"wood",x-w/2+.14,1,z,.11,.21,d-.18));
  for (let i=0;i<7;++i)
    parts.push(box(id,i%2?"roof":"roofLight",x-w/2+(i+.5)*w/7,h-.07,z,w/7-.009,.14,d));
  parts.push(box(id,"iron",x,h-.22,z+d/2-.08,w,.065,.08));
  return parts;
}

export function rackPosition(shed,index) {
  return vector(shed.x+(index%2-.5)*.65,.181+Math.floor(index/8)*.38,
    shed.z+(Math.floor(index/2)%4-1.5)*.51);
}

export function worldParts(doc) {
  const parts=[], objects=new Map(doc.objects.map(o=>[o.id,o]));
  const boundary=objects.get("boundary"), gate=objects.get("gate");
  const bx=boundary.x,bz=boundary.z-(boundary.south+boundary.north)/2;
  const west=bx-boundary.halfWidth,east=bx+boundary.halfWidth;
  const south=boundary.south+bz,north=boundary.north+bz;
  const rail=(id,x,z,w,d)=>parts.push(box(id,"perimeter",x,1.20,z,w,2.40,d));
  parts.push(box("ground","ground",bx,-.12,(north+south)/2,east-west+12,.24,south-north+18));
  for (const x of [west,east]) rail("boundary",x,(north+south)/2,.42,south-north+.42);
  for (const z of [south,north]) rail("boundary",bx,z,east-west,.42);
  for (const sign of [-1,1]) {
    const outer=sign<0?west:east, edge=gate.x+sign*1.5, px=edge+sign*.20;
    rail("gate", (outer+px)/2,gate.z,Math.abs(outer-px),.42);
    parts.push(box("gate","foundation",px,.19,gate.z,.40,.38,.50),
      box("gate","redwood",px,1.4,gate.z,.32,2.04,.38),
      box("gate","brass",px,2.21,gate.z,.39,.10,.42));
    for (const front of doc.objects.filter(o=>o.role==="wall"&&o.side==="front")) {
      const end=front.x+sign*front.span/2;
      rail(front.room+"-seal",(outer+end)/2,front.z,Math.abs(outer-end),.42);
      if (front.room==="A") {
        const side=objects.get("A-"+(sign<0?"left":"right"));
        const z2=side.z+side.span/2;
        rail("A-seal",end,(front.z+z2)/2,.42,Math.abs(front.z-z2));
      }
    }
  }
  parts.push(box("gate","redwood",gate.x,gateTop(.16),gate.z,3.92,.32,.48),
    box("gate","brass",gate.x,2.645,gate.z,4.08,.075,.49),
    box("gate","tile",gate.x,2.81,gate.z+.05,4.30,.26,.61));
  function gateTop(offset) {return SCALE.gateClear+offset;}
  for (const o of doc.objects) {
    if (o.role==="wall") parts.push(...wallParts(o));
    if (o.role==="pillar") parts.push(box(o.id,"timber",o.x,1.2,o.z,.4,2.4,.4));
    if (o.role==="table") {
      parts.push(box(o.id,"wood",o.x,.80,o.z,1.20,.10,.70));
      for (const dx of [-.48,.48]) for (const dz of [-.24,.24])
        parts.push(box(o.id,"timber",o.x+dx,.375,o.z+dz,.12,.75,.12));
    }
  }
  return parts;
}
