"""拉取本轮 K1 指标及源安装日的业务定义，只保留 koa/all 范围的查询。"""
from pathlib import Path
import datetime, json, subprocess, sys
root=Path(__file__).resolve().parent
name=sys.argv[1] if len(sys.argv)>1 else 'semantic'
term=sys.argv[2] if len(sys.argv)>2 else 'agg_marketing_roi_test_geo'
args=['/Users/zhaohaoyang/.local/bin/datalens','semantic',term,'--game','koa','--json']
ts=lambda:datetime.datetime.now().astimezone().isoformat(timespec='seconds')
start=ts()
p=subprocess.run(args,capture_output=True,timeout=90)
(root/('results/'+name+'.datalens.raw')).write_bytes(p.stdout)
(root/('results/'+name+'.datalens.err')).write_bytes(p.stderr)
meta=dict(start=start,end=ts(),code=p.returncode,argv=args,kind='语义元数据，无 SQL 行上限参数')
(root/('logs/'+name+'.datalens.json')).write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
