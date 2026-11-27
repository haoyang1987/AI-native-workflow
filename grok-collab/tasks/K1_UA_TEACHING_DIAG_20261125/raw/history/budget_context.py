"""Bind the exact campaign budgets to the reporting currency, period, and sharing policy."""
from concurrent.futures import ThreadPoolExecutor
import sys
from gateway_history import ROOT,gateway,call
jobs=[]
for f in ROOT.glob('gbind_*.raw'):
    g=gateway(f.stem)
    if not g or not g['count']:continue
    customer=g['customer_id']
    ids=[str(r['campaign.campaign_budget']).rsplit('/',1)[1] for r in g['rows']]
    campaigns=[str(r['campaign.id']) for r in g['rows']]
    jobs.append(('gbudget_'+customer,'google_search',dict(customer_id=customer,resource='campaign_budget',fields=['campaign_budget.id','campaign_budget.explicitly_shared','campaign_budget.reference_count','campaign_budget.period','campaign_budget.amount_micros'],conditions=['campaign_budget.id IN ('+', '.join(ids)+')'],limit=100)))
    jobs.append(('gstatus_'+customer,'google_search',dict(customer_id=customer,resource='campaign',fields=['campaign.id','campaign.name','campaign.status','campaign.start_date','campaign.campaign_budget'],conditions=['campaign.id IN ('+', '.join(campaigns)+')'],limit=100)))
if sys.argv[1:] == ['status']:
    jobs=[(label.replace('gstatus_','gstatus_ok_'),tool,{**args,'fields':[x for x in args['fields'] if x!='campaign.start_date']}) for label,tool,args in jobs if label.startswith('gstatus_')]
with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(lambda x:call(*x),jobs))
