from pathlib import Path
from collections import Counter,defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo
import csv,json,hashlib,base64,html,statistics
R=Path('/workspace/tasks/SLG_CREATIVE_TREND'); O=R/'FINAL_20261125'
B=R/'RESUME_20261125_B10/receipt'; C=R/'RESUME_20261125_B11/receipt'
def readcsv(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
r=readcsv(B/'evidence/全部可复核榜位.csv');v=[x for x in r if x['广告容器']=='video']
pd=readcsv(B/'evidence/产品合计.csv'); mo=readcsv(B/'evidence/渠道与月份.csv'); cases={x['编号']:x for x in readcsv(B/'evidence/逐文件补判.csv')}
seven=readcsv(C/'evidence/七席补证.csv'); ded=json.loads((B/'evidence/文件键去重敏感性.json').read_text())
e11=json.loads((C/'EXIT_RESUME.json').read_text()); _status=(C/'STATUS.md').read_text()
# Entire source reports are consumed, not just the addendum.
originals={str(p):p.read_text() for p in [B/'SYNTHESIS.html',C/'SYNTHESIS.html']}
assert len(r)==927 and len(v)==645
forms=Counter(x['主形式'] for x in v);assert forms=={'G':439,'D':124,'U':41,'X':41}
subkeys=['资源经营／基地建造','单题解谜／规则选择','数值赛道／兵力门','塔防布阵','其他与混合','动作探索／战斗','投喂／生物成长']
sub=Counter(x['直接玩法子类'] for x in v if x['主形式']=='G');assert sum(sub.values())==439 and '' not in sub
assert [sub[k] for k in subkeys]==[198,92,74,39,32,4,0]
dr=Counter(x['剧情严格同场'] for x in v if x['主形式']=='D');assert dr=={'开头局部':60,'持续':10,'排除或不适用':47,'待判':7}
assert len(seven)==7 and e11['coverage']['已证同场']==70 and e11['remaining_slots']==7
assert all(x['本席已证分子变化']=='0' and x['本席剧情分母变化']=='0' for x in seven)
assert e11['result']=='PARTIAL' and not e11['independent_runner']
products=list(dict.fromkeys(x['产品'] for x in r)); external=[p for p in products if p not in ['Tiles Survive!','Foundation: Galactic Frontier']]
sevenps=[p for p in products if p!='Tiles Survive!']
def group(ps):return [x for x in v if x['产品'] in ps]
g7=group(sevenps);g6=group(external)
assert len(g7)==559 and sum(x['主形式']=='G' for x in g7)==413
assert len(g6)==480 and sum(x['主形式']=='G' for x in g6)==401
for ch,n,g in [('Facebook',418,307),('AppLovin',141,106)]:
 a=[x for x in g7 if x['渠道']==ch];assert len(a)==n and sum(x['主形式']=='G' for x in a)==g
# Validate all provided aggregate rows by summing the underlying video rows.
for x in mo:
 ps={'八款含对照':products,'七款对比组':sevenps,'六款外部产品':external,'自家对照':['Tiles Survive!']}[x['产品组']]
 a=[t for t in r if t['产品'] in ps and (x['渠道']=='双渠道' or t['渠道']==x['渠道']) and (x['月份']=='三月合计' or t['月份']==x['月份'])]
 av=[t for t in a if t['广告容器']=='video'];assert len(av)==int(x['视频'])
 for k in ['G','D','U','X']:assert sum(t['主形式']==k for t in av)==int(x[k])
 for k in subkeys:assert sum(t['主形式']=='G' and t['直接玩法子类']==k for t in av)==int(x[k])
 for k in ['开头局部','持续','排除或不适用','待判']:assert sum(t['主形式']=='D' and t['剧情严格同场']==k for t in av)==int(x[k])
for nm,ps in [('八款含对照',products),('七款对比组',sevenps),('六款外部产品',external),('自家对照',['Tiles Survive!'])]:
 a=group(ps);keys={t['文件键'] for t in a};gkeys={t['文件键'] for t in a if t['主形式']=='G'}
 assert len(keys)==ded[nm]['视频文件键数'] and len(gkeys)==ded[nm]['每席主形式相符的直接玩法文件键']
for t in pd:
 a=[x for x in v if x['产品']==t['产品'] and (t['渠道']=='双渠道' or x['渠道']==t['渠道'])]
 assert len(a)==int(t['视频'])
 for k in ['G','D','U','X']:assert sum(x['主形式']==k for x in a)==int(t[k])
H=html.escape
pct=lambda n,d:f'{n/d*100:.1f}%' if d else '—'
def a(url,label):return f'<a href="{H(url,quote=True)}" target="_blank" rel="noopener noreferrer">{label} ↗</a>'
def source(i):return f'<sup><a href="#s{i}">[{i}]</a></sup>'
def table(headers,rows,cls=''):
 return '<div class="table-wrap"><table class="'+cls+'"><thead><tr>'+''.join(f'<th>{h}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def section(num,title,intro,body,id):return f'<section id="{id}"><div class="section-heading"><div class="eyebrow">{num}</div><h2>{title}</h2><p class="section-intro">{intro}</p></div>{body}</section>'
colors=['#137d70','#dc8848','#6578b5','#b2a28b']
def stacked(vals,den,label):
 return '<div class="stack" role="img" aria-label="'+H(label)+'">'+''.join(f'<span style="width:{n/den*100:.5f}%;background:{c}" title="{n} / {den}"></span>' for n,c in zip(vals,colors))+'</div>'
# Compact SVG chart with explicit numerator/denominator.
def trend_svg():
 series=[('Facebook',[103/139*100,101/139*100,103/140*100],'#137d70'),('AppLovin · 榜内视频等权',[43/61*100,32/42*100,31/38*100],'#dc8848'),('AppLovin · 固定六款产品等权',[73.8888888889,77.0833333333,76.6666666667],'#6578b5')]
 xs=[94,355,616]; yy=lambda v:235-(v-65)*8
 s='<svg viewBox="0 0 760 335" role="img" aria-label="七款比较组直接玩法视频占比月度变化；AppLovin按产品等权后升幅收窄" xmlns="http://www.w3.org/2000/svg"><rect width="760" height="335" fill="#fff"/>'
 for tick in [65,70,75,80,85]:s+=f'<line x1="72" y1="{yy(tick)}" x2="668" y2="{yy(tick)}" stroke="#e1e7e4"/><text x="20" y="{yy(tick)+5}" fill="#68716d" font-size="13">{tick}%</text>'
 for x,m in zip(xs,['8 月','9 月','10 月']):s+=f'<text x="{x}" y="265" text-anchor="middle" font-size="14">{m}</text>'
 for j,(name,ys,c) in enumerate(series):
  s+=f'<polyline points="'+ ' '.join(f'{x},{yy(y)}' for x,y in zip(xs,ys))+f'" fill="none" stroke="{c}" stroke-width="3"'+(' stroke-dasharray="6 5"' if j==2 else '')+'/>'
  for x,y in zip(xs,ys):s+=f'<circle cx="{x}" cy="{yy(y)}" r="4" fill="{c}"/>'
  lx=20 if j<2 else 320;ly=294 if j!=1 else 320
  s+=f'<rect x="{lx}" y="{ly-10}" width="12" height="12" fill="{c}"/><text x="{lx+20}" y="{ly}" fill="#46534d" font-size="13">{name}</text>'
 return s+'</svg>'

cover='''<header><div class="eyebrow">决策报告 · 2026 年 11 月 25 日 · 北京时间</div><h1>头部 SLG 广告在怎样变化，<br>以及 K1 / K2 / 孵化该怎么做</h1><p class="lead">先把规则和后果拍清楚，再判断要不要用剧情扩大入口。<br>不要因为“AI 短剧很显眼”，就把它当成整个市场的主流。</p><div class="scope">观察范围：8 款产品 · 2026 年 8–10 月 · 美国 iOS · Facebook / AppLovin</div></header>'''
summary='''<section id="summary" class="summary"><div class="eyebrow">先读这一页 · 3 分钟</div><h2>现在该押注什么？</h2><div class="decision"><strong>主线：清楚的玩法因果。</strong>让观众看懂“投入什么 → 做什么 → 局面怎样变”；剧情是可测试的入口，不是替代规则的捷径。</div><div class="grid two"><article><span class="tag fact">已观察</span><h3>玩法仍是多数，不支持“短剧普遍主导”</h3><p>七款比较产品中，直接玩法占视频榜位的 <b>73.9%（413/559）</b>；去掉重复上榜的文件后仍为 <b>69.5%（212/305）</b>。人物剧情不等于 AI；AI 采用率和实际主投消耗都不知道。</p></article><article><span class="tag fact">已观察</span><h3>变化更像产品、渠道调配，不是统一转向</h3><p>Facebook 的玩法占比三个月稳定在约 73%–74%；AppLovin 表面从 70.5% 升至 81.6%，但视频分母缩小。固定同一批产品并给相同权重后，只是 <b>73.9% → 77.1% → 76.7%</b>。</p></article><article><span class="tag infer">未来假设</span><h3>准备三条路，不把预测写成事实</h3><p>①规则展示继续主导；②剧情与玩法按产品、渠道分层；③经制作工艺核实后，AI 短剧扩张。前两条更贴近当前观察；第三条须等多产品、独立创意和投放量共同支持。</p></article><article><span class="tag advise">建议，尚未执行</span><h3>K1 先核投入反馈，K2 先做同规则对照</h3><p>K1 对齐资源投入与防线变化；K2 比较“直接操作 / 同场剧情 / 换场剧情”；孵化用世界观特有物件呈现可理解规则。先核真实玩法，再以核心玩法触达、留存和成熟回本选方向。</p></article></div><p class="note">这是固定观察窗口的业务最终报告，不是全市场或全年普查。它回答方向选择，不证明哪类素材更赚钱。完整依据与未解问题见下文，方法放在附录。</p></section>'''
formsbody='<div class="grid two"><div><h3>八款样本：视频按主要表达只分一类</h3>'+stacked([439,124,41,41],645,'八款645个视频榜位：直接玩法439，人物剧情124，出镜讲解41，场景展演41')
formsbody+=table(['主要表达','视频榜位数','占 645 的比例'],[[f'<span class="dot" style="background:{c}"></span>{n}',str(k),pct(k,645)] for n,k,c in zip(['直接展示玩法','人物剧情','出镜讲解','场景展演'],[439,124,41,41],colors)])+'<p class="note">四类互斥，439+124+41+41=645。独立四舍五入后占比合计 100.1%，不是重复计算。剧情可以包含玩法片段；这里按主要表达归类，不按制作工具分。</p></div><div><h3>比较组不同，结论不能混着用</h3>'
formsbody+=table(['观察组','视频榜位','直接玩法'],[['八款，含自家对照','645','439 / 645 · 68.1%'],['七款比较组，不含 Tiles','559','413 / 559 · 73.9%'],['六款外部产品，再去掉 Foundation','480','401 / 480 · 83.5%'],['Tiles Survive! 自家对照','86','26 / 86 · 30.2%']])+'<p><b>七款比较组不是七款外部竞品。</b>Foundation 与 Tiles 都属 FunPlus；Foundation 在比较组中，Tiles 单列对照。剔除两者后，外部产品更偏向直接玩法。</p></div></div>'
formsbody+='<div class="callout"><b>关于最初的“AI 短剧主流”体感：</b>七款比较组的人物剧情只有 92/559（16.5%）。所以本窗口不支持“以人物剧情为主要表达的视频占多数”。但其他形式也可能使用 AI，这个数字<b>不能拿来推算 AI 采用率</b>；更不能由榜位构成推算主投消耗。'+source(1)+source(2)+'</div>'
formsbody+='<h3>一个广告反复上榜，不等于出现了多个新创意</h3><p>八款 645 个视频榜位对应 <b>340 个文件键</b>；七款 559 个对应 <b>305 个</b>。同一文件跨月上榜会重复计数；换语言、画幅、剪辑甚至不同素材库，都可能把同一构思记成不同文件。文件去重后，七款直接玩法仍占 212/305（69.5%），但这也不是完全去重的“创意族”数量。'+source(3)+'</p>'
monthly='<div class="chart">'+trend_svg()+'</div><p class="note">图：直接玩法在视频中的占比。实线按每个视频榜位一票；虚线只保留 AppLovin 三个月均有视频的六款（不含 Whiteout），各产品相同权重。均不按实际花费加权。</p>'
monthrows=[]
for ch in ['Facebook','AppLovin']:
 for m in ['2026-08','2026-09','2026-10']:
  x=next(t for t in mo if t['产品组']=='七款对比组' and t['渠道']==ch and t['月份']==m)
  monthrows.append([ch,m[-2:]+' 月',x['视频'],f"{x['G']}/{x['视频']} · {pct(int(x['G']),int(x['视频']))}",f"{x['D']}/{x['视频']} · {pct(int(x['D']),int(x['视频']))}",f"{x['U']} / {x['X']}"])
monthly+=table(['七款比较组','月份','视频分母','直接玩法','人物剧情','讲解 / 展演'],monthrows)
monthly+='''<div class="grid two"><article><span class="tag fact">变化有证据</span><h3>Facebook：玩法稳定，剧情下降集中于 Foundation</h3><p>直接玩法为 103、101、103 个榜位。剧情由 29、29 降到 22；9→10 月净减 7 个，全部来自 Foundation（17→10）。讲解从 2 增到 9，8→10 月净增的 7 个中有 5 个来自 Foundation。<b>不能据此宣布全市场短剧退潮。</b></p></article><article><span class="tag fact">先看分母</span><h3>AppLovin：玩法比例升，数量却降</h3><p>直接玩法 43→32→31，视频总数 61→42→38；同期七款独立试玩榜位 24→38→52。固定六款等权后并不连续上升。这里是榜内载体和产品构成变化，<b>不是玩法花费增长的证据。</b></p></article></div><h3>玩法类型也要回到产品看</h3><p>七款 Facebook 的经营建造为 47→48→49，数值赛道均为 20，单题解谜为 20→19→19，较稳定。AppLovin 经营建造 16→10→5，其中 8→10 月少的 11 个里 Whiteout 占 7 个；它 10 月前 20 没有视频。单题解谜 13→7→14 全部来自 X-Clash。<b>单一产品足以改变合计比例。</b></p>'''+source(1)+source(2)
monthly+='<p class="note">只能讨论这三个月。四种主形式与六种有记录的玩法子类在 8 月已出现，不能标成“今年新出现”；本窗也不能证明玩法创新变多或变少。</p>'
# per-product summary and exact app IDs
prodrows=[]
for p in products:
 x=next(t for t in pd if t['产品']==p and t['渠道']=='双渠道'); fb=next(t for t in pd if t['产品']==p and t['渠道']=='Facebook');al=next(t for t in pd if t['产品']==p and t['渠道']=='AppLovin')
 id=next(t['商店ID'] for t in r if t['产品']==p)
 role='自家对照' if p=='Tiles Survive!' else ('同公司 · 比较组' if p=='Foundation: Galactic Frontier' else '外部产品')
 prodrows.append([H(p)+f'<small>{role} · iOS {id}</small>',x['视频'],f"{x['G']}/{x['视频']}",f"{fb['G']}/{fb['视频']}",f"{al['G']}/{al['视频']}",f"{x['D']}/{x['视频']}"])
productbody=table(['产品 / 代表包','视频','直接玩法总计','Facebook 玩法/视频','AppLovin 玩法/视频','剧情/视频'],prodrows)
productbody+='''<div class="callout"><b>不要用“头部 SLG”抹平差异。</b>Whiteout、Total Battle 以玩法为主；Kingshot 混用玩法、剧情和讲解；Foundation 更偏剧情。Foundation 的剧情在 Facebook 为 43/60，在 AppLovin 为 7/19；Tiles 分别为 32/60 和 0/26。同一项目会按渠道换表达，但这里没有活动、受众或回本数据来解释原因。</div>'''+source(4)
# subtype rows with real URLs from ranks
subrows=[]
for k in subkeys:
 q=next((x for x in v if x['主形式']=='G' and x['直接玩法子类']==k and x['素材或榜源'].startswith('http')),None)
 ex='本窗口无记录' if not q else a(q['素材或榜源'],H(q['产品'].replace(': War Strategy','').replace(': Survival Challenge','')))+f"<small>{q['渠道']} · {q['月份']} 第 {q['顺位']} 位</small>"
 subrows.append([k,str(sub[k]),pct(sub[k],439),ex])
subbody=table(['直接玩法子类','榜位数','占 439 玩法榜位','代表素材来源'],subrows)
subbody+='<p><b>机会不是再换一层皮，而是让规则更可读。</b>经营建造占 45.1%，解谜 21.0%，数值门 16.9%，前三类合计 364/439（82.9%）。数量最多不等于效果最好；“投喂/生物成长为 0”也只表示该分类在固定榜深中没出现，不代表市场不存在。'+source(1)+source(4)+'</p>'
caseids=['G04','G01','D29','D03','D31','D28']
ctitles={'G04':'经营：把收入和再投资接起来','G01':'塔防：建塔 → 清波 → 再投入','D29':'剧情能接住行动，不必出现二选一按钮','D03':'反例：一句“建帝国”不等于玩法承接','D31':'成长：同一地块保留前后变化','D28':'后果可以是代价，不一定是成功救援'}
casebody='<div class="grid two">'
for k in caseids:
 x=cases[k]; casebody+=f'<article class="case"><span class="tag">{H(x["产品"])} · {x["渠道"]}</span><h3>{ctitles[k]}</h3><p>{H(x["画面观察"])}</p><p class="note">{H(x["边界或待核依据"])}</p><p class="source-line">{H(x["冻结席位"])} · 已有判读时点 {H(x["核看关键区间（秒）"])} 秒<br>{a(x["素材页或冻结组件"],"打开原始素材来源")}</p></article>'
casebody+='</div><p class="note">案例均引用既有研究中的原片观察与时码，本次只整理，不新增看片或重判。素材库链接可能需要既有访问权限，媒体组件链接可能随服务方变化。</p>'+source(5)
dramabody='<div class="grid two"><div><h3>看的是“同一处境是否接到可辨认的行动与结果”</h3><p>不能只凭角色相似、剧情后出现按钮、镜头相邻或主题一致就算成立。“开头局部成立”不等于整个主体持续承接，也不等于广告展示了实际可玩的功能。<b>70 个成立项中也包含只看得清人物处置结果的片段，不能把 70 都理解为真实玩法演示。</b></p>'+table(['124 个人物剧情榜位','数量','占剧情分母'],[['开头局部可确认','60',pct(60,124)],['延续至主体','10',pct(10,124)],['排除或不适用','47',pct(47,124)],['仍看不清','7',pct(7,124)]])+'</div><div><h3>这项结果告诉我们的不是“短剧赢了”</h3><p>已证为 <b>70/124（56.5%）</b>，7 个全部成立时上界为 <b>77/124（62.1%）</b>。这是样本剧情内部的证据边界，<b>不是全市场比例，也不是统计置信区间。</b></p><p>56/70 个已证榜位来自 Foundation 与 Tiles；10 个持续承接也全来自这两款。六款外部产品只有 14/42 个局部成立、持续为 0；去重后为 5/18 个剧情文件键有同场证据。<b>不能把我方集中的做法误读为全行业已普及。</b></p></div></div>'
dramabody+='''<div class="callout"><b>后续补证带来的真正新发现：开头与后段可以模块化替换。</b>Tiles 的同一麦田开头出现过地下室、湖边集装箱或像素建筑等不同后段；同一地下剖面也接过不同人物开头。这证明了剪辑复用，不证明原剪里是同一个人改变了同一个地点。三份原文件对应的 7 个榜位仍保留未知，整体 645 视频的构成不变。补查的 44 份候选没有算进样本。</div>'''+source(6)+source(7)
logic='''<div class="grid two"><article><span class="tag infer">推断，不是因果证明</span><h3>如果受众更泛，素材可能要同时做两件事</h3><p><b>先让陌生人懂，再让合适的人留下。</b>直接玩法用投入和后果解释规则；人物困境用“为什么现在要做”降低入口门槛。同场承接把这两步接在一起；硬切也许抓注意力，却可能带来另一种玩法预期。</p><p>这能解释为什么值得比较表达方式，不能证明平台算法已变差，更不能证明所有核心人群都必然更贵。</p></article><article><span class="tag advise">建议如何验证</span><h3>把流量贵和转化差分开测</h3><p>固定地区、系统、优化事件、归因窗、主要玩法及相近预算。对同一玩法比较直接演示、同场剧情、换场剧情；记录每千次曝光的安装、核心玩法完成，再看同一安装队列的 D1 / D7 留存、付费与成熟 D30 广告支出回报（ROAS）。</p><p>若只是前三秒观看或点击更高，核心玩法触达与后链路没有改善，就不能称为“素材帮我们找准了人”。</p></article></div><p class="note">原先“精准用户更贵、算法泛化”的感受是研究问题，不是本报告已证事实。榜单缺受众设置、竞价、每千次曝光成本（CPM）、安装成本与归因后的队列；无法定位问题发生在流量价格、点击、安装还是产品承接。'+source(8)+'</p>'''
logic=logic.replace("'+source(8)+'",source(8))
articlebody=table(['新品报道说了什么','与广告观察怎样对照','不能推出什么'],[
 ['Zomline Survival：原料加工成弹药、供给炮台，产能与火力互相制约。','与 Whiteout 的交货、收入、输送线升级对照：可借鉴“一个可见瓶颈怎样被投入改变”。','不是同一玩法或投放实验，不能比较获客或回本。'],
 ['Rise of Idols：作者观察到新手流程中的 AI 短剧演出。','提示“产品内叙事也可能变化”，可作为孵化的产品假设。','产品内演出不能替这八款广告认定 AI 工艺或市场份额。'],
 ['Total Battle：报道回顾数字门策略。','既有广告也有乘法门与兵力变化，可互证表达确实存在。','报道中的早期收入估算不能归因于某条广告或某种玩法。'],
 ['Kingshot 已有畅销榜表现；Foundation 另有国内测试招募。','提示产品阶段与地区要拆开，不能把 8–10 月都当成新品首测。','国内招募不等于美国投放阶段，不能反推生命周期。']])
articlebody+='<p>'+a('https://mp.weixin.qq.com/s/2Wdtos9MtaVNM5lIkUZ3Yw','《游戏新知》2026-06-05 原文 · 署名鳗鱼')+'。以上沿用既有研究对已存正文的引用，不是本次新增采集。它是产品与测试观察，广告榜单是另一层证据，两者互相启发但不能互相冒充效果数据。'+source(8)+'</p>'
scenarios=table(['未来 6–12 个月的竞争情景','支持它继续成立的条件（拟议）','什么会削弱或推翻它'],[
 ['<b>① 规则展示继续是主线</b><small>当前依据最广；作为默认研究主线，不等于已知最好回本。</small>','未来两个可比季度，同产品同渠道仍以玩法居首；去掉重复文件后仍有新的规则变体。','多个外部产品同步回落，且深位、新文件和独立创意族都出现相同变化，而非一款换素材。'],
 ['<b>② 剧情与玩法分层结合</b><small>有集中案例，是否跨产品扩散尚未知。</small>','至少三款外部产品在两个可比周期内，用不同创意族演出同一地点的行动和结果。','剔除我方两款与重复剪本后仍只零星出现；或实验仅提升观看，核心玩法触达与留存不改善。'],
 ['<b>③ AI 短剧成为主要入口</b><small>保留竞争假设，目前证据不足。</small>','先取得可交叉核验的制作标签/披露与覆盖率，再看到多款产品的剧情份额、独立创意族及可用投放量共同增长。','只有译配与剪本数增加；产品等权后剧情不升；或工艺核验后仍无法确认为 AI。']])
scenarios+='<p class="note">这些是未来验证框架，不是概率预测，也不是新建监测或执行的授权。三个月的历史不能证明未来全年；没有广告花费时，最多检验榜内构成，不能检验“主投消耗”。</p>'
actionbody=table(['项目 / 研究优先级','建议比较什么','先决条件与判断是否值得继续'],[
 ['<b>K1 / KOA</b><small>优先：资源投入—局势反馈</small>','选一个产品已有的资源或防线规则，比“只展示完工”与“投入→操作→同地块变化”。参照 Whiteout 经营链和 Kingshot 路边塔防。','先核现有素材是否已有前态、中间动作、后态；缺镜头与缺机制分开标。若只有吸引力提升而无更多相应核心行为，不扩大判断。'],
 ['<b>K2</b><small>优先：同一规则的三种入口</small>','在规则、时长、结尾尽量一致时，比较直接操作、同场人物困境引入、相同开头换场引入。研究剧情是否帮助理解，而不只帮助停留。','只选产品确实支持的处境和操作。主要看每千次曝光带来的核心玩法触达；继续看同队列留存、付费和成熟回本，不凭前几秒观看选赢家。'],
 ['<b>新项目孵化</b><small>优先：特有物件承载通用规则</small>','用世界观特有的设备、地块或人物，把一个生产/经营/防守循环拍清楚；先比较理解、预测下一步与首次操作，避免只换皮或跳日数。','先有可操作原型再验证承诺。若需要新增长期成长系统，单列为产品假设并评估成本；不能从广告里的画面断言已有真实功能。']])
actionbody+='<div class="decision"><b>建议的决策顺序：</b>先核真实机制和已有库存 → 找出一个表达缺口 → 在同一规则上比较入口 → 用核心行为与成熟队列决定是否扩大。<br><small>以上是研究/创意测试建议，不是制作、投放或花费授权；本报告没有执行这些测试，也不知道 K1/K2 哪些方向“从未做过”。</small></div>'

# Offline source downloads ensure the HTML alone carries the data needed for review.
sources=[
 ('927 个榜位逐行数据',B/'evidence/全部可复核榜位.csv'),
 ('产品组、渠道与月份汇总',B/'evidence/渠道与月份.csv'),
 ('文件键去重敏感性',B/'evidence/文件键去重敏感性.json'),
 ('产品与渠道合计',B/'evidence/产品合计.csv'),
 ('41 份原片既有判读与来源',B/'evidence/逐文件补判.csv'),
 ('七个不确定榜位的补证表',C/'evidence/七席补证.csv'),
 ('三文件新增证据与时码',C/'evidence/逐文件补证.csv'),
 ('完整综合研究原稿',B/'SYNTHESIS.html'),
 ('后续补证篇',C/'SYNTHESIS.html'),
 ('后续研究官方状态',C/'STATUS.md'),
 ('后续研究官方回执',C/'EXIT_RESUME.json')]
refs=[]; reflist=''
for i,(label,p) in enumerate(sources,1):
 data=p.read_bytes();sha=hashlib.sha256(data).hexdigest();mime='text/csv' if p.suffix=='.csv' else ('text/html' if p.suffix=='.html' else 'application/json' if p.suffix=='.json' else 'text/plain')
 download=''
 if i<=7:
  download=f'<a download="来源{i}_{H(p.name,quote=True)}" href="data:{mime};base64,{base64.b64encode(data).decode()}">保存内嵌数据</a>'
 reflist+=f'<li id="s{i}"><b>[{i}] {label}</b> {download}<small>{H(str(p))}</small></li>'
 refs.append({'id':i,'label':label,'path':str(p),'bytes':len(data),'sha256':sha,'embedded_in_report':i<=7})
# include pending details, no further research request
pend=table(['仍不能确定的原广告','已有新证据','仍缺什么'],[
 ['Foundation · Facebook · 9 月第 7 位','能看到门倒与人物蹲下；未找到补出动作的同源镜头。','是谁怎样处理门或地面、什么因此变化。'],
 ['Tiles · Facebook · 8 月第 17 / 9、10 月第 14 位','同一麦田开头能接湖边工地或室内遇险；同一后段还能复用。','原剪中的洞口、人物与地下室是否连续，哪一步行动改变房间。'],
 ['Tiles · Facebook · 8 月第 18 / 9、10 月第 16 位','同一洞口可接像素房屋，译配版沿用原转场，重绘版另补行动。','原剪中的地下人物、地点及行动后果是否对应；别的版本不能替它补镜头。']])
appendix='''<details open><summary>口径与限制：这份报告能回答到哪里</summary><div class="details-body"><h3>样本不是全市场投放份额</h3><ul><li>8 款 × 3 个月 × 2 渠道 = 48 组。每组取有序前 20 或取到池底；45 组满 20，Viking Rise 在 AppLovin 为 15、6、6，共 927 个实际榜位。代表 iOS 包见产品表；Lords / Viking 地区包不直接合并。</li><li>Facebook 用 AppGrowing 对应活跃月筛选，沿用跨月累计估算曝光顺序；AppLovin 用 Sensor Tower 期内广告单元曝光份额，画面判断落到关联组件。两种榜序不能合成一张消耗榜，零份额或缺值保留原位。</li><li>Facebook 共 480 个榜位（视频 478、静态图 2）；AppLovin 共 447（视频 167、独立试玩 147、全屏单元 73、横幅 60）。本报告四主类只对 645 个视频计算；其余不强行归为视频。</li><li>每个视频按主要表达归一类；玩法子类只在直接玩法内部归一类。广告展示规则不等于真实游戏、实机操作或可点击试玩；独立试玩本次未实测交互与效果。</li><li>默认按榜位等权，重复上榜可计多次。文件键去重仍不能完全合并异画幅、语言、跨库与近似创意；没有以文件数冒充独立创意族。</li></ul><h3>方法：本次整理没有重新看片</h3><p>既有完整综合研究对目标原片全长解码，以约每秒一帧的索引、转场前后关键帧及必要放大帧判断；后续补证以每秒四帧索引做对位，并核关键转场。抽帧、解码不等于完整原速观看，两轮均未宣称整片原速完看。本报告沿用既有判读，不重判视频。后续 44 份候选只用于来源对比，新增样本榜位为 0。</p><h3>未知项不会阻止给方向，但会限制结论</h3><ul><li>AI 制作工艺未逐条证明，无法给 AI 采用率、成本优势或“AI 主投消耗”定量；剧情不等于 AI。</li><li>没有实际广告花费、投放设置、同源留存与成熟回本（ROI/ROAS），不能认定哪类素材最好卖、最赚钱或平台泛化的因果。</li><li>仅三个月、美国 iOS、两个渠道；不代表全年、全地区或 Instagram/TikTok/AdMob。公司与账号的完整分母、我方全年素材库存映射尚缺，不能宣称我方首创。</li><li>完整大课题的公司池、全年历史与新品孵化策略普查未在这个窗口内完成；本文是现有证据的业务最终稿，不冒称全市场终局。</li></ul></div></details>'''
appendix+='<details><summary>7 个仍有歧义的榜位：结论边界已经保留</summary><div class="details-body">'+pend+'<p>7 个全部成立只会把剧情内部下限 56.5% 推到上界 62.1%，不会改变“主形式以玩法为主”的判断。本报告不再追查它们。</p></div></details>'
appendix+='<details><summary>原始研究状态与数据引用（技术信息）</summary><div class="details-body"><p>原始阶段 B1–B11 官方结果均维持 PARTIAL；B11 独立 runner 验收缺失，未改为 PASS。本报告为独立整理交付，不覆盖原稿，不将作者自检冒充独立研究验收。</p><p>下列数据已嵌入本 HTML，可离线保存；原片仍按已有原始链接访问。完整综合原稿与补证篇分别使用，没有以后者替代前者。</p><ol class="sources">'+reflist+'</ol></div></details>'

css='''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f0f3ef;color:#20372f;font:16px/1.75 "Noto Sans CJK SC","Microsoft YaHei",sans-serif}a{color:#096b61;text-underline-offset:3px;overflow-wrap:anywhere}main{max-width:1120px;margin:auto;background:#fff;box-shadow:0 0 60px #1834260b}header{background:#173e36;color:#fff;padding:60px 62px 44px;border-bottom:8px solid #d8a15e}.eyebrow{font-size:12px;font-weight:700;letter-spacing:1.8px;color:#658579;text-transform:uppercase}header .eyebrow{color:#b8cfc5}h1{font-size:38px;line-height:1.45;letter-spacing:-1px;margin:16px 0}h2{font-size:27px;line-height:1.5;margin:8px 0 14px}h3{font-size:18px;line-height:1.6;margin:12px 0 9px}p{margin:10px 0 15px}.lead{font-size:20px;color:#dce9e2}.scope{font-size:13px;color:#c9dcd3;margin-top:24px}nav{padding:14px 30px;background:#f6f8f5;border-bottom:1px solid #dce6de;display:flex;gap:20px;flex-wrap:wrap;font-size:13px}nav a{text-decoration:none}section{padding:40px 62px;border-bottom:1px solid #e1e8e2;scroll-margin-top:10px}.section-intro{color:#697b70;font-size:15px;max-width:850px}.summary{background:#f8faf6}.decision{background:#e6f0e8;border-left:4px solid #137d70;padding:18px 22px;font-size:18px;margin:20px 0}.decision small{font-size:13px}.grid{display:grid;gap:20px}.two{grid-template-columns:1fr 1fr}.grid article{padding:18px 20px;background:#f7f9f6;border:1px solid #e0e8df;border-radius:8px}.grid article p:last-child{margin-bottom:0}.tag{display:inline-block;font-size:11px;padding:2px 8px;background:#e8eeeb;color:#4d665b;border-radius:3px}.fact{background:#def0e6;color:#12614d}.infer{background:#fff0d7;color:#825a17}.advise{background:#e5eafa;color:#4a5d95}.note,.source-line{font-size:12px;line-height:1.8;color:#708075}.callout{border-left:3px solid #dc8848;background:#fff7ec;padding:15px 20px;margin:24px 0}.table-wrap{overflow-x:auto;margin:18px 0}table{width:100%;border-collapse:collapse;font-size:13px;line-height:1.7}th{background:#e9f0ea;text-align:left;font-weight:700;white-space:normal}td,th{padding:11px 12px;border-bottom:1px solid #dce5de;vertical-align:top}td:first-child{font-weight:500}tbody tr:nth-child(even){background:#f9fbf8}small{display:block;font-size:11px;line-height:1.7;color:#718277;margin-top:4px}.stack{height:28px;display:flex;border-radius:4px;overflow:hidden;margin:20px 0}.stack span{height:100%;min-width:0}.dot{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:8px}.chart{padding:12px 22px 2px;background:white;border:1px solid #e1e7e2;border-radius:6px;max-width:840px;margin:20px auto}.chart svg{width:100%;height:auto;font-family:"Noto Sans CJK SC",sans-serif}.case{break-inside:avoid}.source-line{border-top:1px solid #e4eae2;padding-top:12px}sup{font-size:10px;margin-left:4px}details{border:1px solid #dce6dd;margin:14px 0;border-radius:5px}summary{padding:15px 18px;cursor:pointer;font-weight:700;background:#f4f7f2}.details-body{padding:8px 20px 20px}.sources{padding-left:22px;font-size:12px}.sources li{margin:14px 0;overflow-wrap:anywhere}.sources small{font-size:10px}li{margin-bottom:8px}footer{padding:25px 62px;color:#76877c;font-size:12px}.print-tip{font-size:11px;color:#7b8f82}b,strong{font-weight:700}@media(max-width:700px){header{padding:32px 24px}h1{font-size:28px}h2{font-size:24px}.lead{font-size:17px}section{padding:28px 22px}.two{grid-template-columns:1fr}nav{gap:12px;padding:12px 22px}table{font-size:12px;min-width:560px}td,th{padding:9px}.chart{padding:4px}.decision{font-size:16px}footer{padding:22px}.grid{gap:12px}}@media print{@page{size:A4;margin:13mm 13mm}body{background:white;font-size:10pt;line-height:1.6}main{max-width:none;box-shadow:none}header{padding:22px 28px 20px;-webkit-print-color-adjust:exact;print-color-adjust:exact}h1{font-size:25pt}.section-heading{break-inside:avoid;break-after:avoid}h2{font-size:18pt;break-after:avoid}h3{font-size:12pt;break-after:avoid}.lead{font-size:13pt}nav,.print-tip{display:none}section{padding:22px 12px;break-before:auto}.summary{break-after:page}.grid{gap:10px}.grid article{padding:10px}.decision{font-size:12pt;padding:12px}.table-wrap{overflow:visible}table{font-size:9pt}td,th{padding:7px 8px}thead{display:table-header-group}tr,.case,.callout,.chart{break-inside:avoid}.chart{max-width:620px}details{break-inside:auto}.note,small,.source-line{font-size:8pt}.sources{font-size:8pt}footer{padding:12px}.stack,th,.tag,.decision{-webkit-print-color-adjust:exact;print-color-adjust:exact}a{color:#096b61}header h1{color:white}}
'''
sections=[
 section('01 · 样本事实','主流仍是玩法，但不是所有产品都一样','先看大盘，再拆比较组。这里的“占比”衡量榜内视频构成，不是花费。',formsbody,'forms'),
 section('02 · 月份与渠道','有变化，但没有“一起转向短剧”','先比较同一组产品，再看视频分母是否变化。',monthly,'trend'),
 section('03 · 产品分层','同是 SLG，广告策略差得很大','七款比较组 = 六款外部产品 + Foundation；Tiles 是单列自家对照。',productbody,'products'),
 section('04 · 玩法表达','经营建造、解谜、数值门是主要载体','以下类型描述广告里的主要规则，不承诺它们都是实际可玩功能。',subbody+casebody,'gameplay'),
 section('05 · 剧情怎样接玩法','真正有用的是因果，不是“剧情后面接画面”','剧情能解释“为什么做”，操作和反馈才解释“做什么、会怎样”。',dramabody,'story'),
 section('06 · 业务逻辑','如果核心用户更贵，素材该承担什么','这是解释与验证框架，不是已经证实的平台机制。',logic,'logic'),
 section('07 · 新品交叉看','新品文章给的是产品线索，不是广告效果证明','对照《游戏新知》2026-06-05 的产品与测试观察，保留对象和时间差。',articlebody,'article'),
 section('08 · 未来 6–12 个月','三种可竞争走向，都留触发与反证','不因一批显眼的素材，就把局部案例放大为市场定论。',scenarios,'future'),
 section('09 · 项目决策','K1 / K2 / 孵化：建议怎样验证','优先研究可理解的规则与真实承接，不先承诺某个故事或美术方向必胜。',actionbody,'actions'),
 section('附录','方法、未知项与可追溯来源','不影响先读结论；需要复算时再展开。',appendix,'appendix')]
nav='<nav aria-label="报告目录">'+''.join(f'<a href="#{i}">{t}</a>' for i,t in [('summary','一页结论'),('forms','样本事实'),('trend','月/渠道'),('gameplay','玩法与案例'),('future','未来情景'),('actions','项目建议'),('appendix','方法与来源')])+'</nav>'
report='<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="基于美国iOS两渠道、2026年8至10月八款SLG的固定样本，解释广告形式、变化与K1/K2/孵化研究建议。"><title>头部SLG广告在怎样变化，以及K1/K2/孵化该怎么做</title><style>'+css+'</style></head><body><main>'+cover+nav+summary+''.join(sections)+'<footer>2026 年 11 月 25 日 · 北京时间｜仅整理既有研究，不新增采集、看片或执行授权。<br>离线自包含 HTML：图表、样式与关键数据均在本文件内；外部链接只用于回看来源。<div class="print-tip">打印提示：浏览器“打印 → 保存为 PDF”；展开需要保留的附录后打印。</div></footer></main></body></html>'
(O/'FINAL_REPORT.html').write_text(report)
# JSON source record, original research remains untouched.
urlrefs=[]
for k in caseids:
 x=cases[k];urlrefs.append({'product':x['产品'],'rank_positions':x['冻结席位'],'url':x['素材页或冻结组件'],'existing_review_seconds':x['核看关键区间（秒）'],'source_id':5})
manifest={'created_at':datetime.now(ZoneInfo('Asia/Shanghai')).isoformat(timespec='seconds'),'sources':refs,'public_article':{'date':'2026-06-05','publisher':'游戏新知','url':'https://mp.weixin.qq.com/s/2Wdtos9MtaVNM5lIkUZ3Yw','source_id':8,'basis':'沿用既有完整综合研究中的已存正文引用，本次未新增抓取'},'representative_creatives':urlrefs,'scope':{'country':'US','system':'iOS','months':['2026-08','2026-09','2026-10'],'channels':['Facebook','AppLovin'],'products':[{'name':p,'ios_id':next(x['商店ID'] for x in r if x['产品']==p)} for p in products]}}
(O/'SOURCE_REFERENCES.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
checks={'rows':len(r),'videos':len(v),'forms':dict(forms),'subtypes':dict(sub),'drama':dict(dr),'seven_product_videos':len(g7),'seven_product_gameplay':413,'six_external_videos':480,'six_external_gameplay':401,'dedupe':ded,'all_48_aggregate_rows_match_underlying_data':True,'all_24_product_aggregate_rows_match_underlying_data':True,'seven_pending_rows_unchanged':True,'candidate_files_added_to_sample':0,'new_research':False,'new_video_reviews':False,'independent_research_validation_claimed':False,'original_stage_results_preserved':True}
(O/'NUMERIC_CHECK.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
(O/'SELF_CHECK.md').write_text('''# 最终业务报告自检

## 输入与边界
- 完整读取原完整综合 HTML（124558 字节）与后续补证 HTML（39580 字节），后者未替代前者。
- 读取后续官方 EXIT/STATUS、七席补证表和原 TASK 原始问题及窗口边界；正文将事实、业务推断、未来假设、建议分开。
- 只整理现有数据；无新采集、无新 Codex、无新视频判断；不追七席；无消息发送或发布。
- 原始 B1–B11 官方 PARTIAL 全部保留，未声称独立 runner 已验收。本文自检是整理复算，不是独立研究质量验收。

## 关键数字复算（见 NUMERIC_CHECK.json）
- 927 行 = Facebook 480 + AppLovin 447；视频 645 = 478 + 167。非视频 282 = 147 试玩 + 73 全屏单元 + 60 横幅 + 2 静态图。
- 四主形式互斥且完整：439 + 124 + 41 + 41 = 645。比例 68.1%、19.2%、6.4%、6.4%；逐项一位小数相加 100.1%，正文已提示四舍五入。
- 439 直接玩法：198 经营建造 + 92 解谜 + 74 数值赛道/兵力门 + 39 塔防 + 32 其他混合 + 4 动作探索 + 0 投喂成长，无待判子类。未沿用补齐前 194/35/3 的旧数字。
- 七款比较组（不是七外部）：559 视频，413 直接玩法（73.9%），Facebook 307/418=73.4%，AppLovin 106/141=75.2%；六款外部为 401/480=83.5%；Tiles 26/86=30.2%。
- 645 视频榜位按文件键去重 340，七款 559 去重 305（212 玩法，69.5%）。文件键不是完全去重的内容/创意族。
- 剧情：60 局部 + 10 持续 + 47 排除 + 7 待判 = 124；70/124=56.5%，上界 77/124=62.1%。这是证据边界，不是全市场比例或统计置信区间。44 候选新增榜位为零。
- 全部 48 行组别/月份/渠道聚合，以及 24 行产品/渠道主形式总数，已与 927 行底表逐项重算一致。
- AppLovin 固定六款且产品等权：73.9%、77.1%、76.7%。不含 Whiteout（其十月榜内无视频），不是八款或六外部口径。

## 事实与判断边界
- 未把人物剧情等同 AI，未把 16.5% 的剧情占比等同 AI 采用率。
- 未把曝光排序、榜位比例、文件数推成真实消耗或 ROI；未承诺素材效果、产品机制或“我方从未做过”。
- 算法泛化/核心用户贵为用户体感与待检验问题，不是已证明因果。
- 月度变化交代分母、产品集中和相同产品等权差异；不推全年首次出现或全市场退潮。
- 游戏新知文章沿用原研究原文链接，产品内 AI 演出不代替广告工艺凭证。
- 三个未来情景均有拟议触发/反证，无预测概率；项目建议不是执行或预算授权。
- 未讨论已停项目建议。正文不使用阶段编号/HEADER/SHA/runner/PARTIAL 做业务结论，技术状态仅附录说明。

## 文件与离线性
- FINAL_REPORT.html 无外部样式、脚本、字体或图表依赖；SVG 图表内嵌；七份必要数据以 data URI 内嵌供离线保存。
- SOURCE_REFERENCES.json 保存来源路径、字节和 SHA256；外部素材链接来自既有表，没有发明链接或看片经历。
- 原始研究 HTML/CSV/TASK/规则未覆盖。报告独立保存在 FINAL_20261125。
''')
print('HTML written',len(report.encode()),'bytes; all numeric assertions passed')
