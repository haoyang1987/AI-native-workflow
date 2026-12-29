"""核验阶段 A 的字段、窗口、启停、快照与完整 SHA，写汇总和 EXIT。"""
import ast
from common import *
from video_collect import catalog,GENERAL,topics
from store_collect import parse_gp

EXPECTED={
 'inputs/sources.yaml':'a11456c217cf618da96340d31d043fa99b4cb5d9efc83b2a4f9239b058806b09',
 'inputs/video_sources_v1.md':'90ca42796139e86b9f5056e9bb5a5a1ea468b62799794a8bbf3af6d1417f41b0',
 'inputs/video_sources_scan_rules_v1.md':'d27dc1f89cb6367827043f5158e038ccd2e0125974951c70aff476620252d58c',
 'inputs/FORMAT_v3.md':'65d05f3329dc1f7658954b362a02b3b16328ff47b29e426ef292e1a6800c5731',
 'inputs/RULES_AGENTS_S6.md':'ac7c36606c686e387781e4172856a05ae994f8951ba5cc0839d444365c8a196b',
}

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load_json(p): return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def md(s): return str(s).replace('|','／').replace('\n','；')

def main():
    manifest=load_json(RD/'work'/'source_manifest.json'); names=manifest['sources']
    statuses={}; data={}; failures=[]; checks=[]; input_hashes=[]
    def check(label,condition):
        checks.append({'check':label,'pass':bool(condition)})
        if not condition: failures.append(label)
    # 仅对已授权输入计算摘要；旧报告只提链接，不使用其中结论。
    paths=[RD/'BRIEF.md']+[RD/'inputs'/n for n in ['RULES_AGENTS_S6.md','plan_v2_s2_s4.md','sources.yaml','video_sources_v1.md','video_sources_scan_rules_v1.md','FORMAT_v3.md','competitor_watchlist_v1.csv','creator_sources_v1.csv','already_listed_prototypes.txt']]
    paths+=sorted((RD/'inputs'/'prior_reports').glob('*.md'))
    paths += [p for src in ['store_public','creator_play','video_prototype'] if (p:=PRIOR/src/'20261120.jsonl').exists()]
    for p in paths:
        key=str(p.relative_to(RD)).replace('\\','/') if p.is_relative_to(RD) else str(p)
        h=sha(p); input_hashes.append({'path':str(p),'sha256':h,'expected':EXPECTED.get(key)})
        if key in EXPECTED: check('冻结输入 SHA：'+key,h==EXPECTED[key])
    write_json(RD/'work'/'input_hashes.json',input_hashes)
    configured=re.findall(r'^  ([a-z_]+):\s*\{enabled:',(RD/'inputs'/'sources.yaml').read_text(encoding='utf-8'),re.M)
    check('sources.yaml 的全部源均已处理',set(configured)<=set(names))
    used=prior_urls(); new_video_urls=[]; all_rows=[]
    for source in names:
        folder=RAW/source; jp=folder/(DAY+'.jsonl'); ep=folder/(DAY+'.error'); sp=folder/(DAY+'.status.json')
        check(source+' 有 JSONL 或明确 error',jp.exists() or (ep.exists() and ep.stat().st_size>0))
        statuses[source]=load_json(sp)
        rows=[json.loads(x) for x in jp.read_text(encoding='utf-8').splitlines() if x.strip()] if jp.exists() else []
        data[source]=rows; all_rows+=rows
        check(source+' 条数与状态一致',len(rows)==statuses[source]['count'])
        rp=RD/'work'/'sources'/source/'README.md'
        check(source+' 入口齐全且 README 不超过 30 行',(rp.parent/'fetch.py').exists() and (rp.parent/'source.yaml').exists() and len(rp.read_text(encoding='utf-8').splitlines())<=30)
        for r in rows:
            check(source+' 标准字段 '+r['id'][-10:],list(r)==FIELDS and r['source']==source and len(r['summary'])<=200 and r['fetched_at'].endswith('+08:00') and r['login_required'] is False and r['login_used'] is None and Path(r['raw_ref']).is_file())
            check(source+' ID 指纹 '+r['id'][-10:],r['id']==source+':'+hashlib.sha256(canonical(r['url']).encode()).hexdigest())
            if r['type']!='app_update':
                check(source+' 视频时间和去重 '+r['id'][-10:],bool(stamp(r['published_at']) and CUTOFF<stamp(r['published_at'])<=dt.datetime.now(TZ) and canonical(r['url']) not in used))
                check(source+' 单条视频已验链 '+r['id'][-10:],r['metrics'].get('link_checked') is True and r['metrics'].get('link_check_status')==200 and Path(r['metrics']['link_check_ref']).is_file())
                new_video_urls.append(canonical(r['url']))
                if r['object']=='PocketGamerbiz': check('PocketGamerbiz 只作背景',r['metrics'].get('background_only') is True and not r['metrics'].get('is_video_proto'))
            else:
                check('商店基线标记 '+r['id'][-10:],r['metrics'].get('baseline_ref')=='20261120' and isinstance(r['metrics'].get('changed'),bool) and isinstance(r['metrics'].get('baseline_missing'),bool))
                if r['metrics']['platform']=='Google Play':
                    parsed,vids=parse_gp(Path(r['raw_ref']).read_text(encoding='utf-8'))
                    check('GP 解析与快照一致 '+r['id'][-10:],all(parsed[k]==r['metrics'][k] for k in ['title','version','updated_on','whats_new','rating','rating_count','installs_range']))
                    raw=RAW/source/DAY/(r['metrics']['package_name']+'.gp.html')
                    check('GP raw 与 snap 副本一致 '+r['id'][-10:],sha(raw)==sha(r['raw_ref']))
    check('新增视频跨源无重复 URL',len(new_video_urls)==len(set(new_video_urls)))
    scans=load_json(RAW/'video_prototype'/(DAY+'.scan.json'))
    check('视频清单所有频道都已处理',{x['id'] for x in scans}=={x['id'] for x in catalog()})
    check('近 90 天日常源判定和防重复源边界',all(bool(s.get('daily_scan'))==bool(s.get('active_source') and s['name'] not in NONDAY and s['name'] not in DISABLED_NAMES) for s in scans))
    check('停用 Deconstructor 未请求',all(not s.get('requested') for s in scans if s['id'] in DISABLED_IDS))
    coverage=load_json(RAW/'store_public'/(DAY+'.coverage.json'))
    watch=[r for r in csv_rows('competitor_watchlist_v1.csv') if r['分区'] in {'监测清单','自家对照组'}]
    check('商店 30 款加 Tiles Survive! 全部逐款处理',len(coverage)==31 and {r['产品名'] for r in watch}=={r['product'] for r in coverage})
    requests=[load_json(p) for p in RAW.glob('*/*/*.http.json')]
    for r in requests:
        u=r['url']
        check('请求边界 '+hashlib.sha256(u.encode()).hexdigest()[:10],not any(x in u for x in DISABLED_IDS) and not any(x in u for x in ['taptap.cn/top/reserve','facebook.com/ads/library','library.tiktok.com','/sale/nextfest']) and not re.search(r'\.(mp4|webm|m3u8)([?]|$)',u,re.I) and r.get('login_used') is False)
    check('没有停用源的内容入库',not data['github'] and all(r['metrics'].get('channel_id') not in DISABLED_IDS and r['object'] not in DISABLED_NAMES for r in all_rows))
    for p in (RD/'work'/'sources').rglob('*.py'):
        try: ast.parse(p.read_text(encoding='utf-8')); okay=True
        except SyntaxError: okay=False
        check('Python 语法 '+str(p.relative_to(RD)),okay)
    result='PASS' if not failures else 'FAIL'
    validation={'result':result,'checked_at':now(),'checks_count':len(checks),'checks':checks,'failures':failures,'record_count':len(all_rows),'unique_video_links':len(new_video_urls),'public_http_evidence_count':len(requests)}
    write_json(RD/'work'/'fetch_validation.json',validation)
    proto=[r for r in all_rows if r['metrics'].get('is_video_proto') and r['metrics'].get('link_checked') and not r['metrics'].get('background_only')]
    daily=[s for s in scans if s.get('daily_scan')]
    changed=[r for r in data['store_public'] if r['type']=='app_update' and r['metrics']['platform']=='Google Play' and r['metrics']['changed'] and not r['metrics']['baseline_missing']]
    ios=[r for r in data['store_public'] if r['metrics'].get('platform')=='App Store']
    oldtrailers=[c for r in data['store_public'] for c in r['metrics'].get('store_trailers_checked',[])]
    lines=['# SLG_INTEL 2026-11-23 阶段 A：抓取汇总','',f'本地生成时间：{now()}；session：`slg20261123_fetch`；hop=1，无转派。',f'按规则处理 {len(names)} 个源；标准条目共 {len(all_rows)} 条。视频主源保留 {len(data["video_prototype"])} 条窗口内新视频，其中视频原型候选 {len(proto)} 条；PocketGamerbiz 背景访谈及 RoK 赛事祝贺片均不计候选。',f'商店覆盖 31 款：29 个 GP 页面、{len(ios)} 个 iOS 条目，共 {len(data["store_public"])} 条商店记录；相对 11-20 的同平台 GP 基线，{len(changed)} 款有可比字段变化。','',f'抓取校验：{result}，共 {len(checks)} 项检查；证据为 `work/fetch_validation.json`。PASS 只表示阶段 A 按规则处理完毕；源级缺口仍如实列在下表。','', '## 每源采集数、状态与原因','', '| 源 | 采集数 | 状态 | 失败、未采或降级原因 |','|---|---:|---|---|']
    for source in names:
        st=statuses[source]; reason='；'.join(st['errors']) or '已完成公开采集；无窗口内新条目' if not st['count'] and not st['errors'] else '；'.join(st['errors'])
        if not reason: reason='公开抓取成功'
        if source=='video_prototype': reason+='；'+str(sum(1 for s in scans if s.get('daily_scan')))+' 个日常源完成 RSS 扫描，'+str(sum(1 for s in scans if s['name'] in NONDAY))+' 个频道仅防重复核时'
        if source=='store_public': reason+='；未展示的版本或评分保持 null，见逐款覆盖台账'
        lines.append(f'| {source} | {st["count"]} | {st["status"]} | {md(reason)} |')
    lines+=['','## 视频窗口、去重与候选','',f'只接收 `published_at > {CUTOFF.isoformat()}` 且不晚于抓取时刻的视频或博主条目。以已用清单、prior_reports 中的视频 URL 和昨日 raw 的视频条目规范化去重；creator_play 再对今日 video_prototype 去重。商店快照不受视频窗口限制，必须完整保留供周报。','所有入库的视频链接均由 YouTube oEmbed 返回 HTTP 200、视频标题和可嵌入 iframe；未下载视频。候选指能打开且元数据相关的待筛视频，画面内容及能否写入日报由阶段 B 继续核看。','综合频道按放置、经营、策略、生存、试玩广告筛选。复核时排除 GameSpot 的“Strategist”角色短片；该角色名不能证明是策略玩法。未用 GTA、WoW 等无明确题材证据的通稿或预告补数。','', '| 来源频道 | 原文标题 | 发布时间（+08:00） | 已核链接 |','|---|---|---|---|']
    for r in proto:
        lines.append(f'| {md(r["object"])} | {md(r["title"])} | {r["published_at"]} | [视频]({r["url"]}) |')
    lines+=['',f'商店共发现并验开 {len(oldtrailers)} 个展示视频链接，均为窗口之前的旧片；其 URL、oEmbed、公开发布时间留在对应 app_update 的 `metrics.store_trailers_checked`，不以旧片补新条目。', '视频明细与原文：`work/raw/video_prototype/'+DAY+'.jsonl`、`'+DAY+'.candidates.json` 及日期子目录中的 RSS/oEmbed。','', '## 近 90 天日常扫描源','',f'判定线：最近一条 `published_at >= {ACTIVE.isoformat()}`。本轮核完 {len(scans)} 个清单/缺口频道状态：37 个不同 RSS 已读取，Deconstructor of Fun 停用不发请求；其中 {len(daily)} 个源纳入日常扫描。RSS 为各源公开返回的最近条目，未登录、未拉私有历史。','', '| 源 | 本轮 RSS 最近一条 | 窗口内条数 | 保留数 |','|---|---|---:|---:|']
    for s in daily: lines.append(f'| {s["name"]} | {s.get("latest_published_at")} | {s["window_count"]} | {s["retained"]} |')
    lines+=['','## 防重复、非日更源','', '以下八个源只核 RSS 最近条目，不写旧视频充数，即使其偶有内容也不作为本轮日更供片。','', '| 源 | 本轮 RSS 最近一条 | 状态 |','|---|---|---|']
    for s in scans:
        if s['name'] in NONDAY: lines.append(f'| {s["name"]} | {s.get("latest_published_at")} | 防重复、非日更 |')
    lines+=['', '另有 Age of Apes、Puzzles & Survival、Miniclip 的最近一条早于 2026-08-25，本轮不纳入日常扫描。Last War、Age of Apes、Puzzles & Survival 的官方身份不作已证实表述。Kingshot RSS 仍为空，保留缺口。','', '## 商店与昨日基线的变化','',f'同平台、同包名匹配 11-20 的 {sum(r["metrics"].get("platform")=="Google Play" for r in data["store_public"])} 个 GP 基线。可比较的版本号、更新说明、更新日期中任一不同即 `changed=true`，共 {len(changed)} 款；缺失字段列入 `comparison_unavailable_fields`，不把 null 与已知值的差别当成已证实更新。纯版本变化只供周报归类。','', '| 产品 | 变化字段 | 11-20 | 本轮 |','|---|---|---|---|']
    for r in changed:
        m=r['metrics']; ks=m['changed_fields']
        lines.append(f'| {md(m["watchlist_name"])} | {", ".join(ks)} | {md(json.dumps({k:m["baseline_values"].get(k) for k in ks},ensure_ascii=False))} | {md(json.dumps({k:m.get(k) for k in ks},ensure_ascii=False))} |')
    fallback=[r for r in ios if r['metrics']['baseline_missing'] and r['metrics']['changed']]
    lines+=['',f'iOS 补抓 {len(ios)} 条，均无 11-20 同平台基线，已标 `baseline_missing=true`；按更新日期落在 2026-11-20 至 2026-11-23 的回退口径，有 {len(fallback)} 款标记 changed。这些不是同源基线对比结论，不并入上述 GP 的 {len(changed)} 款。', 'iOS 日期回退命中：'+('、'.join(r['metrics']['watchlist_name'] for r in fallback) or '无')+'。', 'GP 缺口：Total Battle: War Strategy、Puzzles & Survival 在清单中的包名及链接待补，未猜包名；两款已用给定 iOS 链接补抓。', '部分 GP 页面不公开版本号或评分，保留 null 和 unavailable_fields；未用 iOS 版本号冒充 GP 版本号。稀疏与普通两种 GP 公开数据结构都已解析，并与页面可见更新日期核对。', '31 款逐款覆盖台账：`work/raw/store_public/'+DAY+'.coverage.json`；HTML 快照：`work/snap/store/`（与 raw 副本 SHA 一致）。','', '## 缺口与交接边界','', '视频源：Kingshot feed 为空；专门的试玩广告合集频道仍缺，本轮未扩造频道或链接。', 'creator_play：P0 YouTube RSS 已处理，TouchArcade 只防重复；X 公开页未取得可验视频与可靠发布时间，Bilibili 风控，Reddit 未取得可用新视频。各账号原因见本源 `.error` 和 `.scan.json`。', '停用对象：TapTap 安卓预约榜、Apk Gaming、Deconstructor of Fun 及 github 均停用不抓，没有相应请求或内容入库。', 'Steam：从本轮新视频原文取得并检查 16 个 Steam 应用公开页、预告元数据及近期新闻；未核到窗口内可独立新增的视频，已有 YouTube 实玩不重复计数。Steam Next Fest 未请求，只写“开展前不当日常源（仅有 2027-02 预告页）”。', 'Sensor Tower：只试公开博客入口及其前六篇文章，未核到符合窗口的可观看素材案例；周一可把公开页上的大盘或博客结论留给周报引用，未读到就标缺口，不要为日报凑榜单数字。', 'Google Ads Transparency：落地页可开；URL 关键词访问仍未取得可验证的广告检索结果，检索未完成，标缺口。Meta/TikTok 检索维持缺口，本轮未请求、未声称已能抓广告。', 'x_public 账号清单待补；industry_news RSS 列表待补。飞书不重抓、不读群；指定 inbox 补充仅作后续筛选入口，本阶段未读取，也未改写飞书结论。', 'Datalens、adclaw Sensor Tower、小红书、AGG、UX Insights、own_perf 均为“登录态源未采”；没有登录、借用登录态、下载视频、发送消息、上传或发布。', '', '本阶段只交付抓取及缺口，不写日报或周报。标准条目、源脚本和校验证据均在今日 RD；inputs 与昨日 run 未作为写入目标。', '冻结输入实算 SHA 及去重文件清单见 `work/input_hashes.json`；EXIT evidence 由 Python hashlib 对实际文件逐项计算。']
    if failures: lines+=['','校验失败：'+'；'.join(failures)]
    summary=RD/'work'/'fetch_summary.md'; summary.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    ev=[('抓取汇总',summary),('视频主源原始条目',RAW/'video_prototype'/(DAY+'.jsonl')),('商店原始条目',RAW/'store_public'/(DAY+'.jsonl')),('字段及规则校验',RD/'work'/'fetch_validation.json'),('视频 RSS 扫描台账',RAW/'video_prototype'/(DAY+'.scan.json')),('商店覆盖台账',RAW/'store_public'/(DAY+'.coverage.json')),('冻结输入摘要',RD/'work'/'input_hashes.json')]
    exitdata={'result':result,'session':'slg20261123_fetch','stage':'fetch','evidence':[{'check':label,'path':str(p.resolve()),'sha256':sha(p)} for label,p in ev],'notes':f'执行本地时间 {now()}；阶段 A 已处理 {len(names)} 个源，视频原型候选 {len(proto)} 条，GP 相对昨日变化 {len(changed)} 款；源级缺口见汇总。'+('校验失败：'+'；'.join(failures) if failures else '全部规则和字段检查通过。')}
    write_json(RD/'EXIT_fetch.json',exitdata)
    loaded=load_json(RD/'EXIT_fetch.json')
    assert not (RD/'EXIT_fetch.json').read_bytes().startswith(b'\xef\xbb\xbf')
    assert all(re.fullmatch('[0-9a-f]{64}',e['sha256']) and sha(e['path'])==e['sha256'] for e in loaded['evidence'])
    print(json.dumps({'result':result,'sources':len(names),'records':len(all_rows),'prototype_candidates':len(proto),'gp_changed':len(changed),'validation_checks':len(checks),'failed_checks':failures,'finished_at':now()},ensure_ascii=False))

if __name__=='__main__': main()
