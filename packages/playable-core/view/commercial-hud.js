// All chrome uses the existing instanced glyph atlas. World labels and the CTA
// share the safe layout and input rectangles used by the playable verifier.
export function drawCommercialHud(layout, hud, api) {
  const {pill,rect,text,unit:s,tick} = api, header = layout.header;
  if(header) {
    const {x,y,w,h} = header, badge=h*.78, gap=s*.015;
    if(hud.subtitle && hud.squad===undefined) {
      pill(x,y,w*.81,h,'#132c49');
      text(hud.title,x+gap*2,y+h*.33,h*.30,'#fff7de','left',w*.68);
      text(hud.subtitle,x+gap*2,y+h*.72,h*.22,'#96f4ff','left',w*.68);
    } else {
      pill(x,y+h*.07,w*.87,h*.81,'#183451');
      pill(x,y+h*.09,badge,badge,'#48d6ff');
      pill(x+h*.055,y+h*.15,badge*.84,badge*.84,'#1469dd');
      text(String(hud.squad??0),x+badge/2,y+h*.48,h*.44,'#ffffff','center',badge*.78);
      text(hud.title,x+badge+gap,y+h*.36,h*.28,'#fff9e6','left',w*.65);
      text(hud.subtitle,x+badge+gap,y+h*.66,h*.17,'#94eaff','left',w*.65);
      if(Number.isFinite(hud.progress)){
        const bx=x+badge+gap,bw=w*.47,by=y+h*.78,bh=s*.007;
        rect(bx,by,bw,bh,'#325471');
        rect(bx,by,bw*Math.max(0,Math.min(1,hud.progress)),bh,'#ffc54f');
      }
    }
    if(layout.health){
      const r=layout.health;
      rect(r.x,r.y,r.w,r.h,'#5b3245');
      rect(r.x,r.y,r.w*Math.max(0,Math.min(1,hud.hp)),r.h,'#ff5662');
    }
  }
  if(layout.ctaButton) {
    const hit=layout.ctaButton;
    const pulse=(1+Math.sin(tick*Math.PI/30))*.5;
    const inset=hit.h*.065*pulse;
    const b={x:hit.x+inset,y:hit.y+inset*.6,w:hit.w-2*inset,h:hit.h-inset};
    pill(b.x,b.y+b.h*.08,b.w,b.h,'#592d44');
    pill(b.x,b.y,b.w,b.h,'#ff982c');
    pill(b.x+b.h*.07,b.y+b.h*.03,b.w-b.h*.14,b.h*.82,'#ffdd58');
    text(hud.cta,b.x+b.w*.48,b.y+b.h*.46,s*.068,'#252f43','center',b.w*.69);
    text('›',b.x+b.w*.87,b.y+b.h*.44,s*.078,'#805027','center',b.w*.09);
  }
}
