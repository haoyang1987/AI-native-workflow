#!/usr/bin/env python3
"""把 data.json 里每张卡的 card_link（tasks/X/TASK.md）渲染成 build/tasks/X/TASK.html，并把链接改成 .html。只读 /workspace/tasks，不写回。
2026-11-05 style：与首页同一套深色视觉；顶栏（返回/ID/状态/负责人/下一步，取自 data.json，缺则不显示）；按「## 」段出目录；原序 / 最新在前 切换。纯静态无外链。"""
import json, sys, os, html, re
build = sys.argv[1]; root = '/workspace'
p = os.path.join(build, 'data.json'); d = json.load(open(p, encoding='utf-8'))
try:
    import markdown
    def md(t):
        out = markdown.markdown(t, extensions=['tables', 'fenced_code', 'sane_lists'])
        return out.replace('<table>', '<div class="tbl"><table>').replace('</table>', '</table></div>')
except Exception:
    md = lambda t: '<pre>' + html.escape(t) + '</pre>'
E = lambda s: html.escape(str(s), quote=True)
tasks_by_id = {t.get('id'): t for t in d.get('tasks', []) if isinstance(t, dict)}
STATE_CLS = {'异常': 'alert', '等你拍板': 'wait', '运行中': 'run', '已完成': 'done', '暂停': 'pause', '其他进行中': 'other'}

CSS = r'''
:root{color-scheme:dark;--bg:#0f151a;--bg-deep:#0b1014;--panel:#172127;--panel-raised:#1d2a30;--panel-soft:#141e23;--line:#34454b;--line-soft:rgba(132,157,160,.18);--text:#f0f4f1;--muted:#c0ccca;--dim:#94a6a6;--faint:#6c7d80;--signal:#56d3c1;--signal-soft:rgba(86,211,193,.14);--amber:#d6a24a;--amber-soft:rgba(214,162,74,.15);--alert:#ff7b72;--done:#8ed39e;--pause:#9aa6ad;--other:#8fb3e0;--bar:56px;font-family:"Microsoft YaHei","微软雅黑","PingFang SC",sans-serif}
*{box-sizing:border-box}
html{background:var(--bg-deep);scroll-padding-top:calc(var(--bar) + 16px)}
body{margin:0;min-width:0;background:radial-gradient(circle at 14% -4%,rgba(86,211,193,.08),transparent 30rem),linear-gradient(180deg,#10171c 0%,#0e1519 60%,#0a1014 100%);color:var(--text);font-size:15px;line-height:1.75;-webkit-text-size-adjust:100%}
a{color:var(--signal);text-decoration:none;border-bottom:1px solid rgba(86,211,193,.35)}
a:hover{color:var(--text);border-color:var(--signal)}
:focus-visible{outline:2px solid var(--signal);outline-offset:2px}
.bar{position:sticky;top:0;z-index:20;background:rgba(11,16,20,.94);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.bar-in{max-width:1240px;margin:0 auto;padding:9px 24px;display:flex;align-items:center;gap:10px 14px;min-height:var(--bar);flex-wrap:wrap}
.back{flex:none;display:inline-flex;align-items:center;gap:6px;padding:6px 11px;border:1px solid var(--line);border-radius:8px;color:var(--muted);font-size:13px;background:rgba(23,33,39,.8)}
.back:hover{border-color:var(--signal);color:var(--text)}
.bar-id{font-weight:750;font-size:15px;letter-spacing:.01em;overflow-wrap:anywhere}
.pill{flex:none;display:inline-flex;align-items:center;gap:6px;padding:2px 9px;border-radius:999px;font-size:12px;font-weight:650;border:1px solid currentColor;line-height:1.6}
.pill:before{content:"";width:7px;height:7px;border-radius:50%;background:currentColor}
.c-run{color:var(--signal)}.c-wait{color:var(--amber)}.c-alert{color:var(--alert)}.c-done{color:var(--done)}.c-pause{color:var(--pause)}.c-other{color:var(--other)}
.bar-meta{flex:1 1 320px;min-width:0;display:flex;gap:4px 16px;flex-wrap:wrap;color:var(--dim);font-size:12.5px;line-height:1.5}
.bar-meta span{min-width:0;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.bar-meta b{color:var(--faint);font-weight:600;margin-right:5px}
.bar-meta .nx{flex:1 1 280px;color:var(--muted)}
.wrap{max-width:1240px;margin:0 auto;padding:24px 24px 64px;display:grid;grid-template-columns:260px minmax(0,1fr);gap:32px;align-items:start}
.toc{position:sticky;top:calc(var(--bar) + 16px);max-height:calc(100vh - var(--bar) - 32px);overflow:auto;padding:14px 10px 14px 12px;border:1px solid var(--line);border-radius:14px;background:rgba(20,30,35,.86);font-size:13px;line-height:1.45;scrollbar-width:thin}
.toc summary{list-style:none;cursor:default;color:var(--signal);font-size:11px;font-weight:700;letter-spacing:.14em;margin-bottom:8px}
.toc summary::-webkit-details-marker{display:none}
.toc ol{list-style:none;margin:0;padding:0}
.toc li a{display:block;padding:5px 8px;border:0;border-left:2px solid transparent;border-radius:0 6px 6px 0;color:var(--muted);overflow-wrap:anywhere}
.toc li a:hover{background:var(--signal-soft);color:var(--text)}
.toc li a.on{border-left-color:var(--signal);background:var(--signal-soft);color:var(--text)}
.toc .t{display:block;color:var(--faint);font-size:11px;font-variant-numeric:tabular-nums}
.main{min-width:0}
.head{padding:4px 0 18px;border-bottom:1px solid var(--line);margin-bottom:6px}
.kicker{color:var(--signal);font-size:11px;font-weight:700;letter-spacing:.15em}
.head h1{margin:6px 0 6px;font-size:clamp(22px,3vw,32px);line-height:1.25;letter-spacing:-.02em;overflow-wrap:anywhere}
.src{color:var(--faint);font-size:12px;overflow-wrap:anywhere}
.tools{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:16px 0 4px}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:9px;overflow:hidden}
.seg button,.jump{font:inherit;font-size:13px;color:var(--muted);background:rgba(20,30,35,.8);border:0;padding:7px 13px;cursor:pointer;min-height:36px}
.seg button+button{border-left:1px solid var(--line)}
.seg button[aria-pressed=true]{background:var(--signal-soft);color:var(--signal);font-weight:650}
.jump{border:1px solid var(--line);border-radius:9px}
.jump:hover,.seg button:hover{color:var(--text)}
.count{color:var(--faint);font-size:12px}
.pre{margin-top:14px;padding:4px 20px;border:1px solid var(--line);border-radius:14px;background:rgba(23,33,39,.72)}
.sec{max-width:820px;padding:4px 0 10px;border-bottom:1px solid var(--line-soft)}
.pre,.sec{max-width:820px}
.sec h2{position:relative;margin:26px 0 10px;font-size:19px;line-height:1.4;letter-spacing:-.01em;color:var(--text);overflow-wrap:anywhere}
.sec.dated h2{padding-left:14px}
.sec.dated h2:before{content:"";position:absolute;left:0;top:.35em;bottom:.35em;width:3px;border-radius:2px;background:var(--signal)}
.sec.latest h2:after{content:"最新";margin-left:10px;padding:1px 8px;border-radius:999px;background:var(--amber-soft);color:var(--amber);font-size:11px;font-weight:700;vertical-align:3px}
.body h3{margin:20px 0 8px;font-size:16px;color:var(--text)}
.body h4,.body h5,.body h6{margin:16px 0 6px;font-size:14.5px;color:var(--muted)}
.body p{margin:8px 0}
.body ul,.body ol{margin:6px 0 10px;padding-left:1.4em}
.body li{margin:3px 0}
.body li::marker{color:var(--faint)}
.body li>ul,.body li>ol{margin:2px 0 4px}
.body strong{color:var(--text)}
.body del{color:var(--faint)}
.body p,.body li,.body td{overflow-wrap:anywhere}
.body code{font-family:ui-monospace,"Cascadia Mono",Consolas,"SFMono-Regular",Menlo,monospace;font-size:.86em;padding:1px 6px;border-radius:5px;background:rgba(86,211,193,.08);border:1px solid var(--line-soft);color:#cfe9e4;overflow-wrap:anywhere}
.body pre{margin:10px 0;padding:12px 14px;border:1px solid var(--line);border-radius:10px;background:#0b1115;overflow:auto;line-height:1.55;font-size:13px}
.body pre code{padding:0;border:0;background:none;font-size:inherit;white-space:pre;overflow-wrap:normal}
.body blockquote{margin:10px 0;padding:6px 14px;border-left:3px solid var(--amber);background:var(--amber-soft);border-radius:0 8px 8px 0;color:var(--muted)}
.body blockquote p{margin:4px 0}
.body hr{border:0;border-top:1px solid var(--line);margin:18px 0}
.tbl{margin:10px 0;overflow-x:auto;border:1px solid var(--line);border-radius:10px}
.body table{border-collapse:collapse;width:100%;font-size:13.5px;line-height:1.55}
.body th{background:var(--panel-raised);color:var(--text);text-align:left;font-weight:650;white-space:nowrap}
.body th,.body td{padding:7px 10px;border-bottom:1px solid var(--line-soft);vertical-align:top}
.body tr:last-child td{border-bottom:0}
.body tbody tr:nth-child(even){background:rgba(255,255,255,.02)}
.body img{max-width:100%;height:auto;border-radius:8px}
.foot{max-width:820px;margin-top:28px;color:var(--faint);font-size:12px}
@media(max-width:900px){
 .wrap{grid-template-columns:1fr;gap:12px;padding:14px 14px 48px}
 .toc{position:static;max-height:none;padding:0;background:rgba(20,30,35,.86)}
 .toc summary{cursor:pointer;margin:0;padding:12px 14px;display:flex;justify-content:space-between}
 .toc summary:after{content:"展开 ▾";color:var(--dim);letter-spacing:0;font-weight:500}
 .toc[open] summary:after{content:"收起 ▴"}
 .toc ol{max-height:52vh;overflow:auto;padding:0 8px 10px}
 .bar-in{padding:8px 14px;gap:6px 10px}
 .bar-meta{flex-basis:100%;font-size:12px}
 .bar-meta .own,.bar-meta .ver{display:none}
 .pre{padding:2px 14px}
}
@media(max-width:560px){body{font-size:14.5px;line-height:1.7}.sec h2{font-size:17px;margin-top:22px}.head h1{font-size:21px}.back{padding:5px 9px}.bar-meta .nx{white-space:nowrap}}
@media print{.bar,.toc,.tools{display:none}.wrap{display:block}}
'''

ICON = "data:image/svg+xml,%3Csvg viewBox='0 0 32 32' xmlns='http://www.w3.org/2000/svg'%3E%3Crect width='32' height='32' rx='8' fill='%2311181e'/%3E%3Cpath d='M8 21h16M8 16h11M8 11h7' stroke='%23d6a24a' stroke-width='3' stroke-linecap='round'/%3E%3C/svg%3E"

JS = r'''
(function(){
 var main=document.getElementById('secs'),toc=document.getElementById('tocl'),btns=document.querySelectorAll('.seg button');
 var secs=[].slice.call(main.querySelectorAll('section.sec'));
 function key(s){return s.getAttribute('data-key')||''}
 function order(mode){
  var list=secs.slice();
  if(mode==='new'){var dated=list.filter(function(s){return key(s)}),und=list.filter(function(s){return !key(s)});
   dated.sort(function(a,b){var ka=key(a),kb=key(b);return ka<kb?1:ka>kb?-1:(+b.dataset.i)-(+a.dataset.i)});list=dated.concat(und)}
  list.forEach(function(s){main.appendChild(s)});
  toc.innerHTML='';list.forEach(function(s){var li=document.createElement('li'),a=document.createElement('a');a.href='#'+s.id;a.innerHTML=s.getAttribute('data-toc');li.appendChild(a);toc.appendChild(li)});
  btns.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.mode===mode?'true':'false')});
  try{localStorage.setItem('taskcard-order',mode)}catch(e){}
  spy();
 }
 btns.forEach(function(b){b.addEventListener('click',function(){order(b.dataset.mode);window.scrollTo({top:0})})});
 var jb=document.getElementById('jump');if(jb)jb.addEventListener('click',function(){var l=main.querySelector('section.latest');if(l)l.scrollIntoView({block:'start'})});
 function spy(){var y=window.scrollY+120,cur=null;[].forEach.call(main.children,function(s){if(s.offsetTop<=y)cur=s.id});
  [].forEach.call(toc.querySelectorAll('a'),function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+cur)})}
 var tk=0;window.addEventListener('scroll',function(){if(!tk){tk=1;requestAnimationFrame(function(){tk=0;spy()})}},{passive:true});
 var tocBox=document.getElementById('toc');function tocMode(){if(window.matchMedia('(max-width:900px)').matches)tocBox.removeAttribute('open');else tocBox.setAttribute('open','')}
 tocMode();window.addEventListener('resize',tocMode);
 toc.addEventListener('click',function(e){if(e.target.closest('a')&&window.matchMedia('(max-width:900px)').matches)tocBox.removeAttribute('open')});
 var m='orig';try{m=localStorage.getItem('taskcard-order')||'orig'}catch(e){}
 if(location.hash==='#latest')m='new';
 order(m==='new'?'new':'orig');
})();
'''

DATE_FULL = re.compile(r'(20\d\d)-(\d{1,2})-(\d{1,2})(?:\D{0,6}?(\d{1,2}):(\d{2}))?')
DATE_SHORT = re.compile(r'(?<![\d-])(\d{1,2})-(\d{1,2})\s+~?(\d{1,2}):(\d{2})')

def date_key(title, last_year):
    m = DATE_FULL.search(title)
    if m:
        y, mo, da, h, mi = m.groups()
        return f'{int(y):04d}{int(mo):02d}{int(da):02d}{int(h or 0):02d}{int(mi or 0):02d}', y, (f'{y}-{int(mo):02d}-{int(da):02d}' + (f' {int(h):02d}:{mi}' if h else ''))
    m = DATE_SHORT.search(title)
    if m:
        mo, da, h, mi = m.groups(); y = last_year
        return f'{int(y):04d}{int(mo):02d}{int(da):02d}{int(h):02d}{int(mi):02d}', y, f'{int(mo):02d}-{int(da):02d} {int(h):02d}:{mi}'
    return '', last_year, ''

def split_md(t):
    """返回 (h1 标题, 前言 md, [(## 标题, 段 md)])；跳过 fenced code 内的 ## 。"""
    lines = t.splitlines(); title = ''; pre = []; secs = []; cur = None; fence = False
    for ln in lines:
        if re.match(r'^\s*(```|~~~)', ln): fence = not fence
        if not fence and not title and cur is None and re.match(r'^# (?!#)', ln):
            title = ln[2:].strip(); continue
        if not fence and re.match(r'^## (?!#)', ln):
            cur = [ln[3:].strip(), []]; secs.append(cur); continue
        (cur[1] if cur is not None else pre).append(ln)
    return title, '\n'.join(pre), [(a, '\n'.join(b)) for a, b in secs]

def short_owner(s):
    t = re.sub(r'（[^）]*）|\([^)]*\)', '', s)
    parts = [re.sub(r'^[^：:]{1,8}[：:]', '', x).strip() for x in re.split(r'[；;+＋、]', t)]
    parts = [x for x in parts if x]
    if not parts: return s
    return parts[0] + (f' +{len(parts)-1}' if len(parts) > 1 else '')

def inline(s):
    return md(s).removeprefix('<p>').removesuffix('</p>') if s else ''

def page(name, rel, t):
    title, pre, secs = split_md(t)
    task = tasks_by_id.get(name) or {}
    state = task.get('state4'); owner = task.get('owner'); nxt = task.get('next_step'); ver = task.get('version_current')
    meta = []
    if ver: meta.append(f'<span class="ver" title="{E(ver)}"><b>版本</b>{E(ver)}</span>')
    if owner: meta.append(f'<span class="own" title="{E(owner)}"><b>负责</b>{E(short_owner(owner))}</span>')
    if nxt:
        nx = re.sub(r'~~', '', nxt)
        meta.append(f'<span class="nx" title="{E(nx)}"><b>下一步</b>{E(nx)}</span>')
    pill = f'<span class="pill c-{STATE_CLS.get(state, "other")}">{E("进行中" if state == "其他进行中" else state)}</span>' if state else ''
    bar = (f'<header class="bar"><div class="bar-in"><a class="back" href="../../#progress">← 返回工作台</a>'
           f'<span class="bar-id">{E(name)}</span>{pill}' + (f'<div class="bar-meta">{"".join(meta)}</div>' if meta else '') + '</div></header>')
    year = '2026'; items = []; keys = []
    for i, (h, body) in enumerate(secs):
        k, year, label = date_key(h, year); keys.append(k)
        items.append((i, h, body, k, label))
    latest_i = None
    if any(keys):
        latest_i = max((x for x in items if x[3]), key=lambda x: (x[3], x[0]))[0]
    sec_html = []; ndated = 0
    for i, h, body, k, label in items:
        ndated += bool(k)
        cls = 'sec' + (' dated' if k else '') + (' latest' if i == latest_i else '')
        plain = re.sub(r'[*`~]', '', h)
        if label:
            short = re.sub(r'^\s*(更新\s*)?(20\d\d-)?\d{1,2}-\d{1,2}(\s*~?\d{1,2}:\d{2}([–-]\d{1,2}:\d{2})?)?\s*(Asia/Shanghai|UTC\+8|（UTC\+8）)?\s*[·｜|:：—-]?\s*', '', plain)
            plain = short or plain
        tl = E(plain)
        tocl = (f'<span class="t">{E(label)}</span>' if label else '') + tl
        sec_html.append(f'<section class="{cls}" id="s{i+1}" data-i="{i}" data-key="{k}" data-toc="{E(tocl)}"><h2>{inline(h)}</h2><div class="body">{md(body)}</div></section>')
    tools = ''
    if secs:
        tools = ('<div class="tools"><div class="seg" role="group" aria-label="阅读顺序">'
                 '<button type="button" data-mode="orig" aria-pressed="true">原序</button>'
                 '<button type="button" data-mode="new" aria-pressed="false">最新在前</button></div>'
                 + ('<button type="button" class="jump" id="jump">跳到最新段 ↓</button>' if latest_i is not None else '')
                 + f'<span class="count">{len(secs)} 段 · 带日期 {ndated} 段</span></div>')
    pre_html = f'<div class="pre body">{md(pre)}</div>' if pre.strip() else ''
    toc = (f'<details class="toc" id="toc" open><summary>目录 · {len(secs)} 段</summary><ol id="tocl"></ol></details>' if secs else '<div></div>')
    return (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="robots" content="noindex,nofollow"><link rel="icon" href="{ICON}"><title>{E(name)} · 任务卡</title><style>{CSS}</style></head><body>{bar}'
            f'<div class="wrap">{toc}<main class="main"><div class="head"><div class="kicker">TASK CARD · 只读副本</div>'
            f'<h1>{inline(title) if title else E(name)}</h1><div class="src">源 /workspace/{E(rel)}</div>{tools}</div>{pre_html}'
            f'<div id="secs">{"".join(sec_html)}</div><div class="foot">只读副本，随看板每 10 分钟刷新；不派活、不写回。</div></main></div>'
            + (f'<script>{JS}</script>' if secs else '') + '</body></html>')

done = {}
def fix(o):
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k == 'card_link' and isinstance(v, str) and re.fullmatch(r'tasks/[A-Za-z0-9_\-]+/TASK\.md', v):
                if v not in done:
                    src = os.path.join(root, v); out = v[:-3] + '.html'
                    if os.path.isfile(src):
                        t = open(src, encoding='utf-8', errors='replace').read()
                        name = v.split('/')[1]
                        os.makedirs(os.path.join(build, os.path.dirname(out)), exist_ok=True)
                        open(os.path.join(build, out), 'w', encoding='utf-8').write(page(name, v, t))
                        done[v] = out
                    else:
                        done[v] = None
                if done[v]: o[k] = done[v]
            else:
                fix(v)
    elif isinstance(o, list):
        for v in o: fix(v)
fix(d)
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len([v for v in done.values() if v]), 'cards rendered')
