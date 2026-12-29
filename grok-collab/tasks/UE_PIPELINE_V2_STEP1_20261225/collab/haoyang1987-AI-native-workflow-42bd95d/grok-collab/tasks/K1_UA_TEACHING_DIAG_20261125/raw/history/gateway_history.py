"""Find exact Google campaign bindings and query object-scoped activity only."""
import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path
from pull import A, ROOT, run

def load(name):
    content=(ROOT/(name+'.raw')).read_text()
    return json.loads(content[content.index('{'):])
def gateway(name):
    if not (ROOT/(name+'.raw')).stat().st_size: return None
    outer=load(name)
    if not outer.get('ok') or outer['data'].get('isError'): return None
    payload=outer['data']['content'][0]['text']
    try: return json.loads(payload)
    except ValueError: return None
def call(label,tool,args):
    run((label,[A,'query','ad-platform','call',tool,'--project','koa','--params',json.dumps(dict(game_code='koa',**args),ensure_ascii=False),'--json']))
def bindings():
    dl=load('campaign_bindings_datalens')
    ad=load('campaign_bindings_adclaw')['data']['structuredContent']
    def keyed(cols,rows):
        mapping={}
        for v in rows:
            r=dict(zip(cols,v)) if isinstance(v,list) else dict(v)
            r['cost']=Decimal(str(r['cost']))
            mapping[tuple(str(r[c]) for c in cols[:-1])]=r
        assert len(rows)==len(mapping)
        return mapping
    a=keyed(ad['columns'],ad['data']); d=keyed(dl['columns'],dl['rows'])
    assert a==d and ad['success'] and not ad['has_more'] and not ad['truncated'] and len(d)==dl['rowCount']<10000
    return list(d.values())
def main():
    mode=sys.argv[1]
    rows=bindings()
    calls=[]
    if mode=='google_bind':
        ids=sorted({r['campaign_id'] for r in rows if r['sg']=='Google Install Source' and re.fullmatch(r'\d+',r['campaign_id'])})
        for item in gateway('granted_google')['customers']:
            customer=item['customer_id']
            calls.append(('gbind_'+customer,'google_search',dict(customer_id=customer,resource='campaign',fields=['customer.id','campaign.id','campaign.name','campaign.campaign_budget'],conditions=['campaign.id IN ('+', '.join(ids)+')'],limit=len(ids)+1)))
    if mode.startswith('fb_rules'):
        by_account={}
        for row in sorted(rows,key=lambda r:-r['cost']):
            if row['sg']=='Facebook Install Source' or (row['sg']=='Test SourceGroup' and row['account_id'] in {r['account_id'] for r in rows if r['sg']=='Facebook Install Source'} and re.fullmatch(r'\d+',row['campaign_id'])):
                by_account.setdefault(row['account_id'],{})[row['campaign_id']]=row
        for acc,by_id in by_account.items():
            ids=list(by_id)
            selected=ids[:1] if mode=='fb_rules_probe' else ids[1:]
            if mode!='fb_rules_probe' and gateway('frule_'+ids[0]) is None:continue
            for cid in selected:
                calls.append(('frule_'+cid,'facebook_adrules_history_get',dict(account_id=acc,object_id=cid,hide_no_changes=True,limit=100)))
    if mode in ('google_changes','google_context','google_scalar','google_values'):
        id_app={r['campaign_id']:r['APP_ID'] for r in rows if r['sg']=='Google Install Source'}
        from datetime import datetime, timezone
        from zoneinfo import ZoneInfo
        for f in ROOT.glob('gbind_*.raw'):
            customer=f.stem.replace('gbind_','')
            blob=gateway(f.stem)
            if not blob:continue
            resources=blob.get('rows',[])
            if resources and mode=='google_context':
                calls.append(('gctx_'+customer,'google_search',dict(customer_id=customer,resource='customer',fields=['customer.id','customer.currency_code','customer.time_zone'],limit=1)))
                continue
            group={}
            for row in resources:
                cid=str(row['campaign.id']); assert cid in id_app
                group.setdefault(id_app[cid],set()).add('customers/'+customer+'/campaigns/'+cid)
            for app,ids in group.items():
                info=gateway('gctx_'+customer)['rows'][0]
                tz=ZoneInfo(info['customer.time_zone'])
                bound=lambda day: datetime.fromisoformat(day).replace(tzinfo=timezone.utc).astimezone(tz).strftime('%Y-%m-%d %H:%M:%S')
                where="change_event.campaign IN ("+', '.join("'"+x+"'" for x in sorted(ids))+")"
                fields=['change_event.resource_name','change_event.campaign','change_event.ad_group','change_event.asset','change_event.change_date_time','change_event.change_resource_name','change_event.change_resource_type','change_event.resource_change_operation']
                if mode=='google_changes':fields+=['change_event.changed_fields']
                if mode!='google_scalar':fields+=['change_event.old_resource','change_event.new_resource']
                label={'google_changes':'gchange','google_scalar':'gscalar','google_values':'gvalues'}[mode]
                calls.append((label+'_'+customer+'_'+app.split('.')[1],'google_search',dict(customer_id=customer,resource='change_event',fields=fields,conditions=[where,"change_event.change_date_time >= '"+bound('2026-10-27')+"'","change_event.change_date_time < '"+bound('2026-11-25')+"'"],limit=10000)))
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda spec:call(*spec),calls))
if __name__=='__main__':main()
