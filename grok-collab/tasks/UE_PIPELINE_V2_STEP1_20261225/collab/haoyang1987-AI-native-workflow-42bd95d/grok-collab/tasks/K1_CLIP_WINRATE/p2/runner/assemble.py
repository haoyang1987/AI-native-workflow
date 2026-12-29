import csv,json,os,glob,itertools
from collections import defaultdict,Counter
from common import *
O=P('p2out'); os.makedirs(O,exist_ok=True)
mats=list(csv.DictReader(open(P('materials_p2.csv'))))
M={r['material_id']:r for r in mats}
segs={}
for f in sorted(glob.glob(P('out','seg_b*.json'))):
    for o in jload(f,[]): segs[o['material_id']]=o['segments']
fam={}
for f in sorted(glob.glob(P('out','fam_f*.json'))):
    for o in jload(f,[]): fam[o['material_id']]=o
caps={}
cov=[]
for r in mats:
    m=r['material_id']; d=jload(P('caps',m+'.json'),{})
    if d.get('ok') and (d.get('data') or {}).get('segments'): caps[m]=d['data']; st='切片完成' if m in segs else '有caption但未切片'
    elif d.get('ok'): st='caption无分段'
    else:
        e=json.dumps(d,ensure_ascii=False)[:200]; st='无caption（未入库/非视频）' if ('not' in e.lower() or '不存在' in e or '404' in e) else 'caption调用失败'
    cov.append(dict(material_id=m,family_id=r['family_id'],family_role=r['family_role'],material_role=r['material_role'],category_type=r['category_type'],coverage=st,n_segments=len(segs.get(m,[])),caption_err='' if st in('切片完成','有caption但未切片') else json.dumps(d,ensure_ascii=False)[:160]))
def wcsv(name,rows,cols=None):
    cols=cols or list(rows[0].keys())
    w=csv.DictWriter(open(os.path.join(O,name),'w',newline=''),fieldnames=cols); w.writeheader(); w.writerows(rows)
wcsv('coverage.csv',cov)
def newfam(m):
    x=fam.get(m); return (x or {}).get('new_family_id') or M[m]['family_id']
rows=[]
for m,ss in segs.items():
    r=M[m]; tags=(caps.get(m) or {}).get('tags') or {}
    tg=';'.join(f"{k}={'|'.join(v) if isinstance(v,list) else v}" for k,v in sorted(tags.items()) if v not in (None,'',[]))
    n=len(ss); dur=max([float(s['end_s']) for s in ss]+[0])
    for k,s in enumerate(ss):
        act=s['sub_action']+(('('+s.get('sub_action_other','')+')') if s['sub_action']=='其他' else '')
        vis=' '.join((str(caps[m]['segments'][i].get('visual','')) if i < len(caps[m]['segments']) else '') for i in (s.get('src_caption_segs') or []))
        rows.append(dict(material_id=m,seg_idx=s['seg_idx'],start_s=s['start_s'],end_s=s['end_s'],ts_estimated=s.get('ts_estimated',''),
            position='开头' if k==0 else ('结尾' if k==n-1 else '中段'),summary=s['summary'],cause=s['cause'],action=s['action'],result=s['result'],
            func_label=s['func_label'],func_label_2=s.get('func_label_2',''),sub_action=act,sub_emotion=s['sub_emotion'],sub_realplay=s['sub_realplay'],
            conflict_feedback=s['conflict_feedback'],remark_wrapper=s['sub_wrapper']+('：'+s['wrapper_note'] if s.get('wrapper_note') else ''),
            strong_key=f"{s['func_label']}|{act}|{s['conflict_feedback']}",weak_key=f"{s['func_label']}|{act}",
            repeat_count=s.get('repeat_count',1),complete=s['complete'],incomplete_reason=s.get('incomplete_reason',''),
            edit_op=s['edit_op'],edit_reason=s.get('edit_reason',''),src_caption_segs='|'.join(map(str,s.get('src_caption_segs') or [])),
            finger_guide=s.get('finger_guide',''),first_frame_text=s.get('first_frame_text','') if k==0 else '',note=s.get('note',''),
            material_tags=tg,family_id=r['family_id'],family_id_p2=newfam(m),family_role=r['family_role'],material_role=r['material_role'],
            category_type=r['category_type'],origin_material_id=r['origin_material_id'],origin_source='登记表同编号推定(P1)',
            outcome_p1=r['outcome'],gate_pass_p1=r['gate_pass'],cost_paid_p1=r['cost_paid'],material_dur_s=dur,
            seg_text_src='caption.segments['+('|'.join(map(str,s.get('src_caption_segs') or [])))+'].visual',caption_visual=vis[:600],
            boundary_status='草稿·待创意复核',extraction_status='单源·待创意抽检',label_source='codex gpt-6.1-sol max（据 AdClaw caption 文字）'))
rows.sort(key=lambda x:(x['family_id'],x['material_id'],int(x['seg_idx'])))
wcsv('segment_table.csv',rows)
# lineage
lin=[]
for r in mats:
    m=r['material_id']; x=fam.get(m,{})
    v=x.get('core_segment_replaced') or ('无法判断' if m not in segs else ('基准(单成员族)' if sum(1 for q in mats if q['family_id']==r['family_id'])==1 else '未判'))
    lin.append(dict(material_id=m,family_id=r['family_id'],family_role=r['family_role'],category_type=r['category_type'],applicant_time=r['applicant_time'],
        origin_material_id=r['origin_material_id'],reference_id=x.get('reference_id',''),core_segment_replaced=v,family_id_p2=newfam(m),reason=x.get('reason','' if m in segs else '无切片'),
        status='草稿·单源·待创意复核'))
wcsv('family_lineage_p2.csv',lin)
split=Counter(l['family_id_p2'] for l in lin if l['core_segment_replaced']=='是')
# cross-number candidates (b)
def bg(t):
    t=''.join(ch for ch in t if not ch.isspace()); return set(t[i:i+2] for i in range(len(t)-1))
idx=defaultdict(list)
for i,x in enumerate(rows):
    if x['func_label'] in CORE|{'钩子'}: idx[x['strong_key']].append(i)
BG=[bg(x['caption_visual']) for x in rows]
def jac(a,b): return len(a&b)/max(1,len(a|b))
pairs=defaultdict(list)
for k,L in idx.items():
    for i,j in itertools.combinations(L,2):
        a,b=rows[i],rows[j]
        if a['family_id']==b['family_id'] or a['material_id']==b['material_id']: continue
        s=jac(BG[i],BG[j])
        if s>=0.30:
            key=tuple(sorted([a['material_id'],b['material_id']]))
            pairs[key].append((s,a,b) if a['material_id']==key[0] else (s,b,a))
def cand(th):
    out=[]
    for (ma,mb),L in pairs.items():
        L=[t for t in L if t[0]>=th]
        sa=set(t[1]['seg_idx'] for t in L); sb=set(t[2]['seg_idx'] for t in L)
        if min(len(sa),len(sb))>=2: out.append(((ma,mb),L))
    return out
TH=0.45
C=cand(TH)
cr=[]
for (ma,mb),L in sorted(C,key=lambda z:-max(t[0] for t in z[1])):
    cr.append(dict(material_a=ma,family_a=M[ma]['family_id'],material_b=mb,family_b=M[mb]['family_id'],n_strong_seg_pairs=len(L),
        max_visual_sim=round(max(t[0] for t in L),3),seg_pairs=';'.join(f"a{t[1]['seg_idx']}~b{t[2]['seg_idx']}:{t[1]['strong_key']}:{t[0]:.2f}" for t in sorted(L,key=lambda t:-t[0])[:6]),
        reason=f"≥2 段强近似且 caption 画面描述字二元 Jaccard≥{TH}（文字代理，非画面比对）",status='候选·待创意看片确认，不并族'))
wcsv('cross_number_candidates.csv',cr or [dict(material_a='',family_a='',material_b='',family_b='',n_strong_seg_pairs='',max_visual_sim='',seg_pairs='',reason='',status='')])
fampairs=set(tuple(sorted([M[a]['family_id'],M[b]['family_id']])) for (a,b),_ in C)
lead=[dict(pair=f"{a}~{b}",n=len([t for t in pairs.get(tuple(sorted([a,b])),[]) if t[0]>=TH]),max_sim=round(max([t[0] for t in pairs.get(tuple(sorted([a,b])),[])]+[0]),3)) for a in ['KOA_16680B02'] for b in ['KOA_16678A01','KOA_16678A02']]
ops=Counter(r['edit_op'] for r in rows)
seg_mats=len(segs)
vocab_bad=sum(1 for r in rows if r['func_label'] not in FUNC or r['sub_emotion'] not in EMO or r['sub_realplay'] not in REAL or r['conflict_feedback'] not in CF)
empty=sum(1 for r in rows if not (r['cause'] and r['action'] and r['result']))
S=dict(generated_at=time.strftime('%Y-%m-%d %H:%M:%S %z'),materials=len(mats),families=len(set(r['family_id'] for r in mats)),
    coverage=dict(Counter(c['coverage'] for c in cov)),materials_with_segments=seg_mats,segments=len(rows),
    segments_per_material=round(len(rows)/max(1,seg_mats),2),edit_ops=dict(ops),incomplete_segments=sum(1 for r in rows if r['complete']=='否'),
    ts_estimated_segments=sum(1 for r in rows if r['ts_estimated']=='是'),repeat_gt1=sum(1 for r in rows if int(r['repeat_count'] or 1)>1),
    func_label_dist=dict(Counter(r['func_label'] for r in rows)),
    by_family_role={k:dict(materials=sum(1 for c in cov if c['family_role']==k),with_segments=sum(1 for c in cov if c['family_role']==k and c['coverage']=='切片完成')) for k in set(c['family_role'] for c in cov)},
    lineage=dict(Counter(l['core_segment_replaced'] for l in lin)),new_families=len(split),members_split_out=sum(split.values()),
    origin_families_with_split=len(set(l['family_id'] for l in lin if l['core_segment_replaced']=='是')),
    cross_number=dict(threshold=TH,material_pairs=len(C),family_pairs=len(fampairs),sens_0_35=len(cand(0.35)),sens_0_55=len(cand(0.55)),lead_16680B02=lead),
    dual_source_caption=dict(Counter(r['status'] for r in csv.DictReader(open(os.path.join(O,'dual_source_caption.csv'))))) if os.path.exists(os.path.join(O,'dual_source_caption.csv')) else '未跑',
    hard_gates=dict(all_materials_have_status=len(cov)==len(mats),no_unsplit_with_caption=sum(1 for c in cov if c['coverage']=='有caption但未切片')==0,
        cause_action_result_nonempty=empty==0,vocab_ok=vocab_bad==0,lineage_judged=sum(1 for l in lin if l['core_segment_replaced']=='未判')==0,
        caption_call_failures_zero=sum(1 for c in cov if c['coverage']=='caption调用失败')==0))
jdump(S,os.path.join(O,'summary.json'))
log('assemble '+json.dumps({k:S[k] for k in ['segments','materials_with_segments','new_families','hard_gates']},ensure_ascii=False))
