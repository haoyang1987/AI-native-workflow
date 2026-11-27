"""按已冻结清单读取 RSS；先核活跃，再按时间、题材、回链和已用链接筛选。"""
import json
import re
import urllib.parse
import xml.etree.ElementTree as ET
from common import *

NS={'a':'http://www.w3.org/2005/Atom','yt':'http://www.youtube.com/xml/schemas/2015','m':'http://search.yahoo.com/mrss/'}
GENERAL={'Steam','IGN','GameTrailers','GameSpot','PC Gamer','Google Play'}
INDUSTRY={'GamingonPhone','Sensor Tower','Liftoff Mobile','DasTactic'}
TOPICS={
 '放置':r'\b(idle|incremental|clicker|auto.?battl\w*)\b|放置',
 '经营':r'\b(tycoon|management|city.?build\w*|colony|settlement|factory|automation|farming|base.?build\w*|town.?build\w*|logistics|resource.?management)\b|经营|城建',
 '策略':r'\b(strategy|strategies|strategic|tactical|tactics|4x|turn.based|deck.?build\w*|tower.?defen\w*)\b|策略',
 '生存':r'\b(surviv\w*|wilderness|zombie|apocalyps\w*)\b|生存',
 '试玩广告':r'\b(playable.?ad\w*|ad.?creative|gameplay.?ad\w*)\b|试玩广告',
}

def topics(title, description):
    # 综合频道只采用标题和简介的正文开头，避免通用订阅标签误命中。
    body=title+' '+description.split('\n\n')[0][:700]
    return [k for k,p in TOPICS.items() if re.search(p,body,re.I)]

def catalog():
    rows=[]
    for line in (RD/'inputs'/'video_sources_v1.md').read_text(encoding='utf-8-sig').splitlines():
        if line.startswith('|') and 'youtube.com/feeds' in line:
            cells=[x.strip() for x in re.split(r'(?<!\\)\|',line)[1:-1]]
            rows.append({'name':cells[0],'url':cells[2],'id':cells[4],'focus':cells[6]})
    # 仅补读清单已明确给出的 Kingshot 频道，核空 feed 缺口，不扩造频道。
    rows.append({'name':'Kingshot','url':'https://www.youtube.com/@KingshotOfficial','id':'UCYSPQ7MYC-WZeVewg4OgA3g','focus':'K2'})
    assert len({x['id'] for x in rows})==len(rows)
    return rows

def feed(source,ch):
    if ch['id'] in DISABLED_IDS or ch['name'] in DISABLED_NAMES:
        raise RuntimeError('停用不抓')
    u='https://www.youtube.com/feeds/videos.xml?channel_id='+ch['id']
    cached=evidence(source,ch['id']+'.xml')
    if cached.exists() and cached.with_suffix('.xml.http.json').exists():
        info=json.loads(cached.with_suffix('.xml.http.json').read_text(encoding='utf-8'))
        if info.get('status')!=200 or info.get('url')!=u: raise ValueError('RSS 快照状态或 URL 不符')
        t=cached.read_text(encoding='utf-8')
    else:
        t,info=request(source,u,ch['id']+'.xml',2_000_000)
    root=ET.fromstring(t)
    actual=root.findtext('yt:channelId',namespaces=NS)
    author=root.findtext('a:author/a:uri',namespaces=NS)
    # YouTube feed 根节点可能省略 UC 前缀，作者 URI 仍给完整频道 ID。
    if actual not in {ch['id'],ch['id'][2:]} or author!='https://www.youtube.com/channel/'+ch['id']:
        raise ValueError('RSS channel_id 或作者 URI 与清单不符')
    entries=[]
    for e in root.findall('a:entry',NS):
        video=e.findtext('yt:videoId',namespaces=NS)
        pub=e.findtext('a:published',namespaces=NS)
        title=e.findtext('a:title',default='',namespaces=NS)
        desc=e.findtext('m:group/m:description',default='',namespaces=NS)
        d=stamp(pub)
        if not video or not d: continue
        stats=e.find('m:group/m:community/m:statistics',NS)
        entries.append({'url':'https://www.youtube.com/watch?v='+video,'video_id':video,'published_at':d.astimezone(TZ).isoformat(timespec='seconds'),'title':title,'description':desc,'views':stats.get('views') if stats is not None else None})
    return entries,info,root.findtext('a:title',namespaces=NS)

def run_video():
    src='video_prototype'
    rows=[]; errors=[]; scans=[]; used=prior_urls(); candidates=[]
    for ch in catalog():
        scan={**ch,'fetched_at':now(),'retained':0,'window_count':0,'duplicates':0,'topic_rejected':0,'link_failures':[]}
        if ch['id'] in DISABLED_IDS or ch['name'] in DISABLED_NAMES:
            scan.update(status='停用不抓',requested=False,active_source=None)
            scans.append(scan); errors.append(ch['name']+'：停用不抓'); continue
        try:
            entries,info,actual=feed(src,ch)
            latest=max((stamp(x['published_at']) for x in entries),default=None)
            active=bool(latest and latest>=ACTIVE)
            scan.update(requested=True,status='RSS 已完成',feed_ref=info['snapshot'],channel_title=actual,entry_count=len(entries),latest_published_at=latest.isoformat() if latest else None,active_source=active,daily_scan=active and ch['name'] not in NONDAY)
            if not entries:
                scan['status']='RSS 为空，标缺口'
                errors.append(ch['name']+'：RSS feed 为空，最近视频未核到，标缺口')
            elif ch['name'] in NONDAY:
                scan['status']='防重复、非日更'
            elif not active:
                scan['status']='超过 90 天未更新，不作日常扫描'
            else:
                for e in entries:
                    if stamp(e['published_at'])<=CUTOFF: continue
                    if stamp(e['published_at'])>dt.datetime.now(TZ):
                        errors.append(ch['name']+'：RSS 时间晚于抓取时刻，暂不收 '+e['url']); continue
                    scan['window_count']+=1
                    u=canonical(e['url'])
                    if u in used:
                        scan['duplicates']+=1; continue
                    matched=topics(e['title'],e['description'])
                    background=ch['name']=='PocketGamerbiz'
                    if ch['name'] in GENERAL and not matched:
                        scan['topic_rejected']+=1
                        candidates.append({'channel':ch['name'],**e,'decision':'与放置/经营/策略/生存/试玩广告未建立明确关联，跳过'})
                        continue
                    if ch['name'] in INDUSTRY and not matched:
                        scan['topic_rejected']+=1
                        candidates.append({'channel':ch['name'],**e,'decision':'未见素材/试玩主题，仅保留原始 RSS'})
                        continue
                    try:
                        check=youtube_check(src,u,e['video_id'])
                    except Exception as ex:
                        reason=ch['name']+' '+u+'：单条验链失败 '+str(ex)
                        errors.append(reason); scan['link_failures'].append({'url':u,'reason':str(ex)})
                        continue
                    title=e['title']
                    if ch['name'] in {'Last War:Survival Game','Age of Apes','Puzzles & Survival'}:
                        title=re.sub(r'\bofficial\b|官方','',title,flags=re.I).strip(' -|:')
                    metrics={'platform':'YouTube','channel_name':ch['name'],'channel_id':ch['id'],'channel_title':actual,'active_source':True,'latest_source_published_at':scan['latest_published_at'],'is_video_proto':not background,'background_only':background,'cutoff_exclusive':CUTOFF.isoformat(),'topic_matches':matched,'view_count':e['views'],'content_review':'已核元数据与链接；画面内容待阶段 B 核看',**check}
                    if ch['name']=='Rise of Kingdoms' and 'congratulations' in title.lower():
                        metrics.update(is_video_proto=False,candidate_exclusion_reason='赛事祝贺短片，元数据未显示玩法展示；只作竞品发布备查')
                    if ch['name'] in {'Last War:Survival Game','Age of Apes','Puzzles & Survival'}: metrics['official_identity_verified']=False
                    summary='频道新发布视频；原文标题：'+title
                    if background: summary='仅作行业背景，不作为视频原型候选；原文标题：'+title
                    rows.append(record(src,'creative',ch['name'],title,summary,u,e['published_at'],metrics,info['snapshot']))
                    candidates.append({'channel':ch['name'],**e,'decision':'已保留','topic_matches':matched})
                    used.add(u); scan['retained']+=1
        except Exception as ex:
            scan.update(status='抓取失败',error=str(ex),requested=True,active_source=None,daily_scan=False)
            errors.append(ch['name']+'：RSS 抓取失败 '+str(ex))
        scans.append(scan)
        write_json(RAW/src/(DAY+'.scan.json'),scans)
    write_json(RAW/src/(DAY+'.candidates.json'),candidates)
    return finish(src,rows,errors,{'cutoff_exclusive':CUTOFF.isoformat(),'active_since':ACTIVE.isoformat(),'scan_count':len(scans),'daily_sources':[s['name'] for s in scans if s.get('daily_scan')],'nondaily_sources':sorted(NONDAY),'scans_ref':str(RAW/src/(DAY+'.scan.json'))})

def run_creator():
    src='creator_play'; rows=[]; errors=[]; scans=[]; used=prior_urls()
    p=RAW/'video_prototype'/(DAY+'.jsonl')
    if p.exists():
        used.update(canonical(json.loads(x)['url']) for x in p.read_text(encoding='utf-8').splitlines() if x.strip())
    for r in csv_rows('creator_sources_v1.csv'):
        name=r['频道/账号名']; platform=r['平台']; cid=(re.findall(r'UC[\w-]{22}',r['channel_id/handle']) or [None])[0]
        scan={'name':name,'platform':platform,'priority':r['优先级'],'retained':0}
        if name in DISABLED_NAMES or cid in DISABLED_IDS:
            scan.update(status='停用不抓',requested=False); errors.append(name+'：停用不抓'); scans.append(scan); continue
        if r['优先级']!='P0':
            scan.update(status='非 P0，本轮不采',requested=False); scans.append(scan); continue
        try:
            if platform=='YouTube':
                cache=RAW/'video_prototype'/DAY/(cid+'.xml')
                if cache.exists():
                    # 共用本轮已抓 RSS，避免对同频道重复发请求。
                    t=cache.read_text(encoding='utf-8'); root=ET.fromstring(t)
                    entries=[]
                    for e in root.findall('a:entry',NS):
                        v=e.findtext('yt:videoId',namespaces=NS); published=e.findtext('a:published',namespaces=NS)
                        if v and stamp(published): entries.append({'url':'https://www.youtube.com/watch?v='+v,'video_id':v,'published_at':stamp(published).astimezone(TZ).isoformat(timespec='seconds'),'title':e.findtext('a:title',default='',namespaces=NS),'description':e.findtext('m:group/m:description',default='',namespaces=NS)})
                    info={'snapshot':str(cache)}
                else:
                    entries,info,_=feed(src,{'name':name,'id':cid})
                latest=max((stamp(x['published_at']) for x in entries),default=None)
                scan.update(status='RSS 已完成',requested=not cache.exists(),rss_reused=cache.exists(),latest_published_at=latest.isoformat() if latest else None,active_source=bool(latest and latest>=ACTIVE),feed_ref=info['snapshot'])
                if name in NONDAY:
                    scan['status']='防重复、非日更'; scans.append(scan); continue
                for e in entries:
                    if not CUTOFF<stamp(e['published_at'])<=dt.datetime.now(TZ) or canonical(e['url']) in used: continue
                    try: check=youtube_check(src,e['url'],e['video_id'])
                    except Exception as ex:
                        errors.append(name+' '+e['url']+'：单条验链失败 '+str(ex)); continue
                    m={'platform':'YouTube','channel_name':name,'channel_id':cid,'active_source':scan['active_source'],'is_video_proto':True,'cutoff_exclusive':CUTOFF.isoformat(),**check}
                    rows.append(record(src,'creator_play',name,e['title'],'频道新发布视频；原文标题：'+e['title'],e['url'],e['published_at'],m,info['snapshot']))
                    used.add(canonical(e['url'])); scan['retained']+=1
            elif platform=='X':
                t,info=request(src,r['URL'],'x_'+urllib.parse.urlsplit(r['URL']).path.strip('/')+'.html',2_000_000)
                scan.update(requested=True,raw_ref=info['snapshot'])
                raise RuntimeError('公开页未取得含可靠发布时间和可验视频的帖子；不以落地页充数')
            elif platform=='Bilibili':
                mid=(re.findall(r'\d+',r['channel_id/handle']) or [''])[0]
                t,info=request(src,'https://api.bilibili.com/x/space/arc/search?mid='+mid+'&ps=10&pn=1&order=pubdate','bilibili_'+mid+'.json',1_000_000)
                data=json.loads(t)
                scan.update(requested=True,raw_ref=info['snapshot'])
                if data.get('code')!=0: raise RuntimeError('公开投稿接口风控，code='+str(data.get('code'))+'，'+str(data.get('message')))
                for v in data.get('data',{}).get('list',{}).get('vlist',[]):
                    pub=dt.datetime.fromtimestamp(v['created'],TZ)
                    if not CUTOFF<pub<=dt.datetime.now(TZ): continue
                    u='https://www.bilibili.com/video/'+v['bvid']
                    bt,bi=request(src,u,v['bvid']+'.html',3_000_000)
                    mt=re.search(r'<title[^>]*>(.*?)</title>',bt,re.S|re.I)
                    if not mt or v['title'][:8] not in html.unescape(mt.group(1)): raise RuntimeError('单条视频页未核到匹配标题')
                    m={'platform':'Bilibili','is_video_proto':True,'link_checked':True,'link_check_method':'http_status_and_title','link_check_status':bi['status'],'link_check_ref':bi['snapshot'],'link_checked_at':bi['checked_at'],'cutoff_exclusive':CUTOFF.isoformat()}
                    rows.append(record(src,'creator_play',name,v['title'],'博主新发布视频；原文标题：'+v['title'],u,pub.isoformat(timespec='seconds'),m,info['snapshot'],'zh-CN'))
                    scan['retained']+=1
                scan['status']='投稿接口已完成'
            elif platform=='Reddit':
                t,info=request(src,r['URL'].rstrip('/')+'/new/.rss','reddit_'+r['channel_id/handle'].replace('/','_')+'.xml',2_000_000)
                scan.update(requested=True,raw_ref=info['snapshot'])
                raise RuntimeError('本轮仅接收可验视频/试玩，未完成帖子内视频发布时间与链接核验')
            else:
                raise RuntimeError('P0 公开采集方式未就绪，标缺口')
        except Exception as ex:
            scan.update(status='缺口',reason=str(ex)); errors.append(name+'：'+str(ex))
        scans.append(scan)
    write_json(RAW/src/(DAY+'.scan.json'),scans)
    return finish(src,rows,errors,{'cutoff_exclusive':CUTOFF.isoformat(),'scan_count':len(scans)})
