# 只读：adclaw-cli embedding caption，每条一次；已成功的跳过（可重跑）
import csv,json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
from common import *
os.makedirs(P('caps'),exist_ok=True)
ids=[r['material_id'] for r in csv.DictReader(open(P('materials_p2.csv')))]
def one(m):
    f=P('caps',m+'.json')
    d=jload(f)
    if d and d.get('ok'): return m,'cached'
    for i in range(3):
        p=subprocess.run(['adclaw-cli','embedding','caption','--params',json.dumps({"source":"internal","id":m,"biz_group":"KOA"}),'--json'],capture_output=True,text=True,timeout=300)
        try:
            d=json.loads(p.stdout)
        except Exception:
            d={'ok':False,'err':(p.stdout+p.stderr)[:1500]}
        if d.get('ok') or 'not found' in json.dumps(d,ensure_ascii=False).lower(): break
        time.sleep(5)
    jdump(d,f); return m,('ok' if d.get('ok') else 'fail')
with ThreadPoolExecutor(4) as ex:
    res=list(ex.map(one,ids))
from collections import Counter
log('fetch '+str(Counter(s for _,s in res)))
