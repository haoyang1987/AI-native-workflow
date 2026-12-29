from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
import json, subprocess, sys

DIR = Path(__file__).resolve().parent
ROOT = DIR.parent.parent
AD = '/Users/zhaohaoyang/.local/bin/adclaw-cli'
DL = '/Users/zhaohaoyang/.local/bin/datalens'
def now():
    return datetime.now().astimezone().isoformat(timespec='seconds')
def execute(name, args):
    start = now()
    p = subprocess.run(args, capture_output=True, cwd=ROOT)
    (DIR / f'{name}.out').write_bytes(p.stdout)
    (DIR / f'{name}.err').write_bytes(p.stderr)
    meta = dict(start=start, finish=now(), command=args, exit_code=p.returncode)
    try:
        obj = raw(name)
        if name.endswith('_ad'):
            data = obj.get('data',{}).get('structuredContent',{})
            meta.update(ok=obj.get('ok') is True and data.get('success') is True,
                        actual=len(data.get('data',[])),reported=data.get('row_count'),has_more=data.get('has_more'),truncated=data.get('truncated'))
        elif name.endswith('_dl'):
            meta.update(ok=p.returncode==0 and isinstance(obj.get('rows'),list) and not obj.get('error'),actual=len(obj.get('rows',[])),reported=obj.get('rowCount', obj.get('row_count')),has_more=obj.get('has_more'),truncated=obj.get('truncated'))
        else:
            meta.update(ok=p.returncode==0,reported=obj.get('row_count'))
    except (KeyError,TypeError,ValueError) as ex:
        meta.update(ok=False,error=type(ex).__name__)
    (DIR / f'{name}.meta.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
    print(name, {k:v for k,v in meta.items() if k not in ('command',)},flush=True)
def raw(name):
    s = (DIR / f'{name}.out').read_text()
    return json.loads(s[s.index('{'):])
def pull(name):
    f = DIR / (name+'.sql')
    with ThreadPoolExecutor(max_workers=2) as x:
        list(x.map(lambda a: execute(*a),[(name+'_ad',[AD,'query','funplus-data','--file',str(f.relative_to(ROOT)),'--json']), (name+'_dl',[DL,'sql',f.read_text().strip(),'--max-rows','10000','--json'])]))
if __name__=='__main__':
    if sys.argv[1]=='semantic':
        execute('semantic_'+sys.argv[2],[DL,'semantic',*sys.argv[3:],'--game','koa','--max-rows','10000','--json'])
    else:
        for n in sys.argv[1:]: pull(n)
