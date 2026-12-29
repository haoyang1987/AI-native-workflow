from pathlib import Path
import json,math
from PIL import Image,ImageDraw
ROOT=Path(r'C:\Users\Administrator\koa_18149u01'); QA=ROOT/'r2_1'/'qa'; dta=json.loads((QA/'paths.json').read_text(encoding='utf-8')); paths=dta['paths']

def draw(key,data):
 W,H=1800,1000; im=Image.new('RGB',(W,H),(238,240,242)); d=ImageDraw.Draw(im); x0,x1,y0,y1=data['bounds']
 def px(x,y): return ((x-x0)/(x1-x0)*(W-120)+60,H-((y-y0)/(y1-y0)*(H-120)+60))
 def rect(box,fill,outline,width=3):
  q=[px(box[0],box[2]),px(box[1],box[3])]; d.rectangle((q[0][0],q[1][1],q[1][0],q[0][1]),fill=fill,outline=outline,width=width)
 for b in data.get('ground_boxes',[]): rect(b,(220,225,228),(170,175,180),3)
 for b in data.get('audit_boxes',[]): rect(b,(180,185,190),(75,80,85),3); a=(b[0]-data['radius'],b[1]+data['radius'],b[2]-data['radius'],b[3]+data['radius']); rect(a,None,(245,175,70),2)
 door=data['door']; q0=px(door[0],door[2]);q1=px(door[1],door[3]); d.line((q0[0],q0[1],q0[0],q1[1]),fill=(20,120,70),width=5); d.line((q1[0],q0[1],q1[0],q1[1]),fill=(20,120,70),width=5); d.text((q0[0]+12,q1[1]-20),door[4],fill=(20,100,50))
 def line(points,fill,width,dash=False):
  pp=[px(p[1],p[2]) for p in points]
  if not dash:d.line(pp,fill=fill,width=width,joint='curve'); return
  for a,b in zip(pp,pp[1:]):
   n=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])/12))
   for i in range(0,n,2):
    t0=i/n;t1=min(1,(i+1)/n);d.line((a[0]+(b[0]-a[0])*t0,a[1]+(b[1]-a[1])*t0,a[0]+(b[0]-a[0])*t1,a[1]+(b[1]-a[1])*t1),fill=fill,width=width)
 line(data['old'],(140,140,140),4,True); line(data['hero'],(30,90,210),8)
 for e in data['enemies']: line(e,(205,55,55),4)
 for fr,label in data['events']:
  best=min(data['hero'],key=lambda p:abs(p[0]-fr));q=px(best[1],best[2]);d.ellipse((q[0]-8,q[1]-8,q[0]+8,q[1]+8),fill=(20,150,70),outline=(0,0,0),width=2);d.text((q[0]+10,q[1]-18),f'f{fr} {label} {fr/30:.1f}s',fill=(20,40,60))
 d.text((60,25),f'{key}  r2.1 path plan  A* inflated clearance=r+0.15m',fill=(20,30,40));d.text((60,H-40),'blue=hero  red=enemies  gray=r2 path  orange=inflated audit no-go  green=2.0m door opening',fill=(20,30,40));im.save(QA/f'path_overlay_{key}.png')
for key,data in paths.items():draw(key,data)
print('OVERLAYS_DONE',len(paths))
