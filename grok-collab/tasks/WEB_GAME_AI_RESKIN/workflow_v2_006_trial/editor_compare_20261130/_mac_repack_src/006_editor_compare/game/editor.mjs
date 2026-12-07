import {SCALE} from "./geometry.mjs";

// Native workshop footprint contract: image, density, local origin and world bounds.
const plans=new Map();
export function footprint(o) {
  const side=o.side==="left"||o.side==="right",role=o.role||"start";
  let w=.58,d=.58,color="#447666",round=false,open=false;
  switch(role) {
    case "wall": w=side?SCALE.brick[2]:o.span;d=side?o.span:SCALE.brick[2];color="#b49b73";break;
    case "shed": w=o.width;d=o.depth;color="#638a76";break;
    case "gate": w=SCALE.gateWidth+.8;d=.50;color="#985e42";break;
    case "table": w=1.2;d=.70;color="#976c48";break;
    case "pillar": w=d=.4;color="#67564a";break;
    case "home": w=o.width;d=o.depth;open=true;break;
    case "shed-pad": case "ball-pad": case "unload": w=d=2*SCALE.padRadius;round=true;color=role==="ball-pad"?"#b99348":"#4e937b";break;
    case "enemy": round=true;color="#ab5c48";break;
    case "survivor": round=true;color="#ca9a55";break;
    case "start": round=true;color="#337b96";break;
    case "boundary": w=d=.32;color="#53666a";break;
  }
  const key=[role,w,d].join("/");
  if(plans.has(key))return plans.get(key);
  const density=50,c=document.createElement("canvas");c.width=Math.max(4,Math.round(w*density));c.height=Math.max(4,Math.round(d*density));
  const ctx=c.getContext("2d");ctx.fillStyle=color;ctx.strokeStyle=open?color:"#42574d";ctx.lineWidth=2;
  ctx.beginPath();
  if(round)ctx.ellipse(c.width/2,c.height/2,c.width/2-1,c.height/2-1,0,0,Math.PI*2);
  else ctx.rect(1,1,c.width-2,c.height-2);
  if(!open)ctx.fill();else ctx.setLineDash([5,4]);ctx.stroke();
  if(role==="start"){ctx.fillStyle="#e0f0ed";ctx.beginPath();ctx.moveTo(c.width*.5,c.height*.14);
    ctx.lineTo(c.width*.72,c.height*.65);ctx.lineTo(c.width*.28,c.height*.65);ctx.fill();}
  const plan={width:w,length:d,originX:-w/2,originZ:-d/2,density,image:c,
    bounds:{min:{x:-w/2,z:-d/2},max:{x:w/2,z:d/2}},
    contains(x,z){return round?(2*x/w)**2+(2*z/d)**2<=1:Math.abs(x)<=w/2 && Math.abs(z)<=d/2;}};
  plans.set(key,plan);return plan;
}

const steps={
  swing:"按住场景原地甩链，拖动摇杆走位。",breach:"铁球同时达到速度门和冲量门后震裂、破墙，每段掉三砖。",
  carry:"靠近整砖背运，到仓棚东侧卸货。",warehouse:"投砖地贴停稳确认，两级分别需要 8、12 砖。",
  combat:"每房两只骷髅，每只掉 6 币，靠近拾取。",weapon:"投币地贴停稳确认，两次升级分别需要 10、12 币。",
  rescue:"清除本房威胁后靠近待救者，带他沿开通的巷道回营。"
};
export function inspector(state,actions) {
  const doc=state.doc,sel=state.selection,panel=document.querySelector("#inspector");panel.replaceChildren();
  const item=sel?.type==="start"?doc.start:doc[{object:"objects",step:"steps",island:"islands"}[sel?.type]]?.find(v=>v.id===sel.id);
  document.querySelector("#inspectorTitle").textContent=item?.name||item?.title||(sel?.type==="start"?"英雄出生点":"裂巷救援");
  document.querySelector("#inspectorTag").textContent=item?.id||"006";
  const text=str=>{const p=document.createElement("p");p.textContent=str;panel.append(p);};
  if(!item){text("在地图或图层中选择物件。");return;}
  if(sel.type==="step") {
    text(steps[item.id]||item.title);
    const names=item.targets.map(id=>doc.objects.find(o=>o.id===id)?.name||id);
    text(names.join("、"));return;
  }
  if(sel.type==="island"){text("基地与纵向三房的关卡范围。");return;}
  for(const key of ["x","z"]) {
    const label=document.createElement("label"),input=document.createElement("input");
    label.className="r6-coordinate";label.textContent=key.toUpperCase()+"（米）";
    input.type="number";input.step=".01";input.value=item[key];input.setAttribute("aria-label",label.textContent);
    input.onchange=()=>{if(input.value!=="" && Number.isFinite(input.valueAsNumber))actions.modify(o=>{o[key]=input.valueAsNumber;});};
    label.append(input);panel.append(label);
  }
}
