"""检查派生交付之间的金额/成熟分子分母及原始行覆盖，结果供 STATUS 引用。"""
import csv
from decimal import Decimal
from pathlib import Path
from compare import B,verified

root=B.parents[1]
def read(name):
    with (root/name).open(newline='') as f:return list(csv.DictReader(f))
def dec(x):return Decimal(x) if x!='' else None
def assert_eq(a,b):assert dec(a)==dec(b),(a,b)
pack={(r['APP_ID'],r['period'],r['bucket']):r for r in read('package_snapshot.csv')}
ch={(r['APP_ID'],r['period'],r['source_group']):r for r in read('channel_snapshot.csv')}
cv=read('creative_coverage.csv')
for r in cv:
    s=pack[r['app'],r['window'],'付费桶']
    c=ch[r['app'],r['window'],r['channel']]
    assert_eq(s['cost'],r['main_paid_cost'])
    assert_eq(c['cost'],r['main_channel_cost'])
assert len(cv)==len(ch)
out=0
for r in read('outlook_projection.csv'):
    if r['window_id'] not in ('经营近30天','经营近60天') or r['bucket'] not in ('付费桶','全渠道'):continue
    s=pack[r['app_id'],r['window_id'][2:],r['bucket']]
    for a,b in [('cost','window_cost'),('installs','window_installs'),('d30_cost','D30_mature_cost'),('d30_revenue_c','D30_revenue_c')]:
        assert_eq(s[a],r[b])
    if r['D360_est']:
        est=Decimal(r['D30_revenue_c'])/Decimal(r['D30_mature_cost'])*Decimal(r['D360_D30'])
        assert abs(est-Decimal(r['D360_est']))<Decimal('1e-25')
    out+=1
assert out==8
bridge=read('raw/core/all_paid_bridge.csv')
for app in ('koa.global.prod','koa.legion_lof02.prod'):
    s=pack[app,'近60天','全渠道']
    assert_eq(s['d30_revenue_c'],str(sum(Decimal(r['D30_revenue_c']) for r in bridge if r['APP_ID']==app)))
    assert_eq(s['d30_cost'],str(sum(Decimal(r['cost']) for r in bridge if r['APP_ID']==app)))
rows=verified('channels')
with (B/'hygiene.csv').open('w',newline='') as f:
    fields=['APP_ID','负花费合计','IS_FRAUD标识花费','IS_FRAUD标识校准安装','缺失来源日行数']
    w=csv.writer(f);w.writerow(fields)
    for app in sorted({r['APP_ID'] for r in rows}):
        subset=[r for r in rows if r['APP_ID']==app]
        w.writerow([app]+[sum(Decimal(r[k]) for r in subset) for k in ('negative_cost','flag_cost','flag_installs')]+[sum(r['source_group'] is None for r in subset)])
with (B/'deliverable_closures.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['核对','格数','差异','来源'])
    w.writerows([['素材视图所用主表渠道与付费桶分母',len(cv),0,'creative_coverage.csv / channel_snapshot.csv / package_snapshot.csv'],
                 ['回本展望包、桶及窗口的基础指标与D360乘积',out,0,'outlook_projection.csv / package_snapshot.csv'],
                 ['全渠道与付费收入差额归集',2,0,'raw/core/all_paid_bridge.csv / package_snapshot.csv']])
