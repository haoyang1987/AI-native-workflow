from pathlib import Path
import subprocess,tempfile
from PIL import Image,ImageDraw
ROOT=Path(r'C:\Users\Administrator\koa_18149u01'); out=ROOT/'r2_1'/'qa'/'CMP_r2_vs_r2_1_track2.png'
times=[0,2,5,8,9.8,10,14,18,21.5]; labels=['A 0s','A 2s','A 5s','A 8s','A 9.8s','B 0s','B 4s','B 8s','B 11.5s']
with tempfile.TemporaryDirectory() as td:
 td=Path(td); top=[]; bot=[]
 for i,t in enumerate(times):
  for tag,vid,arr in [('r2',ROOT/'r2'/'track2'/'greybox_spliced.mp4',top),('r2_1',ROOT/'r2_1'/'track2'/'greybox_spliced.mp4',bot)]:
   p=td/f'{tag}_{i}.jpg'; subprocess.run(['ffmpeg','-y','-ss',str(t),'-i',str(vid),'-frames:v','1','-vf','scale=320:180','-q:v','2',str(p)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True); arr.append(Image.open(p).convert('RGB'))
 W=320*len(times); H=42+220*2+430
 canvas=Image.new('RGB',(W,H),(245,245,245)); d=ImageDraw.Draw(canvas)
 d.text((8,8),'r2 track2',fill=(30,30,30)); d.text((8,228),'r2.1 track2',fill=(30,30,30))
 for i,label in enumerate(labels):
  x=i*320; d.text((x+5,25),label,fill=(30,30,30)); canvas.paste(top[i],(x,42)); canvas.paste(bot[i],(x,262))
 a=Image.open(ROOT/'r2_1'/'qa'/'path_overlay_track2_A.png').convert('RGB'); b=Image.open(ROOT/'r2_1'/'qa'/'path_overlay_track2_B.png').convert('RGB'); a.thumbnail((1360,400)); b.thumbnail((1360,400)); y=492; d.text((8,y),'r2.1 top-down A',fill=(30,30,30)); canvas.paste(a,(8,y+20)); d.text((1450,y),'r2.1 top-down B',fill=(30,30,30)); canvas.paste(b,(1450,y+20)); canvas.save(out)
print('CMP_DONE',out,canvas.size)
