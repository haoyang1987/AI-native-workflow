import json,sys
from common import *
def check(b,o):
    ins=jload(b,[]); out=jload(o)
    if not isinstance(out,list): return ['输出无法解析']
    got={x.get('material_id'):x for x in out if isinstance(x,dict)}
    e=[]
    for f in ins:
        for m in f['members']:
            x=got.get(m['material_id'])
            if not x: e.append(m['material_id']+' 缺失'); continue
            v=x.get('core_segment_replaced')
            if v not in ['是','否','无法判断','基准']: e.append(m['material_id']+' 取值 '+str(v))
            if v=='是' and not str(x.get('new_family_id','')).startswith(f['family_id']+'#'): e.append(m['material_id']+' new_family_id 格式')
            if not str(x.get('reason','')).strip() and v!='基准': e.append(m['material_id']+' reason 空')
    return e
if __name__=='__main__':
    e=check(sys.argv[1],sys.argv[2]); print(len(e)); print('\n'.join(e[:80]))
