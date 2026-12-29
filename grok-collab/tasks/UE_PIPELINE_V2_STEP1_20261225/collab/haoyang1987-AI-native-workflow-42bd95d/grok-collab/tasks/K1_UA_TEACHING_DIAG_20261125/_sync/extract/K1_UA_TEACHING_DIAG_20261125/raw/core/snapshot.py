"""从完整、双端逐格相等的源日分片生成现况和实际消耗变化；各层先核对可加数。"""
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal, getcontext
from pathlib import Path
import csv, json
from compare import B, verified

getcontext().prec=38
ROOT=B.parents[1]
ASOF=date(2026,11,24)
APPS={'koa.global.prod':'Global','koa.legion_lof02.prod':'军团'}
PERIODS={'近30天':(ASOF-timedelta(days=29),ASOF),
         '近60天':(ASOF-timedelta(days=59),ASOF),
         '前30天':(ASOF-timedelta(days=59),ASOF-timedelta(days=30))}
MEASURES=('cost','installs','r3','r7','r30')
WINDOWS=(3,7,30)
def prepare(rows):
    for r in rows:
        for k in MEASURES:
            if r[k] is None: raise ValueError(f'基础量为空：{k} {r["day"]}')
            r[k]=Decimal(r[k])
        r['day']=date.fromisoformat(r['day'])
    return rows
def decsum(rows,field):
    return sum((r[field] for r in rows),Decimal(0))
def divide(num,den):
    return num/den if den is not None and den>0 else None
def stats(rows):
    out={'cost':decsum(rows,'cost'),'installs':decsum(rows,'installs')}
    out['cpi']=divide(out['cost'],out['installs'])
    for n in WINDOWS:
        matured=[r for r in rows if r['day']<=ASOF-timedelta(days=n)]
        dates={r['day'] for r in matured}
        cost_n=decsum(matured,'cost') if matured else None
        rev=decsum(matured,'r'+str(n)) if matured else None
        out.update({f'd{n}_source_days':len(dates),f'd{n}_cost':cost_n,f'd{n}_revenue_c':rev,f'd{n}_roi':divide(rev,cost_n)})
    return out
def writecsv(path,rows,fields=None):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(rows[0]));w.writeheader();w.writerows(rows)
def isin(r,w):
    return PERIODS[w][0]<=r['day']<=PERIODS[w][1]
def classified(rows):
    sums=defaultdict(Decimal)
    for r in rows:sums[r['source_group']]+=r['cost']
    return {g for g,c in sums.items() if g and 'organic' not in g.lower() and 'untracked' not in g.lower() and c>0}
def group(rows,keys):
    out=defaultdict(list)
    for r in rows:out[tuple(r[k] for k in keys)].append(r)
    return out
def sums_by(rows,keys):
    return {k:tuple(decsum(rs,c) for c in MEASURES) for k,rs in group(rows,keys).items()}
channels=prepare(verified('channels'))
campaigns=prepare([r for sh in ('global','legion') for period in ('p1','p2') for r in verified('campaign_'+sh+'_'+period)])
control=prepare(verified('alt_control'))
core_cell=sums_by(channels,['APP_ID','day','source_group'])
campaign_cell=sums_by(campaigns,['APP_ID','day','source_group'])
assert core_cell==campaign_cell,'来源×日不闭合，停止出表'
assert sums_by(channels,['APP_ID','day'])==sums_by(control,['APP_ID','day']),'第二视图日总量不闭合'
# 穿透交叉来源、基础量与日粒度；所有核对都保留收入，即使该队列尚未成熟。
checks=[{'核对':'campaign 分片→主视图渠道日','键':'包/源安装日/渠道','格数':len(core_cell),'基础字段':','.join(MEASURES),'差异格':0},
        {'核对':'rs_dw 渠道日→fpdw 对照','键':'包/源安装日','格数':len(control),'基础字段':','.join(MEASURES),'差异格':0}]
writecsv(B/'closures.csv',checks)
idfields=['source_group','account_id','cid','fallback_name']
summary=[];by_channel=[];by_camp=[];elig=[];changes=[];class_by_period={}
for app in APPS:
    for w in PERIODS:
        ch=[r for r in channels if r['APP_ID']==app and isin(r,w)]
        keep=classified(ch);class_by_period[app,w]=keep
        pa=[r for r in ch if r['source_group'] in keep]
        paid_cost=decsum(pa,'cost')
        assert paid_cost>0
        for (source,),items in sorted(group(ch,['source_group']).items()):
            elig.append(dict(APP_ID=app,period=w,source_group=source,net_cost=decsum(items,'cost'),in_paid=source in keep))
        base={'APP_ID':app,'period':w,'start':PERIODS[w][0],'end':PERIODS[w][1]}
        for bucket,rows in [('全渠道',ch),('付费桶',pa)]:
            summary.append({**base,'bucket':bucket,**stats(rows)})
        for (source,),rows in sorted(group(pa,['source_group']).items()):
            by_channel.append({**base,'source_group':source,'paid_cost_share':divide(decsum(rows,'cost'),paid_cost),**stats(rows)})
        cm=[r for r in campaigns if r['APP_ID']==app and isin(r,w) and r['source_group'] in keep]
        for key,rows in group(cm,idfields).items():
            # ID 汇总时显示最近一个源安装日返回的名称；缺 ID 只按同账户同来源同名归集。
            last=max(rows,key=lambda r:r['day'])
            by_camp.append({**base,**dict(zip(idfields,key)),'display_name':last['display_name'],
                            'paid_cost_share':divide(decsum(rows,'cost'),paid_cost),**stats(rows)})
        assert sum(x['cost'] for x in by_camp if x['APP_ID']==app and x['period']==w)==paid_cost
    paid60=class_by_period[app,'近60天']
    base_rows=[r for r in campaigns if r['APP_ID']==app and r['source_group'] in paid60]
    for key,rows in group(base_rows,idfields).items():
        rows.sort(key=lambda r:r['day'])
        prev=[r for r in rows if isin(r,'前30天')]
        cur=[r for r in rows if isin(r,'近30天')]
        prev_stats,cur_stats=stats(prev),stats(cur)
        cost1,cost2=prev_stats['cost'],cur_stats['cost']
        if max(cost1,cost2)<=0:continue
        active=[r['day'] for r in rows if r['cost']>0]
        kind=('后30天首见正花费' if cost1<=0<cost2 else '后30天无净花费' if cost2<=0<cost1 else '两期均有花费，上升' if cost2>cost1 else '两期均有花费，下降' if cost1>cost2 else '两期持平')
        c={'APP_ID':app,**dict(zip(idfields,key)),'display_name':rows[-1]['display_name'],'observed_change':kind,
           'first_positive_in_60d':min(active),'last_positive_in_60d':max(active),'positive_days':len(set(active)),
           'prior_cost':cost1,'recent_cost':cost2,'cost_difference':cost2-cost1}
        for label,ss in [('prior',prev_stats),('recent',cur_stats)]:
            c[label+'_installs']=ss['installs']
            for n in WINDOWS:
                for suffix in ('source_days','cost','revenue_c','roi'):c[f'{label}_d{n}_{suffix}']=ss[f'd{n}_{suffix}']
        # 对有新见日期的对象，取首个正花费日起7个安装日；每一窗口的成熟掩码独立。
        if kind=='后30天首见正花费':
            start=min(active);end=min(start+timedelta(days=6),ASOF)
            firstweek=stats([r for r in rows if start<=r['day']<=end])
            c.update(first7_start=start,first7_end=end,first7_cost=firstweek['cost'],first7_installs=firstweek['installs'],
                     first7_d7_mature_days=firstweek['d7_source_days'],first7_d7_cost=firstweek['d7_cost'],
                     first7_d7_revenue_c=firstweek['d7_revenue_c'],first7_d7_roi=firstweek['d7_roi'])
        changes.append(c)
for rows,path in [(summary,ROOT/'package_snapshot.csv'),(by_channel,ROOT/'channel_snapshot.csv'),(by_camp,ROOT/'campaign_snapshot.csv'),(elig,B/'paid_membership.csv')]:
    writecsv(path,rows)
changes.sort(key=lambda x:(x['APP_ID'],-abs(x['cost_difference'])))
writecsv(ROOT/'campaign_changes.csv',changes,list(dict.fromkeys(k for r in changes for k in r)))
def pct(x):
    return '—' if x is None else f'{x:.2%}'
def money(x):
    return '—' if x is None else f'{x:,.2f}'
def whole(x):
    return '—' if x is None else f'{x:,.0f}'
def fmt(x):return str(x or '未标记').replace('|','\\|').replace('\n',' ')
def cname(s):return s.replace(' Install Source','').replace(' SourceGroup','').replace(' Sourcegroup','')
def table(header,rows):
    return '\n'.join(['| '+' | '.join(header)+' |','|'+'|'.join(['---']*len(header))+'|']+['| '+' | '.join(map(str,r))+' |' for r in rows])
summary_text=['# 付费渠道与 campaign 结构',
              '统计截止为 2026-11-24 UTC。金额按源金额（USD），ROI 使用校准累计收入。近30天为 10-26 至 11-24，近60天为 09-26 至 11-24。D3、D7 仅作早期观察。下表百分比均先分别加总收入和同一批安装日的成本，再相除。空白或「—」表示该窗无合格分母。',
              '## 按包观察到的经营规模与效果',
              table(['包','经营窗','口径','花费','校准安装','CPI','D3 ROI¹','D7 ROI¹','D30 ROI'],[[APPS[r['APP_ID']],r['period'],r['bucket'],money(r['cost']),whole(r['installs']),money(r['cpi']),pct(r['d3_roi']),pct(r['d7_roi']),pct(r['d30_roi'])] for r in summary if r['period']!='前30天']),
              '¹ 同一经营窗内再做成熟掩码。近30天分别有27、23、0个日历日成熟到D3、D7、D30。近60天分别为57、53、30个日历日。各层实际有记录的成熟天数、成本、收入见 CSV。全渠道 CPI 分母含零成本来源安装；投放比较使用付费桶。']
bridge=[]
for app in APPS:
    recent=[r for r in channels if r['APP_ID']==app and isin(r,'近60天')]
    keep=class_by_period[app,'近60天']
    mature=[r for r in recent if r['day']<=ASOF-timedelta(days=30)]
    buckets={'付费桶':[],'Organic':[],'Untracked':[],'其余零成本来源':[]}
    for r in mature:
        sg=r['source_group']
        bucket='付费桶' if sg in keep else 'Organic' if 'organic' in str(sg).lower() else 'Untracked' if 'untracked' in str(sg).lower() else '其余零成本来源'
        buckets[bucket].append(r)
    for k,rows in buckets.items():
        bridge.append({'APP_ID':app,'bucket':k,'cost':decsum(rows,'cost'),'installs':decsum(rows,'installs'),'D30_revenue_c':decsum(rows,'r30')})
writecsv(B/'all_paid_bridge.csv',bridge)
summary_text.extend(['## 全渠道与付费桶的 D30 收入差额','观察到 09-26 至 10-25 成熟队列的全渠道与付费桶成本相同。下列收入分量支持核对两套 ROI 的差额。来源归因收入不能单独用来判断广告带来的增量。',table(['包','归因来源','D30 成熟花费','校准安装','D30 校准收入'],[[APPS[r['APP_ID']],r['bucket'],money(r['cost']),whole(r['installs']),money(r['D30_revenue_c'])] for r in bridge])])
change_text=['# Campaign 实际消耗与随后队列表现','比较相邻两个等长的30天（09-26～10-25、10-26～11-24），限定包内近60天付费来源。按来源、账户、campaign ID 归集，缺 ID 时保留原名。首见及末见仅指该观察窗内的正花费，窗口内零净额、无行或改名等情况不能定位人工操作。']
for app,label in APPS.items():
    summary_text+=['## '+label,'观察到以下来源在对应窗口有净花费。占比的分母是该包该窗全部付费来源的净花费。']
    display=sorted([r for r in by_channel if r['APP_ID']==app and r['period']!='前30天'],key=lambda r:(0 if r['period']=='近30天' else 1,-r['cost']))
    summary_text.append(table(['窗','渠道','花费','占付费桶','安装','CPI','D7 ROI¹','D30 ROI'],[[r['period'],cname(r['source_group']),money(r['cost']),pct(r['paid_cost_share']),whole(r['installs']),money(r['cpi']),pct(r['d7_roi']),pct(r['d30_roi'])] for r in display]))
    top=sorted([r for r in by_camp if r['APP_ID']==app and r['period']=='近30天'],key=lambda r:-r['cost'])[:5]
    summary_text+=['观察到近30天花费最高的五个 campaign 合计占付费花费 '+pct(sum(r['paid_cost_share'] for r in top))+'。',table(['渠道','Campaign','花费','占付费桶','安装','D7 ROI¹'],[[cname(r['source_group']),fmt(r['display_name']),money(r['cost']),pct(r['paid_cost_share']),whole(r['installs']),pct(r['d7_roi'])] for r in top])]
    subset=[r for r in changes if r['APP_ID']==app]
    pick=[]
    for kind in ('后30天首见正花费','后30天无净花费','两期均有花费，上升','两期均有花费，下降'):
        valid=[r for r in subset if r['observed_change']==kind and (r['cid'] or str(r['fallback_name'] or '').strip() not in ('','--','-'))]
        if valid:pick.append(valid[0])
    change_text+=['## '+label,'观察到以下有名称或 ID 的对象在各类变化中花费差额最大。D7 只作早期观察。',table(['相邻30天观察','Campaign','前期花费','后期花费','差额','前期 D7 ROI','后期 D7 ROI','窗内正花费首日／末日'],[[r['observed_change'],fmt(r['display_name']),money(r['prior_cost']),money(r['recent_cost']),money(r['cost_difference']),pct(r['prior_d7_roi']),pct(r['recent_d7_roi']),str(r['first_positive_in_60d'])+'／'+str(r['last_positive_in_60d'])] for r in pick])]
    first=next((r for r in pick if r['observed_change']=='后30天首见正花费'),None)
    if first:
        change_text.append('观察到 '+fmt(first['display_name'])+' 自首见花费日起首个7日历日区间（'+str(first['first7_start'])+'～'+str(first['first7_end'])+'）花费 '+money(first['first7_cost'])+'，校准安装 '+whole(first['first7_installs'])+'，其中有记录且已成熟到 D7 的安装日 '+str(first['first7_d7_mature_days'])+' 天，D7 ROI '+pct(first['first7_d7_roi'])+'。')
change_text+=['尚不能判断支出变化是否来自主动加减预算、调价或暂停。平台操作记录及可见范围见 [campaign 与素材变更](change_history.md)、[出价历史](bid_history.md) 和 [预算历史](budget_history.md)。后30天 D30 成熟安装日为0，调整后的长线回收尚不能判断。','全部对象、首末正花费日、等长两期和首见后7天的成熟分子分母见 [campaign 变化明细](campaign_changes.csv)。理论清单 1、2、5、7、10、13、16、17。']
summary_text+=['## 可复算明细','[包与桶](package_snapshot.csv)、[付费渠道](channel_snapshot.csv) 和 [campaign 全量](campaign_snapshot.csv) 均保留可加分子分母。主要素材的可识别覆盖及效果见 [素材快照](creative_snapshot.md)。两套 D30 × 同队列 D360/D30 见 [回本展望](outlook.md)。','付费成员见 [逐窗渠道清单](raw/core/paid_membership.csv)。渠道内零成本归因行及冲减保留。归因字段 attr_window 的源值分布见 raw/core/results/attribute_window.adclaw.raw；两个包均有多个取值。沿用视图原归因，未从该枚举推断点击与展示回溯参数。理论清单 1、2、5、7、9、13、16、17。']
(ROOT/'structure.md').write_text('\n\n'.join(summary_text)+'\n')
(ROOT/'campaign_observations.md').write_text('\n\n'.join(change_text)+'\n')
print('闭合',checks,'表行',len(summary),len(by_channel),len(by_camp),len(changes))
