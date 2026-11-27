# A 遍：基准与独立素材；B 遍（--b）：同底片跟随素材，注入基准的 A 遍切法
import csv,json,os,sys,glob
from common import *
TK=["gameplay_type","ad_structure","content_type","game_element","emotion","visual_style","editing_technique","tempo"]
def _s(v): return '' if v is None else (v if isinstance(v,str) else json.dumps(v,ensure_ascii=False))
mats=list(csv.DictReader(open(P('materials_p2.csv'))))
BG=jload(P('fh','basegroups.json'),{'follow':{}}); FW=BG['follow']
def item(r):
    d=jload(P('caps',r['material_id']+'.json'),{})
    if r['material_id'] in IMAGES or not d.get('ok') or not (d.get('data') or {}).get('segments'): return None
    x=d['data']; tags=x.get('tags') or {}
    return dict(material_id=r['material_id'],family_id=r['family_id'],category_type=r['category_type'],summary=(x.get('summary') or '')[:400],
        tags={k:tags.get(k) for k in TK if tags.get(k)},
        segments=[dict(i=i,ss=s.get('ss'),to=s.get('to'),visual=_s(s.get('visual')),text_overlay=_s(s.get('text_overlay'))[:120],voice=_s(s.get('voice'))[:100]) for i,s in enumerate(x['segments'])])
B='--b' in sys.argv; N=20 if B else 30
items=[]
if not B:
    items=[it for it in (item(r) for r in mats if r['material_id'] not in FW) if it]
    d,pre='batches','b'
else:
    base={}
    for f in glob.glob(P('out','seg_b*.json')):
        for o in jload(f,[]): base[o['material_id']]=o['segments']
    for r in mats:
        m=r['material_id']
        if m not in FW: continue
        it=item(r); fw=FW[m]
        if not it: continue
        it['base']=dict(material_id=fw['base'],offset_s=fw['offset_s'],shared_span_follower=fw['shared_span_follower'],match_src=fw['src'],
            base_segments=[{k:s.get(k) for k in ['seg_idx','start_s','end_s','summary','cause','action','result','func_label','func_label_2','sub_action','sub_action_other','sub_wrapper','wrapper_note','sub_emotion','sub_realplay','conflict_feedback','repeat_group','repeat_count','result_basis','finger_guide','first_frame_text']} for s in base.get(fw['base'],[])])
        items.append(it)
    d,pre='bbatches','c'
os.makedirs(P(d),exist_ok=True)
for k in range(0,len(items),N): jdump(items[k:k+N],P(d,f'{pre}{k//N:02d}.json'))
log(f'{d} {len(items)} items -> {(len(items)+N-1)//N}')
