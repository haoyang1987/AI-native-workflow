# R6 专用特征：只下载开头 8s，裁模糊填充与固定 UI 后再抽 8x8。不改 R3 用的 fh/*.json。
import os,subprocess,tempfile,base64
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import numpy as np
from common import *
FF=os.path.expanduser('~/Library/Application Support/bilibili/ffmpeg/ffmpeg')
FPS=2; MAXS=8; AN=80; HOOK_N=10; MIN_KEEP=0.40; VAR_RATIO=0.30
def crop_rows(frames):
    # frames: T x AN x AN uint8
    T,H,W=frames.shape
    spat=frames.astype(float).var(axis=2).mean(0)  # per-row spatial var, time-mean
    mid=np.median(spat[H//4:3*H//4]) or 1.0
    top=0
    while top<H-2 and spat[top]<VAR_RATIO*mid: top+=1
    bot=H-1
    while bot>top+2 and spat[bot]<VAR_RATIO*mid: bot-=1
    # bottom static UI: low temporal std vs center
    tstd=frames.astype(float).mean(2).std(0)
    cstd=np.median(tstd[H//4:3*H//4]) or 1.0
    b2=bot
    while b2>top+2 and tstd[b2]<VAR_RATIO*cstd: b2-=1
    if bot-b2>=2: bot=b2
    if (bot-top+1)/H<MIN_KEEP:
        m=int(H*(1-MIN_KEEP)/2); top,bot=m,H-1-m
    return int(top),int(bot)
def one(m,url):
    outp=P('fh_r6',m+'.json'); d=jload(outp)
    if d and d.get('ok') and d.get('g8'): return m,'cached'
    os.makedirs(P('fh_r6'),exist_ok=True)
    # 只解码开头 MAXS 秒，不下载整片（整片 curl 会在 120s 内超时）
    try:
        p=None; err=''
        for _ in range(3):
            p=subprocess.run([FF,'-hide_banner','-loglevel','error','-timeout','30000000',
                '-t',str(MAXS),'-i',url,'-vf',f'fps={FPS},scale={AN}:{AN}:flags=area,format=gray',
                '-f','rawvideo','-'],capture_output=True,timeout=60)
            b=p.stdout; n=len(b)//(AN*AN)
            if n>0: break
            err=p.stderr.decode(errors='ignore')[:200]
        else:
            jdump(dict(ok=False,err='ffmpeg '+err),outp); return m,'decfail'
        fr=np.frombuffer(b[:n*AN*AN],np.uint8).reshape(n,AN,AN)
        hook=fr[:HOOK_N] if n>=HOOK_N else fr
        top,bot=crop_rows(hook)
        roi=hook[:,top:bot+1,:]
        # 8x8 area mean of ROI
        h,w=roi.shape[1],roi.shape[2]
        g=[]
        for t in range(len(roi)):
            block=np.zeros((8,8),np.float32)
            for i in range(8):
                for j in range(8):
                    r0,r1=int(i*h/8),int((i+1)*h/8); c0,c1=int(j*w/8),int((j+1)*w/8)
                    block[i,j]=roi[t,r0:max(r1,r0+1),c0:max(c1,c0+1)].mean()
            g.append(block.astype(np.uint8).reshape(-1))
        g8=np.stack(g)
        jdump(dict(ok=True,fps=FPS,n=len(g8),an=AN,crop=[top,bot],crop_h=int(bot-top+1),
                   g8=base64.b64encode(g8.tobytes()).decode(),params=dict(VAR_RATIO=VAR_RATIO,MIN_KEEP=MIN_KEEP,HOOK_N=HOOK_N)),outp)
        return m,'ok'
    except Exception as e:
        jdump(dict(ok=False,err=str(e)[:200]),outp); return m,'exc'
if __name__=='__main__':
    U=jload(P('fh','urls.json'))['url']
    os.makedirs(P('fh_r6'),exist_ok=True)
    ids=sorted(U)
    with ThreadPoolExecutor(10) as ex: res=list(ex.map(lambda m:one(m,U[m]),ids))
    log('framehash_r6 '+str(Counter(s for _,s in res)))
