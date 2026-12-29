#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v8.2.2: ingest 2026-11-20 daily items on top of v8.2.1 interaction fixes. No change to incubation facts."""
from __future__ import annotations

import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path("/workspace/tasks/K2_REF_LIBRARY/v8_2")
SRC = ROOT / "K2_新包装与新孵化_参考原型库_v8.2_2026-11-20.html"
OUT = ROOT / "K2_新包装与新孵化_参考原型库_v8.2.2_2026-11-20.html"
DIFF = ROOT / "FIX_v8_2_2.diff.txt"

OLD_REFRESH_CALL_TAB = (
    "document.querySelectorAll('[data-project-tab]').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('[data-project-tab]').forEach(x=>x.classList.remove('active'));b.classList.add('active');activeProject=b.dataset.projectTab;refresh()}));"
)
NEW_TAB = (
    "document.querySelectorAll('[data-project-tab]').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('[data-project-tab]').forEach(x=>x.classList.remove('active'));b.classList.add('active');activeProject=b.dataset.projectTab;refresh();if(window._revealActiveProject)window._revealActiveProject()}));"
)

OLD_SELECTED = (
    "function selectedRows(){return payload.directions.flatMap(d=>d.videos.map(vid=>{const v=payload.videos.find(x=>x.id===vid);const m=getMark(vid+'-'+d.id);return {项目:d.project,方向:d.title,机制分类:v.category,参考原型视频:v.title,视频链接:v.url,优先级:d.priority,备注:m.note||'',观察片段:m.observe||v.observe,原作事实:v.fact,项目改造启发:v.inference||v.inspiration||'',目标助手:m.target||'Ignis / Sozai',标记状态:m.status,证据级:v.evidence||''}})).filter(r=>r.标记状态==='已选'||r.标记状态==='高优先级')}"
)
NEW_SELECTED = (
    "function selectedRows(){return payload.directions.flatMap(d=>d.videos.map(vid=>{const v=payload.videos.find(x=>x.id===vid);const m=getMark(vid+'-'+d.id);return {'项目':d.project,'方向':d.title,'机制分类':v.category,'参考原型视频':v.title,'视频链接':v.url,'优先级':d.priority,'备注':m.note||'','观察片段':m.observe||v.observe,'原作事实':v.fact,'项目改造启发':v.inference||v.inspiration||'','目标助手':m.target||'Ignis / Sozai','标记状态':m.status,'证据级':v.evidence||''}})).filter(r=>r['标记状态']==='已选'||r['标记状态']==='高优先级')}"
)

REVEAL_JS = r"""
window._revealActiveProject=function(){
  const dir=document.getElementById('direction-section');
  if(dir) dir.classList.toggle('hidden', activeProject==='灵感日报');
  const target=activeProject==='灵感日报'?document.getElementById('daily-intel'):document.getElementById('direction-section');
  const bar=document.getElementById('version-bar');
  const nav=document.getElementById('subnav');
  const offset=(bar?bar.getBoundingClientRect().height:0)+(nav?nav.getBoundingClientRect().height:0)+8;
  if(target && !target.classList.contains('hidden')){
    const y=target.getBoundingClientRect().top+window.scrollY-offset;
    window.scrollTo(0, Math.max(0,y));
  }
};
"""

CHANGELOG = """<details class="changelog" id="changelog-v8-2-2" open><summary>v8.2.2 变更日志（2026-11-20）</summary><ul><li>把 2026-11-20 灵感日报 6 条去重后并入本库，现共 32 条（2026-11-16 至 2026-11-20）。不改原有孵化事实，不编评分，不另建库。</li><li>当前入口仍为报告 c7ff5ea9-1201-4c52-b8e1-de30127ee996，用 report update 出新版本路径；旧报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90 只保留历史，不再写入。</li><li>沿用 v8.2.1 的页签吸顶、日报区位置、中文键加引号和第一次点击可见修复。</li></ul></details><details class="changelog" id="changelog-v8-2-1"><summary>v8.2.1 变更日志（2026-11-19）</summary><ul>
<li>修复「灵感日报」页签点了看不见内容：页签改到版本条下方吸顶，日报区移到与方向卡同一位置，切换后立即滚到可见区域。不增删日报条目，不改原有事实。</li>
<li>导出函数里的中文键改为引号写法，避免部分环境下脚本被替换字符弄成语法错误，导致页签监听根本没有绑上。</li>
<li>补上日报区完整闭合，避免方向卡被包进「灵感日报」隐藏容器；切回方向/孵化页签时能看到方向卡。日报页签下收起方向专用筛选，课题/日期筛选紧挨标题，保证第一次点击就能看见。</li>
</ul></details>"""

CSS_REPLACEMENTS = [
    (
        ".tabs{display:flex;gap:8px;margin:9px 0 0}",
        ".tabs{display:flex;flex-wrap:wrap;gap:8px;margin:0}.tab{touch-action:manipulation}.topic-nav button,.date-nav a{touch-action:manipulation}#daily-intel,.daily-day,#direction-section{scroll-margin-top:160px}",
    ),
    (
        "#subnav{position:sticky;top:32px;z-index:45;background:#f5f7fb;padding:8px 0 6px;margin:0 -4px;border-bottom:1px solid var(--line)}",
        "#subnav{position:sticky;top:35px;z-index:45;background:#f5f7fb;padding:8px max(18px,calc((100vw - 1240px)/2)) 8px;border-bottom:1px solid var(--line);box-shadow:0 6px 16px #26375d14}#subnav.daily-mode #jumpnav,#subnav.daily-mode .priority-filter,#subnav.daily-mode .ev-filter,#subnav.daily-mode .video-filter,#subnav.daily-mode #export-json,#subnav.daily-mode #export-csv{display:none!important}",
    ),
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def patch(raw: str) -> str:
    # version chrome
    raw = raw.replace(
        "<title>K2 新包装与新孵化参考原型库 · v8.2 · 2026-11-19</title>",
        "<title>K2 新包装与新孵化参考原型库 · v8.2.2 · 2026-11-20</title>",
        1,
    )
    raw = raw.replace(
        '<div class="verbar" id="version-bar"><span>版本 <b>v8.2</b> · 2026-11-19</span><span>上一版 v8.1 · 2026-11-13</span><a href="#changelog">变更日志</a></div>',
        '<div class="verbar" id="version-bar"><span>版本 <b>v8.2.2</b> · 2026-11-20</span><span>上一版 v8.2.1 · 2026-11-19</span><a href="#changelog">变更日志</a></div>',
        1,
    )
    raw = raw.replace(
        "K2 新包装与新孵化参考原型库 · v8.2 · 2026-11-19 · HTML only",
        "K2 新包装与新孵化参考原型库 · v8.2.2 · 2026-11-20 · HTML only",
        1,
    )
    raw = raw.replace(
        '<details class="changelog" id="changelog-v8-2">',
        CHANGELOG + '<details class="changelog" id="changelog-v8-2">',
        1,
    )
    for a, b in CSS_REPLACEMENTS:
        if a not in raw:
            raise SystemExit("missing CSS snippet: " + a[:80])
        raw = raw.replace(a, b, 1)

    # move subnav to after verbar
    m = re.search(r'<div id="subnav">.*?</div></div>', raw, re.S)
    if not m:
        raise SystemExit("cannot find #subnav block")
    subnav = m.group(0)
    raw = raw[: m.start()] + raw[m.end() :]
    marker = '</div><header>'
    # verbar ends with </div><header>
    vb = raw.find('<div class="verbar" id="version-bar">')
    vb_end = raw.find("</div><header>", vb)
    if vb_end < 0:
        raise SystemExit("cannot find verbar end")
    raw = raw[: vb_end + len("</div>")] + subnav + raw[vb_end + len("</div>") :]

    # give direction section an id
    if "<section><h2>参考方向卡</h2>" not in raw:
        raise SystemExit("direction section not found")
    raw = raw.replace(
        "<section><h2>参考方向卡</h2>",
        '<section id="direction-section"><h2>参考方向卡</h2>',
        1,
    )

    # move the COMPLETE daily-intel (balanced sections, all dates) before direction-section
    daily_open = raw.find('<section id="daily-intel"')
    if daily_open < 0:
        raise SystemExit("cannot find daily-intel section")
    da, db = section_span(raw, daily_open)
    daily = raw[da:db]
    for need in ('id="daily-2026-11-16"', 'id="daily-2026-11-17"', 'id="daily-2026-11-18"', 'id="daily-2026-11-19"', 'id="daily-2026-11-20"', 'id="daily-history-notes"'):
        if need not in daily:
            raise SystemExit("daily-intel extract missing " + need)
    # date/topic nav immediately after h2 so first reveal shows filters
    mnav = re.search(
        r'(<section id="daily-intel" class="tab-only" data-project="灵感日报"><h2>灵感日报</h2>)(<p class="note">.*?</p>)(<div class="date-nav">.*?</div>)(<div class="topic-nav" id="daily-topic-nav">.*?</div>)',
        daily,
        re.S,
    )
    if not mnav:
        raise SystemExit("cannot reorder daily filters")
    daily = daily[: mnav.start()] + mnav.group(1) + mnav.group(3) + mnav.group(4) + mnav.group(2) + daily[mnav.end() :]
    raw = raw[:da] + raw[db:]
    anchor = '<section id="direction-section">'
    pos = raw.find(anchor)
    if pos < 0:
        raise SystemExit("direction-section anchor missing after move")
    raw = raw[:pos] + daily + raw[pos:]

    # hide direction grid when daily tab is active (refresh path)
    old_sync = "if(typeof window._syncDailyDayVisibility==='function')window._syncDailyDayVisibility();}"
    new_sync = "if(typeof window._syncDailyDayVisibility==='function')window._syncDailyDayVisibility();const dirSec=document.getElementById('direction-section');if(dirSec)dirSec.classList.toggle('hidden',activeProject==='灵感日报');const sub=document.getElementById('subnav');if(sub)sub.classList.toggle('daily-mode',activeProject==='灵感日报');}"
    if old_sync not in raw:
        raise SystemExit('refresh sync tail not found')
    raw = raw.replace(old_sync, new_sync, 1)

    # JS fixes
    if OLD_SELECTED not in raw:
        raise SystemExit("selectedRows snippet not found")
    raw = raw.replace(OLD_SELECTED, NEW_SELECTED, 1)
    if OLD_REFRESH_CALL_TAB not in raw:
        raise SystemExit("tab listener snippet not found")
    raw = raw.replace(OLD_REFRESH_CALL_TAB, NEW_TAB, 1)
    if "window._revealActiveProject=function" not in raw:
        if "refresh();\n</script>" in raw:
            raw = raw.replace("refresh();\n</script>", REVEAL_JS + "refresh();\n</script>", 1)
        elif "refresh();</script>" in raw:
            raw = raw.replace("refresh();</script>", REVEAL_JS + "refresh();</script>", 1)
        else:
            raise SystemExit("cannot insert reveal helper")
    if "window._revealActiveProject=function" not in raw:
        raise SystemExit("reveal helper missing after insert")

    # also hook jumpnav to reveal with offset (tab click already does it)
    old_jump = "if(t)t.click();const el=document.getElementById((a.getAttribute('href')||'').slice(1));if(el)el.scrollIntoView({behavior:'smooth',block:'start'})"
    new_jump = "if(t)t.click();const el=document.getElementById((a.getAttribute('href')||'').slice(1));if(el&&window._revealActiveProject){const bar=document.getElementById('version-bar');const nav=document.getElementById('subnav');const offset=(bar?bar.getBoundingClientRect().height:0)+(nav?nav.getBoundingClientRect().height:0)+8;window.scrollTo(0,Math.max(0,el.getBoundingClientRect().top+window.scrollY-offset));}else if(window._revealActiveProject)window._revealActiveProject()"
    if old_jump not in raw:
        raise SystemExit("jumpnav handler not found")
    raw = raw.replace(old_jump, new_jump, 1)

    old_topic = "document.querySelectorAll('.topic-filter').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('.topic-filter').forEach(x=>x.classList.remove('active'));b.classList.add('active');topicFilter=b.dataset.topic;refresh()}));"
    new_topic = "document.querySelectorAll('.topic-filter').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('.topic-filter').forEach(x=>x.classList.remove('active'));b.classList.add('active');topicFilter=b.dataset.topic;refresh();const first=[...document.querySelectorAll('.daily-card')].find(c=>!c.classList.contains('hidden'));if(first){const bar=document.getElementById('version-bar');const nav=document.getElementById('subnav');const offset=(bar?bar.getBoundingClientRect().height:0)+(nav?nav.getBoundingClientRect().height:0)+8;window.scrollTo(0,Math.max(0,first.getBoundingClientRect().top+window.scrollY-offset));}}));"
    if old_topic not in raw:
        raise SystemExit("topic-filter handler not found")
    raw = raw.replace(old_topic, new_topic, 1)
    return raw



def section_span(raw: str, at: int) -> tuple[int, int]:
    if raw.startswith("<section", at):
        open_tag = at
    else:
        open_tag = raw.rfind("<section", 0, at + 1)
    if open_tag < 0:
        raise SystemExit("section open not found")
    pos = raw.find(">", open_tag) + 1
    depth = 1
    for m in re.finditer(r"</?section\b[^>]*>", raw[pos:]):
        if m.group().startswith("</"):
            depth -= 1
            if depth == 0:
                return open_tag, pos + m.end()
        else:
            depth += 1
    raise SystemExit("section unclosed")


def payload_equal(a: str, b: str) -> bool:
    def pay(h):
        i = h.index("{", h.index("const payload = "))
        pl, _ = json.JSONDecoder().raw_decode(h[i:])
        return pl
    return pay(a) == pay(b)


def validate_structure(html_text: str, base: str) -> dict:
    VOID = {"meta", "br", "input", "img", "link", "hr", "source", "area", "base", "col", "embed", "param", "track", "wbr"}

    class P(HTMLParser):
        def __init__(s):
            super().__init__()
            s.stack, s.err, s.ids = [], [], []

        def handle_starttag(s, t, a):
            a = dict(a)
            if "id" in a:
                s.ids.append(a["id"])
            if t not in VOID:
                s.stack.append(t)

        def handle_endtag(s, t):
            if t in VOID:
                return
            if not s.stack or s.stack[-1] != t:
                s.err.append((t, s.stack[-1] if s.stack else None))
            for k in range(len(s.stack) - 1, -1, -1):
                if s.stack[k] == t:
                    del s.stack[k:]
                    break

    p = P()
    p.feed(html_text)
    p.close()
    report = {
        "struct_errors": len(p.err),
        "unclosed": list(p.stack),
        "dup_ids": [x for x in set(p.ids) if p.ids.count(x) > 1],
        "daily_cards": html_text.count('class="card daily-card"'),
        "direction_cards": len(re.findall(r'class="card direction-card', html_text)),
        "video_cards": len(re.findall(r'class="card video-card"', html_text)),
        "payload_equal": payload_equal(html_text, base),
        "quoted_keys": "'机制分类':v.category" in html_text and "r['标记状态']" in html_text,
        "subnav_before_header": html_text.find('id="subnav"') < html_text.find("<header>"),
        "daily_before_direction": html_text.find('id="daily-intel"') < html_text.find('id="direction-section"'),
        "has_reveal": "window._revealActiveProject=function" in html_text,
        "storage_key": "k2IncubationReferenceVideoMarksV1" in html_text,
    }
    da, db = section_span(html_text, html_text.find('<section id="daily-intel"'))
    dir_open = html_text.find('<section id="direction-section">')
    report["daily_closed_before_dir"] = 0 < db <= dir_open
    span = html_text[da:db]
    report["all_days_in_daily"] = all(
        s in span
        for s in (
            'id="daily-2026-11-16"',
            'id="daily-2026-11-17"',
            'id="daily-2026-11-18"',
            'id="daily-2026-11-19"',
            'id="daily-2026-11-20"',
            'id="daily-history-notes"',
        )
    )
    report["filters_after_h2"] = bool(
        re.search(
            r'<h2>灵感日报</h2><div class="date-nav">.*</div><div class="topic-nav" id="daily-topic-nav">',
            span,
            re.S,
        )
    )
    return report



def main():
    base = SRC.read_text(encoding="utf-8")
    out = patch(base)
    report = validate_structure(out, base)
    OUT.write_text(out, encoding="utf-8")
    DIFF.write_text(
        "from %s\n%s\n\nto %s\n%s\n\nvalidate=%s\n"
        % (SRC, sha256(SRC), OUT, sha256(OUT), json.dumps(report, ensure_ascii=False, indent=2)),
        encoding="utf-8",
    )
    print(json.dumps({"out": str(OUT), "sha256": sha256(OUT), "bytes": OUT.stat().st_size, "validate": report}, ensure_ascii=False, indent=2))
    hard = (
        report["struct_errors"]
        or report["unclosed"]
        or report["dup_ids"]
        or (not report["payload_equal"])
        or (not report["quoted_keys"])
        or (not report["subnav_before_header"])
        or (not report["daily_before_direction"])
        or (not report["has_reveal"])
        or (not report["daily_closed_before_dir"])
        or (not report["all_days_in_daily"])
        or (not report["filters_after_h2"])
        or report["daily_cards"] != 32
        or report["direction_cards"] != 54
        or report["video_cards"] != 178
        or (not report["storage_key"])
    )
    if hard:
        raise SystemExit("structure validate failed")
    print("STRUCTURE_OK")


if __name__ == "__main__":
    main()
