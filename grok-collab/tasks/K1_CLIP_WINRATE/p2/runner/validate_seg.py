import json,sys
from common import *
def check(bfile,ofile):
    ins=jload(bfile,[]); out=jload(ofile)
    errs=[]
    if not isinstance(out,list): return ['输出不是 JSON 数组或无法解析']
    got={o.get('material_id'):o for o in out if isinstance(o,dict)}
    for it in ins:
        m=it['material_id']; o=got.get(m)
        if not o: errs.append(f'{m} 缺失'); continue
        segs=o.get('segments') or []
        if not segs: errs.append(f'{m} 无片段'); continue
        used=set()
        for s in segs:
            t=f"{m}#{s.get('seg_idx')}"
            for k in ['cause','action','result','summary']:
                if not str(s.get(k,'')).strip(): errs.append(f'{t} {k} 为空')
            if s.get('func_label') not in FUNC: errs.append(f"{t} func_label={s.get('func_label')}")
            if s.get('func_label_2') not in FUNC+['',None]: errs.append(f"{t} func_label_2={s.get('func_label_2')}")
            if s.get('sub_action') not in ACT: errs.append(f"{t} sub_action={s.get('sub_action')}")
            if s.get('sub_action')=='其他' and not (0<len(str(s.get('sub_action_other','')))<=3): errs.append(f'{t} 其他须带≤3字')
            if s.get('sub_wrapper') not in WRAP: errs.append(f"{t} sub_wrapper={s.get('sub_wrapper')}")
            if s.get('sub_emotion') not in EMO: errs.append(f"{t} sub_emotion={s.get('sub_emotion')}")
            if s.get('sub_realplay') not in REAL: errs.append(f"{t} sub_realplay={s.get('sub_realplay')}")
            if s.get('conflict_feedback') not in CF: errs.append(f"{t} conflict_feedback={s.get('conflict_feedback')}")
            if s.get('edit_op') not in ['保留','合并','拆分']: errs.append(f"{t} edit_op")
            if s.get('complete') not in ['是','否']: errs.append(f"{t} complete")
            try: float(s.get('start_s')); float(s.get('end_s'))
            except Exception: errs.append(f'{t} 起止秒非数字')
            for i in s.get('src_caption_segs') or []: used.add(i)
        miss=set(x['i'] for x in it['segments'])-used
        if miss: errs.append(f'{m} 原始分段未被覆盖: {sorted(miss)}')
    return errs
if __name__=='__main__':
    e=check(sys.argv[1],sys.argv[2]); print(len(e)); print('\n'.join(e[:80]))
