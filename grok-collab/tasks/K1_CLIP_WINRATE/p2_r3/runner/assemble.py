import csv,json,os,glob,itertools
from collections import defaultdict,Counter
from common import *
O=P('p2r3out'); os.makedirs(O,exist_ok=True)
mats=list(csv.DictReader(open(P('materials_p2.csv')))); M={r['material_id']:r for r in mats}
segs={}
for f in sorted(glob.glob(P('out','seg_*.json'))):
    for o in jload(f,[]): segs[o['material_id']]=o['segments']
fam={}
for f in sorted(glob.glob(P('out','fam_f*.json'))):
    for o in jload(f,[]): fam[o['material_id']]=o
BG=jload(P('fh','basegroups.json'),{'follow':{},'groups':[]}); FW=BG['follow']; MT=jload(P('fh','match.json'),{})
def wcsv(name,rows,cols=None):
    cols=cols or list(rows[0].keys())
    w=csv.DictWriter(open(os.path.join(O,name),'w',newline='',encoding='utf-8'),fieldnames=cols,extrasaction='ignore'); w.writeheader(); w.writerows(rows)
caps={}; cov=[]
for r in mats:
    m=r['material_id']; d=jload(P('caps',m+'.json'),{})
    if m in IMAGES: st='非视频·图片'
    elif d.get('ok') and (d.get('data') or {}).get('segments'): caps[m]=d['data']; st='切片完成' if m in segs else '有caption但未切片'
    elif d.get('ok'): st='caption无分段'
    else: st='caption调用失败'
    fh=jload(P('fh',m+'.json'),{})
    cov.append(dict(material_id=m,family_id=r['family_id'],family_role=r['family_role'],material_role=r['material_role'],category_type=r['category_type'],coverage=st,
        n_segments=len(segs.get(m,[])),framehash='是' if fh.get('ok') else ('图片不做' if m in IMAGES else '否:'+str(fh.get('err',''))[:60]),
        same_base_of=(FW.get(m) or {}).get('base',''),note='DataLens 登记 material_type=image，不计入片段统计与家族判定' if m in IMAGES else ''))
wcsv('coverage.csv',cov)
# 家族修正（Jarvis 拍板）
OVR={'KOA_16680B02':dict(core_segment_replaced='否',new_family_id='KOA_16680',reason='家族修正①：创意看片与A01同底片(A01 2.0s后=B02 4.5s后)，只换钩子，并回KOA_16680；r3偏移改为2.5（覆盖帧估计2.0），codex_reason按看片更新'),
     'KOA_14304D10':dict(core_segment_replaced='否',new_family_id='KOA_14304',reason='r3家族修正：创意看片确认D10=A01同一底片，只加羊皮纸/素描滤镜和新旁白，核心未换，并回KOA_14304'),
     'KOA_14304D09':dict(core_segment_replaced='否',new_family_id='KOA_14304',reason='r3复核D09：与D10帧相关0.995、偏移0、时长同33s，属同一底片；切点骨架与已看对的A01一致，并回KOA_14304'),
     'KOA_14304D11':dict(core_segment_replaced='否',new_family_id='KOA_14304',reason='r3复核D11：与D09帧相关1.0、偏移-4s（片长短约4s），同底片只裁切头尾，核心段相同，并回KOA_14304'),
     'KOA_14304D12':dict(core_segment_replaced='否',new_family_id='KOA_14304',reason='r3复核D12：与D10帧相关1.0、偏移-2s，同底片；r2「倍增门」描述与D10同源，属旁白误写，并回KOA_14304')}
ref_lin={r['material_id']:r for r in csv.DictReader(open(P('ref','family_lineage_p2.csv')))}
ovr_log=[]
for m,o in OVR.items():
    x=dict(fam.get(m) or dict(material_id=m,family_id=M[m]['family_id'],reference_id=''))
    before=dict(core=x.get('core_segment_replaced'),fid=x.get('new_family_id'),reason=x.get('reason'))
    x['codex_reason']=x.get('reason',''); x.update(o)
    if m=='KOA_16680B02':
        x['codex_reason']='创意看片：A01 2.0s后=B02 4.5s后，同底片只换钩子；same_base偏移2.5（覆盖r2帧估计2.0）'
    fam[m]=x; ovr_log.append(dict(material_id=m,codex_before=before,after=dict(core=x['core_segment_replaced'],fid=x['new_family_id'])))
# 其余成员若被归进 KOA_16680#KOA_16680B02，同步回 KOA_16680
for m,x in fam.items():
    if x.get('new_family_id')=='KOA_16680#KOA_16680B02' and m!='KOA_16680B02':
        x['new_family_id']='KOA_16680'; x['reason']=(x.get('reason','')+'；随家族修正①并回').strip('；'); ovr_log.append(dict(material_id=m,note='随①并回'))
# D09 子族中仅 D09/D11（r2 曾并入 KOA_14304#KOA_14304D09）随本轮复核并回；不扩大到未复核的 D21 等
for m,x in fam.items():
    if m in ('KOA_14304D09','KOA_14304D10','KOA_14304D11','KOA_14304D12'):
        continue
    if x.get('new_family_id') in ('KOA_14304#KOA_14304D09','KOA_14304#KOA_14304D10') and m not in ('KOA_14304D09','KOA_14304D10','KOA_14304D11','KOA_14304D12'):
        pass  # 不自动把未复核成员并回
def newfam(m): return (fam.get(m) or {}).get('new_family_id') or M[m]['family_id']
rows=[]; seg_idx_filled=[]
for m,ss in segs.items():
    r=M[m]; tags=(caps.get(m) or {}).get('tags') or {}
    tg=';'.join(f"{k}={'|'.join(v) if isinstance(v,list) else v}" for k,v in sorted(tags.items()) if v not in (None,'',[]))
    n=len(ss); dur=max([float(s['end_s']) for s in ss]+[0]); seen=set(); fw=FW.get(m) or {}
    for k,s in enumerate(ss):
        if s.get('seg_idx') in (None,''):
            s['seg_idx']=k+1  # 与其余批次一致，从 1 起编；不重切
            seg_idx_filled.append(m)
        act=s['sub_action']+(('('+s.get('sub_action_other','')+')') if s['sub_action']=='其他' else '')
        cs=caps[m]['segments']; src=s.get('src_caption_segs') or []
        vis=' '.join(str(cs[i].get('visual','')) for i in src if isinstance(i,int) and i<len(cs))
        g=str(s.get('repeat_group') or ''); su=1
        if g:
            su=0 if g in seen else 1; seen.add(g)
        rows.append(dict(material_id=m,seg_idx=s['seg_idx'],start_s=s['start_s'],end_s=s['end_s'],ts_estimated=s.get('ts_estimated',''),
            position='开头' if k==0 else ('结尾' if k==n-1 else '中段'),summary=s['summary'],cause=s['cause'],action=s['action'],result=s['result'],result_basis=s.get('result_basis',''),
            func_label=s['func_label'],func_label_2=s.get('func_label_2',''),sub_action=act,sub_emotion=s['sub_emotion'],sub_realplay=s['sub_realplay'],
            conflict_feedback=s['conflict_feedback'],remark_wrapper=s['sub_wrapper']+('：'+s['wrapper_note'] if s.get('wrapper_note') else ''),
            strong_key=f"{s['func_label']}|{act}|{s['conflict_feedback']}",weak_key=f"{s['func_label']}|{act}",
            repeat_group=g,repeat_count=s.get('repeat_count',1),stat_unit=su,complete=s['complete'],incomplete_reason=s.get('incomplete_reason',''),
            edit_op=s['edit_op'],edit_reason=s.get('edit_reason',''),inherit=s.get('inherit',''),same_base_of=fw.get('base',''),base_offset_s=fw.get('offset_s',''),
            src_caption_segs='|'.join(map(str,src)),finger_guide=s.get('finger_guide',''),first_frame_text=s.get('first_frame_text','') if k==0 else '',note=s.get('note',''),
            material_tags=tg,family_id=r['family_id'],family_id_p2r2=newfam(m),family_role=r['family_role'],material_role=r['material_role'],
            category_type=r['category_type'],origin_material_id=r['origin_material_id'],outcome_p1=r['outcome'],gate_pass_p1=r['gate_pass'],cost_paid_p1=r['cost_paid'],material_dur_s=dur,
            caption_visual=vis[:600],boundary_status='草稿·待创意复核',extraction_status='单源·待创意抽检',
            label_source='codex gpt-6.1-sol max（据 AdClaw caption visual 文字；R3/R6 帧比对）'))
rows.sort(key=lambda x:(x['family_id'],x['material_id'],int(x['seg_idx'])))
wcsv('segment_table.csv',rows)
lin=[]
for r in mats:
    m=r['material_id']; x=fam.get(m,{})
    if m in IMAGES: v,why='非视频·图片','不计入'
    else:
        v=x.get('core_segment_replaced') or ('无法判断' if m not in segs else ('基准(单成员族)' if sum(1 for q in mats if q['family_id']==r['family_id'] and q['material_id'] not in IMAGES)==1 else '未判'))
        why=x.get('reason','' if m in segs else '无切片')
    pr=ref_lin.get(m,{})
    lin.append(dict(material_id=m,family_id=r['family_id'],family_role=r['family_role'],category_type=r['category_type'],applicant_time=r['applicant_time'],
        origin_material_id=r['origin_material_id'],reference_id=x.get('reference_id',''),same_base_of=(FW.get(m) or {}).get('base',''),
        core_segment_replaced=v,family_id_p2r2=newfam(m) if m not in IMAGES else r['family_id'],family_id_p2r3=newfam(m) if m not in IMAGES else r['family_id'],reason=why,codex_reason=x.get('codex_reason',''),
        p2_core_segment_replaced=pr.get('core_segment_replaced',''),p2_family_id=pr.get('family_id_p2',''),
        changed_vs_p2='是' if pr and (pr.get('family_id_p2')!=(newfam(m) if m not in IMAGES else r['family_id'])) else '否',
        family_fix=('①并回KOA_16680·偏移2.5' if m=='KOA_16680B02' else ('r3并回KOA_14304·core否' if m in ('KOA_14304D09','KOA_14304D10','KOA_14304D11','KOA_14304D12') else '')),status='草稿·单源·待创意复核'))
wcsv('family_lineage_p2_r2.csv',lin)
# 同底片组
sb=[]
for g in BG.get('groups',[]):
    for m in g['members']:
        fw=FW.get(m) or {}
        sb.append(dict(group_base=g['base'],material_id=m,role='基准' if m==g['base'] else ('跟随' if m in FW else '同组·未直接比对'),offset_s=fw.get('offset_s',''),
            shared_span_follower=json.dumps(fw.get('shared_span_follower'),ensure_ascii=False) if fw else '',match_src=fw.get('src',''),median_corr=fw.get('corr','')))
wcsv('same_base_groups.csv',sb or [dict(group_base='',material_id='',role='',offset_s='',shared_span_follower='',match_src='',median_corr='')])
# 跨编号：(b) 文字代理候选（阈值不改 0.45）+ R6 复用钩子 + 家族修正③
def bg(t):
    t=''.join(ch for ch in t if not ch.isspace()); return set(t[i:i+2] for i in range(len(t)-1))
idx=defaultdict(list)
for i,x in enumerate(rows):
    if x['func_label'] in CORE|{'钩子'}: idx[x['strong_key']].append(i)
BGs=[bg(x['caption_visual']) for x in rows]
def jac(a,b): return len(a&b)/max(1,len(a|b))
pairs=defaultdict(list)
for k,L in idx.items():
    for i,j in itertools.combinations(L,2):
        a,b=rows[i],rows[j]
        if a['family_id']==b['family_id'] or a['material_id']==b['material_id']: continue
        s=jac(BGs[i],BGs[j])
        if s>=0.30:
            key=tuple(sorted([a['material_id'],b['material_id']])); pairs[key].append((s,a,b) if a['material_id']==key[0] else (s,b,a))
TH=0.45
def cand(th):
    out=[]
    for (ma,mb),L in pairs.items():
        L=[t for t in L if t[0]>=th]
        if min(len(set(t[1]['seg_idx'] for t in L)),len(set(t[2]['seg_idx'] for t in L)))>=2: out.append(((ma,mb),L))
    return out
C=cand(TH); cr=[]
for (ma,mb),L in sorted(C,key=lambda z:-max(t[0] for t in z[1])):
    cr.append(dict(kind='候选并族(b)',material_a=ma,family_a=M[ma]['family_id'],material_b=mb,family_b=M[mb]['family_id'],window='',n_strong_seg_pairs=len(L),
        score=round(max(t[0] for t in L),3),detail=';'.join(f"a{t[1]['seg_idx']}~b{t[2]['seg_idx']}:{t[1]['strong_key']}:{t[0]:.2f}" for t in sorted(L,key=lambda t:-t[0])[:6]),
        reason=f'≥2 段强近似且 caption 画面描述字二元 Jaccard≥{TH}（文字代理）',status='候选·待创意看片确认，不并族'))
R6=jload(P('fh_r6','match_r6.json'),{}); hk=[h for h in R6.get('hooks_cross',[]) if h['material_a'] not in IMAGES and h['material_b'] not in IMAGES]
for h in hk:
    cr.append(dict(kind='跨编号复用钩子(R6收紧)',material_a=h['material_a'],family_a=h['family_a'],material_b=h['material_b'],family_b=h['family_b'],window=h.get('window','0–5s'),n_strong_seg_pairs='',
        score=h.get('mean_corr',''),detail=h.get('detail',f"连续{h.get('run_frames','')}帧"),reason='R6收紧：裁填充/UI后，连续≥1s顺序匹配（与并族门槛分开）',status='跨编号复用钩子，不并族'))
fix3=[c for c in cr if {c['material_a'],c['material_b']}=={'KOA_16680B02','KOA_16678A01'} and c['kind'].startswith('跨编号复用钩子')]
if fix3: fix3[0]['reason']+='；家族修正③（创意看片确认 0–4.5s 同一段哈丁战役地图动画）'
else:
    cr.append(dict(kind='跨编号复用钩子(R6)',material_a='KOA_16678A01',family_a=M['KOA_16678A01']['family_id'],material_b='KOA_16680B02',family_b=M['KOA_16680B02']['family_id'],window='0–4.5s',
        n_strong_seg_pairs='',score='',detail='帧检测未达阈值，按创意看片补入',reason='家族修正③（创意看片确认逐帧一致，只复用1段钩子，不满足≥2段强近似）',status='跨编号复用钩子，不并族'))
wcsv('cross_number_candidates.csv',cr)

# 同编号钩子另表
sn=[]
for h in R6.get('hooks_same_number',[]):
    sn.append(dict(kind=h.get('kind','同编号钩子'),material_a=h['material_a'],family_a=h['family_a'],material_b=h['material_b'],family_b=h['family_b'],
        window=h.get('window','0–5s'),run_frames=h.get('run_frames',''),run_s=h.get('run_s',''),score=h.get('mean_corr',''),detail=h.get('detail',''),
        status='同编号另列，不算跨编号复用'))
wcsv('hook_same_number.csv',sn or [dict(kind='',material_a='',family_a='',material_b='',family_b='',window='',run_frames='',run_s='',score='',detail='',status='（本轮无）')])
r6cmp=dict(before_r2=R6.get('r2_before',5029),after_cross=R6.get('after_cross',len(hk)),after_same_number=R6.get('after_same_number',len(sn)),
    params=R6.get('params',{}),note='before 以 r2 旧方法 5029 为准，不在新特征上重算「前」')
jdump(r6cmp,os.path.join(O,'r6_compare.json'))
# 14304 D09/D11/D12 复核表
rev=[
    dict(material_id='KOA_14304D10',verdict='并回KOA_14304，core=否',evidence='创意全片连看+8/15/23s并排图：与A01同一底片，只加羊皮纸滤镜和新旁白，核心未换',note='更正P2/r2的拆分'),
    dict(material_id='KOA_14304D09',verdict='并回KOA_14304，core=否',evidence='与D10帧相关0.995、偏移0、时长同33s；切点骨架与A01一致。本轮未单独看像素，依据帧同一性和D10看片结论',note='证据边界：无D09原片抽帧'),
    dict(material_id='KOA_14304D11',verdict='并回KOA_14304，core=否',evidence='与D09帧相关1.0、偏移-4s（29s对33s），同底片只裁头尾。本轮未单独看像素',note='证据边界：无D11原片抽帧'),
    dict(material_id='KOA_14304D12',verdict='并回KOA_14304，core=否',evidence='与D10帧相关1.0、偏移-2s；r2「倍增门」与D10同源旁白误写。本轮未单独看像素',note='证据边界：无D12原片抽帧'),
]
wcsv('14304_Dx_review.csv',rev)
# P3 候选只登记
p3=[
    dict(group='只改钩子',material_a='KOA_16680A01',material_b='KOA_16680B02',note='创意看片确认，偏移2.5',source='P2复核+r2复核',open_p3='否'),
    dict(group='只改钩子',material_a='KOA_16680D05',material_b='KOA_16680D06',note='创意看片确认',source='P2复核+r2复核',open_p3='否'),
    dict(group='只改钩子',material_a='KOA_13022A01',material_b='KOA_13022Z02',note='创意看片确认，偏移14.5',source='P2复核+r2复核',open_p3='否'),
    dict(group='只改滤镜',material_a='KOA_15372D02',material_b='KOA_15372D04',note='创意看片确认',source='P2复核+r2复核',open_p3='否'),
    dict(group='只改速度',material_a='KOA_16678A01',material_b='KOA_16678A02',note='创意看片确认；不作同底片跟随',source='P2复核+r2复核',open_p3='否'),
    dict(group='只改滤镜+旁白',material_a='KOA_14304A01',material_b='KOA_14304D10',note='r2第二轮新增：D10=A01加羊皮纸滤镜和新旁白',source='CREATIVE_review_p2_r2',open_p3='否'),
    dict(group='换前段、同后段',material_a='KOA_14878D05',material_b='KOA_14878D06',note='r2第二轮新增：D06 11.7s以后=D05约42s以后的战斗',source='CREATIVE_review_p2_r2',open_p3='否'),
]
wcsv('p3_candidates.csv',p3)

# 与 r2 / P2 差异
# 与 P2 差异
p2rows=list(csv.DictReader(open(P('ref','segment_table.csv'))))
r2rows=list(csv.DictReader(open(P('ref','segment_table_r2.csv')))) if os.path.exists(P('ref','segment_table_r2.csv')) else p2rows
p2s=defaultdict(list)
for x in p2rows: p2s[x['material_id']].append(x)
def pts(L): return sorted(set([round(float(x['start_s']),1) for x in L]+[round(float(x['end_s']),1) for x in L]))
bchg=0; add=rem=0; per=[]
for m in segs:
    a=pts(p2s.get(m,[])); b=pts([dict(start_s=s['start_s'],end_s=s['end_s']) for s in segs[m]])
    ad=[t for t in b if not any(abs(t-u)<=0.5 for u in a)]; rm=[t for t in a if not any(abs(t-u)<=0.5 for u in b)]
    if ad or rm: bchg+=1
    add+=len(ad); rem+=len(rm); per.append(dict(material_id=m,p2_segments=len(p2s.get(m,[])),r2_segments=len(segs[m]),cut_points_added=len(ad),cut_points_removed=len(rm)))
wcsv('diff_vs_p2_by_material.csv',per)
r2s=defaultdict(list)
for x in r2rows: r2s[x['material_id']].append(x)
bchg2=0; add2=rem2=0; per2=[]
for m in segs:
    a=pts(r2s.get(m,[])); b=pts([dict(start_s=s['start_s'],end_s=s['end_s']) for s in segs[m]])
    ad=[t for t in b if not any(abs(t-u)<=0.5 for u in a)]; rm=[t for t in a if not any(abs(t-u)<=0.5 for u in b)]
    if ad or rm: bchg2+=1
    add2+=len(ad); rem2+=len(rm); per2.append(dict(material_id=m,r2_segments=len(r2s.get(m,[])),r3_segments=len(segs[m]),cut_points_added=len(ad),cut_points_removed=len(rm)))
wcsv('diff_vs_r2_by_material.csv',per2)
r2sum=jload(P('ref','summary_r2.json'),{}) if os.path.exists(P('ref','summary_r2.json')) else {}

p2fam=set(r['family_id_p2'] for r in ref_lin.values() if r['material_id'] not in IMAGES); r2fam=set(l['family_id_p2r2'] for l in lin if l['material_id'] not in IMAGES)
split=Counter(l['family_id_p2r2'] for l in lin if l['core_segment_replaced']=='是')
p2sum=jload(P('ref','summary.json'),{})
diff=dict(segments=dict(p2=len(p2rows),r2=len(rows),r2_stat_units=sum(r['stat_unit'] for r in rows)),
    families=dict(origin=len(set(r['family_id'] for r in mats)),p2_after_split=len(p2fam),r2_after_split=len(r2fam),p2_new_families=p2sum.get('new_families'),r2_new_families=len(split)),
    boundary=dict(materials_compared=len(segs),materials_boundary_changed=bchg,cut_points_added=add,cut_points_removed=rem,tolerance_s=0.5),
    lineage_changed_members=sum(1 for l in lin if l['changed_vs_p2']=='是'),
    sub_realplay_p2=dict(Counter(x['sub_realplay'] for x in p2rows)),sub_realplay_r2=dict(Counter(r['sub_realplay'] for r in rows)))
empty=sum(1 for r in rows if not (r['cause'] and r['action'] and r['result']))
vocab_bad=sum(1 for r in rows if r['func_label'] not in FUNC or r['sub_emotion'] not in EMO or r['sub_realplay'] not in REAL or r['conflict_feedback'] not in CF or r['result_basis'] not in BASIS)
rg_bad=0
for m,ss in segs.items():
    c=Counter(str(s.get('repeat_group') or '') for s in ss)
    for g,n in c.items():
        if g and any(int(s.get('repeat_count',1))!=n for s in ss if str(s.get('repeat_group') or '')==g): rg_bad+=1
L16=next(l for l in lin if l['material_id']=='KOA_16680B02'); L14=next(l for l in lin if l['material_id']=='KOA_14304D10')
S=dict(generated_at=time.strftime('%Y-%m-%d %H:%M:%S %z'),materials=len(mats),videos=len(mats)-len(IMAGES),coverage=dict(Counter(c['coverage'] for c in cov)),
    materials_with_segments=len(segs),segments=len(rows),stat_units=diff['segments']['r2_stat_units'],segments_per_material=round(len(rows)/max(1,len(segs)),2),
    edit_ops=dict(Counter(r['edit_op'] for r in rows)),inherit=dict(Counter(r['inherit'] for r in rows if r['inherit'])),
    result_basis=dict(Counter(r['result_basis'] for r in rows)),repeat_groups=len(set((r['material_id'],r['repeat_group']) for r in rows if r['repeat_group'])),
    incomplete_segments=sum(1 for r in rows if r['complete']=='否'),func_label_dist=dict(Counter(r['func_label'] for r in rows)),
    framehash=dict(hashed=MT.get('n_hashed'),params=MT.get('params'),same_base_pairs=sum(1 for s in MT.get('same',[]) if s['same_base']=='是'),suspect_pairs=sum(1 for s in MT.get('same',[]) if s['same_base']=='疑似'),
        groups=len(BG.get('groups',[])),followers=len(FW),hook_pairs=len(hk)),
    lineage=dict(Counter(l['core_segment_replaced'] for l in lin)),new_families=len(split),members_split_out=sum(split.values()),
    cross_number=dict(text_candidates_TH045=len(C),sens_0_35=len(cand(0.35)),sens_0_55=len(cand(0.55)),hook_reuse=sum(1 for c in cr if c['kind'].startswith('跨编号复用钩子'))),
    r6=dict(before=R6.get('r2_before',5029),after_cross=R6.get('after_cross',len(hk)),after_same_number=R6.get('after_same_number',0),params=R6.get('params')),
    diff_vs_r2=dict(segments=dict(r2=len(r2rows),r3=len(rows),r2_stat_units=r2sum.get('stat_units'),r3_stat_units=sum(int(r['stat_unit']) for r in rows)),
        families=dict(r2_after_split=len(set(r.get('family_id_p2r2') or r.get('family_id_p2') or '' for r in (csv.DictReader(open(P('ref','family_lineage_p2_r2.csv'))) if os.path.exists(P('ref','family_lineage_p2_r2.csv')) else []))),
                      r3_after_split=len(r2fam),r3_new_families=len(split)),
        boundary=dict(materials_compared=len(segs),materials_boundary_changed=bchg2,cut_points_added=add2,cut_points_removed=rem2,tolerance_s=0.5)),
    family_fixes=dict(fix1_16680B02=dict(core=L16['core_segment_replaced'],family=L16['family_id_p2r2']),fix2_14304D10=dict(core=L14['core_segment_replaced'],family=L14['family_id_p2r2'],reason=L14['reason']),
        fix3_hook=[c['kind']+':'+c['status'] for c in cr if {c['material_a'],c['material_b']}=={'KOA_16680B02','KOA_16678A01'}],override_log=ovr_log),
    assemble_repair=dict(issue='assemble.py KeyError seg_idx：out/seg_b05.json 中 30 条素材全部片段缺 seg_idx（186 段）。validate_seg 用 .get 未强制该字段，批次校验为 0 错。上游 14+19 切批与 8 个家族批均齐全且校验 0 错，未重切、未重判家族。',
        fix='assemble 对缺省 seg_idx 按该素材已按时间排序的片段顺序补 1..n（与其余 733 条素材的 1-based 编号一致）；不改阈值、不改 CONFIG/params.json、不改 out/ 原 JSON。',
        materials=len(set(seg_idx_filled)),segments=len(seg_idx_filled),source='out/seg_b05.json',material_ids=sorted(set(seg_idx_filled))),
    diff_vs_p2=diff,
    hard_gates=dict(all_materials_have_status=len(cov)==len(mats),images_excluded=all(c['coverage']=='非视频·图片' for c in cov if c['material_id'] in IMAGES) and not any(m in segs for m in IMAGES),
        no_unsplit_with_caption=sum(1 for c in cov if c['coverage']=='有caption但未切片')==0,cause_action_result_nonempty=empty==0,vocab_ok=vocab_bad==0,repeat_group_consistent=rg_bad==0,
        lineage_judged=sum(1 for l in lin if l['core_segment_replaced']=='未判')==0,
        fix1=L16['core_segment_replaced']=='否' and L16['family_id_p2r2']=='KOA_16680',fix2=L14['core_segment_replaced']=='否' and L14['family_id_p2r2']=='KOA_14304',
        fix3=any({c['material_a'],c['material_b']}=={'KOA_16680B02','KOA_16678A01'} and c['kind'].startswith('跨编号复用钩子') for c in cr)))
jdump(S,os.path.join(O,'summary.json'))
log('assemble '+json.dumps({k:S[k] for k in ['segments','stat_units','materials_with_segments','new_families','hard_gates']},ensure_ascii=False))
