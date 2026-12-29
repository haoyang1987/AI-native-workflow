"""Steam、Sensor Tower 博客和 Google 广告库的公开访问，不借用登录态。"""
from common import *
from video_collect import topics

def title_of(t):
    m=re.search(r'<title[^>]*>(.*?)</title>',t,re.S|re.I)
    return clean(m.group(1)) if m else None

def run_ads():
    src='ad_library_public'; errors=[]; attempts=[]
    try:
        t,info=request(src,'https://adstransparency.google.com/','google_landing.html',5_000_000)
        attempts.append({**info,'title':title_of(t),'purpose':'免登录落地页'})
        # 仅使用公共 UI 的 URL 查询参数；不逆向私有 RPC，不提交广告，不登录。
        st,si=request(src,'https://adstransparency.google.com/?region=anywhere&query=Kingshot','google_search_Kingshot.html',5_000_000)
        attempts.append({**si,'title':title_of(st),'purpose':'免登录游戏关键词检索尝试','search_complete':False})
        # HTTP 200 的脚本壳和页面名称不能证明获得检索结果。
        errors.append('Google Ads Transparency：落地页可开、检索未完成，标缺口')
    except Exception as ex:
        errors.append('Google Ads Transparency：公开访问失败，检索未完成，标缺口；'+str(ex))
    errors+=['Meta Ad Library：维持缺口，不写成已能抓','TikTok 广告库：维持缺口，不写成已能抓']
    write_json(RAW/src/(DAY+'.attempts.json'),attempts)
    return finish(src,[],errors,{'google_search_complete':False,'meta_search_complete':False,'tiktok_search_complete':False,'login_used':False})

def steam_app_ids():
    p=RAW/'video_prototype'/(DAY+'.candidates.json')
    links={}
    if p.exists():
        for e in json.loads(p.read_text(encoding='utf-8')):
            if e.get('decision')!='已保留' or e['channel']=='PocketGamerbiz': continue
            for appid in re.findall(r'https?://store\.steampowered\.com/app/(\d+)',e.get('description','')):
                links.setdefault(appid,[]).append({'url':e['url'],'published_at':e['published_at'],'channel':e['channel'],'title':e['title']})
    return links

def run_steam():
    src='steam_public'; rows=[]; errors=[]; scans=[]; used=prior_urls()
    for other in ['video_prototype','creator_play','store_public']:
        p=RAW/other/(DAY+'.jsonl')
        if p.exists(): used.update(canonical(json.loads(x)['url']) for x in p.read_text(encoding='utf-8').splitlines() if x.strip())
    try:
        t,info=request(src,'https://store.steampowered.com/?l=english&cc=US','home.html',7_000_000)
        if not title_of(t): raise ValueError('Steam 公开页未取得标题')
        scans.append({'url':info['url'],'status':info['status'],'title':title_of(t),'purpose':'核公开入口，不扫描 Steam Next Fest'})
    except Exception as ex: errors.append('Steam 公开入口：'+str(ex))
    ids=steam_app_ids()
    for appid,discovery in ids.items():
        scan={'app_id':appid,'discovered_from':discovery,'retained':0}
        try:
            u='https://store.steampowered.com/app/'+appid+'/?l=english&cc=US'
            t,info=request(src,u,appid+'_store.html',7_000_000)
            if not title_of(t) or 'agecheck' in info['final_url']: raise ValueError('页面缺标题或进入年龄门，未操作绕过')
            jt,ji=request(src,'https://store.steampowered.com/api/appdetails?appids='+appid+'&l=english&cc=US',appid+'_appdetails.json',3_000_000)
            data=json.loads(jt).get(appid,{})
            if not data.get('success'): raise ValueError('Steam appdetails 未返回 success')
            a=data['data']; genres=[g['description'] for g in a.get('genres',[])]
            matched=topics(a.get('name',''),a.get('short_description','')+' '+' '.join(genres))
            scan.update(name=a.get('name'),genres=genres,topic_matches=matched,title=title_of(t),store_ref=info['snapshot'],metadata_ref=ji['snapshot'],public_movies=[{'id':m.get('id'),'name':m.get('name'),'highlight':m.get('highlight')} for m in a.get('movies',[])],demo_ids=[x.get('appid') for x in a.get('demos',[])])
            if not matched:
                scan['status']='公开页已读，题材未匹配，跳过'; scans.append(scan); continue
            nt,ni=request(src,'https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid='+appid+'&count=5&maxlength=6000&format=json',appid+'_news.json',3_000_000)
            items=json.loads(nt).get('appnews',{}).get('newsitems',[])
            scan['recent_news_count']=0
            for n in items:
                pub=dt.datetime.fromtimestamp(n.get('date',0),TZ)
                if not CUTOFF<pub<=dt.datetime.now(TZ): continue
                scan['recent_news_count']+=1
                content=n.get('contents','')
                urls=[canonical(u) for u in re.findall(r'https?://(?:www\.)?(?:youtube\.com/watch\?v=[\w-]+|youtu\.be/[\w-]+)',content)]
                for vid in re.findall(r'\[/?previewyoutube(?:=|\s+)([\w-]{11})',content): urls.append('https://www.youtube.com/watch?v='+vid)
                for vu in dict.fromkeys(urls):
                    if vu in used: continue
                    v=urllib.parse.parse_qs(urllib.parse.urlsplit(vu).query)['v'][0]
                    try: check=youtube_check(src,vu,appid+'_'+v)
                    except Exception as ex:
                        errors.append(a['name']+' '+vu+'：验链失败 '+str(ex)); continue
                    # 新闻发表时间与影片上传时间不能混用，另外公开核影片元数据。
                    from store_collect import trailer_rows
                    tr,tc,te=trailer_rows(src,[vu],a['name'],ni['snapshot'],used)
                    errors+=te
                    for row in tr:
                        row['metrics'].update(store_trailer=False,steam_news_url=n.get('url'),steam_news_published_at=pub.isoformat(),steam_app_id=appid,steam_genres=genres,topic_matches=matched)
                    rows+=tr; scan['retained']+=len(tr)
            scan['status']='公开页、预告元数据和近期新闻已读；未把未核发布时间的旧预告写成今日新片' if not scan['retained'] else '已取得窗口内可验新视频'
        except Exception as ex:
            scan.update(status='缺口',reason=str(ex)); errors.append('Steam app '+appid+'：'+str(ex))
        scans.append(scan)
        write_json(RAW/src/(DAY+'.scan.json'),scans)
    if not ids: errors.append('没有从本轮新视频的原文简介取得可核 Steam 应用链接；不编应用清单')
    if not rows: errors.append('公开页及预告元数据已检查，未核到可独立入库的窗口内新视频；已有 YouTube 实玩保留在 video_prototype，不重复计数')
    write_json(RAW/src/(DAY+'.scan.json'),scans)
    return finish(src,rows,errors,{'steam_apps_checked':len(ids),'next_fest_requested':False,'scan_ref':str(RAW/src/(DAY+'.scan.json'))})

def run_sensor():
    src='sensortower_public'; rows=[]; errors=[]; scans=[]
    try:
        t,info=request(src,'https://sensortower.com/blog','blog.html',7_000_000)
        paths=[]
        for u in re.findall(r'href=["\']([^"\']*\/blog\/[^"\'#?]+)',t):
            u=urllib.parse.urljoin('https://sensortower.com',html.unescape(u))
            if urllib.parse.urlsplit(u).hostname=='sensortower.com' and u not in paths: paths.append(u)
        # 只检查公开博客入口列出的前六篇，不取榜单数字或构造新清单。
        for idx,u in enumerate(paths[:6]):
            try:
                atxt,ai=request(src,u,'article_'+str(idx+1)+'.html',7_000_000)
                title=title_of(atxt)
                ds=re.findall(r'"datePublished"\s*:\s*"([^"]+)"',atxt)
                if not ds: ds=re.findall(r'property=["\']article:published_time["\'][^>]+content=["\']([^"\']+)',atxt)
                pub=next((stamp(x) for x in ds if stamp(x)),None)
                scan={'url':u,'title':title,'published_at':pub.isoformat() if pub else None,'raw_ref':ai['snapshot'],'retained':0}
                if not pub or not CUTOFF<pub<=dt.datetime.now(TZ):
                    scan['status']='不在新内容窗口或未核到可靠发表时间，不作日报案例'; scans.append(scan); continue
                # 只从真实 iframe 收可观看案例，不把全站页脚链接算素材。
                vids=[]
                for v in re.findall(r'(?:youtube(?:-nocookie)?\.com/embed/|youtu\.be/)([\w-]{11})',atxt):
                    vu='https://www.youtube.com/watch?v='+v
                    if vu not in vids: vids.append(vu)
                matched=topics(title or '',clean(atxt)[:2000])
                if not matched or not vids:
                    scan['status']='未核到题材相关且可观看的素材/试玩案例'; scans.append(scan); continue
                from store_collect import trailer_rows
                tr,tc,te=trailer_rows(src,vids,title or 'Sensor Tower',ai['snapshot'],prior_urls())
                for row in tr: row['metrics'].update(store_trailer=False,article_url=u,article_published_at=pub.isoformat(),topic_matches=matched)
                rows+=tr; errors+=te
                scan.update(status='案例链接已核',retained=len(tr),checks=tc); scans.append(scan)
            except Exception as ex:
                errors.append(u+'：'+str(ex)); scans.append({'url':u,'status':'缺口','reason':str(ex)})
        if not paths: errors.append('公开博客入口未解析到文章列表，未完成素材案例核验')
        if not rows: errors.append('周五不采周报榜单数字；公开博客未核到窗口内可观看的素材/试玩案例，标缺口')
    except Exception as ex: errors.append('Sensor Tower 公开博客：'+str(ex))
    write_json(RAW/src/(DAY+'.scan.json'),scans)
    return finish(src,rows,errors,{'weekly_rankings_collected':False,'scan_ref':str(RAW/src/(DAY+'.scan.json'))})

def run_public(source):
    if source=='ad_library_public': return run_ads()
    if source=='steam_public': return run_steam()
    if source=='sensortower_public': return run_sensor()
    raise ValueError('未登记的源：'+source)
