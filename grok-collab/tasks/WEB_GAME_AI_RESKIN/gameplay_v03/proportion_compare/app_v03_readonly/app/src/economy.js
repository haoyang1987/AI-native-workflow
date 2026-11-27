import {C, DT, pads, dist, obstructed, clamp} from './layout.js';

// Each issued item has exactly one owner. Paid IDs stay in the ledger for replay.
export function createEconomy(emit, random) {
  const items = new Map(), issued = new Set();
  let ballTier=0, shedTier=0, pad={kind:null,ticks:0,done:false,message:''};
  const owned=(kind,owner)=>[...items.values()].filter(i=>i.kind===kind && i.owner===owner);
  const capacity=()=>C.brick_capacities[shedTier];
  function drop(source,tick) {
    if(issued.has(source.id))return;
    issued.add(source.id);
    const kind=source.kind==='wall'?'brick':'coin';
    const count=kind==='brick'?C.brick_per_wall_unit:C.coin_per_skeleton;
    const [low,high]=C.debris_lateral_displacement_target_m;
    const phase=random()*Math.PI*2;
    for(let index=0;index<count;index++){
      const angle=phase+index*Math.PI*2/count, radius=low+(high-low)*random();
      const id=source.id+'/'+kind+'/'+(index+1);
      items.set(id,{id,kind,source:source.id,room:source.room,owner:'ground',born:tick,
        fromX:source.x,fromZ:source.z,dx:radius*Math.cos(angle),dz:radius*Math.sin(angle),
        x:source.x,y:.24,z:source.z});
      emit('drop',{id,kind,source:source.id});
    }
  }
  function pickup(hero,obstacles,tick) {
    let carried=owned('brick','carried').length;
    for(const item of items.values()){
      if(item.owner!=='ground')continue;
      const age=(tick-item.born)*DT;
      const t=clamp(age/C.debris_settle_target_seconds,0,1);
      const progress=1-(1-t)**2;
      item.x=item.fromX+progress*item.dx;item.z=item.fromZ+progress*item.dz;
      item.y=.12+.46*4*t*(1-t);
      if((item.kind==='brick' && age+1e-10<C.debris_pickable_after_seconds) || dist(item,hero)>C.pickup_radius_m ||
         item.kind==='brick' && carried>=capacity() || obstructed(hero,item,obstacles))continue;
      item.owner='carried';
      if(item.kind==='brick')carried++;
      emit('pickup',{id:item.id,kind:item.kind});
    }
  }
  function settle(kind,tryResize) {
    if(kind==='coin'){
      const price=C.ball_upgrade_coin_costs[ballTier],wallet=owned('coin','carried');
      if(price===undefined)return '铁球已满级';
      if(wallet.length<price)return '还差 '+(price-wallet.length)+' 币';
      if(!tryResize(ballTier+1))return '空间不足，换个位置再试';
      const ids=wallet.slice(0,price).map(i=>{i.owner='spent';return i.id;});
      ballTier++;emit('ball_upgrade',{level:ballTier+1,ids});return '铁球升至 '+(ballTier+1)+' 级';
    }
    const price=C.warehouse_upgrade_brick_costs[shedTier];
    if(price===undefined)return '仓棚已满级';
    const need=price-owned('brick','deposited').length;
    const delivery=owned('brick','carried').slice(0,need);
    if(!delivery.length)return '需要带砖回营';
    delivery.forEach(i=>{i.owner='deposited';});
    emit('deposit',{tier:shedTier+1,ids:delivery.map(i=>i.id)});
    if(delivery.length<need)return '还差 '+(need-delivery.length)+' 砖';
    const payment=owned('brick','deposited');
    payment.forEach(i=>{i.owner='spent';});shedTier++;
    emit('shed_upgrade',{tier:shedTier,capacity:capacity(),ids:payment.map(i=>i.id)});
    return '仓棚升阶 · 容量 '+capacity();
  }
  function visit(hero,tryResize) {
    const kind=Object.keys(pads).find(k=>dist(hero,pads[k])<=C.pad_radius)??null;
    if(kind!==pad.kind)pad={kind,ticks:0,done:false,message:''};
    if(!kind||pad.done)return;
    pad.ticks++;
    if(pad.ticks>=Math.ceil(C.pad_confirmation_seconds/DT)){
      pad.message=settle(kind,tryResize);
      pad.done=true;
      emit('pad_result',{kind,message:pad.message});
    }
  }
  function snapshot() {
    return {ballTier,shedTier,capacity:capacity(),coins:owned('coin','carried').length,
      bricks:owned('brick','carried').length,deposited:owned('brick','deposited').length,
      pad:{...pad},resources:[...items.values()].map(i=>({...i}))};
  }
  return {drop,pickup,visit,snapshot,get ballTier(){return ballTier;},get shedTier(){return shedTier;}};
}

