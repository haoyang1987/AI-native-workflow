"""对比列、所有返回行与两端截断标识；只向下游提供完整一致的数据。"""
import collections, csv, hashlib, json, pathlib, sys
from decimal import Decimal, InvalidOperation
B=pathlib.Path(__file__).resolve().parent
COLS=['query','status','ad_rows','dl_rows','columns','ad_more','ad_truncated','dl_limit','diagnosis','sql','ad_raw','dl_raw']
def fetch(name,src):
    prefix=B/'results'/(name+'.'+src+'.raw')
    blob=prefix.read_text()
    if '{' not in blob:
        err=(B/'results'/(name+'.'+src+'.err')).read_text().strip()
        raise ValueError(err or '接口无 JSON 响应')
    payload=json.loads(blob[blob.index('{'):],parse_float=Decimal)
    if src=='adclaw':
        d=payload.get('data',{}).get('structuredContent',{})
        if not payload.get('ok') or not d.get('success') or payload.get('data',{}).get('isError'):
            raise ValueError(d.get('message',payload.get('error','接口调用失败')))
        n=len(d['data'])
        partial=d['truncated'] or d['has_more'] or n!=d['row_count'] or n!=d['total_row_count']
        return d['columns'],d['data'],partial,d['has_more'],d['truncated']
    if not isinstance(payload.get('rows'),list):
        raise ValueError('DataLens 无结果行')
    n=len(payload['rows'])
    cap=10000
    partial=n!=payload.get('rowCount') or n>=cap or bool(payload.get('has_more') or payload.get('hasMore') or payload.get('truncated'))
    return payload['columns'],payload['rows'],partial,None,None
def norm(value):
    if isinstance(value,(Decimal,float,int)):
        return Decimal(str(value))
    if isinstance(value,str):
        return value
    return value
def key_tuple(row,cols):
    return tuple(norm(row[k]) for k in cols)
def compare(name):
    valid={};issues=[]
    for src in ('adclaw','datalens'):
        try:
            obj=fetch(name,src)
            if obj[2]:issues.append(src+' 返回不完整')
            else:valid[src]=obj
        except (KeyError,ValueError) as e:
            issues.append(src+' '+str(e).splitlines()[0][:165])
    a=valid.get('adclaw'); d=valid.get('datalens')
    status='双源一致' if len(valid)==2 else '单源' if len(valid)==1 else '双源均无返回'
    if a and d:
        ca,cd=a[0],d[0]
        use=[k for k in ca if name!='source_clock' or k!='session_instant']
        if name=='source_clock':issues.append('分别执行，比较会话时区及日期；瞬时时间保留各自原值')
        if ca!=cd or collections.Counter(key_tuple(row,use) for row in a[1])!=collections.Counter(key_tuple(row,use) for row in d[1]):
            status='冲突'
            issues.append('列或字段值集合不一致，隔离待排查')
    sql='raw/core/sql/'+name+'.sql'
    ar='raw/core/results/'+name+'.adclaw.raw'
    dr='raw/core/results/'+name+'.datalens.raw'
    return [name,status,len(a[1]) if a else '',len(d[1]) if d else '',len((a or d)[0]) if a or d else '',a[3] if a else '',a[4] if a else '',10000,'；'.join(issues) if issues else '列、行重数及逐字段相等',sql,ar,dr]
def verified(name):
    rec=compare(name)
    if rec[1]!='双源一致':raise ValueError(rec[:9])
    return fetch(name,'adclaw')[1]
if __name__=='__main__':
    names=[p.stem for p in sorted((B/'sql').glob('*.sql')) if (B/'results'/(p.stem+'.adclaw.raw')).exists() and (B/'results'/(p.stem+'.datalens.raw')).exists()]
    with (B/'crosscheck.csv').open('w') as f:
        w=csv.writer(f);w.writerow(COLS)
        for name in names:
            rec=compare(name);w.writerow(rec);print(*rec[:5])
