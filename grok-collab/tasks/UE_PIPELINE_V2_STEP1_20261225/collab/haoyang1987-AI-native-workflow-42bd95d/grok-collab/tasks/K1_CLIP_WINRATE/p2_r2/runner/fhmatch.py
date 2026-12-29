# R3 同编号同底片 + R6 跨编号开头≤5s 复用钩子（8x8 灰度零均值归一相关；新方法参数，不涉及既有业务阈值）
import json,csv,itertools,base64
import numpy as np
from collections import defaultdict
from common import *
SAME=0.70; SUSPECT=0.60; MIN_OVL=10; MIN_COVER=0.40; HOOK_N=10; HOOK_C=0.60; HOOK_K=4
def load():
    out={}
    for r in csv.DictReader(open(P('materials_p2.csv'))):
        d=jload(P('fh',r['material_id']+'.json'))
        if d and d.get('ok') and d.get('g8'):
            x=np.frombuffer(base64.b64decode(d['g8']),np.uint8).reshape(-1,64).astype(float)
            x=x-x.mean(1,keepdims=True); s=x.std(1,keepdims=True); s[s<1e-6]=1; out[r['material_id']]=x/s
    return out
def align(A,B):
    best=None
    for D in range(-len(A)+MIN_OVL,len(B)-MIN_OVL+1):
        i=np.arange(len(A)); j=i+D; k=(j>=0)&(j<len(B))
        c=(A[i[k]]*B[j[k]]).mean(1); med=float(np.median(c))
        if best is None or med>best[0]: best=(med,D,i[k],j[k],c)
    if not best: return None
    med,D,ii,jj,c=best; ok=c>=SUSPECT
    cover=ok.sum()/min(len(A),len(B))
    a=ii[ok]; b=jj[ok]
    return dict(median_corr=round(med,3),offset_s=D/2.0,overlap_s=len(ii)/2.0,cover_shorter=round(float(cover),3),
        a_span=[float(a.min())/2,float(a.max()+1)/2] if len(a) else None,b_span=[float(b.min())/2,float(b.max()+1)/2] if len(b) else None)
if __name__=='__main__':
    H=load(); mats={r['material_id']:r for r in csv.DictReader(open(P('materials_p2.csv')))}
    fam=defaultdict(list)
    for m in H: fam[mats[m]['family_id']].append(m)
    same=[]
    for f,L in fam.items():
        for a,b in itertools.combinations(sorted(L),2):
            r=align(H[a],H[b])
            if not r: continue
            v='是' if (r['median_corr']>=SAME and r['cover_shorter']>=MIN_COVER) else ('疑似' if r['median_corr']>=SUSPECT and r['cover_shorter']>=MIN_COVER else '否')
            if v!='否': same.append(dict(material_a=a,material_b=b,family_id=f,same_base=v,**r))
    ids=sorted(H); hooks=[]
    F={m:H[m][:HOOK_N] for m in ids if len(H[m])>=HOOK_N}
    ks=sorted(F)
    if ks:
        X=np.stack([F[m] for m in ks])  # n,10,64
        for i,a in enumerate(ks):
            c=(X[i][None]*X).mean(2)  # n,10
            cnt=(c>=HOOK_C).sum(1)
            for j in np.where(cnt>=HOOK_K)[0]:
                b=ks[j]
                if j<=i or a[:9]==b[:9] or mats[a]['family_id']==mats[b]['family_id']: continue
                hooks.append(dict(material_a=a,material_b=b,family_a=mats[a]['family_id'],family_b=mats[b]['family_id'],window='0–5s',frames_ge_0_6=int(cnt[j]),mean_corr=round(float(c[j].mean()),3)))
    jdump(dict(params=dict(SAME=SAME,SUSPECT=SUSPECT,MIN_OVL_frames=MIN_OVL,MIN_COVER=MIN_COVER,HOOK_N=HOOK_N,HOOK_C=HOOK_C,HOOK_K=HOOK_K,fps=2,feature='8x8灰度零均值归一相关'),
        same=same,hooks=hooks,n_hashed=len(H)),P('fh','match.json'))
    log(f"fhmatch hashed={len(H)} same_base={sum(1 for s in same if s['same_base']=='是')} suspect={sum(1 for s in same if s['same_base']=='疑似')} hook_pairs={len(hooks)}")
