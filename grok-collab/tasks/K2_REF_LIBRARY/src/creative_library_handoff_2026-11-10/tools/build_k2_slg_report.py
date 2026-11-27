from pathlib import Path
from html import escape
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import mm

out=Path('output'); out.mkdir(exist_ok=True); (out/'pdf').mkdir(exist_ok=True)
font='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
fontb='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
pdfmetrics.registerFont(TTFont('Noto',font)); pdfmetrics.registerFont(TTFont('NotoB',fontb))

k2=[
 {'id':'beam','title':'Beam Rescue / 救援推进','system':'combat + command + defense','tags':'planning · spatial · risk · information · progression','scope':'medium','play':'solo','loop':'发现受困目标 → 规划救援路径/火力 → 打开通道 → 护送/转移 → 获得新单位或区域','decision':'先救谁；火力投入还是撤离安全；走短险路还是长安全路','hook':'光束锁定目标、路径被堵、一次救援改变战场'},
 {'id':'skull','title':'Skull Apocalypse Team RPG / 骷髅末日小队成长','system':'combat + progression + command','tags':'progression · risk · planning · information','scope':'medium → large','play':'solo','loop':'侦查废墟 → 选择小队/技能 → 突破敌群 → 带回资源/新角色 → 扩展营地','decision':'立即拿资源还是保留战力；英雄搭配；风险路线','hook':'小队 1→3→完整编制，敌人类型迫使换阵容'},
 {'id':'supply','title':'Tactical Base-to-Frontline / 基地到前线供给线','system':'building + automation + combat','tags':'planning · optimization · spatial · economy · risk','scope':'medium','play':'solo','loop':'建立生产点 → 铺设供给/运输 → 前线推进 → 线路被打断 → 改线或升级防守','decision':'扩产还是先护线；走更短线路还是更安全线路','hook':'供给线断裂→一处改线→前线颜色立即扩大'},
]
new=[
 {'title':'潮汐闸门·洪水城市','system':'grid city + hazard','tags':'disaster · spatial · planning · countdown · rescue','scope':'small','play':'solo','loop':'读水位→护医院/电站→铺防线/泵→洪峰→保人口换资源','decision':'保关键建筑 vs 扩排水','ref':'Frostpunk','url':'https://store.steampowered.com/app/323190/Frostpunk/'},
 {'title':'断桥车队·路线护送','system':'node map + convoy','tags':'route · escort · resource tradeoff','scope':'small','play':'solo','loop':'侦察→短险路/长安全路→遭遇→修车/换道→营地','decision':'救难民拖速 vs 保燃料','ref':'Mini Metro','url':'https://www.minimetro.io/index.html'},
 {'title':'微型要塞·可见攻击预判','system':'grid tactics + defense','tags':'preview · counter · building protection','scope':'small','play':'solo','loop':'放单位/障碍→读攻击箭头→调位→结算→升级','decision':'保核心建筑还是换位吃伤害','ref':'Into the Breach','url':'https://store.steampowered.com/app/590380/Into_The_Breach/'},
 {'title':'岛屿轮防·逐岛守城','system':'wave defense + island map','tags':'minimal RTS · waves · defense migration · roguelite','scope':'small','play':'solo','loop':'招募建塔→夜袭→撤退/守住→带遗产升级','decision':'守当前岛还是带资源撤退','ref':'Bad North','url':'https://www.badnorth.com/welcome'},
 {'title':'瓦砾拼城·有限地块组合','system':'tile building + objectives','tags':'puzzle building · connectivity · spatial efficiency','scope':'small','play':'solo','loop':'看手牌→旋转放置→完成任务→解锁','decision':'立即完成任务 vs 留接口','ref':'Dorfromantik','url':'https://store.steampowered.com/app/1455840/Dorfromantik/'},
 {'title':'风暴迁城·赛季殖民','system':'roguelite city builder','tags':'migration · short run · inheritance · risk','scope':'medium','play':'solo','loop':'采集→满足需求→风暴前达标→继承科技','decision':'舒适度换产能 vs 安全撤离','ref':'Against the Storm','url':'https://store.steampowered.com/app/1336490/Against_the_Storm/'},
 {'title':'感染围城·噪声与视野','system':'base building + infection waves','tags':'zombies · visibility · noise · auto combat','scope':'small','play':'solo','loop':'扩电网→采集→控噪声→预警→守波→修复','decision':'高产噪声设施 vs 低产静默','ref':'They Are Billions','url':'https://store.steampowered.com/app/644930/They_Are_Billions/'},
]

def svg_loop(items, color='#6d5dfc'):
    w=980; h=170; gap=18; bw=(w-gap*(len(items)+1))/len(items)
    rects=[]
    for i,t in enumerate(items):
        x=gap+i*(bw+gap)
        rects.append(f'<rect x="{x:.1f}" y="38" width="{bw:.1f}" height="74" rx="14" fill="#fff" stroke="{color}" stroke-width="2"/><text x="{x+bw/2:.1f}" y="68" text-anchor="middle" font-size="17" fill="#172033">{escape(t)}</text><text x="{x+bw/2:.1f}" y="92" text-anchor="middle" font-size="12" fill="#667085">{i+1:02d}</text>')
        if i<len(items)-1:
            rects.append(f'<path d="M{x+bw+4:.1f} 75h{gap-8}" stroke="{color}" stroke-width="3" marker-end="url(#a)"/>')
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="玩法循环"><defs><marker id="a" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L6,3 z" fill="{color}"/></marker></defs>'+''.join(rects)+f'<path d="M{w-40} 128H40" stroke="#c8c5ff" stroke-width="2" stroke-dasharray="7 7"/><text x="{w/2}" y="154" text-anchor="middle" font-size="13" fill="#667085">反馈改变下一轮决策</text></svg>'

html=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>K2 与新 SLG 前期玩法方向报告</title><style>
:root{{--bg:#f7f7fb;--ink:#172033;--muted:#667085;--line:#e4e7ec;--brand:#6d5dfc;--brand2:#16a3a3;--card:#fff}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,"Noto Sans SC",sans-serif;line-height:1.6}}header{{padding:42px max(20px,calc((100vw - 1180px)/2));background:linear-gradient(135deg,#1f2555,#6d5dfc);color:#fff}}main{{max-width:1180px;margin:auto;padding:24px}}h1{{font-size:42px;line-height:1.15;margin:0 0 12px}}h2{{margin-top:34px}}.sub{{opacity:.86;max-width:760px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}}.card{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px;box-shadow:0 10px 26px rgba(18,22,56,.06)}}.pill{{display:inline-block;padding:4px 9px;border-radius:999px;background:#efedff;color:#5146cc;font-size:12px;margin:3px 4px 3px 0}}.bar{{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0}}button,select{{font:inherit;padding:9px 12px;border:1px solid var(--line);border-radius:10px;background:#fff}}button.active{{background:var(--brand);color:#fff}}.flow{{background:#fbfbff;border:1px solid #e2e0ff;border-radius:16px;padding:10px;margin:12px 0}}.note{{border-left:4px solid var(--brand2);padding:10px 14px;background:#f0fffd;border-radius:8px}}a{{color:#5146cc}}footer{{max-width:1180px;margin:30px auto;padding:24px;color:var(--muted);font-size:13px}}.hidden{{display:none!important}}@media(max-width:600px){{h1{{font-size:31px}}main{{padding:16px}}}}
</style></head><body><header><div style="max-width:1180px;margin:auto"><div style="letter-spacing:.12em;font-size:12px;opacity:.8">GAMEPLAY ATLAS × K2 / SLG</div><h1>K2 当前素材方向与新 SLG 前期玩法</h1><p class="sub">把玩法筛选从“像哪款游戏”改成可验证字段：系统、标签、复杂度、循环、取舍、参数与素材表现点。</p></div></header><main><section class="card"><h2>先看结论</h2><div class="note">第一轮优先验证：<b>救援推进</b>、<b>基地到前线供给线</b>、<b>可见攻击预判</b>。它们最容易在 3 秒危机 + 1 个操作 + 1 个反馈中讲清楚，也最适合从 K2 现有“Beam Rescue / 末日小队 / 供给线”继续延展。</div><div class="bar"><span class="pill">system → tags → scope → play</span><span class="pill">核心循环 → 关键取舍 → 买量钩子</span></div></section><section><h2>K2 当前主要方向</h2><div class="grid">'''
for k in k2:
    html+=f'''<article class="card k2"><h3>{escape(k['title'])}</h3><div>{''.join(f'<span class="pill">{escape(x.strip())}</span>' for x in k['tags'].split('·'))}</div><p><b>系统：</b>{escape(k['system'])}<br><b>原型：</b>{escape(k['scope'])} / {escape(k['play'])}</p><div class="flow">{svg_loop(k['loop'].split(' → '))}</div><p><b>关键取舍：</b>{escape(k['decision'])}</p><p><b>素材钩子：</b>{escape(k['hook'])}</p></article>'''
html+='''</div></section><section><h2>新 SLG 前期玩法方向</h2><div class="bar"><button class="active" data-filter="all">全部</button><button data-filter="small">Small</button><button data-filter="medium">Medium</button><button data-filter="rescue">救援/护送</button><button data-filter="defense">防守/预判</button><button data-filter="builder">建造/经营</button></div><div id="new-grid" class="grid">'''
for n in new:
    cats=('small ' if n['scope']=='small' else 'medium ')+('rescue ' if any(x in n['title'] for x in ['洪水','车队']) else '')+('defense ' if any(x in n['title'] for x in ['要塞','轮防','感染']) else '')+('builder ' if any(x in n['title'] for x in ['拼城','迁城','洪水']) else '')
    html+=f'''<article class="card new-card" data-cat="{cats}"><h3>{escape(n['title'])}</h3><div><span class="pill">{escape(n['system'])}</span><span class="pill">{escape(n['scope'])}</span><span class="pill">{escape(n['play'])}</span></div><p><b>标签：</b>{escape(n['tags'])}</p><div class="flow"><b>循环：</b>{escape(n['loop'])}</div><p><b>关键取舍：</b>{escape(n['decision'])}</p><p><b>参考：</b><a href="{n['url']}" target="_blank">{escape(n['ref'])}</a></p><small style="color:#667085">“SLG 前期化”部分是基于机制可视化程度的推断，不是该作品原始功能的直接证明。</small></article>'''
html+='''</div></section><section class="card"><h2>Gameplay Atlas 标签如何转成内部筛选</h2><div class="grid"><div><h3>体验标签</h3><p>planning 规划 · timing 时机 · precision 精确 · risk 风险 · spatial 空间 · information 信息 · economy 经济 · progression 成长 · optimization 优化 · randomness 随机 · dexterity 操作</p></div><div><h3>筛选公式</h3><p><b>主系统</b> + <b>AND 标签</b> + <b>原型复杂度</b> + <b>参与方式</b> + <b>循环/取舍</b>。多标签必须同时命中，避免把“题材相似”误判成“机制相似”。</p></div></div></section><section class="card"><h2>第一轮验证矩阵</h2><ol><li>救援推进：同一题材做“救援目标可见 / 不可见”对照。</li><li>供给线：同一场景做“短险路 / 长安全路”对照。</li><li>可见攻击预判：同一战斗做“预告箭头 / 不预告”对照。</li></ol><p class="note">每条只保留一个核心机制，15 秒内完成：危机（3 秒）→ 玩家操作（5 秒）→ 反馈/成长（5 秒）→ 下一步悬念（2 秒）。</p></section><section class="card"><h2>来源与边界</h2><p>K2 规则与项目边界来自现有 GitHub / 工作区记录；Gameplay Atlas 负责提供标签与筛选方法。外部参考来自公开页面：Frostpunk、Mini Metro、Into the Breach、Bad North、Dorfromantik、Against the Storm、They Are Billions、Rail Guard、Steel Republic Rail Defender、OrderlyWorld、Powerplay 等。外部产品的“适合做 SLG 前期素材”是机制可视化推断，不是买量数据结论。</p></section></main><footer>报告版本：2026-11-06 · 仅用于内部研究与原型筛选</footer><script>document.querySelectorAll('[data-filter]').forEach(b=>b.onclick=()=>{{document.querySelectorAll('[data-filter]').forEach(x=>x.classList.remove('active'));b.classList.add('active');const f=b.dataset.filter;document.querySelectorAll('.new-card').forEach(c=>c.classList.toggle('hidden',f!=='all'&&!c.dataset.cat.includes(f)))}})</script></body></html>'''
Path('output/K2_SLG_GameplayAtlas_Report_2026-11-06.html').write_text(html,encoding='utf-8')

styles=getSampleStyleSheet(); styles.add(ParagraphStyle(name='CNTitle',fontName='NotoB',fontSize=22,leading=28,textColor=colors.HexColor('#1f2555'),spaceAfter=8)); styles.add(ParagraphStyle(name='CNHead',fontName='NotoB',fontSize=15,leading=20,textColor=colors.HexColor('#5146cc'),spaceBefore=10,spaceAfter=6)); styles.add(ParagraphStyle(name='CNBody',fontName='Noto',fontSize=9.5,leading=15,spaceAfter=5)); styles.add(ParagraphStyle(name='CNSmall',fontName='Noto',fontSize=7.5,leading=11,textColor=colors.HexColor('#667085')))
doc=SimpleDocTemplate('output/pdf/K2_SLG_GameplayAtlas_Report_2026-11-06.pdf',pagesize=A4,rightMargin=15*mm,leftMargin=15*mm,topMargin=15*mm,bottomMargin=15*mm)
story=[Paragraph('K2 当前素材方向与新 SLG 前期玩法',styles['CNTitle']),Paragraph('Gameplay Atlas 规则版 · 2026-11-06',styles['CNSmall']),Spacer(1,6),Paragraph('<b>结论：</b>第一轮优先验证救援推进、基地到前线供给线、可见攻击预判。三者最适合用“3 秒危机 → 1 个操作 → 1 个反馈”表达，也最贴合 K2 现有 Beam Rescue / 末日小队 / 供给线基线。',styles['CNBody'])]
story += [Paragraph('一、K2 当前主要方向',styles['CNHead'])]
for k in k2:
    story += [Paragraph(k['title'],styles['CNHead']),Paragraph(f"系统：{k['system']}；标签：{k['tags']}；原型：{k['scope']} / {k['play']}",styles['CNBody']),Paragraph('循环：'+k['loop'],styles['CNBody']),Paragraph('关键取舍：'+k['decision'],styles['CNBody']),Paragraph('素材钩子：'+k['hook'],styles['CNBody'])]
story += [PageBreak(),Paragraph('二、新 SLG 前期玩法方向',styles['CNHead'])]
for n in new:
    story += [Paragraph(n['title'],styles['CNHead']),Paragraph(f"系统：{n['system']}；标签：{n['tags']}；原型：{n['scope']} / {n['play']}",styles['CNBody']),Paragraph('循环：'+n['loop'],styles['CNBody']),Paragraph('关键取舍：'+n['decision'],styles['CNBody']),Paragraph(f"参考：{n['ref']} - {n['url']}",styles['CNSmall'])]
story += [PageBreak(),Paragraph('三、Gameplay Atlas 筛选规则转译',styles['CNHead']),Paragraph('筛选层级：玩法系统 → 系统族 → 原型复杂度（small/medium/large）→ 原型参与方式（solo/cooperative/competitive）→ 体验标签（AND 交集）→ 关键词搜索与排序。',styles['CNBody']),Paragraph('标签定义：planning 规划；timing 时机；precision 精确控制；risk 风险取舍；spatial 空间；information 信息判断；economy 经济分配；progression 成长；optimization 优化；randomness 随机；dexterity 操作。',styles['CNBody']),Paragraph('四、第一轮验证矩阵',styles['CNHead']),Paragraph('1）救援推进：救援目标可见 / 不可见；2）供给线：短险路 / 长安全路；3）可见攻击预判：预告箭头 / 不预告。每条只保留一个机制，15 秒内完成危机、操作、反馈、悬念。',styles['CNBody']),Paragraph('来源边界：K2 基线来自既有 GitHub/工作区记录；外部参考来自公开页面；SLG 前期化是基于机制可视化程度的推断，不是买量数据结论。',styles['CNBody'])]
def footer(canvas,doc):
    canvas.saveState(); canvas.setFont('Noto',7); canvas.setFillColor(colors.HexColor('#667085')); canvas.drawString(15*mm,8*mm,'K2 × Gameplay Atlas · 内部研究版'); canvas.drawRightString(A4[0]-15*mm,8*mm,f'{doc.page}'); canvas.restoreState()
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print('generated')
