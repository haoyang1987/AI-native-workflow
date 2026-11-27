# R3/R6 画面比对：原片下载到临时文件（不转码、算完即删），ffmpeg 2fps 抽 8x8 灰度块均值作帧签名。只读。
import json,os,subprocess,sys,tempfile,base64
from concurrent.futures import ThreadPoolExecutor
from common import *
FF=os.path.expanduser('~/Library/Application Support/bilibili/ffmpeg/ffmpeg')
FPS=2; MAXS=120
def one(m,url):
    f=P('fh',m+'.json'); d=jload(f)
    if d and d.get('ok') and d.get('g8'): return m,'cached'
    tmp=tempfile.mktemp(suffix='.mp4',dir=P('fh'))
    try:
        for _ in range(3):
            r=subprocess.run(['curl','-sS','-L','--fail','--max-time','600','-o',tmp,url],capture_output=True,text=True)
            if not r.returncode: break
        if r.returncode: jdump(dict(ok=False,err='download '+r.stderr[:200]),f); return m,'dlfail'
        p=subprocess.run([FF,'-hide_banner','-loglevel','error','-t',str(MAXS),'-i',tmp,'-vf',f'fps={FPS},scale=8:8:flags=area,format=gray','-f','rawvideo','-'],capture_output=True)
        b=p.stdout; n=len(b)//64
        jdump(dict(ok=n>0,fps=FPS,n=n,g8=base64.b64encode(b[:n*64]).decode(),err='' if n else p.stderr.decode(errors='ignore')[:200]),f)
        return m,'ok' if n else 'decfail'
    finally:
        if os.path.exists(tmp): os.remove(tmp)
if __name__=='__main__':
    U=jload(P('fh','urls.json'))['url']; ids=sys.argv[1:] or sorted(U)
    with ThreadPoolExecutor(10) as ex: res=list(ex.map(lambda m:one(m,U[m]),[m for m in ids if m in U]))
    from collections import Counter; log('framehash '+str(Counter(s for _,s in res)))
