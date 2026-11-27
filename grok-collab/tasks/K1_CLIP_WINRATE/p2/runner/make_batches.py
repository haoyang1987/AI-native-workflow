import csv,json,os
from common import *
os.makedirs(P('batches'),exist_ok=True)
mats=list(csv.DictReader(open(P('materials_p2.csv'))))
TK=["gameplay_type","ad_structure","content_type","game_element","emotion","visual_style","editing_technique","tempo"]
def _s(v):
    return '' if v is None else (v if isinstance(v,str) else json.dumps(v,ensure_ascii=False))
items=[]
for r in mats:
    d=jload(P('caps',r['material_id']+'.json'),{})
    if not d.get('ok') or not (d.get('data') or {}).get('segments'): continue
    x=d['data']; tags=x.get('tags') or {}
    items.append(dict(material_id=r['material_id'],family_id=r['family_id'],category_type=r['category_type'],
        summary=(x.get('summary') or '')[:400],
        tags={k:tags.get(k) for k in TK if tags.get(k)},
        segments=[dict(i=i,ss=s.get('ss'),to=s.get('to'),visual=_s(s.get('visual')),text_overlay=_s(s.get('text_overlay'))[:120],voice=_s(s.get('voice'))[:100]) for i,s in enumerate(x['segments'])]))
N=30
for k in range(0,len(items),N):
    jdump(items[k:k+N],P('batches',f'b{k//N:02d}.json'))
log(f'batches {len(items)} items -> {(len(items)+N-1)//N}')
