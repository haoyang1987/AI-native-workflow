"""只对本次已审阅、完整的本地六项证据生成 SHA 索引与 EXIT。"""
import csv, datetime, hashlib, json, os, re
from pathlib import Path

base=Path(__file__).resolve().parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(rel):
    with (base/rel).open(newline='') as f:return list(csv.DictReader(f))
def timestamp(value):return datetime.datetime.fromisoformat(value).timestamp()
head=json.loads((base/'HEADER.json').read_text())
assert os.environ.get('CODEX_THREAD_ID')==head['session_id']
start=timestamp(head['header_ok_time'])
assert start<datetime.datetime.now().timestamp()<timestamp(head['deadline_time'])
evidence_groups=[
 ('01 交叉校对日志','crosscheck_log.md'),('01 经营逐查询','raw/core/crosscheck.csv'),
 ('01 回本逐查询','raw/outlook/crosscheck.csv'),('01 素材逐查询','raw/creative/crosscheck.csv'),
 ('01 历史逐查询','raw/history/crosscheck.csv'),
 ('02 渠道及campaign结构','structure.md'),('02 主要素材及覆盖','creative_snapshot.md'),
 ('02 两包两套回本展望','outlook.md'),('03 出价操作历史与效果','bid_history.md'),
 ('04 预算操作历史与效果','budget_history.md'),('05 campaign与素材调整历史','change_history.md'),
 ('05 campaign消耗与随后队列','campaign_observations.md'),('05 素材报表状态与随后队列','creative_google_states.csv'),
 ('06 样本与成熟限制','maturity.md'),('冻结范围及本次统计截止','SCOPE.md'),('状态与理论自查','STATUS.md'),
 ('机器、会话与模型 HEADER 核验','raw/core/environment.json'),('原始证据、过程与明细哈希索引','raw/evidence_sha256.csv')]
other=set(['package_snapshot.csv','channel_snapshot.csv','campaign_snapshot.csv','campaign_changes.csv'])
other.update(p.name for p in base.glob('creative_*.csv'))
other.update(p.name for p in base.glob('outlook_*.csv'))
other.update(p.name for p in base.glob('*_history.csv'))
captured=set(p for _,p in evidence_groups)|other
for p in (base/'raw').rglob('*'):
    if p.is_file() and '__pycache__' not in p.parts and p.name!='.DS_Store':
        captured.add(str(p.relative_to(base)))
index='raw/evidence_sha256.csv'
captured.discard(index)
for k in ['01','02','03','04','05','06']:assert any(t.startswith(k) for t,p in evidence_groups)
assert len(rows('creative_google_states.csv'))==525 and len(rows('campaign_changes.csv'))==106
for path in ['core','outlook','creative','history']:
    assert rows('raw/'+path+'/crosscheck.csv')
for f in captured:
    p=base/f
    assert p.is_file() and p.stat().st_mtime>start,(f,'非本会话产出或不存在')
    if p.suffix=='.md' and not f.startswith('raw/core/scope_frozen_input'):
        for link in re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)',p.read_text()):
            if link.startswith(('#','https://','http://','mailto:')):continue
            link=link.split('#')[0].strip('<>')
            assert (p.parent/link).exists(),(f,link)
with (base/index).open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['path','bytes','sha256'])
    for rel in sorted(captured):
        p=base/rel;w.writerow([rel,p.stat().st_size,sha(p)])
ev=[{'check':k,'path':p,'sha256':sha(base/p)} for k,p in evidence_groups]
for x in ev:assert (base/x['path']).stat().st_mtime>start
out={'result':'PASS','session':head['session_id'],'stage':'s1_readonly_pull','evidence':ev}
target=base/'EXIT_s1.json'
tmp=base/'.EXIT_s1.pending'
tmp.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
tmp.replace(target)
assert target.stat().st_mtime>start
for e in json.loads(target.read_text())['evidence']:assert sha(base/e['path'])==e['sha256']
print('EXIT PASS',len(ev),'项证据；索引收录',len(captured),'份文件')
