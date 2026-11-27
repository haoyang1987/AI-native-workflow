#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations

import hashlib
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path("/workspace/tasks/K2_REF_LIBRARY")
SRC_HTML = ROOT / "v8_1/K2_新包装与新孵化_参考原型库_v8.1_2026-11-13.html"
OUT_DIR = ROOT / "v8_2"
OUT_HTML = OUT_DIR / "K2_新包装与新孵化_参考原型库_v8.2_2026-11-20.html"
OUT_JSON = OUT_DIR / "daily_items_v8_2.json"
OUT_SHA = OUT_DIR / "SHA256SUMS.txt"
CSS_PATH = OUT_DIR / "css_v8_2.css"
JS_PATH = OUT_DIR / "js_v8_2.js"

DAILY_DATES = ["2026-11-16", "2026-11-17", "2026-11-18", "2026-11-19", "2026-11-20"]
TOPIC_ORDER = ["K1", "K2", "NEO", "孵化"]
LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")

OLD_REFRESH = (
    "function refresh(){document.querySelectorAll('[data-kind]').forEach(card=>{const text=(card.dataset.search||card.textContent||'').toLowerCase();"
    "const projectOk=card.dataset.project===activeProject;const pOk=selectedPriority==='all'||card.dataset.priority===selectedPriority;"
    "const qOk=!query||text.includes(query);const videoOk=card.dataset.kind!=='video'||videoFilter==='all'||(card.dataset.videoStatus||'未选')===videoFilter;"
    "const evOk=card.dataset.kind==='direction'?(evMatch(card)||[...card.querySelectorAll('.video-card')].some(evMatch)):evMatch(card);"
    "card.classList.toggle('hidden',!(projectOk&&pOk&&qOk&&videoOk&&evOk))});"
    "document.querySelectorAll('.tab-only').forEach(el=>el.classList.toggle('hidden',el.dataset.project!==activeProject))}"
)

CHANGELOG = """<details class="changelog" id="changelog-v8-2"><summary>v8.2 变更日志（2026-11-19）</summary><ul>
<li>按浩洋 11-19 要求，把已出灵感日报归入本库同一页，不另建库。日期范围 2026-11-16 至 2026-11-19；去重后入库 26 条（11-18 有 3 条与 11-17 同源，已跳过并保留 11-17 原文）。11-11 旧版式、11-12/11-13「今日无重点」、11-14/11-15 无本地日报，不补写条目。</li>
<li>新增「灵感日报」页签：先展示能怎么用和可点击视频/试玩链接，来源、关系与原文缺口默认折叠。可用日期跳转和 K1/K2/NEO/孵化筛选。不编评分，不改原报事实。</li>
<li>易读性：页签与筛选条吸顶；方向卡/研究卡先给结论（改造启发、钩子、打开视频/试玩），原作事实和长细节默认折叠。不改原卡文字、不改 localStorage 键、不改导出字段。</li>
<li>继续在原 AdClaw 报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90 上 update，不新建报告、不另做对外短链。版本号路径仍可能变化，固定入口调查见任务卡。</li>
</ul></details>"""


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compact(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip())


def md_links_to_html(text: str) -> str:
    parts = []
    last = 0
    for m in LINK_RE.finditer(text or ""):
        parts.append(html.escape(text[last:m.start()]))
        label, url = m.group(1), m.group(2)
        parts.append(
            '<a href="%s" target="_blank" rel="noopener">%s</a>'
            % (html.escape(url, quote=True), html.escape(label))
        )
        last = m.end()
    parts.append(html.escape((text or "")[last:]))
    return compact("".join(parts))


def daily_card_html(it: dict) -> str:
    topics = it.get("topics") or []
    chips = "".join('<span class="chip">%s</span>' % html.escape(t) for t in topics)
    links_html = []
    for i, lk in enumerate(it["links"]):
        cls = "open-link" if i == 0 else "open-link secondary"
        links_html.append(
            '<a class="%s" href="%s" target="_blank" rel="noopener">%s \u2197</a>'
            % (cls, html.escape(lk["url"], quote=True), html.escape(lk["label"]))
        )
    if not links_html:
        links_html.append('<span class="small">本条正文没有可点击视频或试玩链接</span>')
    gap = it.get("item_gaps") or ""
    gap_html = ('<p class="small"><b>原文缺口：</b>%s</p>' % html.escape(gap)) if gap else ""
    search = " ".join([
        it["date"], it["title"], " ".join(topics), it.get("source") or "",
        it["how"], it["saw"], it["relation"],
    ])
    return (
        '<article class="card daily-card" id="{id}" data-kind="daily" data-project="灵感日报" '
        'data-date="{date}" data-topics="{topics}" data-source-key="{skey}" data-search="{search}">'
        '<div class="top"><span class="kicker">{date} · 灵感日报</span><div class="chips">{chips}</div></div>'
        "<h3>{title}</h3>"
        '<div class="card-conclusion"><p class="k-label">能怎么用</p>'
        '<p class="how"><b>我们能怎么用：</b>{how}</p>'
        '<p class="open-links">{links}</p></div>'
        '<details class="more-detail"><summary>看到了什么、和我们的关系、来源与缺口</summary>'
        '<p class="fact"><b>看到了什么：</b>{saw}</p>'
        '<p class="meta"><b>和我们有什么关系：</b>{relation}</p>'
        '<p class="small"><b>日期：</b>{date}　<b>原始来源：</b>{source}　'
        "<b>要不要浩洋拍板：</b>{board}</p>{gap}</details></article>"
    ).format(
        id=it["id"],
        date=it["date"],
        topics=html.escape(" ".join(topics), quote=True),
        skey=html.escape(it.get("source_key") or "", quote=True),
        search=html.escape(search),
        chips=chips,
        title=html.escape(it["title"]),
        how=html.escape(it["how"]),
        links="".join(links_html),
        saw=md_links_to_html(it["saw"]),
        relation=html.escape(it["relation"]),
        source=html.escape(it.get("source") or ""),
        board=html.escape(it.get("board") or "—"),
        gap=gap_html,
    )


def daily_section(data: dict) -> str:
    days = {d["date"]: d for d in data["days"]}
    date_nav = "".join(
        '<a href="#daily-%s">%s（%s）</a>' % (d, d, data["counts"]["by_date_kept"][d])
        for d in reversed(DAILY_DATES)
        if data["counts"]["by_date_kept"][d]
    )
    topic_btns = '<button class="topic-filter active" data-topic="all">全部课题</button>' + "".join(
        '<button class="topic-filter" data-topic="%s">%s</button>' % (t, t) for t in TOPIC_ORDER
    )
    groups = []
    for d in reversed(DAILY_DATES):
        items = [it for it in data["items"] if it["date"] == d]
        if not items:
            continue
        day = days[d]
        cards = "\n".join(daily_card_html(it) for it in items)
        groups.append(
            '<section class="daily-day" id="daily-%s" data-kind="daily-day" data-project="灵感日报">'
            "<h3>%s · %s 条</h3><p class=\"note\">%s %s</p>"
            '<div class="grid">%s</div></section>'
            % (d, d, len(items), html.escape(day["lead"]), html.escape(day["note"]), cards)
        )
    hist = "".join(
        "<li>%s：%s。%s</li>" % (h["date"], html.escape(h["status"]), html.escape(h["reason"]))
        for h in data["history_notes"]
    )
    if data["deduped"]:
        dedup = "".join(
            "<li>跳过 %s「%s」，已保留 %s 原文（%s）。</li>"
            % (x["skipped_date"], html.escape(x["title"]), x["kept_date"], html.escape(x["key"]))
            for x in data["deduped"]
        )
    else:
        dedup = "<li>无跨日重复。</li>"
    kept = data["counts"]["kept"]
    return (
        '<section id="daily-intel" class="tab-only" data-project="灵感日报">'
        "<h2>灵感日报</h2>"
        '<p class="note"><b>本区只归档已出灵感日报正文</b>（日期范围 %s 至 %s，去重后 %s 条）。'
        "分类沿用原报的 K1 / K2 / NEO / 孵化，不另建词表，也不改上面的 K2 与新孵化方向卡。"
        "每条先给「能怎么用」和可点击视频/试玩链接，细节默认折叠。去重按日期和条目来源（视频 ID）。</p>"
        '<div class="date-nav">%s</div><div class="topic-nav" id="daily-topic-nav">%s</div>'
        "%s"
        '<details class="changelog" id="daily-history-notes"><summary>历史日报核对与去重说明</summary>'
        '<ul class="source-list">%s%s</ul></details></section>'
        % (DAILY_DATES[0], DAILY_DATES[-1], kept, date_nav, topic_btns, "".join(groups), hist, dedup)
    )


def split_js_sidecar(sidecar: str):
    # first line(s) through refresh() replacement vs extras
    idx = sidecar.find("document.querySelectorAll('.topic-filter')")
    if idx < 0:
        raise SystemExit("js sidecar 缺少 topic-filter 段")
    return sidecar[:idx].strip(), sidecar[idx:].strip()


def build_html(data: dict) -> str:
    raw = SRC_HTML.read_text(encoding="utf-8")
    css = CSS_PATH.read_text(encoding="utf-8")
    js_side = JS_PATH.read_text(encoding="utf-8")
    refresh_repl, js_extra = split_js_sidecar(js_side)

    raw = raw.replace(
        "<title>K2 新包装与新孵化参考原型库 · v8 · 2026-11-13</title>",
        "<title>K2 新包装与新孵化参考原型库 · v8.2 · 2026-11-19</title>",
        1,
    )
    raw = raw.replace(
        '<div class="verbar" id="version-bar"><span>版本 <b>v8.1</b> · 2026-11-13</span><span>上一版 v7 · 2026-11-10</span><a href="#changelog">变更日志</a></div>',
        '<div class="verbar" id="version-bar"><span>版本 <b>v8.2</b> · 2026-11-19</span><span>上一版 v8.1 · 2026-11-13</span><a href="#changelog">变更日志</a></div>',
        1,
    )
    raw = raw.replace(
        '<details class="changelog" id="changelog-v8-1">',
        CHANGELOG + '<details class="changelog" id="changelog-v8-1">',
        1,
    )
    raw = raw.replace("</style>", "\n" + css + "\n</style>", 1)
    raw = raw.replace(
        '<p class="note"><b>当前库（v8）：</b>5 条 K2 新包装方向 + 48 条新孵化方向（原 18，含 W4 8 条；+W5 7 条；+吞噬 D01–D23 共 23 条）+ 4 张研究卡（11-09）。W5 已剔除 81–83 与吞噬对照 D24 在折叠列表。视频状态、备注和观察片段只保存在当前浏览器 localStorage；导出的任务文件仅供素材助手人工接收，不会自动发送到 Ignis / Sozai。</p>',
        '<p class="note"><b>当前库（v8.2）：</b>5 条 K2 新包装方向 + 48 条新孵化方向（原 18，含 W4 8 条；+W5 7 条；+吞噬 D01–D23 共 23 条）+ 4 张研究卡（11-09）+ 灵感日报去重后 32 条（2026-11-16 至 2026-11-20）。W5 已剔除 81–83 与吞噬对照 D24 在折叠列表。方向卡先给结论和视频入口，长细节默认折叠。视频状态、备注和观察片段只保存在当前浏览器 localStorage；导出的任务文件仅供素材助手人工接收，不会自动发送到 Ignis / Sozai。</p>',
        1,
    )
    old_tabs = '<div class="tabs"><button class="tab active" data-project-tab="K2 新包装方向">K2 新包装方向（5）</button><button class="tab" data-project-tab="新孵化项目">新孵化项目（48 + 研究 4）</button></div>'
    new_tabs = (
        '<div id="subnav"><div class="tabs">'
        '<button class="tab active" data-project-tab="K2 新包装方向">K2 新包装方向（5）</button>'
        '<button class="tab" data-project-tab="新孵化项目">新孵化项目（48 + 研究 4）</button>'
        '<button class="tab" data-project-tab="灵感日报">灵感日报（32）</button></div>'
        '<p class="jumpnav" id="jumpnav">'
        '<a href="#k2-growth" data-jump-project="K2 新包装方向">K2 方向</a>'
        '<a href="#dir-inc-w5-74" data-jump-project="新孵化项目">W5</a>'
        '<a href="#dir-inc-d01" data-jump-project="新孵化项目">吞噬类</a>'
        '<a href="#rs-hole" data-jump-project="新孵化项目">研究卡</a>'
        '<a href="#daily-intel" data-jump-project="灵感日报">灵感日报</a></p>'
    )
    if old_tabs not in raw:
        raise SystemExit("未找到原页签 markup")
    raw = raw.replace(old_tabs, new_tabs, 1)
    raw = raw.replace(
        '<button id="export-csv">导出已选 / 高优先级 CSV</button></div>',
        '<button id="export-csv">导出已选 / 高优先级 CSV</button></div></div>',
        1,
    )
    raw = raw.replace(
        'placeholder="搜索方向、原型、标签、视频…"',
        'placeholder="搜索方向、原型、标签、视频、日报标题或用法…"',
        1,
    )
    if "</main>" not in raw:
        raise SystemExit("未找到 </main>")
    raw = raw.replace("</main>", daily_section(data) + "\n</main>", 1)
    raw = raw.replace(
        "K2 新包装与新孵化参考原型库 · v8 · 2026-11-13 · HTML only",
        "K2 新包装与新孵化参考原型库 · v8.2 · 2026-11-19 · HTML only",
        1,
    )

    m = re.search(r"(const payload = \{.*?\});", raw, re.S)
    if not m:
        raise SystemExit("未找到 payload")
    payload_json = m.group(1)
    js_start = m.end()
    js_end = raw.rfind("</script>")
    after_script = raw[js_end + len("</script>"):]
    head, tail = raw[:js_start], raw[js_start:js_end + len("</script>")]
    if OLD_REFRESH not in tail:
        raise SystemExit("refresh() 原文与预期不符，停止以免误改脚本")
    tail = tail.replace(OLD_REFRESH, refresh_repl, 1)
    if "refresh();</script>" in tail:
        tail = tail.replace("refresh();</script>", js_extra + "\nrefresh();</script>", 1)
    elif "refresh();\n</script>" in tail:
        tail = tail.replace("refresh();\n</script>", js_extra + "\nrefresh();\n</script>", 1)
    else:
        raise SystemExit("未找到结尾 refresh();")
    raw = head + tail + after_script
    m2 = re.search(r"(const payload = \{.*?\});", raw, re.S)
    if not m2 or m2.group(1) != payload_json:
        raise SystemExit("payload 在补丁后发生变化，已中止")
    return raw


def validate(html_text: str, base_text: str, data: dict) -> dict:
    VOID = {"meta", "br", "input", "img", "link", "hr", "source", "area", "base", "col", "embed", "param", "track", "wbr"}

    class P(HTMLParser):
        def __init__(s):
            super().__init__()
            s.stack, s.err, s.links, s.ids = [], [], [], []

        def handle_starttag(s, t, a):
            a = dict(a)
            if "id" in a:
                s.ids.append(a["id"])
            if t == "a" and "href" in a:
                s.links.append(a["href"])
            if t not in VOID:
                s.stack.append((t, s.getpos()))

        def handle_endtag(s, t):
            if t in VOID:
                return
            if not s.stack or s.stack[-1][0] != t:
                s.err.append((t, s.getpos(), s.stack[-1] if s.stack else None))
            for k in range(len(s.stack) - 1, -1, -1):
                if s.stack[k][0] == t:
                    del s.stack[k:]
                    break

    def pay(h):
        i = h.index("{", h.index("const payload = "))
        pl, _ = json.JSONDecoder().raw_decode(h[i:])
        return pl

    p = P()
    p.feed(html_text)
    p.close()
    ext = [l for l in p.links if not l.startswith("#")]
    bad = [l for l in ext if not re.match(r"https?://", l)]
    dup = [x for x in set(p.ids) if p.ids.count(x) > 1]
    pl_new, pl_old = pay(html_text), pay(base_text)
    missing = [i for i in (it["id"] for it in data["items"]) if i not in p.ids]
    return {
        "struct_errors": len(p.err),
        "err_sample": p.err[:3],
        "unclosed": [x[0] for x in p.stack],
        "dup_ids": dup,
        "non_http": bad,
        "storage_key": "k2IncubationReferenceVideoMarksV1" in html_text,
        "payload_equal": pl_new == pl_old,
        "payload_dirs": len(pl_new["directions"]),
        "payload_videos": len(pl_new["videos"]),
        "direction_cards": len(re.findall(r'class="card direction-card', html_text)),
        "video_cards": len(re.findall(r'class="card video-card"', html_text)),
        "research_cards": html_text.count('data-kind="research"'),
        "daily_cards": html_text.count('class="card daily-card"'),
        "daily_missing_ids": missing,
        "export_keys_unchanged": "keys=['项目','方向','机制分类','参考原型视频','视频链接','优先级','备注','观察片段','原作事实','项目改造启发','目标助手','标记状态','证据级']" in html_text,
        "ext_links": len(ext),
    }


def main():
    data = json.loads(OUT_JSON.read_text(encoding="utf-8"))
    html_text = build_html(data)
    base_text = SRC_HTML.read_text(encoding="utf-8")
    report = validate(html_text, base_text, data)
    OUT_HTML.write_text(html_text, encoding="utf-8")
    sums = "\n".join([
        "%s  %s" % (data["base_sha256"], SRC_HTML),
        "%s  %s" % (sha256_file(OUT_JSON), OUT_JSON),
        "%s  %s" % (sha256_file(OUT_DIR / "INGEST_LOG.md"), OUT_DIR / "INGEST_LOG.md"),
        "%s  %s" % (sha256_file(OUT_HTML), OUT_HTML),
        "%s  %s" % (sha256_file(CSS_PATH), CSS_PATH),
        "%s  %s" % (sha256_file(JS_PATH), JS_PATH),
        "",
    ])
    OUT_SHA.write_text(sums, encoding="utf-8")
    print(json.dumps({
        "counts": data["counts"],
        "validate": report,
        "out_html": str(OUT_HTML),
        "out_sha256": sha256_file(OUT_HTML),
        "bytes": OUT_HTML.stat().st_size,
    }, ensure_ascii=False, indent=2, default=str))
    hard = (
        report["struct_errors"]
        or report["unclosed"]
        or report["dup_ids"]
        or report["non_http"]
        or (not report["payload_equal"])
        or (not report["storage_key"])
        or (not report["export_keys_unchanged"])
        or report["daily_cards"] != data["counts"]["kept"]
        or report["daily_missing_ids"]
        or report["direction_cards"] != 54
        or report["video_cards"] != 178
        or report["research_cards"] != 4
    )
    if hard:
        raise SystemExit("校验未通过，见上方 validate")
    print("VALIDATE_OK")


if __name__ == "__main__":
    main()
