"""Re-run one read-only query from this working directory; preserve both receipts."""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parent
A = '/Users/zhaohaoyang/.local/bin/adclaw-cli'
D = '/Users/zhaohaoyang/.local/bin/datalens'

def now():
    return dt.datetime.now().astimezone().isoformat(timespec='seconds')

def run(spec):
    label, cmd = spec
    start = now()
    p = subprocess.run(cmd, capture_output=True, env={**os.environ, 'NO_COLOR':'1'}, timeout=150)
    (ROOT/(label+'.raw')).write_bytes(p.stdout)
    (ROOT/(label+'.err')).write_bytes(p.stderr)
    meta = {'argv':cmd, 'start':start, 'end':now(), 'returncode':p.returncode}
    try:
        out = p.stdout.decode()
        j = json.loads(out[out.index('{'):])
        if 'structuredContent' in (j.get('data') or {}):
            v = j['data']['structuredContent']
            meta.update(ok=j.get('ok'),success=v.get('success'), rows=len(v.get('data',[])), row_count=v.get('row_count'), truncated=v.get('truncated'), has_more=v.get('has_more'))
        elif 'rows' in j:
            meta.update(rows=len(j['rows']), **{k:j[k] for k in ('truncated','has_more','row_count','rowCount','rowCountTotal','totalRows','total_rows','error') if k in j})
        elif 'ok' in j:
            meta['ok'] = j['ok']
        print(label, {k:v for k,v in meta.items() if k!='argv'}, 'keys', list(j))
    except (ValueError, TypeError, KeyError) as e:
        print(label,'response shape', str(e),p.returncode)
    (ROOT/(label+'.meta.json')).write_text(json.dumps(meta, ensure_ascii=False, indent=2)+'\n')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('kind',choices=['sql','gateway','semantic','catalog','call'])
    ap.add_argument('name')
    ap.add_argument('extra',nargs='*')
    args=ap.parse_args()
    if args.kind=='sql':
        file=ROOT/'sql'/(args.name+'.sql')
        commands=[(args.name+'_adclaw', [A, 'query', 'funplus-data', '--file', str(file),'--json']), (args.name+'_datalens', [D, 'sql', file.read_text(),'--max-rows','10000','--json'])]
    elif args.kind=='gateway':
        commands=[(args.name, [A,'query','ad-platform','tools','--project','koa','--json'])]
    elif args.kind=='catalog':
        commands=[(args.name,[A,'sql2api','catalog',*args.extra,'--json'])]
    elif args.kind=='call':
        tool,payload=args.extra
        commands=[(args.name,[A,'query','ad-platform','call',tool,'--project','koa','--params',payload,'--json'])]
    else:
        commands=[(args.name,[D,'semantic',*args.extra,'--game','koa','--max-rows','10000','--json'])]
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(run,commands))
if __name__=='__main__':
    main()
