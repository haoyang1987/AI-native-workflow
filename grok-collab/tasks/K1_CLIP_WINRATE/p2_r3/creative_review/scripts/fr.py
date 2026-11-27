# 抽帧/拼图/镜头切换曲线工具（创意 r3 抽查用）
import subprocess,os,sys,json,numpy as np
from PIL import Image,ImageDraw,ImageFont
VL={}
for p in open('/tmp/koa_vids.txt').read().split():
    b=os.path.basename(p)
    if b.count('_')==1: VL.setdefault(b[:-4],p)
try: FONT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
except Exception: FONT=ImageFont.load_default()
def frame(mid,t,w=220):
    p=VL[mid]
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(t,0):.3f}','-i',p,'-frames:v','1','-vf',f'scale={w}:-2','-f','image2pipe','-vcodec','png','-'],capture_output=True)
    from io import BytesIO
    try: return Image.open(BytesIO(r.stdout)).convert('RGB')
    except Exception: im=Image.new('RGB',(w,w),(60,0,0)); return im
def label(im,txt):
    d=ImageDraw.Draw(im); d.rectangle([0,0,im.width,20],fill=(0,0,0)); d.text((3,2),txt,fill=(255,255,0),font=FONT); return im
def grid(rows,out,w=220):
    # rows: list of (rowlabel, mid, [times])
    ims=[[label(frame(m,t,w),f'{lab} {t:.2f}s') for t in ts] for lab,m,ts in rows]
    H=max(i.height for r in ims for i in r); W=max(len(r) for r in ims)*w
    G=Image.new('RGB',(W,H*len(ims)),(30,30,30))
    for y,r in enumerate(ims):
        for x,i in enumerate(r): G.paste(i,(x*w,y*H))
    G.save(out); return out
def diffcurve(mid,fps=10,s=64):
    p=VL[mid]
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'fps={fps},scale={s}:{s},format=gray','-f','rawvideo','-'],capture_output=True)
    x=np.frombuffer(r.stdout,np.uint8).reshape(-1,s*s).astype(float)
    d=np.abs(np.diff(x,axis=0)).mean(1)
    return d  # d[i] = change between frame i and i+1, time ~ (i+1)/fps
def cuts_near(d,t,fps=10,win=1.5):
    i0=max(int((t-win)*fps),0); i1=min(int((t+win)*fps),len(d))
    seg=d[i0:i1]; med=np.median(d)
    k=int(np.argmax(seg)); return round((i0+k+1)/fps,2), round(float(seg[k]),1), round(float(med),1)
