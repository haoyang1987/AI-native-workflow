import {program,attr,buffer} from './gl.js';
import {drawCommercialHud} from './commercial-hud.js';
import {rgb} from './geometry.js';
import {project,hudLayout} from './camera.js';

const vs=`#version 300 es
layout(location=0) in vec2 corner;
layout(location=1) in vec4 rect;
layout(location=2) in vec4 region;
layout(location=3) in vec4 tint;
uniform vec2 viewport;
out vec2 uv;out vec4 color;
void main(){ vec2 xy=(rect.xy+corner*rect.zw)/viewport;
gl_Position=vec4(xy*vec2(2.,-2.)+vec2(-1.,1.),0,1);uv=region.xy+corner*region.zw;color=tint;}`;
const fs=`#version 300 es
precision mediump float;
in vec2 uv;in vec4 color;uniform sampler2D atlas;out vec4 frag;
void main(){frag=vec4(color.rgb,color.a*texture(atlas,uv).a);}`;

export function createHud(gl) {
  const shader=program(gl,vs,fs),vao=gl.createVertexArray();gl.bindVertexArray(vao);
  buffer(gl,new Float32Array([0,0, 0,1, 1,1, 0,0, 1,1, 1,0]));attr(gl,0,2,0,0);
  const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);
  const data=new Float32Array(4096*12);gl.bufferData(gl.ARRAY_BUFFER,data.byteLength,gl.DYNAMIC_DRAW);
  for(let i=0;i<3;i++)attr(gl,i+1,4,48,i*16,true);
  const size=1024,cell=64,canvas=new OffscreenCanvas(cell,cell),ctx=canvas.getContext('2d');
  ctx.font='bold 42px Arial, sans-serif';ctx.textBaseline='middle';
  const texture=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,texture);
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,size,size,0,gl.RGBA,gl.UNSIGNED_BYTE,null);
  gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([255,255,255,255]));
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
  ctx.clearRect(0,0,cell,cell);ctx.fillStyle='#fff';
  ctx.beginPath();ctx.arc(32,32,31,0,2*Math.PI);ctx.fill();
  gl.texSubImage2D(gl.TEXTURE_2D,0,cell,0,gl.RGBA,gl.UNSIGNED_BYTE,canvas);
  const disk=[cell/size,0,cell/size,cell/size];
  const cells=new Map();let count=0,next=2;
  function glyph(char) {
    if(cells.has(char))return cells.get(char);
    if(next>=256)throw Error('HUD glyph atlas exhausted');
    const left=(next%16)*cell,top=Math.floor(next/16)*cell;next++;
    ctx.clearRect(0,0,cell,cell);ctx.fillStyle='#fff';ctx.fillText(char,4,32);
    const advance=ctx.measureText(char).width, width=Math.min(64,Math.ceil(advance)+8);
    gl.bindTexture(gl.TEXTURE_2D,texture);
    gl.texSubImage2D(gl.TEXTURE_2D,0,left,top,gl.RGBA,gl.UNSIGNED_BYTE,canvas);
    const g={uv:[left/size,top/size,width/size,cell/size],advance,width}; cells.set(char,g);return g;
  }
  const white=[.5/size,.5/size,0,0];
  function sprite(x,y,w,h,u,color,alpha=1) {
    if(count===data.length/12)throw Error('HUD instance budget exceeded');
    data.set([x,y,w,h,...u,...rgb(color),alpha],count++*12);
  }
  const rect=(x,y,w,h,col,a)=>sprite(x,y,w,h,white,col,a);
  function pill(x,y,w,h,col) {
    sprite(x,y,h,h,disk,col);sprite(x+w-h,y,h,h,disk,col);
    if(w>h)rect(x+h/2,y,w-h,h,col);
  }
  function text(str,x,y,h,color,align='left',max=Infinity) {
    if(!str)return;
    const chars=Array.from(String(str),glyph);
    const width=chars.reduce((n,g)=>n+g.advance,0);
    const s=Math.min(h/42,max/(width||1));
    if(align==='center')x-=width*s/2;
    if(align==='right')x-=width*s;
    for(const g of chars){sprite(x-4*s,y-32*s,g.width*s,64*s,g.uv,color);x+=g.advance*s}
  }
  const loc=gl.getUniformLocation(shader,'viewport');
  return function draw(scene,c,tick,labels,shake) {
    count=0;
    gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,texture);
    const {width:w,height:h}=c, s=Math.min(w,h*.68), hud=scene.hud||{};
    for(const i of labels) {
      const anchor=project(c,i.x,(i.y||0)+(i.h||1)*(i.kind==='gate'?.78:1.10),i.z,scene.focusZ||0);
      if(anchor.x<0||anchor.y<0||anchor.x>w||anchor.y>h)continue;
      const x=anchor.x+shake[0]*w/2,y=anchor.y-shake[1]*h/2;
      let labelHeight=Math.min(s*.082,Math.max(s*.024,(i.h||1)/c.spanY*h*(i.kind==='gate'?.33:.21)));
      if(hud.commercial && i.kind==='gate'){
        labelHeight=Math.min(s*.087,i.w/c.spanX*w*.35);
        const labelWidth=Math.max(labelHeight*1.75,String(i.label).length*labelHeight*.67);
        pill(x-labelWidth/2,y-labelHeight*.62,labelWidth,labelHeight*1.21,'#163559');
      }
      if(i.kind==='impact-number'){
        text(i.label,x+1,y+1,s*.032,'#53223e','center',s*.12);
        text(i.label,x,y,s*.032,'#ffed9c','center',s*.12);continue;
      }
      if(i.kind!=='gate') {
        const bw=Math.min(w*.25,Math.max(labelHeight*1.75,String(i.label).length*labelHeight*.65));
        rect(x-bw/2,y-labelHeight*.68,bw,labelHeight*1.4,'#102631',.83);
      }
      text(i.label,x+1,y+1,labelHeight,'#132c34','center',s*.26);
      text(i.label,x,y,labelHeight,'#fff4d5','center',s*.26);
    }
    const layout=hudLayout(scene,c);
    if(hud.commercial)drawCommercialHud(layout,hud,{pill,rect,text,unit:s,tick});
    else if(layout.header){
      const {x:margin,y:top,w:panelW,h:ph}=layout.header;
      rect(margin,top,panelW,ph,'#152a33',.94);
      rect(margin,top,s*.009,ph,'#f6bb69');
      rect(margin+panelW-s*.062,top+s*.014,s*.043,s*.007,'#739791');
      text(hud.title,margin+s*.031,top+ph*(hud.subtitle?.34:.50),s*.033,'#fff1cf','left',panelW-s*.13);
      if(hud.subtitle)text(hud.subtitle,margin+s*.031,top+ph*.76,s*.022,'#adcec6','left',panelW-s*.09);
      if(layout.health) {
        const hp=Math.max(0,Math.min(1,hud.hp));
        const r=layout.health;rect(r.x,r.y,r.w,r.h,'#4b313c');
        rect(r.x,r.y,r.w*hp,r.h,'#ff765f');
      }
    }
    if(!hud.commercial && layout.ctaButton){
      const p=layout.ctaPanel,b=layout.ctaButton;
      rect(p.x,p.y,p.w,p.h,'#11242e',.96);
      rect(p.x,p.y,p.w,s*.006,'#e39961');
      rect(b.x,b.y,b.w,b.h,'#dca862');
      text(typeof hud.cta==='string'?hud.cta:'PLAY AGAIN',b.x+b.w/2,b.y+b.h/2,s*.055,'#202b30','center',w*.60);
    }
    gl.useProgram(shader);gl.uniform2f(loc,w,h);gl.bindVertexArray(vao);
    gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferSubData(gl.ARRAY_BUFFER,0,data,0,count*12);
    if(count)gl.drawArraysInstanced(gl.TRIANGLES,0,6,count);
    return count?1:0;
  };
}
