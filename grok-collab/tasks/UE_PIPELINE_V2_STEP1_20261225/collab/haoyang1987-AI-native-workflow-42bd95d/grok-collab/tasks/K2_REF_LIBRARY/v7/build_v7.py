import json, re, html, sys
sys.path.insert(0,'/workspace/tasks/K2_REF_LIBRARY/v7')
from w4_data import *
E=html.escape
SRC='/workspace/tasks/K2_REF_LIBRARY/src/creative_library_handoff_2026-11-10/current/K2_新包装与新孵化_参考原型库_2026-11-08.html'
OUT='/workspace/tasks/K2_REF_LIBRARY/v7/K2_新包装与新孵化_参考原型库_v7_2026-11-10.html'
s=open(SRC,encoding='utf-8').read()

# ---------- payload ----------
pl_line_start=s.index('const payload = ')
i=s.index('{',pl_line_start); payload,end=json.JSONDecoder().raw_decode(s[i:]); pl_end=i+end

# ---------- 证据级（现有卡）----------
LOW_NOTE_MEDIA='事实来自媒体/平台频道转载的预告（IGN、GameTrailers、GameSpot 等），未逐条核到发行方原始来源；A/B 拿不准，按低一级标 B。'
LOW_NOTE_SEARCH='视频入口为公开搜索页或未指定具体版本，事实依据为商店/官网描述；视频本身未核定，按低一级标 B。'
LOW_NOTE_VAGUE='原文只写「公开资料/公开视频」，未写明是否官方来源；拿不准，按低一级标 B。'
DIR_EV={'k2-growth':('B',LOW_NOTE_VAGUE),'k2-rescue':('B','其中 Dome Keeper 事实取自 IGN 视频简介（媒体频道）；按卡内最低一级标 B。'),
 'k2-firepower':('A',''),'k2-supply':('A',''),'k2-cleanup':('A',''),'inc-storm':('A',''),'inc-tiles':('A',''),
 'inc-backpack':('B','事实取自 IGN 预告（媒体频道）；按低一级标 B。'),'inc-egg':('A',''),'inc-township':('A',''),'inc-cats':('A',''),
 'inc-hole':('B',LOW_NOTE_VAGUE),'inc-shoot-td':('A',''),'inc-aim':('A',''),'inc-head-slg':('A','')}
VID_EV={'v-bad-north':('B',LOW_NOTE_SEARCH),'v-mini-motorways':('B',LOW_NOTE_SEARCH),'v-factorio':('B',LOW_NOTE_SEARCH),
 'v-subnautica-search':('B',LOW_NOTE_SEARCH),'v-egg':('B',LOW_NOTE_SEARCH),'v-township':('B',LOW_NOTE_SEARCH),'v-cats':('B',LOW_NOTE_SEARCH),
 'v-dome-keeper':('B',LOW_NOTE_MEDIA),'v-dome-keeper-release':('B',LOW_NOTE_MEDIA),'v-they-are-billions':('B',LOW_NOTE_MEDIA),
 'v-backpack':('B',LOW_NOTE_MEDIA),'v-hitman-shadows':('B',LOW_NOTE_MEDIA),'v-holeio':('B',LOW_NOTE_VAGUE),'v-survivio':('B',LOW_NOTE_VAGUE)}
for v in payload['videos']:
    ev,note=VID_EV.get(v['id'],('A',''))
    v['evidence']=ev; v['evidence_note']=note
for d in payload['directions']:
    d['evidence'],d['evidence_note']=DIR_EV[d['id']]
title2dir={d['title']:d for d in payload['directions']}
vidmap={}
for v in payload['videos']: vidmap.setdefault(v['id'],v)

def badges(prio,ev,label=None):
    return f'<span class="badges"><span class="priority {prio.lower()}">优先级 {prio}</span><span class="ev ev-{ev}">证据 {label or ev}</span></span>'
def evnote(note): return f'<p class="small ev-note"><b>证据级说明：</b>{E(note)}</p>' if note else ''

# 方向卡
def patch_dir(m):
    block=m.group(0)
    t=re.search(r'<h3>(.*?)</h3>',block).group(1)
    d=title2dir[html.unescape(t)]
    block=block.replace('data-kind="direction"',f'data-kind="direction" data-evidence="{d["evidence"]}" data-dir-id="{d["id"]}"',1)
    block=re.sub(r'<span class="priority (p\d)">优先级 (P\d)</span>',lambda mm:badges(mm.group(2),d['evidence']),block,count=1)
    block=re.sub(r'(<p class="fact"><b>原作品事实：</b>.*?</p>)',lambda mm:mm.group(1)+evnote(d['evidence_note']),block,count=1,flags=re.S)
    return block
s=re.sub(r'<article class="card direction-card"[^>]*>\s*<div class="top">.*?<h3>.*?</h3>.*?<p class="fact">.*?</p>',patch_dir,s,flags=re.S)
# 视频卡
def patch_vid(m):
    block=m.group(0)
    full=re.search(r'data-video-id="([^"]+)"',block).group(1)
    vid=next(k for k in sorted(vidmap,key=len,reverse=True) if full.startswith(k+'-'))
    v=vidmap[vid]
    block=block.replace('data-kind="video"',f'data-kind="video" data-evidence="{v["evidence"]}"',1)
    block=re.sub(r'<span class="priority (p\d)">优先级 (P\d)</span>',lambda mm:badges(mm.group(2),v['evidence']),block,count=1)
    block=re.sub(r'(<p><b>参考原型事实：</b>.*?</p>)',lambda mm:mm.group(1)+evnote(v['evidence_note']),block,count=1,flags=re.S)
    return block
s=re.sub(r'<article class="card video-card"[^>]*>\s*<div class="top">.*?<p><b>参考原型事实：</b>.*?</p>',patch_vid,s,flags=re.S)
# 重新定位 payload（上面替换没动 script，但偏移变了）
pl_line_start=s.index('const payload = '); i=s.index('{',pl_line_start); _,end=json.JSONDecoder().raw_decode(s[i:]); pl_end=i+end

# ---------- W4 新卡 ----------
W4_EV_NOTE='原作事实为 UX 按 Google Play 商店描述归纳（A），量级为 ST 第三方估算，核心循环/剪法来自第三方玩家实机录屏连看；卡内来源混合，按最低一级标 B。改造逻辑一律 C（假设）。'
W4_VID_NOTE='第三方玩家/主播实机录屏（非官方渠道、非广告库）；A/B 拿不准，按低一级标 B。'
VTPL='''<article class="card video-card" id="video-{fid}" data-kind="video" data-evidence="B" data-video-id="{fid}" data-project="新孵化项目" data-priority="{prio}" data-search="{search}">
      <div class="top">{badges}<span class="kicker">{kicker}</span></div>
      <h4>{title}</h4><p class="small"><b>所属项目 / 方向：</b>新孵化项目 / {dtitle}</p>
      <p><b>参考原型事实：</b>{fact}</p>{evn}<p class="inference"><b>项目改造启发：</b>{insp}</p>
      <p class="small"><b>建议观察片段：</b>{observe}</p><a href="{url}" target="_blank" rel="noopener">观看公开视频 / 入口 ↗</a>
      <div class="video-mark"><span class="small"><b>标记：</b></span><button class="mark-btn" data-mark="未选">未选</button><button class="mark-btn" data-mark="已选">已选</button><button class="mark-btn" data-mark="高优先级">高优先级</button></div>
      <label class="video-field">备注 <input class="video-note" placeholder="例如：优先截取路线改道镜头"></label><label class="video-field">实际观察片段 <input class="video-observe" placeholder="例如：00:31–00:43"></label>
      <label class="video-field">目标助手 <select class="video-target"><option>Ignis</option><option>Sozai</option><option selected>Ignis / Sozai</option></select></label>
    </article>'''
TODO=[]  # 待补清单
new_dirs=[];new_vids=[];cards_html=[]
for pid in ORDER:
    it=ITEMS[pid]; seat=SEAT[pid]; prio=PRIO[pid]; did=f'inc-w4-{pid}'
    lq,advice,reform=PRODUCT[pid]
    dtitle=f'W4-{pid} {it["name"]} · {it["direction"]}'
    kept=pid in LOOP
    fact=f'【商店/描述归纳，未实机 30 分钟】{it["mech"]}。量级：{SCALE[pid]}。'
    loop=LOOP.get(pid,'待补（创意未连看；机制仅有 UX 商店归纳，见原作品事实）')
    hook=HOOK.get(pid,f'待补（创意未连看）。UX 建议首 3 秒【假设】：{it["first3"]}。')
    tags=[it['direction'],'W4 城建生存/注意力分配',seat]
    d=dict(id=did,project='新孵化项目',title=dtitle,priority=prio,system=f'{it["sub"]}（UX 分类）',tags=tags,
           scope='待补',play='待补',reference=it['name'],fact=fact,loop=loop,decisions='待补',inference=reform,hook=hook,
           videos=[],evidence='B',evidence_note=W4_EV_NOTE,w4=dict(seat=seat,learn=lq,advice=advice,clip=CLIP[pid],store=it['store']))
    TODO+= [(dtitle,'体验标签（Atlas）'),(dtitle,'原型复杂度'),(dtitle,'参与方式'),(dtitle,'关键取舍')]
    if not kept: TODO+=[(dtitle,'核心循环'),(dtitle,'买量/素材钩子（创意首 3 秒）'),(dtitle,'创意剪法')]
    if pid==70: TODO+=[(dtitle,'核心循环（片源缺口）')]
    vhtml=[]
    for n,(url,uxnote) in enumerate(it['vids'],1):
        vid=f'v-w4-{pid}-{n}'; fid=f'{vid}-{did}'
        if kept:
            j,cut,f3,show,flaw,watched,block=VID[(pid,n)]
            vfact=f'创意连看（{watched}）：日建夜守 {j}；视频可表现 {show}（创意判断）。'
            insp=f'剪辑用法【创意定，改造为假设】：首 3 秒 {f3}；需剪/裁：{flaw}；阻塞：{block}。'
            obs=f'剪辑时间点【创意定】：{cut}。（UX 原标：{uxnote}）'
        else:
            vfact=f'UX 2026-11-06 oembed 核链；创意未连看（{"等浩洋定单剪口径后补看" if pid==69 else "待浩洋拍板后补看"}）。'
            if pid==66 and n==1: vfact+='该片为 6 声道音频，补看前需补转码。'
            insp='待补'; obs=f'UX 建议观察段（未连看）：{uxnote}'
            TODO.append((f'{dtitle} / 测片 {pid}_{n}','项目改造启发'))
        vtitle=f'{it["name"]}｜W4 测片 {pid}_{n}（第三方实机录屏）'
        v=dict(id=vid,title=vtitle,category=it['direction'],priority=prio,direction=dtitle,url=url,observe=obs,fact=vfact,inspiration=insp,evidence='B',evidence_note=W4_VID_NOTE)
        new_vids.append(v); d['videos'].append(vid)
        search=' '.join([dtitle,'新孵化项目','W4',str(pid),seat,vtitle,it['direction']])
        vhtml.append(VTPL.format(fid=fid,prio=prio,search=E(search),badges=badges(prio,'B'),kicker=E(it['direction']+' · '+seat),title=E(vtitle),dtitle=E(dtitle),
            fact=E(vfact),evn=evnote(W4_VID_NOTE),insp=E(insp),observe=E(obs),url=E(url)))
    new_dirs.append(d)
    pending=' pending' if seat.startswith('待定') else ''
    dsearch=' '.join([dtitle,'新孵化项目',d['system'],*tags,it['name'],'W4',str(pid),*[x['title'] for x in new_vids if x['id'].startswith(f'v-w4-{pid}-')]])
    card=f'''<article class="card direction-card w4-card{pending}" id="dir-{did}" data-kind="direction" data-evidence="B" data-dir-id="{did}" data-project="新孵化项目" data-priority="{prio}" data-search="{E(dsearch)}">
      <div class="top">{badges(prio,'B')}<span class="kicker">W4 孵化候选 · {E(seat)}</span></div><h3>{E(dtitle)}</h3><div class="chips">{''.join(f'<span class="chip">{E(t)}</span>' for t in tags)}</div>
      <p class="meta"><b>玩法系统：</b>{E(d['system'])}<br><b>体验标签（Atlas）：</b>待补 · <b>原型复杂度：</b>待补 · <b>参与方式：</b>待补<br><b>学习门槛（产品初筛）：</b>{E(lq)}<br><b>参考原型：</b>{E(it['name'])}（{E(it['platform'])}；<a href="{E(it['store'])}" target="_blank" rel="noopener">商店页 ↗</a>）</p>
      <p class="fact"><b>原作品事实：</b>{E(fact)}</p>{evnote(W4_EV_NOTE)}<p class="inference"><b>项目改造启发：</b>{E(reform)}</p>
      <div class="w4box"><p><b>浩洋抽席（11-06 14:08）：</b>{'保留' if kept else '待定'}　<b>产品初筛（11-06）：</b>{E(advice)}</p><p><b>创意剪法（11-10）：</b>{E(CLIP[pid])}</p></div>
      <h4>核心循环</h4><p>{E(loop)}</p><h4>关键取舍</h4><p>待补</p><p><b>买量/素材钩子：</b>{E(hook)}</p>
      <details><summary>视频参考（{len(vhtml)} 个）</summary><div class="video-grid">{''.join(vhtml)}</div></details>
    </article>'''
    cards_html.append(card)

# ---------- 研究卡并入 ----------
rs=s.index('<section id="research-update">'); re_end=s.index('</section>',rs)+len('</section>')
research=s[rs:re_end]
arts=re.findall(r'<article class="card">.*?</article>',research,flags=re.S)
assert len(arts)==4
RS_META=[('rs-hole','P0','A/B'),('rs-active-td','P0','A'),('rs-aim','P0','A/B'),('rs-slg-ads','P1','A/B')]
rcards=[];rindex=[];payload['research']=[]
for art,(rid,prio,orig) in zip(arts,RS_META):
    low=max(re.findall('[ABC]',orig))
    note='' if orig==low else f'原标 {orig}：来源含官方/可玩页（A）与广告情报或行业拆解（B）；筛选按最低一级 {low}。'
    if rid=='rs-slg-ads': note+='月度投放信号与曝光数为第三方广告库估算。'
    title=re.search(r'<h3>(.*?)</h3>',art).group(1)
    kicker=re.search(r'<span class="kicker">(.*?)</span>',art).group(1)
    a=art.replace('<article class="card">',f'<article class="card research-card" id="{rid}" data-kind="research" data-project="新孵化项目" data-priority="{prio}" data-evidence="{low}">',1)
    a=re.sub(r'<span class="priority (p\d)">[^<]*</span>',badges(prio,low,orig if orig!=low else None),a,count=1)
    a=a.replace(f'<span class="kicker">{kicker}</span>',f'<span class="kicker">研究卡 · 2026-11-09 · {kicker}</span>',1)
    a=a.replace('</h3>','</h3>'+evnote(note) if note else '</h3>',1)
    rcards.append(a); rindex.append(f'<li><a href="#{rid}" data-goto="{rid}">{title}</a>（优先级 {prio} · 证据 {orig}）</li>')
    payload['research'].append(dict(id=rid,title=html.unescape(title),priority=prio,evidence=low,evidence_original=orig))
new_research=f'''<section id="research-update"><h2>新增原型与近期投放研究 · 2026-11-09（索引）</h2><p class="note">v7 起，这 4 张研究卡已并入「新孵化项目」页签，可与方向卡一起按优先级、证据级和关键词筛选；原文、来源链接与 A/B/C 标注全部保留。点击下方条目会切换到新孵化页签并定位。</p><ul class="source-list">{''.join(rindex)}</ul></section>'''
s=s[:rs]+new_research+s[re_end:]

# 已舍弃折叠列表
disc='<details class="discarded tab-only" data-project="新孵化项目" style="margin-top:16px"><summary>W4 已舍弃（2 款，不进卡片区）</summary><ul class="source-list">'+''.join(
    f'<li><b>W4-{pid} {E(n)}</b>（<a href="{E(u)}" target="_blank" rel="noopener">商店页 ↗</a>）：{E(r)}浩洋 11-06 抽席定舍弃。</li>' for pid,n,u,r in DISCARDED)+'</ul></details>'

# 插入到方向卡网格末尾
anchor='</details>\n    </article></div></section>\n<section><h2>工作区来源盘点与边界</h2>'
assert s.count(anchor)==1
s=s.replace(anchor,'</details>\n    </article>'+'\n'+'\n'.join(cards_html)+'\n'+'\n'.join(rcards)+'</div>'+disc+'</section>\n<section><h2>工作区来源盘点与边界</h2>',1)

# 来源盘点加 W4
s=s.replace('<li><b>NEO 资料（分离保留）</b>','<li><b>孵化 W4（v7 新增）</b>：/workspace/incubate/w4_round_20261106/ 下 DECISION.md（浩洋 11-06 抽席）、report_20261106.md 与 items.json（UX 候选）、product/w4_product_screen_20261106.html（产品初筛）、w4_clip_method_20261110.md/.html（创意剪法）；量级为 ST 估算，71 营收估数待数据岗核实、本页不引用。</li><li><b>NEO 资料（分离保留）</b>',1)

# ---------- payload 写回 ----------
payload['directions']+=new_dirs; payload['videos']+=new_vids
pj=json.dumps(payload,ensure_ascii=False).replace('</','<\\/')
pl_line_start=s.index('const payload = '); i=s.index('{',pl_line_start); _,end=json.JSONDecoder().raw_decode(s[i:])
s=s[:i]+pj+s[i+end:]

# ---------- 顶部、筛选、文案 ----------
s=s.replace('<title>K2 新包装与新孵化参考原型库 · 2026-11-09</title>','<title>K2 新包装与新孵化参考原型库 · v7 · 2026-11-10</title>',1)
CSS='.verbar{position:sticky;top:0;z-index:50;background:#111733;color:#fff;font-size:13px;padding:7px max(18px,calc((100vw - 1240px)/2));display:flex;gap:14px;align-items:center;flex-wrap:wrap}.verbar b{color:#7ff0e4}.verbar a{color:#cfd4ff}.badges{display:flex;gap:6px;align-items:center}.ev{font-size:11px;font-weight:800;padding:3px 8px;border-radius:999px}.ev-A{background:#dff1ff;color:#075985}.ev-B{background:#fff1d8;color:#8a5300}.ev-C{background:#f3e8ff;color:#6b21a8}.ev-note{margin:6px 0 0}.w4box{background:#f6f5ff;border:1px dashed #b9b3f5;border-radius:9px;padding:6px 11px;font-size:13px;margin-top:10px}.w4box p{margin:5px 0}.w4-card.pending{border-color:#f0c36d}.research-card{border-color:#9fd9d1}.changelog{background:#ffffff14;border-radius:10px;padding:6px 12px;margin-top:10px;max-width:950px}.changelog summary{color:#fff}.changelog li{font-size:13px}'
s=s.replace('</style>',CSS+'\n</style>',1)
VER='<div class="verbar" id="version-bar"><span>版本 <b>v7</b> · 2026-11-10</span><span>上一版 v6 · 2026-11-08</span><a href="#changelog">变更日志</a></div>'
CHANGELOG='''<details class="changelog" id="changelog"><summary>v7 变更日志（2026-11-10）</summary><ul>
<li>新增「证据级」筛选（A 官方商店/开发者页/可直接试玩或视频；B 广告库或行业拆解；C 我方推断/设计假设）。方向卡、视频卡、研究卡都标了证据级，可与项目页签、优先级、视频状态、搜索叠加；拿不准的按低一级标，并在卡上注明原因。导出 JSON/CSV 加「证据级」字段，原有字段不变。</li>
<li>新孵化页签并入孵化 W4：保留 64/65/67/70/71（65/71 主推，64/67 备选，70 备选·片源缺口）与待定 66/68/69（69 等浩洋定单剪口径），共 8 张方向卡、24 个视频卡，附产品初筛结论与创意剪法要点；72/73 只放「已舍弃」折叠列表。资料里没有的字段写「待补」。</li>
<li>11-09 的 4 张研究卡移入新孵化页签，可按优先级/证据级/关键词筛选；原研究区改为索引，来源与 A/B/C 标注保留。</li>
<li>顶部固定显示版本号与日期。localStorage 键 k2IncubationReferenceVideoMarksV1 不变，v6 的视频标记继续有效。</li></ul></details>'''
s=s.replace('<body><header>','<body>'+VER+'<header>',1)
s=s.replace('避免把外部机制误写成项目现有功能。</p></div></header>','避免把外部机制误写成项目现有功能。</p>'+CHANGELOG+'</div></header>',1)
s=s.replace('<b>当前库：</b>5 条 K2 新包装方向 + 10 条新孵化方向。','<b>当前库（v7）：</b>5 条 K2 新包装方向 + 18 条新孵化方向（含 W4 8 条）+ 4 张研究卡（11-09）。',1)
s=s.replace('新孵化项目（10）</button>','新孵化项目（18 + 研究 4）</button>',1)
EVBTN='<button class="ev-filter active" data-ev="all">全部证据级</button><button class="ev-filter" data-ev="A">证据 A</button><button class="ev-filter" data-ev="B">证据 B</button><button class="ev-filter" data-ev="C">证据 C</button>'
s=s.replace('<button class="video-filter active" data-video-filter="all">',EVBTN+'<button class="video-filter active" data-video-filter="all">',1)
s=s.replace('<p class="small">优先级是内部首轮验证顺序推断','<p class="small"><b>证据级：</b>A = 官方商店/开发者页面/可直接试玩或视频；B = 广告情报或行业拆解（含第三方估算、媒体转载、第三方实机录屏等拿不准的来源）；C = 针对 K2/新孵化的设计推断。卡片证据级只评「原作事实」栏的来源，「项目改造启发」一律属 C；拿不准按低一级标。方向卡在证据级筛选时，若其下有匹配的视频卡也会保留，以便看片。W4 卡的优先级按席位映射（主推 P0、备选 P1、待定 P2）。</p><p class="small">优先级是内部首轮验证顺序推断',1)
s=s.replace('<footer>K2 新包装与新孵化参考原型库 · 2026-11-09 · HTML only</footer>','<footer>K2 新包装与新孵化参考原型库 · v7 · 2026-11-10 · HTML only</footer>',1)

# ---------- JS ----------
s=s.replace("let activeProject='K2 新包装方向', selectedPriority='all', videoFilter='all', query='';","let activeProject='K2 新包装方向', selectedPriority='all', videoFilter='all', evFilter='all', query='';",1)
old_refresh=re.search(r'function refresh\(\)\{.*?\}\)\}\n',s,flags=re.S).group(0)
new_refresh="function evMatch(el){return evFilter==='all'||el.dataset.evidence===evFilter}\nfunction refresh(){document.querySelectorAll('[data-kind]').forEach(card=>{const text=(card.dataset.search||card.textContent||'').toLowerCase();const projectOk=card.dataset.project===activeProject;const pOk=selectedPriority==='all'||card.dataset.priority===selectedPriority;const qOk=!query||text.includes(query);const videoOk=card.dataset.kind!=='video'||videoFilter==='all'||(card.dataset.videoStatus||'未选')===videoFilter;const evOk=card.dataset.kind==='direction'?(evMatch(card)||[...card.querySelectorAll('.video-card')].some(evMatch)):evMatch(card);card.classList.toggle('hidden',!(projectOk&&pOk&&qOk&&videoOk&&evOk))});document.querySelectorAll('.tab-only').forEach(el=>el.classList.toggle('hidden',el.dataset.project!==activeProject))}\n"
s=s.replace(old_refresh,new_refresh,1)
s=s.replace("document.querySelector('#search').addEventListener('input'","document.querySelectorAll('.ev-filter').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('.ev-filter').forEach(x=>x.classList.remove('active'));b.classList.add('active');evFilter=b.dataset.ev;refresh()})); document.querySelectorAll('[data-goto]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();const t=document.querySelector('[data-project-tab=\"新孵化项目\"]');if(t)t.click();const el=document.getElementById(a.dataset.goto);if(el)el.scrollIntoView({behavior:'smooth',block:'start'})})); document.querySelector('#search').addEventListener('input'",1)
s=s.replace("目标助手:m.target||'Ignis / Sozai',标记状态:m.status}","目标助手:m.target||'Ignis / Sozai',标记状态:m.status,证据级:v.evidence||''}",1)
s=s.replace("'项目改造启发','目标助手','标记状态']","'项目改造启发','目标助手','标记状态','证据级']",1)
open(OUT,'w',encoding='utf-8').write(s)
json.dump(TODO,open('/workspace/tasks/K2_REF_LIBRARY/v7/todo_fields.json','w'),ensure_ascii=False,indent=1)
print('written',len(s),'todo',len(TODO))
