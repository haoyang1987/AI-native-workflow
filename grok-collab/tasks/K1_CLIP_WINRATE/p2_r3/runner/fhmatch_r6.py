# R6 收紧：裁切后的 8x8，连续≥1s 顺序匹配；跨编号与同编号分表。
import csv,base64,itertools
import numpy as np
from common import *
HOOK_C=0.60; HOOK_RUN=3; HOOK_N=10  # 3 frames at 2fps = 1.0s
R2_BEFORE=5029
def load():
    out={}
    for r in csv.DictReader(open(P('materials_p2.csv'))):
        if r['material_id'] in IMAGES: continue
        d=jload(P('fh_r6',r['material_id']+'.json'))
        if d and d.get('ok') and d.get('g8'):
            x=np.frombuffer(base64.b64decode(d['g8']),np.uint8).reshape(-1,64).astype(float)
            x=x-x.mean(1,keepdims=True); s=x.std(1,keepdims=True); s[s<1e-6]=1; out[r['material_id']]=x/s
    return out
def longest_run(c, thr):
    best=cur=0
    for v in c:
        if v>=thr: cur+=1; best=max(best,cur)
        else: cur=0
    return best
def famno(m):
    return m[:9]  # KOA_16680
if __name__=='__main__':
    H=load(); mats={r['material_id']:r for r in csv.DictReader(open(P('materials_p2.csv')))}
    ids=sorted(m for m in H if len(H[m])>=HOOK_RUN)
    hooks_x=[]; hooks_n=[]
    # pairwise same-index corr on first min(HOOK_N, len) frames
    feats={m:H[m][:HOOK_N] for m in ids}
    ks=ids
    for i,a in enumerate(ks):
        Aa=feats[a]
        for b in ks[i+1:]:
            Bb=feats[b]
            n=min(len(Aa),len(Bb))
            if n<HOOK_RUN: continue
            c=(Aa[:n]*Bb[:n]).mean(1)
            run=int(longest_run(c,HOOK_C))
            if run<HOOK_RUN: continue
            rec=dict(material_a=a,material_b=b,family_a=mats[a]['family_id'],family_b=mats[b]['family_id'],
                     window='0–5s',run_frames=run,run_s=round((run-1)/2.0,2),mean_corr=round(float(c.mean()),3),
                     max_corr=round(float(c.max()),3),detail=f'连续{run}帧相关≥{HOOK_C}（≥1s顺序匹配）')
            if famno(a)==famno(b) or mats[a]['family_id']==mats[b]['family_id']:
                rec['kind']='同编号钩子（另列，不算跨编号）'
                hooks_n.append(rec)
            else:
                rec['kind']='跨编号复用钩子(R6收紧)'
                hooks_x.append(rec)
    out=dict(params=dict(HOOK_C=HOOK_C,HOOK_RUN=HOOK_RUN,HOOK_N=HOOK_N,fps=2,feature='裁填充/UI后8x8灰度零均值归一相关',
                         rule='同时间顺序连续≥3帧(1.0s)相关≥0.60'),
             r2_before=R2_BEFORE,
             after_cross=len(hooks_x),after_same_number=len(hooks_n),
             hooks_cross=hooks_x,hooks_same_number=hooks_n,n_hashed=len(H))
    # fix typo guard
    out['r2_before']=R2_BEFORE
    jdump(out,P('fh_r6','match_r6.json'))
    log(f"fhmatch_r6 hashed={len(H)} before={R2_BEFORE} after_cross={len(hooks_x)} same_number={len(hooks_n)}")
