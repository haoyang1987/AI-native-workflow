"""Recheck permissions on oldest periods, and verify datasets returning a round page size."""
import datetime as dt
import json
from concurrent.futures import ThreadPoolExecutor
from gateway_history import ROOT, call, gateway
from zoneinfo import ZoneInfo
from pathlib import Path

def split_job(spec):
  tag,base, start, end = spec
  values=json.loads((ROOT/(base+'.meta.json')).read_text())['argv']
  args=json.loads(values[values.index('--params')+1])
  args.pop('game_code')
  customer=args['customer_id']
  tz=ZoneInfo(gateway('gctx_'+customer)['rows'][0]['customer.time_zone'])
  local=lambda x:x.astimezone(tz).strftime('%Y-%m-%d %H:%M:%S')
  args['conditions']=[args['conditions'][0],"change_event.change_date_time >= '"+local(start)+"'","change_event.change_date_time < '"+local(end)+"'"]
  label=tag+'_'+customer+'_'+start.strftime('%m%d%H%M%S')+'_'+end.strftime('%m%d%H%M%S')
  call(label,'google_search',args)
  response=gateway(label)
  if response and response['count']>=200:
    assert (end-start).total_seconds()>1
    cut=start+(end-start)/2
    for first,last in [(start,cut),(cut,end)]:split_job((tag,base,first,last))

def main():
  d=lambda x:dt.datetime.fromisoformat(x).replace(tzinfo=dt.timezone.utc)
  jobs=[]
  for f in sorted(ROOT.glob('gvalues_*.raw')):
    for lo,hi,tag in [('2026-09-26','2026-10-26','gprior'),('2026-10-26','2026-10-27','gedge')]:
      jobs.append((tag,f.stem,d(lo),d(hi)))
    if gateway(f.stem)['count']>=200:
      for lo,hi in [('2026-10-27','2026-11-19'),('2026-11-19','2026-11-25')]:
        jobs.append(('gsplit',f.stem,d(lo),d(hi)))
  with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(split_job,jobs))
if __name__=='__main__':main()
