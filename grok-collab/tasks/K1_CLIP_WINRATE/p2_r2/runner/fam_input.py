import csv,json,os,glob
from collections import defaultdict
from common import *
os.makedirs(P('fbatches'),exist_ok=True)
mats=[r for r in csv.DictReader(open(P('materials_p2.csv'))) if r['material_id'] not in IMAGES]
segs={}
for f in sorted(glob.glob(P('out','seg_*.json'))):
    for o in jload(f,[]): segs[o['material_id']]=o['segments']
FW=jload(P('fh','basegroups.json'),{'follow':{}})['follow']
fam=defaultdict(list)
for r in mats: fam[r['family_id']].append(r)
items=[]
for fid,ms in sorted(fam.items()):
    if len(ms)<2: continue
    ms=sorted(ms,key=lambda r:(r['applicant_time'] or '9',r['material_id']))
    orig=ms[0]['origin_material_id'] or ''
    if orig in segs: ref,note=orig,'原版有切片'
    else:
        c=[r['material_id'] for r in ms if r['material_id'] in segs]
        if not c: ref,note='','全族无切片'
        else: ref,note=c[0],f'原版{orig or "未知"}无切片，用最早有切片成员'
    mem=[]
    for r in ms:
        s=segs.get(r['material_id'])
        fmt=lambda x:f"{x['func_label']}|{x['sub_action']}{('('+x.get('sub_action_other','')+')') if x['sub_action']=='其他' else ''}|{x['conflict_feedback']}|{x.get('inherit','')}|{x['summary']}"
        fw=FW.get(r['material_id'])
        mem.append(dict(material_id=r['material_id'],category_type=r['category_type'],applicant_time=r['applicant_time'],has_segments=bool(s),
            same_base=(dict(base=fw['base'],offset_s=fw['offset_s'],src=fw['src']) if fw else None),
            core=[fmt(x) for x in (s or []) if x['func_label'] in CORE],other=[fmt(x) for x in (s or []) if x['func_label'] not in CORE]))
    items.append(dict(family_id=fid,reference_id=ref,reference_note=note,members=mem))
B=[];cur=[];n=0
for it in items:
    cur.append(it); n+=len(it['members'])
    if n>=90: B.append(cur);cur=[];n=0
if cur: B.append(cur)
for i,b in enumerate(B): jdump(b,P('fbatches',f'f{i:02d}.json'))
log(f'fam batches {len(B)} families {len(items)}')
