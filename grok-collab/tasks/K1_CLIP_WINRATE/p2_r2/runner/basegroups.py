# R3：同编号同底片分组（帧比对 + 创意看片确认补入），基准=组内最早上线的有 caption 成员；跟随成员带相对基准的偏移
import csv,json
from collections import defaultdict
from common import *
mats={r['material_id']:r for r in csv.DictReader(open(P('materials_p2.csv')))}
caps={m for m in mats if (jload(P('caps',m+'.json'),{}).get('data') or {}).get('segments')}
M=jload(P('fh','match.json'),{}); pairs={}
for s in M.get('same',[]):
    if s['same_base']=='是' and s['material_a'] in caps and s['material_b'] in caps:
        pairs[(s['material_a'],s['material_b'])]=dict(offset_s=s['offset_s'],a_span=s['a_span'],b_span=s['b_span'],src='帧比对',corr=s['median_corr'])
# 创意看片确认（lineage_review_p2.csv）；offset = b 时间 - a 时间
CREATIVE=[('KOA_16680A01','KOA_16680B02',2.5,'创意:A01 2.0s后=B02 4.5s后'),('KOA_16680D05','KOA_16680D06',2.0,'创意:D05全片=D06 2.0s后'),
          ('KOA_13022A01','KOA_13022Z02',14.5,'创意:A01全片=Z02 14.5–57.2'),('KOA_15372D02','KOA_15372D04',0.0,'创意:逐帧同底片,D04加描边滤镜')]
for a,b,off,why in CREATIVE:
    if (a,b) not in pairs: pairs[(a,b)]=dict(offset_s=off,a_span=None,b_span=None,src=why,corr=None)
    else: pairs[(a,b)]['src']+='；'+why
# 创意确认变速（16678A01≈A02 的 1.6 倍速）：帧对齐不可靠，不作同底片跟随
EXCL={('KOA_16678A01','KOA_16678A02')}
for k in list(pairs):
    if k in EXCL or k[::-1] in EXCL: pairs.pop(k)
adj=defaultdict(set)
for a,b in pairs: adj[a].add(b); adj[b].add(a)
seen=set(); groups=[]
for m in sorted(adj):
    if m in seen: continue
    st=[m]; g=set()
    while st:
        x=st.pop()
        if x in g: continue
        g.add(x); st.extend(adj[x]-g)
    seen|=g; groups.append(sorted(g,key=lambda z:(mats[z]['applicant_time'] or '9',z)))
out=[]; follow={}
for g in groups:
    base=g[0]
    for m in g[1:]:
        if (base,m) in pairs: p=pairs[(base,m)]; off=p['offset_s']; span=p['b_span']
        elif (m,base) in pairs: p=pairs[(m,base)]; off=-p['offset_s']; span=p['a_span']
        else: continue   # 与基准无直接比对，不作跟随，A 遍独立切
        follow[m]=dict(base=base,offset_s=off,shared_span_follower=span,src=p['src'],corr=p['corr'])
    out.append(dict(base=base,members=g,followers=[m for m in g[1:] if m in follow]))
jdump(dict(groups=out,follow=follow,pairs=[dict(a=a,b=b,**v) for (a,b),v in pairs.items()]),P('fh','basegroups.json'))
log(f'basegroups groups={len(out)} followers={len(follow)} pairs={len(pairs)}')
