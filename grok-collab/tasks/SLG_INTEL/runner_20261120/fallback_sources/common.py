"""阶段 A 共用的免登录 HTTP、证据和标准条目；仅用 Python 标准库。"""
from __future__ import annotations
import csv
import datetime as dt
import hashlib
import html
import json
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

RD = Path(__file__).resolve().parents[2]
RAW = RD / 'work' / 'raw'
DAY = '20261120'
TZ = dt.timezone(dt.timedelta(hours=8))
CUTOFF = dt.datetime.fromisoformat('2026-11-19T07:21:00+08:00')
ACTIVE = dt.datetime.fromisoformat('2026-08-22T00:00:00+08:00')
PRIOR = RD.parent / 'run_20261119' / 'work' / 'raw'
DISABLED_IDS = {'UCkeDo2NpXfi-PW3Kw2O745w', 'UCbJdp9rI3sDhVzKKZkWDZuw'}
DISABLED_NAMES = {'TapTap 安卓预约榜', 'Apk Gaming', 'Deconstructor of Fun'}
NONDAY = {'TouchArcade','Homa Games','Voodoo Games','Lilith Games','Kwalee','FunPlus','Supersonic from Unity','Whiteout Survival'}
FIELDS = ['id','source','type','object','title','summary','url','fetched_at','published_at','login_required','login_used','metrics','raw_ref','lang','region']
START = time.monotonic()
socket.setdefaulttimeout(20)

def now():
    return dt.datetime.now(TZ).isoformat(timespec='seconds')

def stamp(s):
    if not s:
        return None
    try:
        d = dt.datetime.fromisoformat(s.replace('Z', '+00:00'))
        return d if d.tzinfo else d.replace(tzinfo=TZ)
    except (ValueError, TypeError):
        return None

def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

def evidence(source, name):
    p = RAW / source / DAY / name
    p.parent.mkdir(parents=True, exist_ok=True)
    return p

def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()

def canonical(u):
    if not u:
        return None
    u = html.unescape(u).strip().rstrip('.,;；。')
    p = urllib.parse.urlsplit(u)
    if p.hostname in {'youtube.com','www.youtube.com','m.youtube.com','youtu.be','www.youtube-nocookie.com'}:
        v = (urllib.parse.parse_qs(p.query).get('v') or [None])[0]
        if not v:
            if p.hostname == 'youtu.be': v = p.path.split('/')[1]
            elif p.path.startswith(('/embed/','/shorts/','/live/')): v = p.path.split('/')[2]
        if v and re.fullmatch(r'[\w-]{11}', v):
            return 'https://www.youtube.com/watch?v='+v
    if p.hostname == 'store.steampowered.com' and re.match(r'/app/\d+',p.path):
        return 'https://store.steampowered.com'+re.match(r'/app/\d+',p.path).group()+'/'
    return urllib.parse.urlunsplit((p.scheme.lower(),p.netloc.lower(),p.path,p.query,''))

def prior_urls():
    found = set()
    paths = [RD/'inputs'/'already_listed_prototypes.txt']
    paths += sorted((RD/'inputs'/'prior_reports').glob('*.md'))
    for p in paths:
        if p.exists():
            for u in re.findall(r'https?://[^\s<>\]）)"|]+', p.read_text(encoding='utf-8-sig')):
                found.add(canonical(u))
    for src in ['creator_play','video_prototype']:
        p = PRIOR/src/'20261119.jsonl'
        if p.exists():
            for line in p.read_text(encoding='utf-8-sig').splitlines():
                if line.strip(): found.add(canonical(json.loads(line).get('url')))
    return found

def request(source, url, name, max_bytes=8_000_000):
    """每次请求最多 20 秒；不重试、不登录、不存 Cookie、不请求视频文件。"""
    if time.monotonic()-START > 2400:
        raise RuntimeError('阶段抓取预算已到，停止增加请求')
    if any(x in url for x in DISABLED_IDS) or 'taptap.cn/top/reserve' in url:
        raise RuntimeError('停用不抓')
    if re.search(r'\.(?:mp4|webm|m3u8)(?:[?]|$)',url,re.I):
        raise RuntimeError('禁止下载视频文件')
    p=evidence(source,name)
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; SLGIntelPublicResearch/1.0)','Accept-Language':'en-US,en;q=0.8'})
    begin=now()
    try:
        with urllib.request.urlopen(req,timeout=20) as r:
            if (r.headers.get('Content-Type') or '').startswith('video/'):
                raise RuntimeError('拒绝视频文件响应')
            body=r.read(max_bytes+1)
            if len(body)>max_bytes: raise RuntimeError('响应超出元数据大小上限')
            p.write_bytes(body)
            info={'url':url,'final_url':r.url,'status':r.status,'checked_at':begin,'content_type':r.headers.get('Content-Type'),'bytes':len(body),'snapshot':str(p),'login_used':False}
            write_json(p.with_suffix(p.suffix+'.http.json'),info)
            return body.decode('utf-8',errors='replace'),info
    except Exception as e:
        info={'url':url,'checked_at':begin,'status':getattr(e,'code',None),'error':str(e),'login_used':False}
        if isinstance(e,urllib.error.HTTPError):
            body=e.read(100_000)
            p.write_bytes(body)
            info['snapshot']=str(p)
        write_json(p.with_suffix(p.suffix+'.http.json'),info)
        raise

def record(source, kind, obj, title, summary, url, published, metrics, raw_ref, lang='en', region=None):
    u=canonical(url)
    d={'id':source+':'+hashlib.sha256((u or f'{obj}|{title}|{published}').encode()).hexdigest(),'source':source,'type':kind,'object':obj,'title':title,'summary':clean(summary)[:200],'url':u,'fetched_at':now(),'published_at':published,'login_required':False,'login_used':None,'metrics':metrics,'raw_ref':str(raw_ref),'lang':lang,'region':region}
    assert list(d)==FIELDS
    assert d['fetched_at'].endswith('+08:00')
    assert len(d['summary'])<=200
    return d

def finish(source, rows, errors=None, details=None):
    folder=RAW/source
    folder.mkdir(parents=True,exist_ok=True)
    p=folder/(DAY+'.jsonl')
    p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf-8')
    ep=folder/(DAY+'.error')
    if errors:
        ep.write_text('\n'.join(errors)+'\n',encoding='utf-8')
    status={'source':source,'count':len(rows),'status':'部分成功' if rows and errors else ('缺口或未采' if errors else '已完成'),'errors':errors or [],'finished_at':now(),**(details or {})}
    write_json(folder/(DAY+'.status.json'),status)
    print(json.dumps({'source':source,'count':len(rows),'errors':len(errors or []),'finished_at':status['finished_at']},ensure_ascii=False),flush=True)
    return status

def youtube_check(source,url,prefix):
    u=canonical(url)
    data,info=request(source,'https://www.youtube.com/oembed?url='+urllib.parse.quote(u,safe='')+'&format=json',prefix+'_oembed.json',500_000)
    data=json.loads(data)
    if not data.get('title') or data.get('type')!='video' or '<iframe' not in data.get('html',''):
        raise ValueError('oEmbed 未确认可嵌入的视频')
    return {'link_checked':True,'link_check_method':'youtube_oembed','link_check_status':info['status'],'link_check_title':data['title'],'link_check_ref':info['snapshot'],'link_checked_at':info['checked_at'],'embed_available':True}

def csv_rows(name):
    with (RD/'inputs'/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
