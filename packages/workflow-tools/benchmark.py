#!/usr/bin/env python3
"""Time the real CLI from first submit to its durable terminal receipt."""
import argparse
import json
from pathlib import Path
import sqlite3
import subprocess
import time


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--contract',type=Path,required=True)
    p.add_argument('--key',required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    if a.out.exists():
        raise SystemExit('Use a fresh evidence path')
    start=time.monotonic()
    ctl=str(Path.home()/'.local/bin/factoryctl')
    def call(*args):
        proc=subprocess.run([ctl,*map(str,args)],capture_output=True,text=True)
        payload=json.loads(proc.stdout)
        if proc.returncode and not (args[0] in ('status','submit') and payload.get('job_id') and payload.get('status') in ('failed_preflight','failed_verify','cancelled')):
            raise RuntimeError(f'{args[0]} returned {proc.returncode}: {payload}')
        return payload
    submit=call('submit','--contract',a.contract,'--key',a.key)
    accepted=time.monotonic()
    job=submit['job_id']
    while True:
        status=call('status',job)
        if status['status'] not in ['queued','running','verifying','aesthetic_review']:
            break
        time.sleep(.3)
    end=time.monotonic()
    artifacts=call('artifacts',job) if status['status']=='ready_for_review' else None
    home=Path.home()/'.local/share/ainw-factory'
    db=sqlite3.connect(f'file:{home}/factoryctl.sqlite?mode=ro',uri=True)
    events=db.execute('select time,event,detail from events where job=? order by rowid',(job,)).fetchall()
    evidence=dict(job_id=job,key=a.key,status=status,submit_ms=round((accepted-start)*1000,2),
        wall_s=round(end-start,3),replay=submit.get('replay'),events=events,artifacts=artifacts)
    a.out.write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:evidence[k] for k in ['job_id','status','wall_s','replay']}))
    return int(status['status']!='ready_for_review')


if __name__=='__main__':
    raise SystemExit(main())
