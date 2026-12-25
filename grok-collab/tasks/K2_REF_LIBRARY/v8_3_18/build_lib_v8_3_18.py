#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, hashlib, html
from pathlib import Path

items = json.loads(Path("/workspace/incubate/w9_round_20261211/items.json").read_text(encoding="utf-8"))
oemb = json.loads(Path("/workspace/incubate/w9_round_20261211/oembed.json").read_text(encoding="utf-8"))
SRC = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_17/K2_新包装与新孵化_参考原型库_v8.3.17_2026-12-11.html")
OUTDIR = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_18")
OUT = OUTDIR / "K2_新包装与新孵化_参考原型库_v8.3.18_2026-12-11.html"
WEEK_LIB = "待定·搬运堆叠/装卸交付"
# UX 筛选建议：主推 117/119/115 为 P0；114 为替补、116 同为叠高携带跑酷、118 为 P1；其余 P2
PRIO = {117:"P0",119:"P0",115:"P0",114:"P1",116:"P1",118:"P1",120:"P2",121:"P2",122:"P2",123:"P2"}
OFFICIAL_AUTHORS = {"Supercent","Team17","Nokta Games"}

def esc(s): return html.escape(s or "", quote=True)
def ev_for_vid(vid): return "A" if oemb.get(vid, {}).get("author") in OFFICIAL_AUTHORS else "B"

def card_html(x):
    pid = x["id"]; pr = PRIO[pid]; prl = pr.lower(); name = x["name"]; d = x["D"]
    title = "W9-%s %s · %s" % (pid, name, d)
    did = "inc-w9-%s" % pid
    search = " ".join([title, "新孵化项目", d, x["C"], WEEK_LIB, "候选", name, "W9", str(pid)])
    scale = x["scale"]
    if x.get("gp_inst") and "GP 安装档" not in scale and "GP 1" not in scale and "GP 1" not in scale:
        pass
    fact = "【商店/描述归纳，未实机 30 分钟】%s。量级：%s。分类：%s。画面：%s。发行：%s。UX 备注：%s。" % (
        x["mech"], scale, x["stc"], x["K"], x["pub"], x["note"])
    ev_note = "原作事实为 UX 按 Google Play / Steam 商店描述归纳（A），量级为 Sensor Tower 第三方月度估算或 Steam recommendations（B）；视频为 2026-12-11 外网检索 + oembed 核链，建议剪辑段未逐帧核；产品尚未初筛。卡内来源混合，按最低一级标 B。改造/包装一律属 C（假设）。"
    infer = x["pack"].rstrip("。") + "。产品尚未初筛，本卡状态为候选，改造逻辑待产品回。"
    vids = x["vids"]; vhtml = []
    for i,(vid,clip) in enumerate(vids, start=1):
        ev = ev_for_vid(vid)
        ev_vnote = "发行商或官方渠道预告/官方短片（oembed 作者 %s）；oembed 2026-12-11 返回 200。" % oemb.get(vid,{}).get("author") if ev=="A" else "第三方玩家/主播实机或未标明官方渠道；A/B 拿不准，按低一级标 B。剪辑段为 UX 建议、未逐帧核。"
        vsearch = " ".join([title, "新孵化项目", "W9", str(pid), "候选", name, "｜W9 测片 %s_%s" % (pid,i), d])
        vhtml.append("""<article class="card video-card" id="video-v-w9-%(pid)s-%(i)s-inc-w9-%(pid)s" data-kind="video" data-evidence="%(ev)s" data-video-id="v-w9-%(pid)s-%(i)s-inc-w9-%(pid)s" data-project="新孵化项目" data-priority="%(pr)s" data-search="%(vsearch)s">
      <div class="top"><span class="badges"><span class="priority %(prl)s">优先级 %(pr)s</span><span class="ev ev-%(evl)s">证据 %(ev)s</span></span><span class="kicker">%(d)s · 候选</span></div>
      <h4>%(name)s｜W9 测片 %(pid)s_%(i)s</h4><p class="small"><b>所属项目 / 方向：</b>新孵化项目 / %(title)s</p>
      <p><b>参考原型事实：</b>UX 2026-12-11 oembed 核链（返回 200）。建议剪辑段（未逐帧核）：%(clip)s。创意未连看。UX 建议视频可表现：%(vis)s（待创意判）。</p><p class="small ev-note"><b>证据级说明：</b>%(ev_vnote)s</p><p class="inference"><b>项目改造启发：</b>UX 包装【假设】：%(pack)s 产品尚未初筛。</p>
      <p class="small"><b>建议观察片段：</b>UX 建议观察段（未逐帧核）：%(clip)s</p><a href="https://www.youtube.com/watch?v=%(vid)s" target="_blank" rel="noopener">观看公开视频 / 入口 ↗</a>
      <div class="video-mark"><span class="small"><b>标记：</b></span><button class="mark-btn" data-mark="未选">未选</button><button class="mark-btn" data-mark="已选">已选</button><button class="mark-btn" data-mark="高优先级">高优先级</button><button class="mark-btn" data-mark="已排除">已排除</button></div>
      <label class="video-field">备注 <input class="video-note" placeholder="例如：优先截取路线改道镜头"></label><label class="video-field">实际观察片段 <input class="video-observe" placeholder="例如：00:31–00:43"></label>
      <label class="video-field">目标助手 <select class="video-target"><option>Ignis</option><option>Sozai</option><option selected>Ignis / Sozai</option></select></label>
    </article>""" % dict(pid=pid,i=i,ev=ev,evl=ev.lower(),pr=pr,prl=prl,d=esc(d),name=esc(name),title=esc(title),vsearch=esc(vsearch),clip=esc(clip),vis=esc(x["vis"]),ev_vnote=esc(ev_vnote),pack=esc(x["pack"]),vid=esc(vid)))
    body = """<article class="card direction-card w9-card" id="dir-%(did)s" data-kind="direction" data-evidence="B" data-dir-id="%(did)s" data-project="新孵化项目" data-priority="%(pr)s" data-search="%(search)s">
      <div class="top"><span class="badges"><span class="priority %(prl)s">优先级 %(pr)s</span><span class="ev ev-B">证据 B</span></span><span class="status st-cand">候选</span><span class="kicker">W9 孵化候选 · 候选</span></div>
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
assert hashlib.sha256(SRC.read_bytes()).hexdigest() == "4ded94cf3cbe9abc27529c78046cb9d8fa4d4c42d4f5d41db012078778d40a05"
assert "k2IncubationReferenceVideoMarksV1" in src and "已排除" in src
assert 'id="dir-inc-d01"' in src and 'id="dir-inc-w7-' not in src and 'id="dir-inc-w9-' not in src
out = src
def rep(a, b):
    global out
    assert out.count(a) == 1, ("anchor", a, out.count(a))
    out = out.replace(a, b, 1)
rep("<title>K2 新包装与新孵化参考原型库 · v8.3.17 · 2026-12-11</title>", "<title>K2 新包装与新孵化参考原型库 · v8.3.18 · 2026-12-11</title>")
rep("版本 <b>v8.3.17</b> · 2026-12-11</span><span>上一版 v8.3.16 · 2026-12-10</span>", "版本 <b>v8.3.18</b> · 2026-12-11</span><span>上一版 v8.3.17 · 2026-12-11</span>")
rep("当前库（v8.3.17）：", "当前库（v8.3.18）：")
assert out.count("新孵化项目（68 + 研究 4）") == 1
out = out.replace("新孵化项目（68 + 研究 4）", "新孵化项目（78 + 研究 4）")
rep('<a href="#dir-inc-w8-104" data-jump-project="新孵化项目">W8</a>', '<a href="#dir-inc-w8-104" data-jump-project="新孵化项目">W8</a><a href="#dir-inc-w9-114" data-jump-project="新孵化项目">W9</a>')
old_lead = "5 条 K2 新包装方向 + 68 条新孵化方向（原 18，含 W4 8 条；+W5 7 条；+吞噬 D01–D23 共 23 条；+W6 84–93 共 10 条；+W8 待定通路连接/流体引导 10 条，状态均为候选）+ 4 张研究卡（11-09）+ 灵感日报去重后 114 条（2026-11-16 至 2026-12-11）。W8 优先级只反映 UX 筛选建议（104/105/107 主推 P0，106/108/109 对照或次推 P1，其余 P2），不是产品或创意拍板。"
new_lead = "5 条 K2 新包装方向 + 78 条新孵化方向（原 18，含 W4 8 条；+W5 7 条；+吞噬 D01–D23 共 23 条；+W6 84–93 共 10 条；+W8 待定通路连接/流体引导 10 条；+W9 待定搬运堆叠/装卸交付 10 条，状态均为候选）+ 4 张研究卡（11-09）+ 灵感日报去重后 114 条（2026-11-16 至 2026-12-11）。W8 优先级只反映 UX 筛选建议（104/105/107 主推 P0，106/108/109 对照或次推 P1，其余 P2）；W9 优先级只反映 UX 筛选建议（117/119/115 主推 P0，114/116/118 为 P1，其余 P2），不是产品或创意拍板。下一轮大类待定。"
rep(old_lead, new_lead)
clog = ('<details class="changelog" id="changelog-v8-3-18" open><summary>v8.3.18 变更日志（2026-12-11）</summary><ul>'
 '<li>按周五例程把本周 10 条新候选（114–123，搬运堆叠/装卸交付；下一轮大类待定）并入模块一孵化分区，不另起页面。</li>'
 '<li>初始状态一律「候选」；出处链接、量级、证据级按 weekly_candidates_20261211.md 原文录入，不编。</li>'
 '<li>保留视频标记「已排除」及其筛选，localStorage key 仍为 k2IncubationReferenceVideoMarksV1；词表未冻结，按 LABEL_NAME 规则 v2，不新造体验标签字段。</li>'
 '<li>不覆盖 v8.3.17 源文件。W7（94–103）仍未入库，本版不补。请 Jarvis 对当前入口 96329208-b516-4445-82cb-d0f5285c2b0e 执行 report update --if-version 12，不要写已退役的 7cb15bca / c7ff5ea9 / cd50d25e。UX 不上传、不新建报告。</li></ul></details>')
rep('<details class="changelog" id="changelog-v8-3-17" open>', clog + '<details class="changelog" id="changelog-v8-3-17">')
block = "\n".join(card_html(x) for x in sorted(items, key=lambda z: z["id"]))
idx = out.find('id="dir-inc-d01"'); assert idx > 0
art = out.rfind("<article", 0, idx); assert art > 0
out = out[:art] + block + out[art:]

for pid in range(114,124): assert out.count('id="dir-inc-w9-%s"' % pid) == 1
assert "新孵化项目（78 + 研究 4）" in out
assert 'id="dir-inc-w6-84"' in out and 'id="dir-inc-w7-' not in out
assert out.count('data-mark="已排除"') == src.count('data-mark="已排除"') + 30
data = out.encode("utf-8")
OUT.write_bytes(data)
sync = OUTDIR / "k2_ref_library_v8_3_18.html"; sync.write_bytes(data)
h = hashlib.sha256(data).hexdigest()
print("wrote", OUT, "bytes", len(data), "sha256", h)
print("FFFD", out.count("\ufffd"))
print("excluded marks src", src.count('data-mark="已排除"'), "out", out.count('data-mark="已排除"'))
print("w9 dirs", out.count('id="dir-inc-w9-'), "w9 videos", out.count('id="video-v-w9-'))
print("marks key src", src.count("k2IncubationReferenceVideoMarksV1"), "out", out.count("k2IncubationReferenceVideoMarksV1"))
evA = sum(1 for x in items for v,_ in x["vids"] if ev_for_vid(v)=="A"); print("video ev A", evA, "B", 30-evA)
