from collections import Counter,defaultdict
import csv, json
from decimal import Decimal as N
from pathlib import Path
from pull import DIR,ROOT,raw
def dump(path,rows):
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)
def num(s):
    return None if s is None else N(str(s))
def add(*values):
    v=[num(x) for x in values if x is not None]
    return sum(v) if v else None
def pct(a,b):
    return (num(a)/num(b)*100).quantize(N('.000001')) if a is not None and b is not None and num(b)>0 else None
def display(a,places=2):
    return '—' if a is None else f'{num(a):,.{places}f}'
def check(n):
    m={s:json.loads((DIR/f'{n}_{s}.meta.json').read_text()) for s in ('ad','dl')}
    if not all(x['ok'] for x in m.values()):
        return dict(query=n,status='元数据两侧未返回',ad_rows='',dl_rows='',diagnosis='目录权限不足。由 DataLens 语义返回的 K1 项目表另行逐表查询。',evidence=f'raw/creative/{n}.sql')
    a=raw(n+'_ad')['data']['structuredContent'];b=raw(n+'_dl')
    assert not a['truncated'] and not a['has_more']
    assert len(a['data'])==int(a['row_count'])==int(a['total_row_count'])
    assert len(b['rows'])==int(b['rowCount'])<10000
    assert a['columns']==b['columns'] and a['data']==b['rows'],n
    return dict(query=n,status='双源一致',ad_rows=len(a['data']),dl_rows=len(b['rows']),diagnosis=f"列、行、排序及全部返回值相同。两入口同一底层对象。字段数 {len(b['columns'])}。",evidence=f'raw/creative/{n}.sql')
log=[check(p.stem) for p in sorted(DIR.glob('*.sql'))]
for p in sorted(DIR.glob('semantic_*.meta.json')):
    k=p.name.split('.')[0];d=raw(k)
    log.append(dict(query=k,status='单源',ad_rows='',dl_rows=d['row_count'],diagnosis='DataLens 语义元数据，仅用于确定视图和字段。',evidence=f'raw/creative/{k}.out'))
dump(DIR/'crosscheck.csv',log)
def rows(n):return raw(n+'_dl')['rows']
def period(r,k,w):
    if w=='近60天':return add(r[k+'_p'],r[k+'_r'])
    return num(r[k+('_p' if w=='前30天' else '_r')])
def periodkey(w):return 'p' if w=='前30天' else 'r' if w=='近30天' else '60'
windows=['前30天','近30天','近60天']
source_totals={}
unassigned={}
details=[]
for n in ['material','google']:
    for r in rows(n):
        key=r['app'],r['channel']
        if int(r['is_total'])==1: source_totals[key]=r
        elif r['asset_id']=='__无编号__':unassigned[key]=r
        else:details.append((n,r))
channel=defaultdict(dict)
for r in rows('main_denominator'):
    channel[r['app'],r['channel']][r['period']]=num(r['cost'])
paid=defaultdict(lambda:N(0))
main={}
for key,d in channel.items():
    for w,v in zip(windows,[d.get('P'),d.get('R'),add(d.get('P'),d.get('R'))]):
        if v is not None and v>0:
            main[(*key,w)]=v;paid[key[0],w]+=v
coverage=[]
for (app,ch,w),cost in sorted(main.items()):
    total=period(source_totals[app,ch],'cost',w) if (app,ch) in source_totals else None
    unknown=period(unassigned[app,ch],'cost',w) if (app,ch) in unassigned else 0
    coverage.append(dict(app=app,channel=ch,window=w,main_channel_cost=cost,main_paid_cost=paid[app,w],main_channel_pct=pct(cost,paid[app,w]),asset_view_cost=total,unassigned_cost=unknown,asset_view_minus_main=total-cost if total is not None else None,asset_vs_main_pct=pct(total,cost),diagnosis=('Google 可组合资产，花费与主表独立核对。' if ch.startswith('Google') else '素材报表独立分摊；差额按原值列示。')))
dump(ROOT/'creative_coverage.csv',coverage)
out=[]
for n,r in details:
    app,ch=r['app'],r['channel']
    for w in windows:
        main_cost=main.get((app,ch,w));v=period(r,'cost',w)
        if main_cost is None or v is None or v<=0 or int(r['rank_'+periodkey(w)])>10:continue
        total=period(source_totals[app,ch],'cost',w)
        d=dict(app=app,window=w,channel=ch,asset_id=r['asset_id'],channel_rank=r['rank_'+periodkey(w)],source=n,asset_cost=v,asset_table_channel_cost=total,within_asset_channel_pct=pct(v,total),main_paid_cost=paid[app,w],asset_cost_over_main_paid_pct_reference=pct(v,paid[app,w]),installs_c=period(r,'inst',w))
        for i in (3,7,30):
            co=period(r,f'm{i}_cost',w); rev=period(r,f'm{i}_d{i}',w)
            d.update({f'd{i}_mature_cost':co,f'd{i}_mature_revenue_c':rev,f'd{i}_roi_pct':pct(rev,co)})
        out.append(d)
out.sort(key=lambda r:(r['app'],r['window'],r['channel'],int(r['channel_rank'])))
dump(ROOT/'creative_snapshot.csv',out)
changes=[]
for n,r in details:
    app,ch=r['app'],r['channel']
    if (app,ch,'近60天') not in main:continue
    cp,cr=period(r,'cost','前30天'),period(r,'cost','近30天')
    if max(cp or 0,cr or 0)<=0:continue
    changes.append(dict(app=app,channel=ch,asset_id=r['asset_id'],prior_cost=cp,recent_cost=cr,observed_delta=(cr or N(0))-(cp or N(0)),
        prior_first_spend=r['first_spend_p'],prior_last_spend=r['last_spend_p'],prior_spend_days=r['spend_days_p'],
        recent_first_spend=r['first_spend_r'],recent_last_spend=r['last_spend_r'],recent_spend_days=r['spend_days_r'],
        recent_d7_mature_cost=r['m7_cost_r'],recent_d7_mature_revenue_c=r['m7_d7_r'],recent_d7_roi_pct=pct(r['m7_d7_r'],r['m7_cost_r']),
        status='仅本期观察到正花费' if (cp or 0)<=0 else ('仅前期观察到正花费' if (cr or 0)<=0 else '两期均观察到正花费')))
changes.sort(key=lambda r:(r['app'],-abs(r['observed_delta']),r['channel'],r['asset_id']))
dump(ROOT/'creative_changes.csv',changes)
follow=[dict(**r,d3_roi_pct=pct(r['m3_rev'],r['m3_cost']),d7_roi_pct=pct(r['m7_rev'],r['m7_cost'])) for r in rows('followup')]
dump(ROOT/'creative_followup.csv',follow)
states=[dict(**r,d7_roi_pct=pct(r['m7_rev'],r['m7_cost'])) for r in rows('google_state_history')]
dump(ROOT/'creative_google_states.csv',states)
apps=['koa.global.prod','koa.legion_lof02.prod']
names=dict(zip(apps,['Global','现行军团']))
md=['# 主要素材与随后表现','',
    '观察到两个包的近 60 天付费渠道在 campaign ROI 主表中各自只有一个 VIDEO_ID 值 `--`。以下以素材报表补充，按包、渠道、素材标识聚合。对照分母用同包经营窗的主表付费花费。〔1、4、7、16、17〕','',
    '近 30 天为 2026-10-26 至 11-24，前 30 天为 09-26 至 10-25，近 60 天覆盖两期。使用各视图的 INSTALL_DATE 按主表 UTC 安装日边界筛选，金额单位 USD。Google 的花费及转化价值沿用资产报表，尚不能判断其逐笔记账日或晚到归因与主表完全对应。D3、D7 仅作早期观察，近 30 天没有 D30 成熟安装日。〔5、6、7、13〕','',
    '## 近 30 天主要素材','',
    '表中列每包 Facebook 与 Google 各前三个有标识的素材。素材报表中部分标识为文本或组合资产。每个 ROI 仅使用同组已成熟日期的校准收入和成本。近 30 天、近 60 天和前 30 天各渠道前十见 [完整素材表](creative_snapshot.csv)。','',
    '|包|渠道|素材标识|花费|占素材表本渠道|素材花费÷主表付费总额¹|D7 ROI（早期）|',
    '|---|---|---|---:|---:|---:|---:|']
for r in out:
    if r['window']=='近30天' and r['channel'].split(' ')[0] in ('Facebook','Google') and int(r['channel_rank'])<=3:
        md.append(f"|{names[r['app']]}|{r['channel'].split(' ')[0]}|{r['asset_id']}|{display(r['asset_cost'])}|{display(r['within_asset_channel_pct'])}%|{display(r['asset_cost_over_main_paid_pct_reference'])}%|{display(r['d7_roi_pct'])}{'%' if r['d7_roi_pct'] is not None else ''}|")
md+=['','¹ 两列占比使用不同分母。一列以对应素材报表同渠道花费为分母，另一列以同包主表付费总额作参照。观察到同一渠道两个表的花费仍有下列差额，Google 资产可能组合记账，尚不能判断其精确包级素材占比、单素材增量收入或跨渠道总排名。〔1、2、7、10〕','',
    '|包|近30天主表付费总额|渠道|主表渠道花费|素材表花费|素材表减主表|无编号素材花费|',
    '|---|---:|---|---:|---:|---:|---:|']
for x in coverage:
    if x['window']=='近30天':
        md.append(f"|{names[x['app']]}|{display(x['main_paid_cost'])}|{x['channel']}|{display(x['main_channel_cost'])}|{display(x['asset_view_cost'])}|{display(x['asset_view_minus_main'])}|{display(x['unassigned_cost'])}|")
md+=['','观察到 Global 的 Incent CPE 素材表花费全部落在无编号行，其他渠道有覆盖差额。尚不能判断无编号来源中哪条素材承担花费，或据素材表补齐全包结构。[三期覆盖与分母](creative_coverage.csv)。','',
'## 结构变化与随后队列','',
'观察到下列 Facebook 素材在当前 30 天的首个正花费日，以及从该日开始 7 个自然日的安装队列表现。前期天数为前 30 天内有正花费的天数。尚不能判断首次上线时间或人工加量动作。〔5、6、10、13〕','',
'|包|素材标识|前期花费天数|本期首见|随后7日观察花费|达到D7的安装日|对应成熟花费|D7校准收入|D7 ROI（早期）|',
'|---|---|---:|---|---:|---:|---:|---:|---:|']
for r in follow:
    if r['asset_id']=='KOA_16327D05' and r['app']==apps[0]:continue
    md.append(f"|{names[r['app']]}|{r['asset_id']}|{r['prior_spend_days']}|{r['reported_first_recent']}|{display(r['cost'])}|{r['m7_days']}|{display(r['m7_cost'])}|{display(r['m7_rev'])}|{display(r['d7_roi_pct'])}%|")
md+=['','[前后两期花费、首末日与早期效果](creative_changes.csv) · [首见后七天收入、花费与观察天数](creative_followup.csv)。变化表纳入任一期或合计花费居该渠道前十者，缺值表示该素材在该期未返回数值。首次或末次花费日只能描述该窗内的观察。','',
'## Google 素材报表状态','',
'观察到同一广告账户、campaign、广告组、素材标识、资产值/类型/位置连续两个日期各自状态唯一且发生变化。下表为全量相邻日状态对，数字是状态变化条数，同一素材可以反复出现。变化日期以安装日报表标记，尚不能判断操作人、实际操作时点或状态调整的因果效果。〔1、2、10、16〕','',
'|包|ENABLED → DELETED|DELETED → ENABLED|合计|','|---|---:|---:|---:|']
cnt=Counter((r['app'],r['last_state'],r['state']) for r in states)
for app in apps:
    de=cnt[app,'ENABLED','DELETED'];en=cnt[app,'DELETED','ENABLED']
    md.append(f'|{names[app]}|{de}|{en}|{de+en}|')
md+=['','[逐条状态前后、日期及随后 7 个安装日表现](creative_google_states.csv)。随后窗口从新状态日期起算，受 11-24 截止、该资产有记录的天数及 D7 成熟掩码约束；相邻变化可能共用安装日，尚不能判断单次变化的独立收益。','',
'近 30 天 Facebook 素材与主表渠道的花费差额为 Global +0.0022 USD、军团 +0.0123 USD；Google 专表两包差额分别为 +10,406.0159 USD、+9,154.2104 USD。晚到回传、资产分摊各自占差额多少，尚不能判断。','',
'通用素材表采用 MATERIAL_ID、NEW_INSTALLS_C 和 Dn_REVENUE_C，Google 专表采用 METIRIAL_ID、INSTALLS_C、CONVERSION_VALUE_DAY_n_C。均先按安装日期与标识汇总所有相关记录，再计算 ROI。移动素材表筛 iOS/Android，主表按 IS_PC 剔除 PC。诊断与原始查询见 [素材双源校对](raw/creative/crosscheck.csv)。']
(ROOT/'creative_snapshot.md').write_text('\n'.join(md)+'\n')
