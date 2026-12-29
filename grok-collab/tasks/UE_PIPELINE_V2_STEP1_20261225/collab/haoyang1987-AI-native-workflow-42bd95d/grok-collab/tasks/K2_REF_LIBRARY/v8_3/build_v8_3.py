#!/usr/bin/env python3
# Build v8.3 from v8.2.2: append this week's 10 incubation candidates. Do not overwrite v8.2.2.
import json, hashlib, html, re
from pathlib import Path

SRC = Path("/workspace/tasks/K2_REF_LIBRARY/v8_2/K2_新包装与新孵化_参考原型库_v8.2.2_2026-11-20.html")
OUTDIR = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3")
OUT = OUTDIR / "K2_新包装与新孵化_参考原型库_v8.3_2026-11-20.html"
ITEMS = Path("/workspace/incubate/w6_round_20261120/items.json")

WEEK = "待定·圈地扩张/合球成长"
PRIO = {84:"P0",85:"P0",86:"P0",87:"P1",88:"P1",89:"P2",90:"P2",91:"P2",92:"P2",93:"P2"}
OFFICIAL_IDS = {
    "avh9QFMH9Wk","tUo65vS6srA",
    
    "qK8NjXzrEds","XaPiMr4l41M","DDNc5ZSPXo4",
    "q3vuo32l9uU","TkOfTkPy1Es",
    "tjnyIiCkp9Q",
}

def esc(s):
    return html.escape(s, quote=True)

def ev_for_vid(vid):
    return "A" if vid in OFFICIAL_IDS else "B"

def card_html(x):
    pid = x["id"]
    pr = PRIO[pid]
    prl = pr.lower()
    name = x["name"]
    d = x["D"]
    title = "W6-%s %s · %s" % (pid, name, d)
    did = "inc-w6-%s" % pid
    search = " ".join([title, "新孵化项目", d, x["C"], WEEK, "候选", name, "W6", str(pid)])
    scale = x["scale"]
    if x.get("gp_inst"):
        scale += "；GP 安装档 %s（2026-11-20 回读 Play 页头）" % x["gp_inst"]
    fact = "【商店/描述归纳，未实机 30 分钟】%s。量级：%s。分类：%s。画面：%s。发行：%s。UX 备注：%s。" % (
        x["mech"], scale, x["stc"], x["K"], x["pub"], x["note"])
    ev_note = "原作事实为 UX 按 Google Play / Steam 商店描述归纳（A），量级为 Sensor Tower 第三方月度估算或 Steam recommendations（B）；视频为 2026-11-20 外网检索 + oembed 核链，建议剪辑段未逐帧核；产品尚未初筛。卡内来源混合，按最低一级标 B。改造/包装一律属 C（假设）。"
    infer = x["pack"].rstrip("。") + "。产品尚未初筛，本卡状态为候选，改造逻辑待产品回。"
    vids = x["vids"]
    nv = len(vids)
    vhtml = []
    for i,(vid,clip) in enumerate(vids, start=1):
        ev = ev_for_vid(vid)
        evl = ev.lower()
        ev_vnote = "发行商或官方渠道预告/官方实机；oembed 2026-11-20 返回 200。" if ev=="A" else "第三方玩家/主播实机或未标明官方渠道；A/B 拿不准，按低一级标 B。剪辑段为 UX 建议、未逐帧核。"
        vsearch = " ".join([title, "新孵化项目", "W6", str(pid), "候选", name, "｜W6 测片 %s_%s" % (pid,i), d])
        vhtml.append("""<article class="card video-card" id="video-v-w6-%(pid)s-%(i)s-inc-w6-%(pid)s" data-kind="video" data-evidence="%(ev)s" data-video-id="v-w6-%(pid)s-%(i)s-inc-w6-%(pid)s" data-project="新孵化项目" data-priority="%(pr)s" data-search="%(vsearch)s">
      <div class="top"><span class="badges"><span class="priority %(prl)s">优先级 %(pr)s</span><span class="ev ev-%(ev)s">证据 %(ev)s</span></span><span class="kicker">%(d)s · 候选</span></div>
      <h4>%(name)s｜W6 测片 %(pid)s_%(i)s</h4><p class="small"><b>所属项目 / 方向：</b>新孵化项目 / %(title)s</p>
      <p><b>参考原型事实：</b>UX 2026-11-20 oembed 核链（返回 200）。建议剪辑段（未逐帧核）：%(clip)s。创意未连看。UX 建议视频可表现：%(vis)s（待创意判）。</p><p class="small ev-note"><b>证据级说明：</b>%(ev_vnote)s</p><p class="inference"><b>项目改造启发：</b>UX 包装【假设】：%(pack)s 产品尚未初筛。</p>
      <p class="small"><b>建议观察片段：</b>UX 建议观察段（未逐帧核）：%(clip)s</p><a href="https://www.youtube.com/watch?v=%(vid)s" target="_blank" rel="noopener">观看公开视频 / 入口 ↗</a>
      <div class="video-mark"><span class="small"><b>标记：</b></span><button class="mark-btn" data-mark="未选">未选</button><button class="mark-btn" data-mark="已选">已选</button><button class="mark-btn" data-mark="高优先级">高优先级</button><button class="mark-btn" data-mark="已排除">已排除</button></div>
      <label class="video-field">备注 <input class="video-note" placeholder="例如：优先截取路线改道镜头"></label><label class="video-field">实际观察片段 <input class="video-observe" placeholder="例如：00:31–00:43"></label>
      <label class="video-field">目标助手 <select class="video-target"><option>Ignis</option><option>Sozai</option><option selected>Ignis / Sozai</option></select></label>
    </article>""" % dict(pid=pid,i=i,ev=ev,pr=pr,prl=prl,d=esc(d),name=esc(name),title=esc(title),vsearch=esc(vsearch),clip=esc(clip),vis=esc(x["vis"]),ev_vnote=esc(ev_vnote),pack=esc(x["pack"]),vid=esc(vid)))
    body = """<article class="card direction-card w6-card" id="dir-%(did)s" data-kind="direction" data-evidence="B" data-dir-id="%(did)s" data-project="新孵化项目" data-priority="%(pr)s" data-search="%(search)s">
      <div class="top"><span class="badges"><span class="priority %(prl)s">优先级 %(pr)s</span><span class="ev ev-B">证据 B</span></span><span class="status st-cand">候选</span><span class="kicker">W6 孵化候选 · 候选</span></div>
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
""" % dict(did=did, pr=pr, prl=prl, search=esc(search), title=esc(title), C=esc(x["C"]), d=esc(d), WEEK=esc(WEEK), name=esc(name), plat=esc(x["plat"]), link=esc(x["link"]), fact=esc(fact), ev_note=esc(ev_note), infer=esc(infer), f3=esc(x["f3"]), nv=nv, vhtml="".join(vhtml))
    return body

def main():
    items = json.loads(ITEMS.read_text(encoding="utf-8"))
    html_src = SRC.read_text(encoding="utf-8")
    assert "k2IncubationReferenceVideoMarksV1" in html_src
    assert "已排除" in html_src
    assert 'id="dir-inc-d01"' in html_src
    out = html_src
    out = out.replace(".st-drop{background:#fee2e2;color:#991b1b}", ".st-drop{background:#fee2e2;color:#991b1b}.st-cand{background:#dbeafe;color:#1e40af}", 1)
    out = out.replace('<span>版本 <b>v8.2.2</b> · 2026-11-20</span><span>上一版 v8.2.1 · 2026-11-19</span>',
                      '<span>版本 <b>v8.3</b> · 2026-11-20</span><span>上一版 v8.2.2 · 2026-11-20</span>', 1)
    out = out.replace("新孵化项目（48 + 研究 4）", "新孵化项目（58 + 研究 4）")
    out = out.replace('<a href="#dir-inc-w5-74" data-jump-project="新孵化项目">W5</a>',
                      '<a href="#dir-inc-w5-74" data-jump-project="新孵化项目">W5</a><a href="#dir-inc-w6-84" data-jump-project="新孵化项目">W6</a>', 1)
    # lead sentence: 48 条新孵化方向
    old_lead = "5 条 K2 新包装方向 + 48 条新孵化方向（原 18，含 W4 8 条；+W5 7 条；+吞噬 D01–D23 共 23 条）+ 4 张研究卡（11-09）+ 灵感日报去重后 32 条（2026-11-16 至 2026-11-20）。"
    new_lead = "5 条 K2 新包装方向 + 58 条新孵化方向（原 18，含 W4 8 条；+W5 7 条；+吞噬 D01–D23 共 23 条；+W6 待定圈地/合球 10 条，状态均为候选）+ 4 张研究卡（11-09）+ 灵感日报去重后 32 条（2026-11-16 至 2026-11-20）。W6 优先级只反映 UX 筛选建议（84/85/86 主推 P0，87/88 对照 P1，其余 P2），不是产品或创意拍板。"
    assert old_lead in out, "lead text not found"
    out = out.replace(old_lead, new_lead, 1)
    out = out.replace('当前库（v8.2）：', '当前库（v8.3）：', 1)
    # changelog: add a details after version bar if possible, or prepend a short details after changelog start
    clog = '<details class="changelog" id="changelog-v83"><summary>v8.3 变更日志（2026-11-20）</summary><ul><li>按周五例程把本周 10 条新候选（84–93，圈地/涂色扩张 + 合球堆叠成长；下一轮大类待定）并入模块一孵化分区，不另起页面。</li><li>初始状态一律「候选」；出处链接、量级、证据级按 weekly_candidates_20261120.md 原文录入，不编。</li><li>保留视频标记「已排除」及其筛选，localStorage key 仍为 k2IncubationReferenceVideoMarksV1；词表未冻结，不新造体验标签字段。</li><li>不覆盖 v8.2.2 源文件。本页待 Jarvis 用 report update 更新当前入口报告 c7ff5ea9-1201-4c52-b8e1-de30127ee996，UX 不上传。</li></ul></details>'
    out = out.replace('<details class="changelog" id="changelog">', clog + '<details class="changelog" id="changelog">', 1)
    block = "\n".join(card_html(x) for x in items)
    marker = '<article class="card direction-card devour-card" id="dir-inc-d01"'
    # some versions may not have devour-card class only id
    idx = out.find('id="dir-inc-d01"')
    assert idx > 0
    # find article start before this id
    art = out.rfind("<article", 0, idx)
    assert art > 0
    out = out[:art] + block + out[art:]
    # sanity
    assert "k2IncubationReferenceVideoMarksV1" in out
    assert out.count('data-mark="已排除"') >= html_src.count('data-mark="已排除"')
    assert out.count('id="dir-inc-w6-84"') == 1
    assert out.count('id="dir-inc-w6-93"') == 1
    assert "新孵化项目（58 + 研究 4）" in out
    OUTDIR.mkdir(parents=True, exist_ok=True)
    OUT.write_text(out, encoding="utf-8")
    h = hashlib.sha256(out.encode("utf-8")).hexdigest()
    print("wrote", OUT, "bytes", len(out.encode("utf-8")), "sha256", h)
    (OUTDIR / "SHA256.txt").write_text(h + "  " + OUT.name + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
