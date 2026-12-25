#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, hashlib, html, re
from pathlib import Path

items = json.loads(Path("/workspace/incubate/w10_round_20261218/items.json").read_text(encoding="utf-8"))
oemb = json.loads(Path("/workspace/incubate/w10_round_20261218/oembed.json").read_text(encoding="utf-8"))
SRC = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_23/K2_新包装与新孵化_参考原型库_v8.3.23_2026-12-18.html")
OUTDIR = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_24")
OUT = OUTDIR / "K2_新包装与新孵化_参考原型库_v8.3.24_2026-12-18.html"
WEEK_LIB = "待定·切割切片/加工成型"
# UX 筛选建议：主推 125/124/126 为 P0；甜点制作/装饰 127/128/129 为 P1；130–133（下滑/近窗弱/2D 待判/Steam 题材对照）为 P2
PRIO = {125:"P0",124:"P0",126:"P0",127:"P1",128:"P1",129:"P1",130:"P2",131:"P2",132:"P2",133:"P2"}
OFFICIAL_AUTHORS = {"CrazyLabs Games","AZGames"}

def esc(s): return html.escape(s or "", quote=True)
def ev_for_vid(vid): return "A" if oemb.get(vid, {}).get("author") in OFFICIAL_AUTHORS else "B"

def card_html(x):
    pid = x["id"]; pr = PRIO[pid]; prl = pr.lower(); name = x["name"]; d = x["D"]
    title = "W10-%s %s · %s" % (pid, name, d)
    did = "inc-w10-%s" % pid
    search = " ".join([title, "新孵化项目", d, x["C"], WEEK_LIB, "候选", name, "W10", str(pid)])
    scale = x["scale"]
    fact = "【商店/描述归纳，未实机 30 分钟】%s。量级：%s。分类：%s。画面：%s。发行：%s。UX 备注：%s。" % (
        x["mech"], scale, x["stc"], x["K"], x["pub"], x["note"].rstrip("。"))
    ev_note = "原作事实为 UX 按 Google Play / Steam 商店描述归纳（A），量级为 Sensor Tower 第三方月度估算或 Steam recommendations（B）；视频为 2026-12-18 外网检索 + oembed 核链，建议剪辑段未逐帧核；产品尚未初筛。卡内来源混合，按最低一级标 B。改造/包装一律属 C（假设）。"
    infer = x["pack"].rstrip("。").removeprefix("假设：") + "。产品尚未初筛，本卡状态为候选，改造逻辑待产品回。"
    vids = x["vids"]; vhtml = []
    for i,(vid,clip) in enumerate(vids, start=1):
        ev = ev_for_vid(vid)
        ev_vnote = "发行商或官方渠道预告/官方短片（oembed 作者 %s）；oembed 2026-12-18 返回 200。" % oemb.get(vid,{}).get("author") if ev=="A" else "第三方玩家/主播实机或未标明官方渠道；A/B 拿不准，按低一级标 B。剪辑段为 UX 建议、未逐帧核。"
        if vid == "p3L9pcvkoIE":
            ev_vnote += " yt-dlp 提示不可用，但 oembed 返回 200、观看页 playabilityStatus 为 OK，可访问性待创意复核。"
        vsearch = " ".join([title, "新孵化项目", "W10", str(pid), "候选", name, "｜W10 测片 %s_%s" % (pid,i), d])
        vhtml.append("""<article class="card video-card" id="video-v-w10-%(pid)s-%(i)s-inc-w10-%(pid)s" data-kind="video" data-evidence="%(ev)s" data-video-id="v-w10-%(pid)s-%(i)s-inc-w10-%(pid)s" data-project="新孵化项目" data-priority="%(pr)s" data-search="%(vsearch)s">
      <div class="top"><span class="badges"><span class="priority %(prl)s">优先级 %(pr)s</span><span class="ev ev-%(evl)s">证据 %(ev)s</span></span><span class="kicker">%(d)s · 候选</span></div>
      <h4>%(name)s｜W10 测片 %(pid)s_%(i)s</h4><p class="small"><b>所属项目 / 方向：</b>新孵化项目 / %(title)s</p>
      <p><b>参考原型事实：</b>UX 2026-12-18 oembed 核链（返回 200）。建议剪辑段（未逐帧核）：%(clip)s。创意未连看。UX 建议视频可表现：%(vis)s（待创意判）。</p><p class="small ev-note"><b>证据级说明：</b>%(ev_vnote)s</p><p class="inference"><b>项目改造启发：</b>UX 包装【假设】：%(pack)s 产品尚未初筛。</p>
      <p class="small"><b>建议观察片段：</b>UX 建议观察段（未逐帧核）：%(clip)s</p><a href="https://www.youtube.com/watch?v=%(vid)s" target="_blank" rel="noopener">观看公开视频 / 入口 ↗</a>
      <div class="video-mark"><span class="small"><b>标记：</b></span><button class="mark-btn" data-mark="未选">未选</button><button class="mark-btn" data-mark="已选">已选</button><button class="mark-btn" data-mark="高优先级">高优先级</button><button class="mark-btn" data-mark="已排除">已排除</button></div>
      <label class="video-field">备注 <input class="video-note" placeholder="例如：优先截取路线改道镜头"></label><label class="video-field">实际观察片段 <input class="video-observe" placeholder="例如：00:31–00:43"></label>
      <label class="video-field">目标助手 <select class="video-target"><option>Ignis</option><option>Sozai</option><option selected>Ignis / Sozai</option></select></label>
    </article>""" % dict(pid=pid,i=i,ev=ev,evl=ev.lower(),pr=pr,prl=prl,d=esc(d),name=esc(name),title=esc(title),vsearch=esc(vsearch),clip=esc(clip),vis=esc(x["vis"]),ev_vnote=esc(ev_vnote),pack=esc(x["pack"].removeprefix("假设：")),vid=esc(vid)))
    body = """<article class="card direction-card w10-card" id="dir-%(did)s" data-kind="direction" data-evidence="B" data-dir-id="%(did)s" data-project="新孵化项目" data-priority="%(pr)s" data-search="%(search)s">
      <div class="top"><span class="badges"><span class="priority %(prl)s">优先级 %(pr)s</span><span class="ev ev-B">证据 B</span></span><span class="status st-cand">候选</span><span class="kicker">W10 孵化候选 · 候选</span></div>
      <h3>%(title)s</h3><div class="chips"><span class="chip">%(C)s</span><span class="chip">%(d)s</span><span class="chip">%(WEEK)s</span><span class="chip">候选</span></div>
      <p class="meta"><b>玩法系统：</b>%(d)s（UX 分类）<br>
      <b>体验标签（Atlas）：</b>待补（词表未冻结，本版不新造） · <b>原型复杂度：</b>待补 · <b>参与方式：</b>待补<br>
      <b>学习门槛（产品初筛）：</b>待产品初筛<br>
      <b>状态：</b>候选<br>
      <b>参考原型：</b>%(name)s（%(plat)s；<a href="%(link)s" target="_blank" rel="noopener">商店页 ↗</a>）</p>
      <p class="fact"><b>原作品事实：</b>%(fact)s</p>
      <p class="small ev-note"><b>证据级说明：</b>%(ev_note)s</p>
      <p class="inference"><b>项目改造启发：</b>%(infer)s</p>
      <h4>核心循环</h4><p>待补（创意未连看；机制仅有 UX 商店归纳，见原作品事实）。</p><h4>关键取舍</h4><p>待补</p>
      <p><b>买量/素材钩子：</b>待补（创意未连看）。UX 建议首 3 秒【假设】：%(f3)s。剪辑段为建议，未逐帧核。</p>
      <details open><summary>视频参考（%(nv)s 个）</summary><div class="video-grid">%(vhtml)s</div></details>
    </article>
""" % dict(did=did, pr=pr, prl=prl, search=esc(search), title=esc(title), C=esc(x["C"]), d=esc(d), WEEK=esc(WEEK_LIB), name=esc(name), plat=esc(x["plat"]), link=esc(x["link"]), fact=esc(fact), ev_note=esc(ev_note), infer=esc(infer), f3=esc(x["f3"]), nv=len(vids), vhtml="".join(vhtml))
    return body

src = SRC.read_text(encoding="utf-8")
assert hashlib.sha256(SRC.read_bytes()).hexdigest() == "a18d8e691e34cb7588a13ef722e62c7bf70801df9932c6d74db8fffa7a00a4fa"
assert "k2IncubationReferenceVideoMarksV1" in src and "已排除" in src
assert 'id="dir-inc-d01"' in src and 'id="dir-inc-w7-' not in src and 'id="dir-inc-w10-' not in src
out = src
def rep(a, b):
    global out
    assert out.count(a) == 1, ("anchor", a, out.count(a))
    out = out.replace(a, b, 1)
rep("<title>K2 新包装与新孵化参考原型库 · v8.3.23 · 2026-12-18</title>", "<title>K2 新包装与新孵化参考原型库 · v8.3.24 · 2026-12-18</title>")
rep("版本 <b>v8.3.23</b> · 2026-12-18</span><span>上一版 v8.3.22 · 2026-12-17</span>", "版本 <b>v8.3.24</b> · 2026-12-18</span><span>上一版 v8.3.23 · 2026-12-18</span>")
rep("当前库（v8.3.23）：", "当前库（v8.3.24）：")
assert out.count("新孵化项目（78 + 研究 4）") == 1
out = out.replace("新孵化项目（78 + 研究 4）", "新孵化项目（88 + 研究 4）")
rep('<a href="#dir-inc-w9-114" data-jump-project="新孵化项目">W9</a>', '<a href="#dir-inc-w9-114" data-jump-project="新孵化项目">W9</a><a href="#dir-inc-w10-124" data-jump-project="新孵化项目">W10</a>')
old_lead = "+W9 待定搬运堆叠/装卸交付 10 条，状态均为候选）+ 4 张研究卡（11-09）+ 灵感日报去重后 146 条（2026-11-16 至 2026-12-18）。"
new_lead = "+W9 待定搬运堆叠/装卸交付 10 条；+W10 待定切割切片/加工成型 10 条，W10 状态均为候选）+ 4 张研究卡（11-09）+ 灵感日报去重后 146 条（2026-11-16 至 2026-12-18）。"
rep(old_lead, new_lead)
rep("78 条新孵化方向（原 18，", "88 条新孵化方向（原 18，")
rep("W9 优先级只反映 UX 筛选建议（117/119/115 主推 P0，114/116/118 为 P1，其余 P2），不是产品或创意拍板。下一轮大类待定。",
    "W9 优先级只反映 UX 筛选建议（117/119/115 主推 P0，114/116/118 为 P1，其余 P2）；W10 优先级只反映 UX 筛选建议（125/124/126 主推 P0，127/128/129 为 P1，130–133 为 P2），不是产品或创意拍板。下一轮大类待定。W9 产品初筛建议（2026-12-11）已录：保留 114/115/119；保留·对照 116/118/120/122/123（飞书 L 录「保留」）；待定 121；已剔除 117。初筛建议不是定稿。")
clog = ('<details class="changelog" id="changelog-v8-3-24" open><summary>v8.3.24 变更日志（2026-12-18）</summary><ul>'
 '<li>按周五例程把本周 10 条新候选（124–133，切割切片/加工制作成型；下一轮大类待定）并入模块一孵化分区，不另起页面。</li>'
 '<li>初始状态一律「候选」；出处链接、量级、证据级按 weekly_candidates_20261218.md 原文录入，不编。</li>'
 '<li>W9（114–123）产品初筛建议（2026-12-11，w9_product_ql_for_ux_20261211.md）此前未上页，本版按 W5 页面写法更新 W9 卡的状态与「学习门槛（产品初筛）」；117 已剔除，按 W5 惯例只放折叠列表、不进卡片区。W9 卡的 UX 优先级建议不变。</li>'
 '<li>保留视频标记「已排除」及其筛选，localStorage key 仍为 k2IncubationReferenceVideoMarksV1；词表未冻结，按 LABEL_NAME 规则 v2，不新造体验标签字段。</li>'
 '<li>不覆盖 v8.3.23 源文件。W7（94–103）仍未入库，本版不补；W6/W8 页面仍为候选，本版不动。请 Jarvis 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 18，不要写已退役的 7cb15bca / c7ff5ea9 / cd50d25e。UX 不上传、不新建报告。</li></ul></details>')
rep('<details class="changelog" id="changelog-v8-3-23" open>', clog + '<details class="changelog" id="changelog-v8-3-23">')
block = "\n".join(card_html(x) for x in sorted(items, key=lambda z: z["id"]))
idx = out.find('id="dir-inc-d01"'); assert idx > 0
art = out.rfind("<article", 0, idx); assert art > 0
out = out[:art] + block + out[art:]

# ---- W9 product screening onto page ----
W9P = {
 114:("Sandwich Runner","保留","低"),
 115:("Popsicle Stack","保留","低"),
 116:("Stacky Ice Cream Runner","保留·对照","低"),
 117:("Burger Please!","已剔除","低"),
 118:("My Dream Store!","保留·对照","低"),
 119:("Paper Delivery Boy","保留","低"),
 120:("My Mini Mart","保留·对照","中"),
 121:("Suzy's Food Restaurant Game","待定","中"),
 122:("Moving Out","保留·对照","中"),
 123:("Supermarket Simulator","保留·对照","高"),
}
CLS = {"保留":"st-keep","保留·对照":"st-ctrl","待定":"st-pend","已剔除":"st-drop"}
SRCNOTE = "（产品初筛建议 2026-12-11，非定稿）"

def card_span(s, pid):
    i = s.find('<article class="card direction-card w9-card" id="dir-inc-w9-%d"' % pid)
    assert i >= 0, pid
    # card ends at next direction-card article start
    j = s.find('<article class="card direction-card', i + 10)
    return i, j

def sub1(seg, a, b):
    assert seg.count(a) == 1, ("w9 anchor", a, seg.count(a))
    return seg.replace(a, b, 1)

# extract 117 first
i, j = card_span(out, 117)
c117 = out[i:j]
out = out[:i] + out[j:]

for pid,(name,st,q) in W9P.items():
    if pid == 117: continue
    i, j = card_span(out, pid)
    seg = out[i:j]
    en = esc(name)
    seg = sub1(seg, ' 候选 %s W9 %d">' % (en, pid), ' %s W9 %d %s">' % (st, pid, st))
    # video cards inside
    assert seg.count(' W9 %d 候选 %s ｜W9 测片' % (pid, en)) == 3
    seg = seg.replace(' W9 %d 候选 %s ｜W9 测片' % (pid, en), ' W9 %d %s %s ｜W9 测片' % (pid, st, en))
    assert seg.count(' 产品尚未初筛。</p>') == 3
    seg = seg.replace(' 产品尚未初筛。</p>', ' 产品初筛建议已回（2026-12-11，非定稿）。</p>')
    seg = sub1(seg, '<span class="status st-cand">候选</span><span class="kicker">W9 孵化候选 · 候选</span>',
               '<span class="status %s">%s</span><span class="kicker">W9 孵化候选 · %s</span>' % (CLS[st], st, st))
    seg = sub1(seg, '<span class="chip">候选</span>', '<span class="chip">%s</span>' % st)
    seg = sub1(seg, '<b>学习门槛（产品初筛）：</b>待产品初筛<br>', '<b>学习门槛（产品初筛）：</b>%s%s<br>' % (q, SRCNOTE))
    if st == "保留·对照":
        seg = sub1(seg, '<b>状态：</b>候选<br>', '<b>状态：</b>保留·对照 <b>飞书 L 列：</b>保留（按 W5 惯例）<br>')
    else:
        seg = sub1(seg, '<b>状态：</b>候选<br>', '<b>状态：</b>%s<br>' % st)
    assert seg.count(' · 候选</span></div>') == 3
    seg = seg.replace(' · 候选</span></div>', ' · %s</span></div>' % st)
    seg = seg.replace("产品尚未初筛。卡内来源混合", "产品初筛建议已回（2026-12-11，非定稿）。卡内来源混合", 1)
    seg = seg.replace("产品尚未初筛，本卡状态为候选，改造逻辑待产品回。", "产品初筛建议（2026-12-11，非定稿）：%s；改造逻辑见产品初筛稿，不在本卡复写。" % st)
    out = out[:i] + seg + out[j:]

# 117 folded list before 吞噬 card
i117 = c117
m = re.search(r'<a href="([^"]+)"[^>]*>商店页', i117)
link117 = m.group(1) if m else ""
vids117 = re.findall(r'href="(https://www\.youtube\.com/watch\?v=[^"]+)"', i117)
fold = ('<details class="dropped-w9" id="dropped-w9-117"><summary>W9 已剔除（1 款，不进卡片区；产品原文「舍弃」，按 W4/W5 惯例录成「已剔除」）</summary>'
        '<ul class="source-list"><li><b>W9-117 Burger Please!</b>（<a href="%s" target="_blank" rel="noopener">商店页 ↗</a>）：'
        '<b>已剔除</b>（产品原文「舍弃」，与库内 43 Pizza Ready! 经营形态过近重复，按 W7·98 先例不占席；产品初筛建议 2026-12-11，非定稿）；学习门槛 低（产品初筛建议，非定稿）。'
        '测片：%s</li></ul></details>\n') % (esc(link117), "、".join('<a href="%s" target="_blank" rel="noopener">%s ↗</a>' % (esc(v), esc(v.split("v=")[1])) for v in vids117))
idx = out.find('id="dir-inc-d01"'); art = out.rfind("<article", 0, idx)
out = out[:art] + fold + out[art:]

for pid in range(124,134): assert out.count('id="dir-inc-w10-%s"' % pid) == 1
assert out.count('id="dir-inc-w9-117"') == 0
for pid in [114,115,116,118,119,120,121,122,123]: assert out.count('id="dir-inc-w9-%d"' % pid) == 1
assert "新孵化项目（88 + 研究 4）" in out
assert 'id="dir-inc-w6-84"' in out and 'id="dir-inc-w7-' not in out
data = out.encode("utf-8")
OUT.write_bytes(data)
sync = OUTDIR / "k2_ref_library_v8_3_24.html"; sync.write_bytes(data)
h = hashlib.sha256(data).hexdigest()
print("wrote", OUT, "bytes", len(data), "sha256", h)
print("FFFD", out.count("\ufffd"))
print("excluded marks src", src.count('data-mark="已排除"'), "out", out.count('data-mark="已排除"'))
print("w10 dirs", out.count('id="dir-inc-w10-'), "w10 videos", out.count('id="video-v-w10-'))
print("w9 videos", out.count('id="video-v-w9-'))
print("marks key src", src.count("k2IncubationReferenceVideoMarksV1"), "out", out.count("k2IncubationReferenceVideoMarksV1"))
evA = sum(1 for x in items for v,_ in x["vids"] if ev_for_vid(v)=="A"); print("video ev A", evA, "B", 30-evA)
print("117 link", link117, "vids", vids117)
