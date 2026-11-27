# 只读：DataLens v_koa_creativeplus_material_caption 同 ID 拉一遍，对比分段（理论清单 1/2）
import csv,json,subprocess,os
from common import *
os.makedirs(P('dl'),exist_ok=True)
ids=[r['material_id'] for r in csv.DictReader(open(P('materials_p2.csv')))]
rows=[]
for k in range(0,len(ids),40):
    f=P('dl',f'c{k//40:02d}.json')
    d=jload(f)
    if not d:
        q="SELECT material_id, caption, caption_updated_at FROM rs_dw.ad_tech.v_koa_creativeplus_material_caption WHERE biz_group='KOA' AND material_id IN ("+",".join("'"+i+"'" for i in ids[k:k+40])+")"
        p=subprocess.run(['datalens','sql',q,'--json'],capture_output=True,text=True,timeout=600)
        t=p.stdout
        try: d=json.loads(t[t.index('{'):])
        except Exception: d={'err':(t+p.stderr)[:1500],'rows':[]}
        jdump(d,f)
    cols=d.get('columns') or []
    for r in d.get('rows',[]):
        rows.append(dict(zip(cols,r)) if isinstance(r,list) else r)
dlmap={}
for r in rows: dlmap.setdefault(r['material_id'],r)
out=[]
for m in ids:
    a=jload(P('caps',m+'.json'),{})
    sa=((a.get('data') or {}).get('segments') or None) if a.get('ok') else None
    r=dlmap.get(m)
    sb=None
    if r and r.get('caption'):
        c=r['caption']
        try: c=json.loads(c) if isinstance(c,str) else c
        except Exception: c={}
        sb=(c.get('segments') or None) if isinstance(c,dict) else None
    def key(s): return [(round(float(x.get('ss',0)),1),round(float(x.get('to',0)),1),x.get('visual','')) for x in (s or [])]
    st='两源都无' if sa is None and sb is None else ('仅AdClaw' if sb is None else ('仅DataLens' if sa is None else ('一致' if key(sa)==key(sb) else '不一致')))
    out.append(dict(material_id=m,adclaw_segs=len(sa or []),datalens_segs=len(sb or []),status=st,dl_caption_updated_at=(r or {}).get('caption_updated_at','')))
os.makedirs(P('p2out'),exist_ok=True)
w=csv.DictWriter(open(P('p2out','dual_source_caption.csv'),'w'),fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
from collections import Counter
log('dual '+str(Counter(o['status'] for o in out)))
