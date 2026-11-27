"""监测清单的 GP 快照及可选 iOS；保留缺失字段和同平台昨日差异。"""
import shutil
from common import *

def at(value,*indices):
    try:
        for i in indices:
            # GP 的 protobuf JSON 有时把高序号字段放进数组末尾的稀疏字典。
            if isinstance(value,list) and value and isinstance(value[-1],dict) and str(i+1) in value[-1]:
                value=value[-1][str(i+1)]
            else:
                value=value[i]
        return value
    except (IndexError,KeyError,TypeError): return None

def text_breaks(value):
    if value is None: return None
    value=re.sub(r'<br\s*/?>','\n',str(value),flags=re.I)
    return html.unescape(re.sub('<[^>]+>','',value)).strip()

def parse_gp(t):
    m=re.search(r"AF_initDataCallback\(\{key:\s*'ds:5'.*?data:",t,re.S)
    if not m: raise ValueError('商店应用数据 ds:5 未读到，不能把 HTTP 200 当采集成功')
    data=json.JSONDecoder().raw_decode(t[m.end():])[0]
    a=at(data,1,2)
    title=at(a,0,0)
    if not isinstance(title,str) or not title: raise ValueError('未读到应用标题')
    version=at(a,140,0,0,0)
    if not isinstance(version,str): version=None
    updated_raw=at(a,145,0,0)
    try: updated=dt.datetime.strptime(updated_raw,'%b %d, %Y').date().isoformat()
    except (TypeError,ValueError): updated=None
    visible=re.search(r'Updated on</div>\s*<div[^>]*>([^<]+)',t)
    if visible and updated_raw and clean(visible.group(1))!=updated_raw:
        raise ValueError('GP 结构数据与页面可见更新日期不一致')
    m={'platform':'Google Play','title':title,'version':version,'updated_on':updated,'updated_on_raw':updated_raw,'whats_new':text_breaks(at(a,144,1,1)) or '', 'rating':at(a,51,0,1),'rating_count':at(a,51,2,1),'installs_range':at(a,13,3) or at(a,13,0),'developer':at(a,68,0),'description_excerpt':clean(at(a,73,0,1)),'gp_detail_array_length':len(a),'gp_sparse_tail':bool(a and isinstance(a[-1],dict))}
    m['unavailable_fields']=[k for k in ['version','updated_on','whats_new','rating','rating_count','installs_range'] if m[k] is None]
    trailer_part=json.dumps(at(a,100),ensure_ascii=False)
    trailer_part+=' '.join(re.findall(r'<iframe[^>]+src=["\']([^"\']+)',t,re.I))
    vids=[]
    for u in re.findall(r'https?://(?:www\.)?(?:youtube\.com/(?:embed/|watch\?v=)[\w-]+|youtu\.be/[\w-]+)',trailer_part):
        u=canonical(u)
        if u not in vids: vids.append(u)
    return m,vids

def baseline_index():
    p=PRIOR/'store_public'/'20261120.jsonl'
    index={}
    if p.exists():
        for line in p.read_text(encoding='utf-8-sig').splitlines():
            if not line.strip(): continue
            r=json.loads(line); m=r.get('metrics',{})
            if r.get('type')!='app_update': continue
            key=(m.get('platform'),m.get('package_name') if m.get('platform')=='Google Play' else str(m.get('app_id')))
            index[key]=r
    return index

def compare(m,old):
    keys=['version','whats_new','updated_on']
    m.update(baseline_ref='20261120',baseline_missing=old is None)
    if old is None:
        m.update(comparison_mode='updated_date_fallback',changed=m.get('updated_on') in {'2026-11-20','2026-11-21','2026-11-22','2026-11-23'},changed_fields=[],baseline_values=None,comparison_unavailable_fields=keys)
    else:
        prev=old['metrics']
        def norm(x): return re.sub(r'\s+',' ',str(x)).strip() if x is not None else None
        different=[k for k in keys if prev.get(k) is not None and m.get(k) is not None and norm(prev.get(k))!=norm(m.get(k))]
        m.update(comparison_mode='baseline_diff',changed=bool(different),changed_fields=different,baseline_values={k:prev.get(k) for k in keys},baseline_raw_ref=old['raw_ref'],comparison_unavailable_fields=[k for k in keys if prev.get(k) is None or m.get(k) is None],newly_observed_fields=[k for k in keys if prev.get(k) is None and m.get(k) is not None],comparison_note='只把两期均读到的字段差异计为变化；未展示字段保持 null，不据此推断变化')

def trailer_rows(src,urls,obj,store_ref,used):
    rows=[]; checks=[]; errors=[]
    for u in urls:
        v=urllib.parse.parse_qs(urllib.parse.urlsplit(u).query)['v'][0]
        check={'url':u,'store_ref':store_ref}
        try:
            check.update(youtube_check(src,u,'trailer_'+v))
            t,info=request(src,u,'trailer_'+v+'_watch.html',5_000_000)
            dates=re.findall(r'"(?:publishDate|uploadDate)"\s*:\s*"([^"]+)"',t)
            if not dates: dates=re.findall(r'itemprop=["\'](?:datePublished|uploadDate)["\'][^>]+content=["\']([^"\']+)',t)
            pub=next((stamp(x) for x in dates if stamp(x)),None)
            check['published_at']=pub.isoformat() if pub else None
            check['publication_time_verified']=bool(pub and len(dates[0])>10)
            if not pub or pub<=CUTOFF or pub>dt.datetime.now(TZ) or (pub.date()==CUTOFF.date() and not check['publication_time_verified']):
                check['decision']='已验链接；发布时间不满足新视频窗口或无法精确核时，仅存商店快照备查'
            elif u in used:
                check['decision']='已用或已采视频，去重不写独立条目'
            else:
                m={**check,'platform':'YouTube','store_trailer':True,'is_video_proto':True,'cutoff_exclusive':CUTOFF.isoformat(),'background_only':False}
                rows.append(record(src,'creative',obj,check['link_check_title'],'商店展示的视频；原文标题：'+check['link_check_title'],u,pub.astimezone(TZ).isoformat(timespec='seconds'),m,store_ref))
                used.add(u); check['decision']='已写入新视频条目'
        except Exception as ex:
            check.update(link_checked=False,error=str(ex),decision='验链或发布时间核验失败，不写视频条目')
            errors.append(obj+' 商店视频 '+u+'：'+str(ex))
        checks.append(check)
    return rows,checks,errors

def run_store():
    src='store_public'; rows=[]; errors=[]; coverage=[]; old=baseline_index(); used=prior_urls()
    for other in ['video_prototype','creator_play']:
        p=RAW/other/(DAY+'.jsonl')
        if p.exists(): used.update(canonical(json.loads(x)['url']) for x in p.read_text(encoding='utf-8').splitlines() if x.strip())
    watch=[r for r in csv_rows('competitor_watchlist_v1.csv') if r['分区'] in {'监测清单','自家对照组'}]
    assert len(watch)==31
    for r in watch:
        product=r['产品名']; package=r['GP 包名']; gp=r['GP 链接']; item={'product':product,'partition':r['分区'],'index':r['序号'],'gp':'缺口','ios':'未提供链接'}
        if gp.startswith('https://play.google.com/') and package!='待补':
            u=gp+'&hl=en&gl=US'
            try:
                raw=evidence(src,package+'.gp.html')
                # 仅复用本次开始后抓的探针，不引用旧 run 或其他会话的页面。
                if raw.exists() and raw.with_suffix('.html.http.json').exists():
                    info=json.loads(raw.with_suffix('.html.http.json').read_text(encoding='utf-8'))
                    t=raw.read_text(encoding='utf-8')
                    if info.get('status')!=200 or info.get('url')!=u: raise ValueError('快照 URL 或状态不匹配')
                else: t,info=request(src,u,package+'.gp.html')
                snap=RD/'work'/'snap'/'store'/(package+'.gp.html'); snap.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(info['snapshot'],snap)
                m,trailers=parse_gp(t)
                m.update(package_name=package,app_id=None,watchlist_name=product,watchlist_partition=r['分区'],watchlist_index=r['序号'],link_checked=True,link_check_method='http_status_and_application_title',link_check_status=info['status'],link_checked_at=info['checked_at'],link_check_title=m['title'],is_video_proto=False)
                compare(m,old.get(('Google Play',package)))
                tr,checks,terr=trailer_rows(src,trailers,product,str(snap),used)
                m['store_trailers_checked']=checks; errors+=terr
                rows.append(record(src,'app_update',m['title']+' | '+package,m['title'],'商店更新说明（原文）：'+(m['whats_new'] or '公开页未展示更新说明'),u,m['updated_on'],m,snap,'en','US'))
                rows+=tr
                item.update(gp='成功',package_name=package,title=m['title'],changed=m['changed'],baseline_missing=m['baseline_missing'],changed_fields=m['changed_fields'],unavailable_fields=m['unavailable_fields'],trailer_count=len(trailers),trailers_retained=len(tr),raw_ref=str(snap))
            except Exception as ex:
                item.update(gp='失败',gp_reason=str(ex)); errors.append(product+' GP：'+str(ex))
        else:
            item['gp_reason']='清单 GP 包名/链接待补，不猜包名、不探测其他包'
            errors.append(product+' GP：'+item['gp_reason'])
        ios=r['iOS 链接']
        if ios.startswith('https://apps.apple.com/'):
            appid=re.search(r'/id(\d+)',ios)
            if not appid:
                errors.append(product+' iOS：已有链接未提取到 ID'); coverage.append(item); continue
            appid=appid.group(1)
            try:
                t,info=request(src,'https://itunes.apple.com/lookup?id='+appid+'&country=us','ios_'+appid+'.json',2_000_000)
                data=json.loads(t)
                if not data.get('resultCount'): raise ValueError('公开 iTunes US 查询无结果')
                a=data['results'][0]
                if str(a.get('trackId'))!=appid: raise ValueError('iOS ID 不一致')
                pub=a.get('currentVersionReleaseDate') or a.get('releaseDate')
                m={'platform':'App Store','title':a.get('trackName'),'version':a.get('version'),'updated_on':pub[:10] if pub else None,'updated_on_raw':pub,'whats_new':a.get('releaseNotes'),'rating':a.get('averageUserRating'),'rating_count':a.get('userRatingCount'),'installs_range':None,'developer':a.get('sellerName'),'package_name':None,'bundle_id':a.get('bundleId'),'app_id':appid,'watchlist_name':product,'watchlist_partition':r['分区'],'watchlist_index':r['序号'],'is_video_proto':False,'link_checked':True,'link_check_method':'itunes_public_lookup_id_match','link_check_status':info['status'],'link_checked_at':info['checked_at'],'link_check_ref':info['snapshot'],'unavailable_fields':['installs_range'],'store_trailers_checked':[]}
                compare(m,old.get(('App Store',appid)))
                rows.append(record(src,'app_update',a['trackName']+' | '+appid,a['trackName'],'商店更新说明（原文）：'+(a.get('releaseNotes') or '公开接口未展示更新说明'),ios,pub,m,info['snapshot'],'en','US'))
                item.update(ios='成功',ios_id=appid,ios_changed=m['changed'],ios_baseline_missing=m['baseline_missing'])
            except Exception as ex:
                item.update(ios='失败',ios_reason=str(ex)); errors.append(product+' iOS：'+str(ex))
        coverage.append(item)
        write_json(RAW/src/(DAY+'.coverage.json'),coverage)
    return finish(src,rows,errors,{'expected_products':31,'coverage_ref':str(RAW/src/(DAY+'.coverage.json')),'gp_success':sum(x['gp']=='成功' for x in coverage),'gp_missing':sum(x['gp']!='成功' for x in coverage),'ios_success':sum(x['ios']=='成功' for x in coverage),'gp_changed':sum(x.get('changed',False) and not x.get('baseline_missing',True) for x in coverage),'gp_fallback_changed':sum(x.get('changed',False) and x.get('baseline_missing',False) for x in coverage),'gp_baseline_missing':sum(x.get('baseline_missing',False) for x in coverage)})
