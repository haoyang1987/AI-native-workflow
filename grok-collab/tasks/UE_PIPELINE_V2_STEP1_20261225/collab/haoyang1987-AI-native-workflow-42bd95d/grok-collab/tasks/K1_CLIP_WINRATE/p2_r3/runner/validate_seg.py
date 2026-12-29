import json,sys
from collections import Counter
from common import *
def check(bfile,ofile):
    ins=jload(bfile,[]); out=jload(ofile); errs=[]
    if not isinstance(out,list): return ['输出不是 JSON 数组或无法解析']
    got={o.get('material_id'):o for o in out if isinstance(o,dict)}
    for it in ins:
        m=it['material_id']; o=got.get(m); fol='base' in it
        if not o: errs.append(f'{m} 缺失'); continue
        segs=o.get('segments') or []
        if not segs: errs.append(f'{m} 无片段'); continue
        used=set(); rg=Counter(); rc={}; idxs=[]
        prev_end=None
        for i,s in enumerate(segs):
            if 'seg_idx' not in s or s.get('seg_idx') in (None,''):
                errs.append(f'{m} 第{i}段缺 seg_idx'); t=f'{m}#?'
            else:
                try: idx=int(s['seg_idx']); idxs.append(idx); t=f'{m}#{idx}'
                except Exception:
                    errs.append(f"{m} 第{i}段 seg_idx 非整数: {s.get('seg_idx')}"); t=f'{m}#?'
            for k in ['cause','action','result','summary']:
                if not str(s.get(k,'')).strip(): errs.append(f'{t} {k} 为空')
            if s.get('func_label') not in FUNC: errs.append(f"{t} func_label={s.get('func_label')}")
            if s.get('func_label_2') not in FUNC+['',None]: errs.append(f"{t} func_label_2={s.get('func_label_2')}")
            if s.get('sub_action') not in ACT: errs.append(f"{t} sub_action={s.get('sub_action')}")
            if s.get('sub_action')=='其他' and not (0<len(str(s.get('sub_action_other','')))<=3): errs.append(f'{t} 其他须带≤3字')
            if s.get('sub_wrapper') not in WRAP: errs.append(f"{t} sub_wrapper={s.get('sub_wrapper')}")
            if s.get('sub_emotion') not in EMO: errs.append(f"{t} sub_emotion={s.get('sub_emotion')}")
            if s.get('sub_realplay') not in REAL: errs.append(f"{t} sub_realplay={s.get('sub_realplay')}（五档：{'/'.join(REAL)}）")
            if s.get('conflict_feedback') not in CF: errs.append(f"{t} conflict_feedback={s.get('conflict_feedback')}")
            if s.get('result_basis') not in BASIS: errs.append(f"{t} result_basis={s.get('result_basis')}")
            if s.get('result_basis')=='待看片' and not str(s.get('result','')).startswith('待看片'): errs.append(f'{t} result_basis=待看片 时 result 须以「待看片」开头')
            if s.get('edit_op') not in ['保留','合并','拆分']: errs.append(f"{t} edit_op")
            if s.get('complete') not in ['是','否']: errs.append(f"{t} complete")
            if fol and s.get('inherit') not in INH: errs.append(f"{t} inherit={s.get('inherit')}")
            g=str(s.get('repeat_group') or '')
            try: n=int(s.get('repeat_count',1))
            except Exception: n=-1; errs.append(f'{t} repeat_count 非整数')
            if g: rg[g]+=1; rc.setdefault(g,set()).add(n)
            elif n!=1: errs.append(f'{t} 无 repeat_group 时 repeat_count 须为 1')
            try:
                a=float(s.get('start_s')); b=float(s.get('end_s'))
                if b<a: errs.append(f'{t} 结束早于开始')
                if prev_end is not None and a<prev_end-1e-6: errs.append(f'{t} 与前一段时间重叠 ({prev_end}→{a})')
                prev_end=b
            except Exception: errs.append(f'{t} 起止秒非数字')
            for j in s.get('src_caption_segs') or []: used.add(j)
        if idxs and sorted(idxs)!=list(range(1,len(segs)+1)):
            errs.append(f'{m} seg_idx 不连续或不是 1..n: {idxs}')
        for g,c in rg.items():
            if rc[g]!={c}: errs.append(f'{m} repeat_group {g} 段数 {c} 与 repeat_count {sorted(rc[g])} 不符（R2：每单元各成一段）')
            if c<2: errs.append(f'{m} repeat_group {g} 只有 1 段')
        if fol and not any(s.get('inherit')=='沿用基准' for s in segs) and it['base'].get('base_segments'): errs.append(f'{m} 同底片跟随但无「沿用基准」段')
        miss=set(x['i'] for x in it['segments'])-used
        if miss: errs.append(f'{m} 原始分段未被覆盖: {sorted(miss)}')
    return errs
if __name__=='__main__':
    e=check(sys.argv[1],sys.argv[2]); print(len(e)); print('\n'.join(e[:80]))
