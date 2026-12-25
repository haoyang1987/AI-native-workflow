// Restricted GLB profile produced by k2-asset-pack. Keep authored joint
// hierarchy and inverse bind matrices; bake matrix palettes once per clip.
const dimensions={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT4:16};
const types={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array};
const ident=()=>new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1]);
function multiply(a,b) {
  const c=new Float32Array(16);
  for(let j=0;j<4;j++)for(let i=0;i<4;i++)
    c[4*j+i]=a[i]*b[4*j]+a[4+i]*b[4*j+1]+a[8+i]*b[4*j+2]+a[12+i]*b[4*j+3];
  return c;
}
function local(n) {
  if(n.matrix)return n.matrix;
  let [x,y,z,w]=n.rotation||[0,0,0,1];
  const len=Math.hypot(x,y,z,w)||1;
  x/=len;y/=len;z/=len;w/=len;
  const [a,b,c]=n.scale||[1,1,1], [tx,ty,tz]=n.translation||[0,0,0];
  return [(1-2*y*y-2*z*z)*a,(2*x*y+2*z*w)*a,(2*x*z-2*y*w)*a,0,
    (2*x*y-2*z*w)*b,(1-2*x*x-2*z*z)*b,(2*y*z+2*x*w)*b,0,
    (2*x*z+2*y*w)*c,(2*y*z-2*x*w)*c,(1-2*x*x-2*y*y)*c,0,tx,ty,tz,1];
}
export function readActor(buffer) {
  const view=new DataView(buffer);
  const n=view.getUint32(12,true);
  const doc=JSON.parse(new TextDecoder().decode(new Uint8Array(buffer,20,n)));
  const base=28+n;
  function values(index) {
    const a=doc.accessors[index],v=doc.bufferViews[a.bufferView],T=types[a.componentType];
    const dim=dimensions[a.type], stride=(v.byteStride||dim*T.BYTES_PER_ELEMENT)/T.BYTES_PER_ELEMENT;
    const src=new T(buffer,base+(v.byteOffset||0)+(a.byteOffset||0),(a.count-1)*stride+dim);
    if(stride===dim&&!a.normalized)return src;
    const out=new Float32Array(a.count*dim);
    const max=a.normalized?({5120:127,5121:255,5122:32767,5123:65535}[a.componentType]):1;
    for(let i=0;i<a.count;i++)for(let j=0;j<dim;j++)out[i*dim+j]=Math.max(-1,src[i*stride+j]/max);
    return out;
  }
  const p=doc.meshes[0].primitives[0],a=p.attributes;
  const pos=values(a.POSITION),norm=values(a.NORMAL),uv=values(a.TEXCOORD_0);
  const vertices=new Float32Array(pos.length/3*12);
  for(let i=0;i<pos.length/3;i++){
    vertices.set([pos[i*3],pos[i*3+1],pos[i*3+2],norm[i*3],norm[i*3+1],norm[i*3+2],
      1,1,1,uv[i*2],uv[i*2+1],0],i*12);
  }
  const skin=doc.skins[0],binds=values(skin.inverseBindMatrices),roots=doc.scenes[doc.scene||0].nodes;
  if(skin.joints.length>64)throw Error('Actor exceeds 64 joints');
  const clips={};
  for(const clip of doc.animations) {
    const channels=clip.channels.map(ch=>{
      const s=clip.samplers[ch.sampler];
      const t=values(s.input),v=values(s.output);
      return {...ch.target,t,v,size:v.length/t.length};
    });
    const duration=Math.max(...channels.map(c=>c.t.at(-1)));
    const count=Math.max(1,Math.ceil(duration*30));
    const frames=[];
    for(let frame=0;frame<count;frame++){
      const t=frame/count*duration,pose=doc.nodes.map(n=>({...n}));
      for(const c of channels){
        let j=0;while(j+1<c.t.length&&c.t[j+1]<=t)j++;
        const next=Math.min(c.t.length-1,j+1),u=next===j?0:(t-c.t[j])/(c.t[next]-c.t[j]);
        pose[c.node][c.path]=Array.from({length:c.size},(_,k)=>c.v[j*c.size+k]*(1-u)+c.v[next*c.size+k]*u);
      }
      const world=[];
      function visit(id,parent){world[id]=multiply(parent,local(pose[id]));for(const child of pose[id].children||[])visit(child,world[id])}
      for(const id of roots)visit(id,ident());
      const palette=new Float32Array(skin.joints.length*16);
      skin.joints.forEach((id,i)=>palette.set(multiply(world[id],binds.subarray(i*16,i*16+16)),i*16));
      frames.push(palette);
    }
    clips[clip.name.toLowerCase()]=frames;
  }
  const image=doc.images[doc.textures[doc.materials[p.material].pbrMetallicRoughness.baseColorTexture.index].source];
  const v=doc.bufferViews[image.bufferView];
  return {vertices,indices:values(p.indices), joints:Float32Array.from(values(a.JOINTS_0)),
    weights:Float32Array.from(values(a.WEIGHTS_0)),clips,
    image:new Blob([new Uint8Array(buffer,base+(v.byteOffset||0),v.byteLength)],{type:image.mimeType})};
}
