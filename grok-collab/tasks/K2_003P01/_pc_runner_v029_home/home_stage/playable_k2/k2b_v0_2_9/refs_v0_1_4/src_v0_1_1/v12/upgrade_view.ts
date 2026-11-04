// K2B v0.1.1 display-only upgrade pads, outlines, overlap audit and feedback.
const V12UpgradeDefaultScales:any = [1,1.10,1.22,1.35];
const V12UpgradeFallbackScales:any = [1,1.08,1.16,1.25];
const V12UpgradeScaleTables:any = { cutter:V12UpgradeDefaultScales.slice(), grill:V12UpgradeDefaultScales.slice(), counter:V12UpgradeDefaultScales.slice() };
const V12UpgradeOverlapReports:any = {};
const V12UpgradeOutlines:any = {};
const V12UpgradeFx:any[] = [];
const V12UpgradeFxHistory:any[] = [];
const V12UpgradeFxTextures:any = {};

function v12UpgradeIconKind(id:string){ return id==='u_cutter'?'knife':id==='u_grill'?'flame':'coin'; }
function v12RoundRect(x:any,ctx:any,px:number,py:number,w:number,h:number,r:number){ ctx.beginPath(); if(ctx.roundRect)ctx.roundRect(px,py,w,h,r); else ctx.rect(px,py,w,h); }
function v12DrawPadIcon(ctx:any,kind:string,cx:number,cy:number,s:number){
  ctx.save(); ctx.translate(cx,cy); ctx.scale(s,s); ctx.strokeStyle='#26364a'; ctx.fillStyle='#26364a'; ctx.lineWidth=7; ctx.lineCap='round'; ctx.lineJoin='round';
  if(kind==='knife'){ ctx.beginPath(); ctx.moveTo(-36,20); ctx.lineTo(24,-30); ctx.quadraticCurveTo(43,-39,37,-17); ctx.lineTo(-13,27); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-25,27); ctx.lineTo(-4,45); ctx.stroke(); }
  else if(kind==='flame'){ ctx.beginPath(); ctx.moveTo(0,42); ctx.bezierCurveTo(-34,25,-33,-7,-9,-23); ctx.bezierCurveTo(-7,-39,5,-50,12,-57); ctx.bezierCurveTo(14,-30,37,-16,28,12); ctx.bezierCurveTo(23,29,13,39,0,42); ctx.fill(); ctx.fillStyle='#ffbd38'; ctx.beginPath(); ctx.moveTo(2,28); ctx.bezierCurveTo(-11,16,-10,1,2,-10); ctx.bezierCurveTo(3,-20,10,-26,13,-31); ctx.bezierCurveTo(24,-7,22,13,2,28); ctx.fill(); }
  else { ctx.beginPath(); ctx.arc(0,0,31,0,Math.PI*2); ctx.fillStyle='#ffcf4a'; ctx.fill(); ctx.strokeStyle='#9b6a11'; ctx.stroke(); ctx.fillStyle='rgba(255,255,255,.78)'; ctx.beginPath(); ctx.arc(-10,-11,7,0,Math.PI*2); ctx.fill(); ctx.strokeStyle='rgba(155,106,17,.8)'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(0,0,20,0,Math.PI*2); ctx.stroke(); }
  ctx.restore();
}
function drawUpgradePad(ctx:any,opt:any){
  const S=256, glow=Number(opt.glow)||0, progress=Math.max(0,Math.min(1,Number(opt.progress)||0)); ctx.clearRect(0,0,S,S);
  const g=ctx.createRadialGradient(128,128,72,128,128,126); g.addColorStop(0,'rgba(76,255,106,'+(0.12+glow*.18)+')'); g.addColorStop(1,'rgba(76,255,106,0)'); ctx.fillStyle=g; ctx.fillRect(0,0,S,S);
  ctx.save(); ctx.shadowColor='rgba(20,40,60,.28)'; ctx.shadowBlur=10; ctx.shadowOffsetY=5; ctx.fillStyle='#fff'; v12RoundRect(null,ctx,12,12,S-24,S-24,30); ctx.fill(); ctx.restore();
  ctx.strokeStyle='#d8dee7'; ctx.lineWidth=5; v12RoundRect(null,ctx,12,12,S-24,S-24,30); ctx.stroke();
  ctx.strokeStyle='rgba(76,255,106,'+(0.45+glow*.4)+')'; ctx.lineWidth=9; v12RoundRect(null,ctx,7,7,S-14,S-14,36); ctx.stroke();
  ctx.strokeStyle='rgba(76,255,106,'+(0.25+glow*.35)+')'; ctx.lineWidth=10; ctx.beginPath(); ctx.arc(128,128,106,-Math.PI/2,-Math.PI/2+Math.PI*2); ctx.stroke();
  ctx.strokeStyle='#37d85a'; ctx.lineWidth=10; ctx.beginPath(); ctx.arc(128,128,106,-Math.PI/2,-Math.PI/2+Math.PI*2*progress); ctx.stroke();
  v12DrawPadIcon(ctx,opt.icon||'coin',102,92,.9);
  ctx.strokeStyle='#3bd764'; ctx.fillStyle='#3bd764'; ctx.lineWidth=9; ctx.beginPath(); ctx.moveTo(154,108); ctx.lineTo(154,53); ctx.stroke(); ctx.beginPath(); ctx.moveTo(137,69); ctx.lineTo(154,50); ctx.lineTo(171,69); ctx.stroke();
  ctx.fillStyle='#ffcf4a'; ctx.strokeStyle='#9b6a11'; ctx.lineWidth=4; ctx.beginPath(); ctx.arc(70,196,22,0,Math.PI*2); ctx.fill(); ctx.stroke(); ctx.fillStyle='rgba(255,255,255,.78)'; ctx.beginPath(); ctx.arc(63,188,6,0,Math.PI*2); ctx.fill(); ctx.strokeStyle='rgba(155,106,17,.8)'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(70,196,13,0,Math.PI*2); ctx.stroke();
  ctx.fillStyle='#24364d'; ctx.font='900 90px system-ui'; ctx.textAlign='left'; ctx.textBaseline='middle'; ctx.fillText(String(Math.max(0,Math.round(Number(opt.price)||0))),92,199);
}
function v12UpgradePadTexture(id:string,remain:number){
  const m=V12StickerMeshes[id]; if(!m)return; const cv=m.userData.cv, ctx=cv.getContext('2d'); const s=V12Stickers[id]; const cost=Math.max(1,Number(s.cost)||1);
  drawUpgradePad(ctx,{icon:v12UpgradeIconKind(id),price:remain,progress:Math.max(0,Math.min(1,(Number(s.paid)||0)/cost)),glow:.5+.5*Math.sin((Number(V12WorldTime)||0)*Math.PI*2/1.2)}); m.userData.remain=remain; m.userData.style='upgradePad'; if(m.material.map)m.material.map.needsUpdate=true;
}
function v12UpgradeScaleFor(key:string,level:number){ const t=V12UpgradeScaleTables[key]||V12UpgradeDefaultScales; return t[Math.max(0,Math.min(3,level))]||1; }
function v12UpgradeLevelScales(){ return {cutter:V12UpgradeScaleTables.cutter.slice(),grill:V12UpgradeScaleTables.grill.slice(),counter:V12UpgradeScaleTables.counter.slice()}; }
function v12HideShadowsForBox(root:any){ const hidden:any[]=[]; root.traverse((o:any)=>{ if(o.name==='artShadow'&&o.visible){hidden.push(o);o.visible=false;} }); return hidden; }
function v12RestoreHidden(hidden:any[]){ for(const o of hidden)o.visible=true; }
function v12XZBox(root:any){ const hidden=v12HideShadowsForBox(root); V12Scene.updateMatrixWorld(true); const b=new THREE.Box3().setFromObject(root); v12RestoreHidden(hidden); return {minX:b.min.x,maxX:b.max.x,minZ:b.min.z,maxZ:b.max.z}; }
function v12OverlapArea(a:any,b:any){ return Math.max(0,Math.min(a.maxX,b.maxX)-Math.max(a.minX,b.minX))*Math.max(0,Math.min(a.maxZ,b.maxZ)-Math.max(a.minZ,b.minZ)); }
function v12MeasureUpgradeOverlap(target:any,peers:any[]){ const a=v12XZBox(target), out:any={totalArea:0,peers:{}}; for(const p of peers){ const b=v12XZBox(p); const area=v12OverlapArea(a,b); out.peers[p.name]={area:+area.toFixed(4)}; out.totalArea+=area; } out.totalArea=+out.totalArea.toFixed(4); return out; }
function v12InitUpgradeLayout(){
  if(!V12Scene)return; const stationNames=['legTable_zhiwuban','cutter_qierouji','rawBoard_zhuangrouban_1','grill_kaorouji','roastBoard_zhuangrouban_2','counter_shoumaizhuo','belt1','belt2'];
  const all:any={}; for(const n of stationNames){ const o=V12Scene.getObjectByName(n); if(o)all[n]=o; }
  for(const id of V12UpgradeIds){ const key=v12UpgradeKey(id), target=all[V12Cfg.stickers[id].building]; if(!target)continue; const peers=stationNames.filter(n=>n!==target.name&&all[n]).map(n=>all[n]); const levels:any[]=[]; for(const n of stationNames)if(all[n]&&n!==target.name)all[n].scale.setScalar(1); target.scale.setScalar(1); const base=v12MeasureUpgradeOverlap(target,peers); levels.push({level:0,scale:1,totalArea:base.totalArea,relative:0,pressed:false,peers:base.peers}); let pressed=false;
    for(let lv=1;lv<=3;lv++){ const scale=V12UpgradeDefaultScales[lv]; target.scale.setScalar(scale); const m=v12MeasureUpgradeOverlap(target,peers), relative=+(m.totalArea-base.totalArea).toFixed(4), bad=relative>0.05; pressed=pressed||bad; levels.push({level:lv,scale,totalArea:m.totalArea,relative,pressed:bad,peers:m.peers}); }
    const rollback=pressed, chosen=rollback?V12UpgradeFallbackScales:V12UpgradeDefaultScales; const recheck:any[]=[]; target.scale.setScalar(1); for(let lv=1;lv<=3;lv++){target.scale.setScalar(chosen[lv]); const m=v12MeasureUpgradeOverlap(target,peers); recheck.push({level:lv,scale:chosen[lv],totalArea:m.totalArea,relative:+(m.totalArea-base.totalArea).toFixed(4),pressed:+(m.totalArea-base.totalArea).toFixed(4)>0.05,peers:m.peers});} target.scale.setScalar(1); V12UpgradeScaleTables[key]=chosen.slice(); V12UpgradeOverlapReports[key]={building:target.name,base:levels[0],levels,rollback,recheck,applied:chosen.slice()};
  }
}
function v12EnsureUpgradeOutline(key:string,g:any){
  if(!g)return null;
  let h=V12UpgradeOutlines[key];
  if(!h){
    h=new THREE.Group(); h.name='upgradeOutline_'+key; h.renderOrder=35; V12Scene.add(h); V12UpgradeOutlines[key]=h;
    V12Scene.updateMatrixWorld(true);
    g.traverse((o:any)=>{
      if(!o.isMesh||!o.geometry||o.name==='artShadow')return;
      const edges=new THREE.EdgesGeometry(o.geometry,24);
      const mat=new THREE.LineBasicMaterial({color:0xffc83d,transparent:true,opacity:.9,linewidth:1,depthTest:false,depthWrite:false});
      const line=new THREE.LineSegments(edges,mat); line.name='upgradeOutlineEdge'; line.renderOrder=35; line.matrixAutoUpdate=false; line.userData.source=o; h.add(line);
    });
  }
  V12Scene.updateMatrixWorld(true);
  const level=Math.max(0,Number(g.userData.upgradeLevel)||0);
  h.traverse((o:any)=>{ if(o.userData?.source){ o.matrix.copy(o.userData.source.matrixWorld); o.matrixWorldNeedsUpdate=true; if(o.material){o.material.opacity=.72+.09*level; o.material.linewidth=1+level*1.5; o.material.color.setHex(level>=3?0xffd451:0xffc83d);} } });
  h.visible=level>0; return h;
}
function v12UpgradeOutlineVisible(key:string){ return !!V12UpgradeOutlines[key]?.visible; }
function v12UpgradeOverlapReport(){ return JSON.parse(JSON.stringify(V12UpgradeOverlapReports)); }
function v12FxTexture(kind:string){ if(V12UpgradeFxTextures[kind])return V12UpgradeFxTextures[kind]; const c=document.createElement('canvas'); c.width=c.height=128; const x=c.getContext('2d'); x.clearRect(0,0,128,128); x.strokeStyle='#4cff6a'; x.fillStyle='#4cff6a'; x.lineWidth=11; x.lineCap='round'; x.lineJoin='round'; if(kind==='arrow'){x.beginPath();x.moveTo(64,103);x.lineTo(64,24);x.stroke();x.beginPath();x.moveTo(38,49);x.lineTo(64,22);x.lineTo(90,49);x.stroke();} else { x.strokeStyle='#26364a'; x.lineWidth=7; x.fillStyle=kind==='knife'?'#f7fbff':kind==='flame'?'#ffae38':'#ffcf4a'; if(kind==='knife'){x.beginPath();x.moveTo(22,92);x.lineTo(91,29);x.lineTo(104,39);x.lineTo(36,105);x.closePath();x.fill();x.stroke();} else if(kind==='flame'){x.beginPath();x.moveTo(64,110);x.bezierCurveTo(18,88,31,49,57,35);x.bezierCurveTo(58,18,70,11,75,7);x.bezierCurveTo(78,35,103,50,91,81);x.bezierCurveTo(84,101,74,108,64,110);x.fill();} else {x.beginPath();x.arc(64,64,38,0,Math.PI*2);x.fill();x.fillStyle='rgba(255,255,255,.85)';x.beginPath();x.arc(50,48,10,0,Math.PI*2);x.fill();x.strokeStyle='#8b6010';x.lineWidth=6;x.beginPath();x.arc(64,64,24,0,Math.PI*2);x.stroke();} } const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; V12UpgradeFxTextures[kind]=t; return t; }
function v12DisposeUpgradeFlash(fx:any){ for(const m of fx.flashMeshes||[]){ if(m.parent)m.removeFromParent(); if(m.material){m.material.dispose();} } fx.flashMeshes=[]; }
function v12StartUpgradeFx(key:string,level:number){ const g=V12Scene?.getObjectByName(V12Cfg.stickers['u_'+key]?.building); if(!g)return; const kind=key==='cutter'?'knife':key==='grill'?'flame':'coin'; const root=new THREE.Group(); root.name='upgradeFx_'+key; root.position.set(g.position.x,.25,g.position.z); root.renderOrder=1000; V12Scene.add(root); const originals:any[]=[]; g.traverse((o:any)=>{if(o.isMesh&&o.geometry&&o.parent&&o.name !== 'artShadow')originals.push(o);}); const flashMeshes:any[]=[]; for(const o of originals){ /* Keep the source mesh and its shared material untouched. */ const wm=new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:1,depthTest:false,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,toneMapped:false}); const flash=new THREE.Mesh(o.geometry,wm); flash.position.copy(o.position); flash.quaternion.copy(o.quaternion); flash.scale.copy(o.scale); flash.renderOrder=1000; flash.frustumCulled=false; flash.userData.upgradeFlash=true; o.parent.add(flash); flashMeshes.push(flash); } const icon=new THREE.Sprite(new THREE.SpriteMaterial({map:v12FxTexture(kind),transparent:true,depthTest:false,depthWrite:false})); icon.position.set(0,4.0,0); icon.scale.setScalar(1.1); icon.renderOrder=1000; icon.frustumCulled=false; root.add(icon); const arrows:any[]=[]; for(let i=0;i<8;i++){const a=new THREE.Sprite(new THREE.SpriteMaterial({map:v12FxTexture('arrow'),transparent:true,depthTest:false,depthWrite:false,color:i%2?0xffd24a:0x4cff6a})); const col=i%4,row=Math.floor(i/4); a.position.set((col-1.5)*.48,.28+row*.76,((i%3)-1)*.32); a.scale.setScalar(.72); a.renderOrder=1000; a.frustumCulled=false; root.add(a); arrows.push(a);} const fx={key,level,t:V12WorldTime,age:0,flash:true,arrows:arrows.length,icon,root,flashMeshes}; V12UpgradeFx.push(fx); V12UpgradeFxHistory.push({key,level,t:V12WorldTime,flash:true,arrows:arrows.length,icon:kind}); if(V12UpgradeFxHistory.length>32)V12UpgradeFxHistory.shift(); }
function v12UpdateUpgradeFx(dt:number){ for(let i=V12UpgradeFx.length-1;i>=0;i--){ const fx=V12UpgradeFx[i]; fx.age+=dt; const q=Math.min(1,fx.age/.55); if(fx.flash&&fx.age>.18){fx.flash=false; v12DisposeUpgradeFlash(fx);} fx.root.position.y+=dt*1.15; fx.root.children.forEach((o:any)=>{if(o.material)o.material.opacity=1-q;}); if(q>=1){v12DisposeUpgradeFlash(fx); fx.root.removeFromParent(); V12UpgradeFx.splice(i,1);} } }
function v12UpgradeFxSnapshot(){ return {active:V12UpgradeFx.length,history:V12UpgradeFxHistory.map((x:any)=>({...x}))}; }
