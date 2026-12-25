#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v8.3.30: append W11 incubation candidates 134-143 onto clean local source v8.3.29."""
import json, hashlib, html
from pathlib import Path

items = json.loads(Path("/workspace/incubate/w11_round_20261225/items.json").read_text(encoding="utf-8"))
oemb = json.loads(Path("/workspace/incubate/w11_round_20261225/yt/oembed.json").read_text(encoding="utf-8"))
SRC = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_29/K2_新包装与新孵化_参考原型库_v8.3.29_2026-12-25.html")
OUTDIR = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_30")
OUT = OUTDIR / "K2_新包装与新孵化_参考原型库_v8.3.30_2026-12-25.html"
WEEK_LIB = "待定·组装拼接/零件合体"
PRIO = {134:"P0", 140:"P0", 135:"P0", 136:"P1", 139:"P1", 137:"P2", 138:"P2", 141:"P2", 142:"P2", 143:"P2"}
OFFICIAL = {"SayGames", "FreePlay", "Aviassembly", "KAGERO GAMES", "Mech Builder"}

def esc(s):
    return html.escape(s or "", quote=True)

def ev_for_vid(vid):
    return "A" if oemb.get(vid, {}).get("author") in OFFICIAL else "B"

def card_html(x):
    pid = x["id"]; pr = PRIO[pid]; prl = pr.lower(); name = x["name"]; d = x["D"]
    title = "W11-%s %s · %s" % (pid, name, d)
    did = "inc-w11-%s" % pid
    search = " ".join([title, "新孵化项目", d, x["C"], WEEK_LIB, "候选", name, "W11", str(pid)])
    fact = "【商店/描述归纳，未实机 30 分钟】%s。量级：%s。分类：%s。画面：%s。发行：%s。UX 备注：%s。" % (
        x["mech"], x["scale"], x["stc"], x["K"], x["pub"], x["note"].rstrip("。"))
    ev_note = "原作事实为 UX 按 Google Play / Steam 商店描述归纳（A），量级为 Sensor Tower 第三方月度估算或 Steam recommendations（B）；视频为 2026-12-25 外网检索 + oembed 核链，建议剪辑段未逐帧核；产品尚未初筛。卡内来源混合，按最低一级标 B。改造/包装一律属 C（假设）。"
    pack = x["pack"].rstrip("。").removeprefix("假设：")
    infer = pack + "。产品尚未初筛，本卡状态为候选，改造逻辑待产品回。"
    vids = x["vids"]; vhtml = []
    for i, (vid, clip) in enumerate(vids, start=1):
        ev = ev_for_vid(vid)
        author = oemb.get(vid, {}).get("author")
        if ev == "A":
            ev_vnote = "发行商或官方渠道预告/官方短片（oembed 作者 %s）；oembed 2026-12-25 返回 200。" % author
        else:
            ev_vnote = "第三方玩家/主播实机或未标明官方渠道；A/B 拿不准，按低一级标 B。剪辑段为 UX 建议、未逐帧核。"
        vsearch = " ".join([title, "新孵化项目", "W11", str(pid), "候选", name, "｜W11 测片 %s_%s" % (pid, i), d])
        vhtml.append("""<article class="card video-card" id="video-v-w11-%(pid)s-%(i)s-inc-w11-%(pid)s" data-kind="video" data-evidence="%(ev)s" data-video-id="v-w11-%(pid)s-%(i)s-inc-w11-%(pid)s" data-project="新孵化项目" data-priority="%(pr)s" data-search="%(vsearch)s">
      <div class="top"><span class="badges"><span class="priority %(prl)s">优先级 %(pr)s</span><span class="ev ev-%(evl)s">证据 %(ev)s</span></span><span class="kicker">%(d)s · 候选</span></div>
      <h4>%(name)s｜W11 测片 %(pid)s_%(i)s</h4><p class="small"><b>所属项目 / 方向：</b>新孵化项目 / %(title)s</p>
      <p><b>参考原型事实：</b>UX 2026-12-25 oembed 核链（返回 200）。建议剪辑段（未逐帧核）：%(clip)s。创意未连看。UX 建议视频可表现：%(vis)s（待创意判）。</p><p class="small ev-note"><b>证据级说明：</b>%(ev_vnote)s</p><p class="inference"><b>项目改造启发：</b>UX 包装【假设】：%(pack)s 产品尚未初筛。</p>
      <p class="small"><b>建议观察片段：</b>UX 建议观察段（未逐帧核）：%(clip)s</p><a href="https://www.youtube.com/watch?v=%(vid)s" target="_blank" rel="noopener">观看公开视频 / 入口 ↗</a>
      <div class="video-mark"><span class="small"><b>标记：</b></span><button class="mark-btn" data-mark="未选">未选</button><button class="mark-btn" data-mark="已选">已选</button><button class="mark-btn" data-mark="高优先级">高优先级</button><button class="mark-btn" data-mark="已排除">已排除</button></div>
      <label class="video-field">备注 <input class="video-note" placeholder="例如：优先截取路线改道镜头"></label><label class="video-field">实际观察片段 <input class="video-observe" placeholder="例如：00:31–00:43"></label>
      <label class="video-field">目标助手 <select class="video-target"><option>Ignis</option><option>Sozai</option><option selected>Ignis / Sozai</option></select></label>
    </article>""" % dict(pid=pid, i=i, ev=ev, evl=ev.lower(), pr=pr, prl=prl, d=esc(d), name=esc(name), title=esc(title), vsearch=esc(vsearch), clip=esc(clip), vis=esc(x["vis"]), ev_vnote=esc(ev_vnote), pack=esc(pack), vid=esc(vid)))
    return """<article class="card direction-card w11-card" id="dir-%(did)s" data-kind="direction" data-evidence="B" data-dir-id="%(did)s" data-project="新孵化项目" data-priority="%(pr)s" data-search="%(search)s">
      <div class="top"><span class="badges"><span class="priority %(prl)s">优先级 %(pr)s</span><span class="ev ev-B">证据 B</span></span><span class="status st-cand">候选</span><span class="kicker">W11 孵化候选 · 候选</span></div>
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

src = SRC.read_text(encoding="utf-8")
assert hashlib.sha256(SRC.read_bytes()).hexdigest() == "679fd0b3391b1d9cb8a407277bee4d7b051d9126193a5414e7710217f7e1da0e"
assert "k2IncubationReferenceVideoMarksV1" in src and "已排除" in src
assert 'id="dir-inc-w11-' not in src
assert len(items) == 10 and [x["id"] for x in items] == list(range(134, 144))
out = src

def rep(a, b):
    global out
    assert out.count(a) == 1, ("anchor", a, out.count(a))
    out = out.replace(a, b, 1)

rep("<title>K2 新包装与新孵化参考原型库 · v8.3.29 · 2026-12-25</title>", "<title>K2 新包装与新孵化参考原型库 · v8.3.30 · 2026-12-25</title>")
rep("版本 <b>v8.3.29</b> · 2026-12-25</span><span>上一版 v8.3.28 · 2026-12-24</span>", "版本 <b>v8.3.30</b> · 2026-12-25</span><span>上一版 v8.3.29 · 2026-12-25</span>")
rep("当前库（v8.3.29）：", "当前库（v8.3.30）：")
assert out.count("新孵化项目（88 + 研究 4）") == 1
out = out.replace("新孵化项目（88 + 研究 4）", "新孵化项目（98 + 研究 4）")
rep('<a href="#dir-inc-w10-124" data-jump-project="新孵化项目">W10</a>', '<a href="#dir-inc-w10-124" data-jump-project="新孵化项目">W10</a><a href="#dir-inc-w11-134" data-jump-project="新孵化项目">W11</a>')
rep("+W10 待定切割切片/加工成型 10 条，W10 状态均为候选）", "+W10 待定切割切片/加工成型 10 条，W10 状态均为候选；+W11 待定组装拼接/零件合体 10 条，W11 状态均为候选）")
rep("88 条新孵化方向（原 18，", "98 条新孵化方向（原 18，")

cards = "\n".join(card_html(x) for x in items)
anchor = '<details class="dropped-w9" id="dropped-w9-117">'
assert out.count(anchor) == 1
out = out.replace(anchor, cards + "\n" + anchor, 1)

clog = '''<details class="changelog" id="changelog-v8-3-30" open><summary>v8.3.30 变更日志（2026-12-25）</summary><ul>
<li>按周五例程把本周 10 条新候选（134–143，待定·组装拼接/零件合体；下一轮大类待定）并入模块一「市场素材参考原型」的孵化分区，不另起页面。初始状态一律「候选」。</li>
<li>基底为本地干净源 v8.3.29。保留视频标记「已排除」及其筛选，localStorage key 仍为 k2IncubationReferenceVideoMarksV1。词表/命名规则未冻结，不新造字段。</li>
<li>UX 优先级只作筛选建议：W11 主推 P0 = 134/140/135，P1 = 136/139，P2 = 137/138/141/142/143，不是产品或创意拍板。</li>
<li>W10 124–133 产品初筛建议已于 2026-12-18 返回，但飞书 L/Q 与本页状态尚未按初筛更新，本版仍保持候选，不在本版改写。</li>
<li>出处链接、量级、证据级按 /workspace/incubation/weekly_candidates_20261225.md 原文，不编。UX 不上传、不新建报告。</li>
</ul></details>'''
old_open = '<details class="changelog" id="changelog-v8-3-29" open>'
assert out.count(old_open) == 1
out = out.replace(old_open, clog + '<details class="changelog" id="changelog-v8-3-29">', 1)

for pid in range(134, 144):
    assert out.count('id="dir-inc-w11-%s"' % pid) == 1, pid
for pid in range(124, 134):
    assert out.count('id="dir-inc-w10-%s"' % pid) == 1
assert "k2IncubationReferenceVideoMarksV1" in out
assert out.count("\ufffd") == 0
data = out.encode("utf-8")
OUTDIR.mkdir(parents=True, exist_ok=True)
OUT.write_bytes(data)
(OUTDIR / "k2_ref_library_v8_3_30.html").write_bytes(data)
print("wrote", OUT, len(data), hashlib.sha256(data).hexdigest())
print("FFFD", out.count("\ufffd"))
print("excluded src", src.count('data-mark="已排除"'), "out", out.count('data-mark="已排除"'))
print("marks key", src.count("k2IncubationReferenceVideoMarksV1"), out.count("k2IncubationReferenceVideoMarksV1"))
print("w11 dirs", out.count('id="dir-inc-w11-'), "w11 videos", out.count('id="video-v-w11-'))
print("tab", out.count("新孵化项目（98 + 研究 4）"))
