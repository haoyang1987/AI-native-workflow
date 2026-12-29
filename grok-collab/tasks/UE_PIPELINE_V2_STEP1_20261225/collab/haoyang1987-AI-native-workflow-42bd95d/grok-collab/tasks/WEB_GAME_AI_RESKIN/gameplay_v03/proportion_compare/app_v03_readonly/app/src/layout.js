import config from '../config.json' with { type: 'json' };
export const C = config;
export const DT = C.fixed_dt_seconds;
export const vec = (x,y,z) => ({x,y,z});
export const point = ([x,z]) => ({x,z});
export const dist = (a,b) => Math.hypot(a.x-b.x,a.z-b.z);
export const clamp = (x,min,max) => Math.max(min,Math.min(max,x));
export const safe = point(C.safe_point);
export const pads = {coin:point(C.coin_pad),brick:point(C.brick_pad)};
export function padOffer(s,kind) {
  if(kind==='coin'){
    const price=C.ball_upgrade_coin_costs[s.ballTier];
    if(price===undefined)return '铁球已满级';
    return s.coins<price ? '铁球 · 差 '+(price-s.coins)+' 币' : '铁球 · 投 '+price+' 币';
  }
  const price=C.warehouse_upgrade_brick_costs[s.shedTier];
  if(price===undefined)return '仓棚已满级';
  return '仓棚 · 尚需 '+(price-s.deposited)+' 砖';
}
export const rooms = C.room_centres_z.map((z,i)=>({id:'ABC'[i],x:0,z}));
export const walls = rooms.flatMap(({id:room,z}) => {
  const w=C.room_half_width, d=C.room_half_depth,h=C.wall_height,t=C.wall_thickness;
  return [['front',0,z+d,2*w+t,t],['back',0,z-d,2*w+t,t],
    ['left',-w,z,t,2*d-t],['right',w,z,t,2*d-t]].map(([side,x,z,width,depth]) =>
    ({id:room+'-'+side,room,side,x,z,y:h/2,width,depth,height:h,kind:'wall'}));
});
export const posts = [-1,1].flatMap(ix=>[-1,1].map(iz=>({
  id:'post-'+ix+'-'+iz, x:C.shed_center[0]+ix*1.04,z:C.shed_center[1]+iz*.76,width:.18,depth:.18
})));
export function obstructed(a,b,obstacles,margin=0) {
  return obstacles.some(o=>segmentHits(a,b,o,margin));
}
function segmentHits(a,b,o,margin) {
  let enter=0, exit=1;
  for(const [axis,width] of [['x','width'],['z','depth']]){
    const delta=b[axis]-a[axis], half=o[width]/2+margin;
    const lo=o[axis]-half-a[axis],hi=o[axis]+half-a[axis];
    if(Math.abs(delta)<1e-10) { if(lo>0 || hi<0)return false; continue; }
    const u=lo/delta,v=hi/delta;
    enter=Math.max(enter,Math.min(u,v));exit=Math.min(exit,Math.max(u,v));
    if(enter>exit)return false;
  }
  return true;
}

