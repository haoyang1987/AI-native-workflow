// Export the same instanced stage modules for DCC inspection or offline use.
import {mkdirSync,writeFileSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {makeModel} from '../playable-core/view/geometry.js';

function meshGlb(name) {
  const model=makeModel(name);
  const n=model.vertices.length/12;
  const data=Buffer.alloc(n*36);
  const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];
  for(let i=0;i<n;i++){
    for(let k=0;k<9;k++)data.writeFloatLE(model.vertices[i*12+k],(i*9+k)*4);
    for(let k=0;k<3;k++){
      lo[k]=Math.min(lo[k],model.vertices[i*12+k]);hi[k]=Math.max(hi[k],model.vertices[i*12+k]);
    }
  }
  const ix=Buffer.alloc(model.indices.length*2);
  model.indices.forEach((v,i)=>ix.writeUInt16LE(v,i*2));
  const bin=Buffer.concat([data,ix,Buffer.alloc((4-ix.length%4)%4)]);
  const doc={asset:{version:'2.0',generator:'k2-asset-pack'},scene:0,scenes:[{nodes:[0]}],
    nodes:[{name,mesh:0}],meshes:[{name,primitives:[{attributes:{POSITION:0,NORMAL:1,COLOR_0:2},indices:3}]}],
    buffers:[{byteLength:bin.length}],bufferViews:[
      {buffer:0,byteOffset:0,byteLength:data.length,byteStride:36,target:34962},
      {buffer:0,byteOffset:data.length,byteLength:ix.length,target:34963}],
    accessors:[{bufferView:0,byteOffset:0,componentType:5126,count:n,type:'VEC3',min:lo,max:hi},
      {bufferView:0,byteOffset:12,componentType:5126,count:n,type:'VEC3'},
      {bufferView:0,byteOffset:24,componentType:5126,count:n,type:'VEC3'},
      {bufferView:1,componentType:5123,count:model.indices.length,type:'SCALAR'}]};
  const raw=Buffer.from(JSON.stringify(doc)),header=Buffer.concat([raw,Buffer.alloc((4-raw.length%4)%4,32)]);
  const tag=(n,type)=>{const b=Buffer.alloc(8);b.writeUInt32LE(n);b.write(type,4,'ascii');return b};
  const file=Buffer.alloc(12);file.write('glTF');file.writeUInt32LE(2,4);file.writeUInt32LE(28+header.length+bin.length,8);
  return {bytes:Buffer.concat([file,tag(header.length,'JSON'),header,tag(bin.length,'BIN\0'),bin]),tris:ix.length/6};
}
const dir=resolve(process.argv[2]||'tools/packages/asset-pack/dist/scene-kit');
mkdirSync(dir,{recursive:true});
const manifest={};
for(const kind of ['wall','masonry','gate','road','barricade','debris','building','crate','lamp']){
  const {bytes,tris}=meshGlb(kind);writeFileSync(join(dir,kind+'.glb'),bytes);
  manifest[kind]={bytes:bytes.length,tris,sha256:createHash('sha256').update(bytes).digest('hex')};
}
writeFileSync(join(dir,'modules.json'),JSON.stringify(manifest,null,2)+'\n');
console.log(JSON.stringify(manifest));
