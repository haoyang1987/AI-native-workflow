# 只读：DataLens 查视频 url（v_koa_creativeplus_material_caption.url）与登记表 material_type
import csv,json,subprocess,os
from common import *
os.makedirs(P('fh'),exist_ok=True)
ids=[r['material_id'] for r in csv.DictReader(open(P('materials_p2.csv')))]
def q(sql):
    p=subprocess.run(['datalens','sql',sql,'--json'],capture_output=True,text=True,timeout=600); t=p.stdout
    d=json.loads(t[t.index('{'):]); return d['rows']
U={};T={}
for k in range(0,len(ids),60):
    L=",".join("'"+i+"'" for i in ids[k:k+60])
    for r in q(f"SELECT material_id,url FROM rs_dw.ad_tech.v_koa_creativeplus_material_caption WHERE material_id IN ({L})"): U.setdefault(r['material_id'],r['url'])
    for r in q(f"SELECT material_id,material_type FROM rs_dw.ad_tech.v_koa_creativeplus_material_id WHERE data_type='material-id' AND material_id IN ({L})"): T[r['material_id']]=r['material_type']
jdump(dict(url=U,type=T),P('fh','urls.json'))
log(f'urls {len(U)} types {dict(__import__("collections").Counter(T.values()))}')
