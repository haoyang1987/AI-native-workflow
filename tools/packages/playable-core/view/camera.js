// Orthographic camera. A wider native frame reveals more lateral scenery;
// the near and far limits of the portrait composition always remain visible.
export function cameraFor(width, height, spec, rig) {
  if (!(width > 0 && height > 0)) throw new RangeError('Positive viewport required');
  const view = spec.view || {};
  const pitch = (view.pitch ?? 52) * Math.PI / 180;
  const base = view.width ?? 14;
  const spanY = Math.max(base * 16 / 9, base * height / width);
  return {width,height,rig,spanY,spanX:spanY*width/height,
    heroBottom:view.heroBottom ?? .32,pitchSin:Math.sin(pitch),pitchCos:Math.cos(pitch)};
}

export function project(c,x,y,z,focusZ=0) {
  return {x:(.5+x/c.spanX)*c.width,
    y:(1-c.heroBottom+((z-focusZ)*c.pitchSin-y*c.pitchCos)/c.spanY)*c.height};
}

export function inView(c,item,focusZ=0) {
  const rx = (item.w ?? .5)/2, rz = (item.d ?? .5)/2;
  const foot = project(c,item.x+rx,item.y ?? 0,item.z+rz,focusZ);
  const head = project(c,item.x-rx,(item.y ?? 0)+(item.h ?? 1),item.z-rz,focusZ);
  return head.x >= 0 && head.y >= 0 && foot.x <= c.width && foot.y <= c.height;
}

// Pixel bounds used by both the HUD and the offline occlusion assertion.
// Reserve the brow-to-crown region (including a horned boss and camera shake).
export function protectedHead(c,item,focusZ=0) {
  const boss=item.kind==='boss', halfX=item.w*(boss?.42:.34), halfZ=(item.d||.5)*.27;
  const low=project(c,item.x+halfX,(item.y||0)+item.h*.78,item.z+halfZ,focusZ);
  const high=project(c,item.x-halfX,(item.y||0)+item.h*1.02,item.z-halfZ,focusZ);
  const sx=.004*c.width, sy=.004*c.height;
  return {x:high.x-sx,y:high.y-sy,w:low.x-high.x+2*sx,h:low.y-high.y+2*sy};
}
export function overlaps(a,b) {
  return !!(a&&b&&a.x<b.x+b.w&&a.x+a.w>b.x&&a.y<b.y+b.h&&a.y+a.h>b.y);
}
export function hudLayout(scene,c) {
  const {width:w,height:h}=c, s=Math.min(w,h*.68),hud=scene.hud||{};
  const side=s*.043, inset=Math.max(h*.031,side);
  const width=Math.min(w-2*side,s*(hud.commercial?.72:.81)), ph=s*(hud.commercial?.14:hud.subtitle?.113:.08);
  const bar=Number.isFinite(hud.hp)?s*.01:0;
  const headBounds=scene.items.filter(i=>i.kind==='boss'||i.kind==='hero')
    .map(i=>protectedHead(c,i,scene.focusZ||0));
  const button=hud.cta?{x:w*.16,y:h*.66,w:w*.68,h:h*.12}:null;
  const panel=button?{x:w*.085,y:h*.64,w:w*.83,h:h*.175}:null;
  if(!hud.title&&!hud.subtitle)return {header:null,health:null,ctaPanel:panel,ctaButton:button};
  const top={x:side,y:inset,w:width,h:ph}, bottom={...top,y:h-inset-ph-bar};
  const candidates=Number.isFinite(hud.hp)?[bottom,top]:[top,bottom];
  const header=candidates.find(r=>{
    const content={...r,h:r.h+bar};
    return !overlaps(content,panel) && headBounds.every(head=>!overlaps(content,head));
  });
  // Preserve faces and the primary CTA if neither slot fits a custom level.
  const health=header&&bar?{x:header.x,y:header.y+header.h,w:header.w,h:bar}:null;
  return {header:header||null,health,ctaPanel:panel,ctaButton:button};
}
