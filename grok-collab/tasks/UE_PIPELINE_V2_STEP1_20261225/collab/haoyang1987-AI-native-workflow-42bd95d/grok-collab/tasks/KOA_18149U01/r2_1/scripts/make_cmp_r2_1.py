import subprocess,tempfile
from pathlib import Path
from PIL import Image,ImageDraw
ROOT=Path(r'C:\Users\Administrator\koa_18149u01'); times=[0,2,5,8,9.8,10,14,18,21.5]; labels=['A0','A2','A5','A8','A9.8','B0','B4','B8','B11.5']
def grab(v,t,p): subprocess.run(['ffmpeg','-y','-ss',str(t),'-i',str(v),'-frames:v','1','-vf','scale=320:180','-q:v','2',str(p)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
r2=ROOT/'r2'/'track2'/'greybox_spliced.mp4'; r21=ROOT/'r2_1'/'track2'/'greybox_spliced.mp4'; out=ROOT/'r2_1'/'qa'/'CMP_r2_vs_r2_1_track2.png'
with tempfile.TemporaryDirectory() as td:
 td=Path(td); a=[];b=[]
 for i,t in enumerate(times):
  pa=td/f'a{i}.jpg';pb=td/f'b{i}.jpg';grab(r2,t,pa);grab(r21,t,pb);a.append(Image.open(pa).convert('RGB'));b.append(Image.open(pb).convert('RGB'))
 W=320*len(times); H=40+2*220+560; c=Image.new('RGB',(W,H),(245,245,245));d=ImageDraw.Draw(c);d.text((8,8),'r2 upper',fill=(20,20,20));d.text((8,228),'r2.1 lower',fill=(20,20,20))
 for i,l in enumerate(labels): x=i*320;d.text((x+5,24),l,fill=(20,20,20));c.paste(a[i],(x,40));c.paste(b[i],(x,260))
 o1=Image.open(ROOT/'r2'/'qa'/'path_overlay_track2_A.png').convert('RGB');o2=Image.open(ROOT/'r2_1'/'qa'/'path_overlay_track2_A.png').convert('RGB'); thumb1=o1.resize((900,500));thumb2=o2.resize((900,500)); y=480; d.text((8,y-20),'r2 path overlay A',fill=(20,20,20));d.text((920,y-20),'r2.1 path overlay A',fill=(20,20,20));c.paste(thumb1,(0,y));c.paste(thumb2,(920,y));c.save(out); print(out,c.size)
