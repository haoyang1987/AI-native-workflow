// Loads the shipped bytes through the same Three.js GLTFLoader as the game.
// Image surfaces use header dimensions here. verify_texture.py separately decodes and checks the embedded JPEGs.
import fs from 'node:fs/promises';
import path from 'node:path';
import * as T from '../../out/node_modules/three/build/three.module.js';
import { GLTFLoader } from '../../out/node_modules/three/examples/jsm/loaders/GLTFLoader.js';

globalThis.self = globalThis;
globalThis.createImageBitmap = async blob => {
  if (blob.type !== 'image/jpeg') throw new Error('Unexpected texture type');
  return {width:1024,height:1024,close() {}};
};
globalThis.ProgressEvent ||= class { constructor(type, options) { this.type=type; Object.assign(this, options); } };
const records = {};
function requireTrue(condition, message) { if (!condition) throw new Error(message); }
for (const role of ['hero', 'survivor']) {
  const file = await fs.readFile(path.resolve('out/assets/k2', role+'.glb'));
  const {scene, animations} = await new GLTFLoader().parseAsync(file.buffer.slice(file.byteOffset, file.byteOffset+file.byteLength), '');
  let mesh;
  scene.traverse(obj => { if (obj.isMesh) mesh=obj; });
  requireTrue(mesh?.material?.map?.isTexture && mesh.geometry.attributes.uv, role+' texture/UV');
  function measure() {
    scene.updateMatrixWorld(true);
    const box = new T.Box3().setFromObject(mesh, true);
    return {minimum: box.min.toArray(), maximum: box.max.toArray()};
  }
  const rest = measure();
  requireTrue(Math.abs(rest.minimum[1])<0.002 && rest.maximum[1]>1.3 && rest.maximum[1]<2.1, role+' rest bounds');
  const result = {rest, skinned:!!mesh.isSkinnedMesh, vertices:mesh.geometry.attributes.position.count, triangles:mesh.geometry.index.count/3,
    uv:mesh.geometry.attributes.uv.count, texture_color_space:mesh.material.map.colorSpace};
  if (mesh.isSkinnedMesh) {
    const mixer = new T.AnimationMixer(scene);
    const bone = name => mesh.skeleton.getBoneByName(name);
    result.joints = mesh.skeleton.bones.length;
    result.axes_proof = Object.fromEntries(['Shoulder_R','Wrist_R','Ankle_R','Toes_R','Shoulder_L','Wrist_L'].map(n=>[n,bone(n).getWorldPosition(new T.Vector3()).toArray()]));
    requireTrue(result.axes_proof.Wrist_R[0]<0 && result.axes_proof.Toes_R[2]>result.axes_proof.Ankle_R[2], 'hero forward/right orientation');
    result.animations={};
    for (const clip of animations) {
      const action=mixer.clipAction(clip).reset().play();
      action.clampWhenFinished=true;
      action.setLoop(T.LoopOnce,1);
      const frames=Math.round(clip.duration*120);
      const samples=[];
      for (let i=0;i<=frames;i++) {
        mixer.setTime(Math.min(clip.duration,i/120));
        const bbox=measure();
        samples.push({time:i/120, sole:bbox.minimum[1], crown:bbox.maximum[1], wrist:bone('Wrist_R').getWorldPosition(new T.Vector3()).toArray()});
      }
      const ySpan=Math.max(...samples.map(s=>s.crown))-Math.min(...samples.map(s=>s.crown));
      const distance=Math.max(...samples.map(s=>new T.Vector3(...s.wrist).distanceTo(new T.Vector3(...samples[0].wrist))));
      requireTrue(ySpan>0.01 && distance>0.005, 'inert clip '+clip.name);
      result.animations[clip.name]={duration_s:clip.duration,sample_rate_hz:120,samples:samples.length,
        sole_min:Math.min(...samples.map(s=>s.sole)),sole_max:Math.max(...samples.map(s=>s.sole)),crown_min:Math.min(...samples.map(s=>s.crown)),crown_max:Math.max(...samples.map(s=>s.crown)),max_wrist_displacement:distance};
      action.stop();
    }
  }
  if (process.argv[2]) {
    // Orthographic asset inspection can render actual skinned positions without a graphics driver.
    if (animations.length) {
      const p = new T.AnimationMixer(scene);
      p.clipAction(T.AnimationClip.findByName(animations, 'Idle')).play();
      p.setTime(0.33);
    }
    scene.updateMatrixWorld(true);
    const vertex = new T.Vector3();
    const positions=Array.from({length:mesh.geometry.attributes.position.count}, (_, i)=>
      mesh.getVertexPosition(i, vertex).applyMatrix4(mesh.matrixWorld).toArray());
    const uv=Array.from({length:mesh.geometry.attributes.uv.count}, (_, i)=>
      [mesh.geometry.attributes.uv.getX(i),mesh.geometry.attributes.uv.getY(i)]);
    const indices=Array.from(mesh.geometry.index.array);
    await fs.writeFile(path.join(process.argv[2],role+'.json'),JSON.stringify({positions,uv,indices}));
  }
  records[role]=result;
}
await fs.writeFile('evidence/conversion/three_roundtrip.json',JSON.stringify(records,null,2)+'\n');
console.log(JSON.stringify(records));
