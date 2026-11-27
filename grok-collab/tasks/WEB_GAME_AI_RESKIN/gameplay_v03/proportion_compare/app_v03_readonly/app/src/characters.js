import {GLTFLoader,Group,Vector3,Box3} from '../vendor/three.mjs';
import {createHeroRig} from '../vendor/k2-rig.mjs';

export function createCharacters(scene) {
  let active=false,requested=false,assets,pending,status='原版角色';
  const vector=new Vector3();
  function show() {if(assets)assets.group.visible=active;}
  async function load(){
    const loader=new GLTFLoader();
    const [hero,civilian]=await Promise.all(['hero','survivor'].map(
      name=>loader.loadAsync(new URL('../assets/k2/'+name+'.glb',import.meta.url).href)));
    const group=new Group(),root=new Group();
    root.add(hero.scene);group.add(root);
    root.updateMatrixWorld(true);
    const bounds=new Box3().setFromObject(root,true),feet=[];
    hero.scene.traverse(mesh=>{
      if(!mesh.isMesh)return;
      mesh.castShadow=mesh.receiveShadow=true;mesh.frustumCulled=false;
      const ids=[];
      for(let i=0;i<mesh.geometry.attributes.position.count;i++){
        mesh.getVertexPosition(i,vector).applyMatrix4(mesh.matrixWorld);
        if(vector.y<bounds.min.y+.12)ids.push(i);
      }
      // Sample the sole of both feet for the active animation, retaining the original units.
      if(ids.length)feet.push({mesh,ids:ids.filter((_,i)=>i%Math.max(1,Math.floor(ids.length/64))===0)});
    });
    const rig=createHeroRig(hero);
    const civilianFloor=new Box3().setFromObject(civilian.scene,true).min.y;
    const people=Array.from({length:3},()=>{const m=civilian.scene.clone(true);group.add(m);
      m.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true;});return m;});
    group.visible=false;scene.add(group);
    assets={group,root,feet,rig,people,civilianFloor,gripError:null};
  }
  async function select(k2){
    requested=k2;
    if(!k2){active=false;status='原版角色';show();return status;}
    status='正在装配 K2 角色';
    try{if(!assets){pending??=load().finally(()=>{pending=null;});await pending;}
      active=requested;status=active?'K2 角色':'原版角色';}
    catch(e){active=false;status='角色资源加载失败 · '+e.message;}
    show();return status;
  }
  function draw(s) {
    if(!active)return false;
    const {root,rig,feet,people,civilianFloor}=assets;
    root.position.set(s.hero.x,0,s.hero.z);root.rotation.y=s.hero.yaw;
    rig.sample(s);root.updateMatrixWorld(true);
    let sole=Infinity;
    for(const {mesh,ids} of feet)for(const i of ids){
      mesh.getVertexPosition(i,vector).applyMatrix4(mesh.matrixWorld);sole=Math.min(sole,vector.y);
    }
    root.position.y-=Number.isFinite(sole)?sole:0;root.updateMatrixWorld(true);
    vector.set(s.hand.x,s.hand.y,s.hand.z);
    assets.gripError=rig.solve(vector,s.hero.yaw).distanceTo(vector);
    s.refugees.forEach((r,i)=>{const p=people[i];p.position.set(r.x,-civilianFloor,r.z);p.rotation.y=r.yaw;});
    return true;
  }
  return {draw,select,info:()=>({active,requested,status,gripError:assets?.gripError})};
}

