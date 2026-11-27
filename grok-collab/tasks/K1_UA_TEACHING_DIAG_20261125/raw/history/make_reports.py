"""Generate the event ledger and UA notes from this pull's validated source responses."""
import csv
import json
import datetime as dt
from collections import Counter, defaultdict
from decimal import Decimal as Dec
from pathlib import Path
from zoneinfo import ZoneInfo
from gateway_history import ROOT, load, gateway, bindings
PKGS=['koa.global.prod','koa.legion_lof02.prod']
ASOF=dt.date(2026,11,24)
DAY=dt.timedelta(days=1)
CN=ZoneInfo('Asia/Shanghai')
OUT=ROOT.parent.parent
def write_csv(name,rows,fields=None,folder=ROOT):
    cols=fields if fields is not None else list(rows[0])
    with (folder/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)

def checked(name):
    dl=load(name+'_datalens')
    ad=load(name+'_adclaw')
    s=ad['data']['structuredContent']
    assert ad['ok'] and s['success'] and not s['has_more'] and not s['truncated']
    assert len(dl['rows'])==dl['rowCount']==s['row_count']==len(s['data'])<10000
    assert dl['columns']==s['columns'] and dl['rows']==s['data']
    return dl['rows']

def changes(a,b,base=''):
    if isinstance(a,dict) or isinstance(b,dict):
        a=a or {};b=b or {}
        assert isinstance(a,dict) and isinstance(b,dict)
        return [z for k in sorted(set(a)|set(b)) for z in changes(a.get(k),b.get(k),(base+'.'+k).strip('.'))]
    return [] if a==b else [(base,a,b)]

def dec(v):return Dec(str(v)) if v is not None else None
def percent(n,d):
    return str((Dec(100)*n/d).quantize(Dec('.0001'))) if d and n is not None else ''
def nice(v):
    return '—' if v=='' or v is None else f'{Dec(v):,.2f}'
def pct(v):return '—' if v=='' or v is None else f'{Dec(v):.2f}%'
def get_events():
    out=[]
    for f in sorted(ROOT.glob('gvalues_*.raw')):
        c=f.stem.split('_')[1]
        ctx=gateway('gctx_'+c)['rows'][0]
        rr=gateway(f.stem)['rows']
        scalar=gateway('gscalar_'+c+'_global')['rows']
        scalar_names={r['change_event.resource_name'] for r in scalar}
        get_names=lambda rows:{r['change_event.resource_name'] for r in rows}
        assert get_names(rr)==scalar_names and len(rr)==len(scalar_names)
        if len(rr)>=200:
            sliced=[r for part in sorted(ROOT.glob('gsplit_'+c+'_*.raw')) for r in gateway(part.stem)['rows']]
            assert len(sliced)==len(rr) and {r['change_event.resource_name']:r for r in rr}=={r['change_event.resource_name']:r for r in sliced}
            rr=sliced
        for r in rr:
            get=lambda name:r['change_event.'+name]
            when=dt.datetime.strptime(get('change_date_time'),'%Y-%m-%d %H:%M:%S.%f').replace(tzinfo=ZoneInfo(ctx['customer.time_zone']))
            when_utc=when.astimezone(dt.timezone.utc)
            assert dt.date(2026,10,27)<=when_utc.date()<=ASOF
            vals=changes(get('old_resource'),get('new_resource'))
            kind=get('change_resource_type')
            op=get('resource_change_operation')
            flat={k:(a,b) for k,a,b in vals}
            category='其他结构'
            if kind=='CAMPAIGN_BUDGET':category='预算'
            elif any(k.endswith('target_roas.target_roas') or k.endswith('target_cpa_micros') or k.endswith('cpc_bid_micros') for k in flat) and op=='UPDATE':category='出价'
            elif kind=='CAMPAIGN':category='Campaign'
            elif kind=='AD_GROUP':category='广告组'
            elif kind in ('AD','AD_GROUP_AD','AD_GROUP_ASSET','CAMPAIGN_ASSET'):category='素材或广告'
            elif kind.endswith('CRITERION'):category='定向'
            oids=get('change_resource_name').split('/')[-1]
            rawfields=[]
            for k,a,b in vals:
                # The original typed values remain in .raw, including large arrays.
                if isinstance(a,list) or isinstance(b,list):rawfields.append(k+' [变更前/后条数 '+str(len(a or []))+'/'+str(len(b or []))+']')
                else:rawfields.append(k)
            before=after=unit=''
            if category=='预算' and 'campaign_budget.amount_micros' in flat:
                a,b=flat['campaign_budget.amount_micros']; before=dec(a)/1000000 if a is not None else ''; after=dec(b)/1000000 if b is not None else '';unit=ctx['customer.currency_code']+'/日'
            if category=='出价':
                assert 'campaign.target_roas.target_roas' in flat
                a,b=flat['campaign.target_roas.target_roas'];before=100*dec(a);after=100*dec(b);unit='目标ROAS %'
            if op=='UPDATE' and len(flat)==1:
                k=next(iter(flat))
                if k in ('campaign.status','ad_group.status','ad_group_ad.status'):
                    before,after=flat[k];unit='状态枚举'
            out.append(dict(app=PKGS[0],campaign_id=get('campaign').split('/')[-1],event_id=get('resource_name'),customer=c,event_time_shanghai=when.astimezone(CN).isoformat(timespec='microseconds'),event_time_utc=when_utc.isoformat(timespec='microseconds'),install_date_utc=when_utc.date().isoformat(),category=category,resource_type=kind,resource_id=oids,operation=op,old_value=before,new_value=after,unit=unit,fields=' | '.join(rawfields),source='AdClaw单源',raw_file='raw/history/'+f.name))
    return sorted(out,key=lambda x:(x['event_time_utc'],x['event_id']))

def follow(events):
    daily=checked('event_follow_daily')
    bykey=defaultdict(list)
    for r in daily:bykey[(r['APP_ID'],r['campaign_id'])].append(r)
    def roll(app,obj,first,last):
        last=min(last,ASOF)
        selected=[r for r in bykey[(app,obj)] if first<=dt.date.fromisoformat(r['INSTALL_DATE'])<=last]
        def total(col,subset):
            vals=[dec(r[col]) for r in subset if r[col] is not None]
            return sum(vals,Dec(0)) if vals else None
        data=dict(first=first,last=last if last>=first else '',elapsed_days=max(0,(last-first).days+1),rows=len(selected),cost=total('cost',selected),installs=total('installs_c',selected))
        for n in (3,7,30):
            mature=[r for r in selected if dt.date.fromisoformat(r['INSTALL_DATE'])+n*DAY<=ASOF]
            data['cost_m'+str(n)]=total('cost',mature)
            data['rev_m'+str(n)]=total('rev_m'+str(n),mature)
            data['roi_m'+str(n)+'_pct']=percent(data['rev_m'+str(n)],data['cost_m'+str(n)])
            data['mature_days_'+str(n)]=max(0,(min(last,ASOF-n*DAY)-first).days+1)
        return data
    impact=[]
    unique=sorted({(x['app'],x['campaign_id'],x['install_date_utc']) for x in events})
    for app,cid,day in unique:
        anchor=dt.date.fromisoformat(day)
        for obj,level in [(cid,'campaign'),('__all_paid__','paid')]:
            for w,first,last in [('before',anchor-7*DAY,anchor-DAY),('after',anchor+DAY,anchor+7*DAY)]:
                impact.append(dict(app=app,campaign_id=cid,event_date_utc=day,level=level,window=w,**roll(app,obj,first,last)))
    return impact

def start_ledger():
    rows=checked('start_follow')
    for r in rows:
        date=dt.date.fromisoformat(r['start_date'])
        r['first7_elapsed_days']=min(7,(ASOF-date).days+1)
        for n in (3,7,30):
            r['mature_days_'+str(n)]=min(7,max(0,(ASOF-n*DAY-date).days+1))
            r['roi_m'+str(n)+'_pct']=percent(dec(r['rev_m'+str(n)]),dec(r['cost_m'+str(n)]))
    return rows

def ledger():
    bindings()
    es=get_events();imp=follow(es);starts=start_ledger()
    write_csv('google_events.csv',es)
    write_csv('event_follow.csv',imp)
    write_csv('campaign_start_follow.csv',starts)
    return es,imp,starts

def reports(es,imp,starts):
    impact={(r['app'],r['campaign_id'],r['event_date_utc'],r['level'],r['window']):r for r in imp}
    name={'出价':'bid_history.md','预算':'budget_history.md'}
    for kind,fn in name.items():
        rows=[r for r in es if r['category']==kind and r['operation']=='UPDATE']
        lines=[f'# {kind}调整历史','',f'观察到 Global 的 Google Ads 事件日志有 {len(rows)} 次{kind}调整。军团包在本次对象范围内尚不能判断实际{kind}调整。平台事件是 AdClaw 单源，随后效果来自 AdClaw 与 DataLens 一致的安装日队列。','']
        if kind=='出价':lines+=['观察到的调整字段为 `campaign.target_roas.target_roas`，按百分比展示。固定金额出价的调整尚不能判断。11 月 18 日同笔记录还修改了转化动作。','']
        if kind=='预算':lines+=['观察到的调整字段为 `campaign_budget.amount_micros`，除以 1,000,000 后按美元/日展示。该对象在创建回执中为非共享，当前配置为 DAILY、非共享、引用数 1。','']
        lines+=['| 执行时间（上海） | Campaign ID | 对象 ID | 调前 | 调后 | 口径 |','|---|---|---|---:|---:|---|']
        for r in rows:lines.append(f"| {r['event_time_shanghai'][:19].replace('T',' ')} | {r['campaign_id']} | {r['resource_id']} | {nice(r['old_value'])} | {nice(r['new_value'])} | {r['unit']} |")
        lines+=['','## 随后效果与回本','','观察到的比较窗口为事件 UTC 日之前、之后各 7 个安装日，跳过操作当天。截止 11 月 24 日；后窗按实际经过天数，D3 只含成熟部分。下表“前→后”为实际合计花费或各自成熟收入÷对应花费。D3 为早期观察。','','| 事件 UTC 日 | 后窗经过/目标日 | 后窗 D3 成熟日 | Campaign 花费 USD 前→后 | Campaign D3 ROI 前→后 | 包内付费桶 D3 ROI 前→后 |','|---|---:|---:|---:|---:|---:|']
        for cid,day in sorted({(r['campaign_id'],r['install_date_utc']) for r in rows}):
            get=lambda lev,w:impact[(PKGS[0],cid,day,lev,w)]
            b=get('campaign','before');a=get('campaign','after');pb=get('paid','before');pa=get('paid','after')
            lines.append(f"| {day} | {a['elapsed_days']}/7 | {a['mature_days_3']} | {nice(b['cost'])} → {nice(a['cost'])} | {pct(b['roi_m3_pct'])} → {pct(a['roi_m3_pct'])} | {pct(pb['roi_m3_pct'])} → {pct(pa['roi_m3_pct'])} |")
        lines+=['','尚不能判断调整对回本的影响。调整后的 D30、D360 队列均未成熟，后窗有重叠；同日多次动作共用同一安装日对照。表中“—”为尚无可比数值。'
                if kind=='预算' else '尚不能判断调整对回本的影响。11 月 18 日后窗与 campaign 启用、转化动作修改重叠；11 月 24 日的三次操作共享同一安装日，截止日后尚无完整安装日。调整后 D30、D360 均未成熟。表中“—”为尚无可比数值。','']
        if kind=='预算':
            created=[r for r in es if r['category']==kind and r['operation']=='CREATE']
            lines+=['观察到两个新预算的创建值，单列以保留原始动作。'+ '、'.join(f"{r['event_time_shanghai'][:10]} 的 {r['campaign_id']} 为 {nice(r['new_value'])} 美元/日" for r in created)+'。','']
        lines+=['检索范围、未覆盖的日期与渠道见 [调整记录与覆盖](change_history.md)。每笔事件的原始 ID、时间、调整字段和文件见 [Google 事件表](raw/history/google_events.csv)，分子、分母、成熟天数和付费桶前后花费见 [效果表](raw/history/event_follow.csv)。']
        (OUT/fn).write_text('\n'.join(lines)+'\n')
    return impact

def change_note(es,imp,starts):
    nfb=sum(1 for p in ROOT.glob('frule_*.raw') if gateway(p.stem) is not None)
    ngrp=sum(1 for p in ROOT.glob('fgrule_*.raw') if gateway(p.stem) is not None)
    assert all(gateway(p.stem)['count']==0 and not gateway(p.stem).get('truncated') for pattern in ['frule_*.raw','fgrule_*.raw'] for p in ROOT.glob(pattern))
    fb_by_pkg=Counter()
    for r in bindings():
        if (ROOT/('frule_'+str(r['campaign_id'])+'.raw')).exists():fb_by_pkg[r['APP_ID']]+=1
    impacts={(r['app'],r['campaign_id'],r['event_date_utc'],r['level'],r['window']):r for r in imp}
    lines=['# Campaign 与素材调整记录','',
      '观察到两种可以落到时间和对象的记录。Google 提供平台操作时间、资源 ID 和操作类型，为 AdClaw 单源；ROI 主表提供 Campaign 起投日期及对应安装队列表现，两端逐格一致。','',
      '## 平台操作与随后表现','',
      f'观察到 Global 的 4 个 Google Campaign 已绑定到 3 个账号，其中 3 个 Campaign 返回 {len(es)} 条事件。包括两条 Campaign 创建、两条 Campaign 状态更新、三条改名、8 条广告组创建、24 条广告组更新、8 条广告组广告创建，以及 43 条广告资源更新。另有 257 条定向、6 条预算和 4 条目标 ROAS 事件。相同时间的不同平台事件保留各自的事件 ID。','',
      '| 包 | Campaign ID | 操作时间（上海） | 操作 | 随后安装日数 | Campaign 实际花费 USD | D7 成熟日 | Campaign D7 ROI | 包内付费 D7 ROI |',
      '|---|---|---|---|---:|---:|---:|---:|---:|']
    for e in es:
        if e['category']!='Campaign' or not (e['operation']=='CREATE' or e['unit']=='状态枚举'):continue
        r=impacts[(e['app'],e['campaign_id'],e['install_date_utc'],'campaign','after')]
        pr=impacts[(e['app'],e['campaign_id'],e['install_date_utc'],'paid','after')]
        action='平台创建' if e['operation']=='CREATE' else f"状态 {e['old_value']}→{e['new_value']}（更新后启用）"
        lines.append(f"| Global | {e['campaign_id']} | {e['event_time_shanghai'][:19].replace('T',' ')} | {action} | {r['elapsed_days']}/7 | {nice(r['cost'])} | {r['mature_days_7']} | {pct(r['roi_m7_pct'])} | {pct(pr['roi_m7_pct'])} |")
    lines+=['','观察到现行配置中上述两个 Campaign 均为 ENABLED。表中后窗是事件次日起最多 7 个 UTC 安装日，D7 仅为早期观察。同日多项调整使用同一后窗，单项增量和回本贡献尚不能判断。Google 广告素材组合、组状态和定向动作的逐笔字段及对象 ID 见 [事件表](raw/history/google_events.csv)；每个事件日的 Campaign 与付费桶实际花费、成熟收入、ROI 见 [随后效果表](raw/history/event_follow.csv)。','',
       '## 两包起投队列','','观察到近 60 天主表有明确数值 ID、单一有效 CAMP_START_DATE 和正净消耗的起投队列如下。两端独立取得相同的起投日、实际花费、校准安装与成熟收入。按包、渠道、账号、Campaign ID、名称分行；首 7 个安装日含起投当天，靠近截止日的队列保留已过天数。','',
       '| 包 | 有效起投 ID | 首 7 日合计实际花费 USD | 首 7 日已经走完的 ID | 首 7 日队列全部到 D30 的 ID |','|---|---:|---:|---:|---:|']
    for app,label in zip(PKGS,['Global','军团']):
        rows=[r for r in starts if r['APP_ID']==app]
        lines.append(f"| {label} | {len(rows)} | {nice(sum(dec(r['first7_cost']) or Dec(0) for r in rows))} | {sum(r['first7_elapsed_days']==7 for r in rows)} | {sum(r['mature_days_30']==7 for r in rows)} |")
    lines+=['','观察到的具体例子按包内首周实际花费排序。','','| 包 | Campaign ID | 起投日（UTC） | 首周实际花费 USD | D7 成熟日 | D7 ROI | D30 成熟日 | D30 ROI |','|---|---|---|---:|---:|---:|---:|---:|']
    for app,label in zip(PKGS,['Global','军团']):
        for r in sorted([r for r in starts if r['APP_ID']==app],key=lambda r:-(dec(r['first7_cost']) or Dec(0)))[:2]:
            lines.append(f"| {label} | {r['campaign_id']} | {r['start_date']} | {nice(r['first7_cost'])} | {r['mature_days_7']} | {pct(r['roi_m7_pct'])} | {r['mature_days_30']} | {pct(r['roi_m30_pct'])} |")
    lines+=['','观察到同名 Campaign 可以有不同 ID。起投字段、状态字段与窗内首次花费日各自保留；状态字段没有变更时间。逐条 ID、D3/D7/D30 成本及收入见 [65 条起投记录](raw/history/campaign_start_follow.csv)。','',
       '## 素材与结构','',
       '观察到 Google 广告资源更新涉及组合素材等字段。主表无法把对象级编辑单独映射到回收增量。逐日素材投放状态差异及随后效果见 [Google 素材状态表](creative_google_states.csv)，其中源表前后状态的差异尚不能判断操作者或实际执行时间。','',
       '## 检索覆盖与缺口','',
       '- **Google Ads。** 观察到近 60 天有消耗的 Google Campaign 为 Global 4 个、军团 8 个。逐个精确 ID 在项目授权清单的 16 个客户中查询，10 个客户成功返回，5 个未启用或已停用、1 个权限不足。Global 4 个 ID 全部绑定，军团 8 个在可读客户里未命中。3 个已绑定客户使用美元，账户时区为 Etc/GMT 或 Europe/London；逐条转为 UTC 安装日及上海执行时间。按完整 UTC 日，变更接口可读 10 月 27 日至 11 月 24 日，9 月 26 日至 10 月 26 日请求被 30 天回溯限制拒绝。平台预算按精确 budget ID 核对共享属性和币种。','',
       f'- **Facebook。** 观察到 4 个已绑定账户的 {nfb} 个 Campaign ID（Global {fb_by_pkg[PKGS[0]]}、军团 {fb_by_pkg[PKGS[1]]}，包括可绑定 Facebook 账号的 Test SourceGroup）以及每个账户头部 Campaign 下可见的 {ngrp} 个广告组，逐对象规则历史返回 0 条且无截断标志。接口未返回覆盖起止时间。账户全量手工活动接口只有账号和时间参数，缺少对象过滤。两包下其他广告组、广告和人工操作历史尚不能判断。','',
       '- **其余渠道及 DataLens。** 观察到 ROI 主表 760 个字段含 BIDDING_METHOD、CAMPAIGN_STATUS、CAMP_START_DATE、ADSET_START_DATE，缺少完整动作时间和设置前后值。项目范围的数据字典 SQL 两侧均被权限拒绝；DataLens 语义检索返回 5 条指标释义，未定位历史调整表。可见平台目录中的 AppLovin/TikTok 工具提供现状或表现，未提供对应操作审计。Incent/CPE、Other 来源的实际设置变动、军团的完整操作历史均尚不能判断。','',
       '观察到的查询命令、时刻、行数、限制和原始响应见 [逐次回执](raw/history/receipts.csv)。重算入口为 [报告脚本](raw/history/make_reports.py)。']
    (OUT/'change_history.md').write_text('\n'.join(lines)+'\n')

def receipt_files():
    rows=[]
    for path in sorted(ROOT.glob('*.meta.json')):
        m=json.loads(path.read_text())
        base=path.name.removesuffix('.meta.json')
        cmd=m['argv']
        if cmd[0].endswith('adclaw-cli') and cmd[1:3]==['query','ad-platform']:
            if cmd[3]=='tools':
                j=load(base);s=j['data'];num=len(s['tools']);ok=j['ok'];diagnosis='项目工具目录'
            else:
                s=gateway(base)
                if s is None:
                    ok=False;num=''
                    err=(ROOT/(base+'.err')).read_text();diagnosis=json.loads(err)['error']['message'] if err.strip().startswith('{') else '服务错误'
                else:
                    ok=True;num=s.get('count',len(s.get('rows',[])) if 'rows' in s else '')
                    if s.get('truncated'):raise ValueError('truncated '+base)
                    if 'rows' in s:assert len(s['rows'])==num
                    if 'history' in s:assert len(s['history'])==num
                    diagnosis='返回完整可见响应；时间与对象范围见命令'
        elif cmd[1]=='semantic':
            s=load(base);ok=s['success'];num=s['row_count'];diagnosis='语义检索非表级授权目录'
        else:
            ok=m.get('returncode')==0 and m.get('ok',True) and m.get('success',True)
            num=m.get('rows','') if ok else ''
            diagnosis='显式 --max-rows 10000；行数不足限额' if ok and 'datalens' in base else 'has_more=false, truncated=false' if ok else '数据字典查询被拒绝'
        rows.append(dict(receipt=base,source='DataLens' if cmd[0].endswith('datalens') else 'AdClaw',start=m['start'],end=m['end'],success=ok,rows=num,detail=diagnosis,command='raw/history/'+path.name,raw_file='raw/history/'+base+'.raw',error_file='raw/history/'+base+'.err'))
    write_csv('receipts.csv',rows)
    checks=[]
    def cc(name,status,n_a,n_d,scope,evid):checks.append(dict(table=name,status=status,adclaw_rows=n_a,datalens_rows=n_d,diagnosis=scope,evidence=evid))
    for name,description in [('roi_schema','760个字段顺序、字段名一致。'),('campaign_bindings','金额及所有对象维度逐行完全一致。'),('start_follow','起投及随后的成熟分子分母逐行完全一致。'),('event_follow_daily','分包、安装日、对象、花费、安装及D3/D7/D30收入逐行完全一致。')]:
        n=len(checked(name));cc(name,'双源一致',n,n,description,'raw/history/'+name+'_{adclaw,datalens}.raw')
    cc('google_change_event','单源',len(get_events()),'','AdClaw平台事件，DataLens主表缺少同粒度时间及前后值。字段掩码首次失败，去除该字段重拉。200行返回另分两段全量重拉184+16，ID与前后值完全闭合。','raw/history/google_events.csv')
    cc('google_customer / campaign / campaign_budget','单源','16个授权客户；4个绑定对象','','AdClaw账户时区和预算币种、周期、共享属性。6个客户在按ID读取时被拒绝或停用。','raw/history/receipts.csv')
    cc('facebook_adrules_history_get','单源',0,'','AdClaw逐对象返回0条规则动作。实际人工操作或其他对象尚不能判断。','raw/history/receipts.csv')
    cc('DataLens.semantic','单源','',5,'按koa项目检索事件术语，返回指标释义。','raw/history/event_terms.raw')
    cc('ad-platform tools','单源',len(load('platform_tools')['data']['tools']),'','AdClaw项目工具目录。','raw/history/platform_tools.raw')
    cc('information_schema.tables（权限探针）','双端无结果','','','两侧授权拒绝，无数据可比。','raw/history/history_catalog_adclaw.raw | raw/history/history_catalog_datalens.err')
    write_csv('crosscheck.csv',checks)
if __name__=='__main__':
    es,imp,starts=ledger()
    reports(es,imp,starts)
    change_note(es,imp,starts)
    receipt_files()
