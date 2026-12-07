#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble the 2026-12-02 integrated market report. No new research. Do not write into 11-25 or 11-27 dirs."""
from __future__ import annotations

import csv
import hashlib
import json
import re
import shutil
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote

ROOT = Path("/workspace/tasks/SLG_CREATIVE_TREND")
ORIG = ROOT / "FINAL_20261125" / "FINAL_REPORT.html"
NPM = ROOT / "NEW_PRODUCT_MODULE"
OUT = ROOT / "FINAL_INTEGRATED_20261202"
PARTS = OUT / "parts"

PRODUCTS = [
    ("Whiteout Survival", "6443575749"),
    ("Kingshot", "6739554056"),
    ("Lords Mobile: Kingdom Wars", "1071976327"),
    ("Viking Rise", "6443577184"),
    ("Total Battle: War Strategy", "1274132545"),
    ("Foundation: Galactic Frontier", "6737595599"),
    ("X-Clash: Survival Challenge", "6744812012"),
    ("Tiles Survive!", "6738109752"),
]
SEVEN = [p[0] for p in PRODUCTS if p[0] != "Tiles Survive!"]
SIX = [p[0] for p in PRODUCTS if p[0] not in ("Tiles Survive!", "Whiteout Survival")]
MONTHS = ["2026-08", "2026-09", "2026-10"]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def extract_section(html: str, sid: str) -> str:
    m = re.search(rf'<section[^>]*\bid="{re.escape(sid)}"[^>]*>[\s\S]*?</section>', html)
    if not m:
        raise SystemExit(f"missing section id={sid}")
    return m.group(0)


def extract_style(html: str) -> str:
    m = re.search(r"<style>([\s\S]*?)</style>", html)
    if not m:
        raise SystemExit("missing style")
    return m.group(1)


def extract_downloads(html: str) -> list[dict]:
    items = []
    for m in re.finditer(r"<a\b([^>]+)>([\s\S]*?)</a>", html):
        attrs, inner = m.group(1), m.group(2)
        href_m = re.search(r'href="(data:[^"]+)"', attrs)
        dl_m = re.search(r'download="([^"]+)"', attrs)
        if not href_m or not dl_m:
            continue
        label = re.sub(r"<[^>]+>", "", inner).strip()
        items.append({"href": href_m.group(1), "download": dl_m.group(1), "label": label})
    return items


def decode_data_uri(href: str) -> bytes:
    header, payload = href.split(",", 1)
    if "base64" in header:
        import base64
        return base64.b64decode(payload)
    return unquote(payload).encode("utf-8")


def pct(n: int, d: int, digits: int = 1) -> str:
    if d == 0:
        raise ZeroDivisionError
    x = 100.0 * n / d
    return f"{x:.{digits}f}"


def almost(a: float, b: float, tol: float = 0.051) -> bool:
    return abs(a - b) <= tol


def main() -> None:
    orig = ORIG.read_text(encoding="utf-8")
    css = extract_style(orig) + "\n" + (OUT / "css_extra.css").read_text(encoding="utf-8")
    downloads = extract_downloads(orig)
    if len(downloads) != 7:
        raise SystemExit(f"expected 7 embedded downloads, got {len(downloads)}")

    # Decode ranking CSV for numeric audit
    ranking_csv = None
    monthly_csv = None
    product_csv = None
    dedupe_json = None
    for d in downloads:
        raw = decode_data_uri(d["href"])
        if "全部可复核榜位" in d["download"]:
            ranking_csv = raw.decode("utf-8-sig")
        elif "渠道与月份" in d["download"]:
            monthly_csv = raw.decode("utf-8-sig")
        elif "产品合计" in d["download"]:
            product_csv = raw.decode("utf-8-sig")
        elif "去重敏感性" in d["download"]:
            dedupe_json = json.loads(raw.decode("utf-8"))
    if not ranking_csv or not monthly_csv or not product_csv or not dedupe_json:
        raise SystemExit("failed to decode embedded sources")

    audit = run_numeric_audit(ranking_csv, monthly_csv, product_csv, dedupe_json)

    sections = {
        "forms": extract_section(orig, "forms"),
        "trend": extract_section(orig, "trend"),
        "products": extract_section(orig, "products"),
        "gameplay": extract_section(orig, "gameplay"),
        "story": extract_section(orig, "story"),
        "logic": extract_section(orig, "logic"),
        "appendix": extract_section(orig, "appendix"),
    }
    appendix = inject_appendix(sections["appendix"], downloads)

    new_parts = [
        (PARTS / "01_edition.html").read_text(encoding="utf-8"),
        (PARTS / "02_summary.html").read_text(encoding="utf-8"),
        sections["forms"],
        sections["trend"],
        sections["products"],
        sections["gameplay"],
        sections["story"],
        sections["logic"],
        (PARTS / "03_newproducts.html").read_text(encoding="utf-8"),
        (PARTS / "04_gemini.html").read_text(encoding="utf-8"),
        (PARTS / "05_merge.html").read_text(encoding="utf-8"),
        appendix,
    ]

    html = build_html(css, "\n".join(new_parts))
    html = html.replace("<details>", "<details open>")
    html_path = OUT / "FINAL_INTEGRATED_REPORT.html"
    html_path.write_text(html, encoding="utf-8")

    write_support_files(audit, html_path, downloads)
    print("HTML_BYTES", html_path.stat().st_size)
    print("HTML_SHA256", sha256_file(html_path))
    print("AUDIT_OK", audit["ok"])
    if not audit["ok"]:
        raise SystemExit("numeric audit failed: " + json.dumps(audit["failures"], ensure_ascii=False))


def inject_appendix(appendix_html: str, downloads: list[dict]) -> str:
    extra = (PARTS / "06_appendix_extra.html").read_text(encoding="utf-8")
    # Insert extra coverage before the technical research-status heading.
    marker = "<details><summary>原始研究状态与数据引用（技术信息）</summary>"
    if marker not in appendix_html:
        raise SystemExit("appendix marker not found")
    inserted = (
        '<details open><summary>新品模块与 Gemini 独立稿的方法边界</summary>'
        '<div class="details-body">' + extra + "</div></details>\n" + marker
    )
    appendix_html = appendix_html.replace(marker, inserted, 1)
    # Add integrated sources after existing list, before closing section.
    added = """
<li>[12] 主体报告 HTML（2026-11-25）
<small>/workspace/tasks/SLG_CREATIVE_TREND/FINAL_20261125/FINAL_REPORT.html</small></li>
<li>[13] 主体报告自检与数字复算
<small>/workspace/tasks/SLG_CREATIVE_TREND/FINAL_20261125/SELF_CHECK.md 与 NUMERIC_CHECK.json</small></li>
<li>[14] 新品模块 Grok 独立分析稿（2026-11-25）
<small>/workspace/tasks/SLG_CREATIVE_TREND/NEW_PRODUCT_MODULE/GROK_ANALYSIS.md</small></li>
<li>[15] Gemini 独立判断原文与官方会话
<small>/workspace/tasks/SLG_CREATIVE_TREND/NEW_PRODUCT_MODULE/GEMINI_ANALYSIS_RAW.md ；https://gemini.google.com/app/3bc3d1db7a4f4614</small></li>
<li>[16] 新品来源覆盖、公开来源与矩阵
<small>SOURCE_COVERAGE.md、PUBLIC_SOURCES.md、SOURCE_MATRIX.csv、SOURCE_MATRIX_2026_PRIMARY.csv、ARTICLE_INDEX.csv</small></li>
<li>[17] 课题卡与新品模块说明
<small>/workspace/tasks/SLG_CREATIVE_TREND/TASK.md 与 BRIEF_NEW_PRODUCT_MODULE.md</small></li>
<li>[18] 对照整合稿 INTEGRATED_MODULE.md（2026-12-02）
<small>/workspace/tasks/SLG_CREATIVE_TREND/NEW_PRODUCT_MODULE/INTEGRATED_MODULE.md ；SHA256 9874f85536a95a9900fc45e2651a0af295a34773cb8514fe1ee0b2904e1e98c2</small></li>
<li>[19] 上一版合成总稿（2026-11-27，本轮不覆盖）
<small>/workspace/tasks/SLG_CREATIVE_TREND/FINAL_INTEGRATED_20261127/FINAL_INTEGRATED_REPORT.html</small></li>
"""
    # The original list ends with [11] ... EXIT_RESUME.json then maybe closing tags.
    if "EXIT_RESUME.json" not in appendix_html:
        raise SystemExit("cannot find end of original source list")
    # Insert after the [11] list item. Find the last </li> after EXIT_RESUME.
    pos = appendix_html.rfind("EXIT_RESUME.json")
    li_end = appendix_html.find("</li>", pos)
    if li_end < 0:
        raise SystemExit("cannot close last source li")
    insert_at = li_end + len("</li>")
    appendix_html = appendix_html[:insert_at] + "\n" + added + appendix_html[insert_at:]
    return appendix_html


def build_html(css: str, body_sections: str) -> str:
    title = "头部SLG广告与新品探索总稿：该押什么、入口怎样变、以及K1/K2/孵化该怎么做"
    desc = (
        "在2026年11月25日主体报告与11月27日合成总稿之上，于12月2日并入对照整合稿INTEGRATED_MODULE。"
        "广告窗口为8款产品、2026年8至10月、美国iOS、Facebook与AppLovin；"
        "新品模块另有源群与公开来源。占比是榜内视频构成，不是花费。"
    )
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta name="description" content="{desc}"/>
<title>{title}</title>
<style>
{css}
</style>
</head>
<body>
<main>
<header>
<p class="eyebrow">决策总稿 · 2026 年 12 月 2 日 · 北京时间 / Asia/Shanghai</p>
<h1>头部 SLG 广告在怎样变化，<br/>新品入口怎样探索，<br/>以及 K1 / K2 / 孵化该怎么做</h1>
<p class="lead">先把规则和后果拍清楚，再判断入口许诺在游戏里能否成立。<br/>不要因为“AI 短剧很显眼”，就把它当成整个市场的主流。</p>
<p class="scope">广告窗口：8 款产品 · 2026 年 8–10 月 · 美国 iOS · Facebook / AppLovin</p>
<p class="edition-line">新品模块：飞书源群可见历史至 2026-11-25；Gemini 独立稿基于当时 15 份公开来源。2026-12-02 并入 INTEGRATED_MODULE.md（SHA256 9874f85536a95a9900fc45e2651a0af295a34773cb8514fe1ee0b2904e1e98c2）。本版为本地合成，不新增采集或上传。</p>
</header>
<nav>
<a href="#edition">本版说明</a>
<a href="#summary">先读结论</a>
<a href="#forms">样本事实</a>
<a href="#trend">月份与渠道</a>
<a href="#products">产品分层</a>
<a href="#gameplay">玩法表达</a>
<a href="#story">剧情承接</a>
<a href="#logic">业务逻辑</a>
<a href="#newproducts">新品探索</a>
<a href="#gemini">Gemini 独立判断</a>
<a href="#merge">对照整合</a>
<a href="#appendix">附录</a>
</nav>
{body_sections}
<footer>
<p>2026 年 12 月 2 日 · 北京时间｜在 11 月 25 日主体报告与 11 月 27 日总稿之上并入对照整合稿；不新增采集、看片、上传或执行授权。</p>
<p>离线自包含 HTML：图表、样式与关键数据均在本文件内；外部链接只用于回看来源。</p>
<p class="print-tip">打印提示：浏览器“打印 → 保存为 PDF”；展开需要保留的附录后打印。完整可保存内嵌数据的版本是本 HTML；PDF 为便于翻阅的附件。</p>
</footer>
</main>
</body>
</html>
"""


def run_numeric_audit(ranking_csv: str, monthly_csv: str, product_csv: str, dedupe: dict) -> dict:
    rows = list(csv.DictReader(ranking_csv.splitlines()))
    failures = []
    notes = []

    def fail(msg):
        failures.append(msg)

    if len(rows) != 927:
        fail(f"rows {len(rows)} != 927")

    videos = [r for r in rows if r["广告容器"] == "video"]
    if len(videos) != 645:
        fail(f"videos {len(videos)} != 645")

    forms = Counter(r["主形式"] for r in videos)
    if forms.get("G") != 439 or forms.get("D") != 124 or forms.get("U") != 41 or forms.get("X") != 41:
        fail(f"forms {dict(forms)}")
    if forms["G"] + forms["D"] + forms["U"] + forms["X"] != 645:
        fail("forms do not sum to 645")

    # rounded percents
    g_p, d_p, u_p, x_p = (float(pct(forms[k], 645)) for k in "GDUX")
    if (g_p, d_p, u_p, x_p) != (68.1, 19.2, 6.4, 6.4):
        fail(f"form percents {(g_p,d_p,u_p,x_p)}")
    if abs((g_p + d_p + u_p + x_p) - 100.1) > 0.001:
        fail("rounded form percents should add to 100.1")

    subtypes = Counter(r["直接玩法子类"] for r in videos if r["主形式"] == "G")
    expect_sub = {
        "资源经营／基地建造": 198,
        "单题解谜／规则选择": 92,
        "数值赛道／兵力门": 74,
        "塔防布阵": 39,
        "其他与混合": 32,
        "动作探索／战斗": 4,
        "投喂／生物成长": 0,
    }
    # 0 may be absent
    for name, n in expect_sub.items():
        got = subtypes.get(name, 0)
        if got != n:
            fail(f"subtype {name}: {got} != {n}")
    if sum(subtypes.values()) != 439:
        fail(f"subtype sum {sum(subtypes.values())} != 439")
    top3 = 198 + 92 + 74
    if top3 != 364 or pct(top3, 439) != "82.9":
        fail(f"top3 {top3} pct {pct(top3,439)}")
    for name, n, want in [
        ("资源经营／基地建造", 198, "45.1"),
        ("单题解谜／规则选择", 92, "21.0"),
        ("数值赛道／兵力门", 74, "16.9"),
        ("塔防布阵", 39, "8.9"),
        ("其他与混合", 32, "7.3"),
        ("动作探索／战斗", 4, "0.9"),
    ]:
        if pct(n, 439) != want:
            fail(f"{name} pct {pct(n,439)} != {want}")

    seven_v = [r for r in videos if r["产品"] in SEVEN]
    seven_g = [r for r in seven_v if r["主形式"] == "G"]
    if len(seven_v) != 559 or len(seven_g) != 413:
        fail(f"seven {len(seven_v)} G {len(seven_g)}")
    if pct(413, 559) != "73.9":
        fail(f"seven pct {pct(413,559)}")
    seven_d = sum(1 for r in seven_v if r["主形式"] == "D")
    if seven_d != 92 or pct(92, 559) != "16.5":
        fail(f"seven drama {seven_d} pct {pct(seven_d,559)}")

    six_v = [r for r in videos if r["产品"] in SIX or r["产品"] == "Whiteout Survival"]
    # 六款外部 = SEVEN minus Foundation
    six_ext_v = [r for r in videos if r["产品"] not in ("Foundation: Galactic Frontier", "Tiles Survive!")]
    six_ext_g = [r for r in six_ext_v if r["主形式"] == "G"]
    if len(six_ext_v) != 480 or len(six_ext_g) != 401:
        fail(f"six ext {len(six_ext_v)} G {len(six_ext_g)}")
    if pct(401, 480) != "83.5":
        fail(f"six ext pct {pct(401,480)}")

    tiles_v = [r for r in videos if r["产品"] == "Tiles Survive!"]
    tiles_g = [r for r in tiles_v if r["主形式"] == "G"]
    if len(tiles_v) != 86 or len(tiles_g) != 26 or pct(26, 86) != "30.2":
        fail(f"tiles {len(tiles_v)} G {len(tiles_g)}")

    # channels
    fb = [r for r in rows if r["渠道"] == "Facebook"]
    al = [r for r in rows if r["渠道"] == "AppLovin"]
    if len(fb) != 480 or len(al) != 447:
        fail(f"channel rows fb {len(fb)} al {len(al)}")
    fb_v = [r for r in fb if r["广告容器"] == "video"]
    al_v = [r for r in al if r["广告容器"] == "video"]
    if len(fb_v) != 478 or len(al_v) != 167:
        fail(f"channel videos fb {len(fb_v)} al {len(al_v)}")
    containers = Counter(r["广告容器"] for r in rows)
    if containers.get("playable") != 147 or containers.get("full_screen") != 73 or containers.get("banner") != 60 or containers.get("image") != 2:
        fail(f"containers {dict(containers)}")
    if 147 + 73 + 60 + 2 != 282:
        fail("non-video != 282")

    # FB / AL monthly seven-group
    expect_month = {
        ("Facebook", "2026-08"): (139, 103, 29, "74.1", "20.9"),
        ("Facebook", "2026-09"): (139, 101, 29, "72.7", "20.9"),
        ("Facebook", "2026-10"): (140, 103, 22, "73.6", "15.7"),
        ("AppLovin", "2026-08"): (61, 43, 5, "70.5", "8.2"),
        ("AppLovin", "2026-09"): (42, 32, 4, "76.2", "9.5"),
        ("AppLovin", "2026-10"): (38, 31, 3, "81.6", "7.9"),
    }
    for (ch, mo), (v, g, d, gp, dp) in expect_month.items():
        subset = [r for r in videos if r["渠道"] == ch and r["月份"] == mo and r["产品"] in SEVEN]
        got_v, got_g, got_d = len(subset), sum(1 for r in subset if r["主形式"] == "G"), sum(1 for r in subset if r["主形式"] == "D")
        if (got_v, got_g, got_d) != (v, g, d):
            fail(f"{ch} {mo} counts {(got_v,got_g,got_d)} != {(v,g,d)}")
        if pct(got_g, got_v) != gp or pct(got_d, got_v) != dp:
            fail(f"{ch} {mo} pct {pct(got_g,got_v)} / {pct(got_d,got_v)}")

    # equal weight six products AL, exclude Whiteout and Tiles
    eq = []
    for mo in MONTHS:
        rates = []
        for p in SIX:
            vs = [r for r in videos if r["产品"] == p and r["渠道"] == "AppLovin" and r["月份"] == mo]
            n = len(vs)
            g = sum(1 for r in vs if r["主形式"] == "G")
            if n == 0:
                fail(f"equal-weight missing videos {p} {mo}")
                continue
            rates.append(g / n)
        avg = sum(rates) / len(rates)
        eq.append(round(avg * 100, 1))
    if eq != [73.9, 77.1, 76.7]:
        fail(f"equal weight {eq} != [73.9, 77.1, 76.7]")

    # Whiteout AL Oct videos = 0
    w_oct = [r for r in videos if r["产品"] == "Whiteout Survival" and r["渠道"] == "AppLovin" and r["月份"] == "2026-10"]
    if len(w_oct) != 0:
        fail(f"Whiteout AL Oct videos {len(w_oct)}")

    # drama
    drama = [r for r in videos if r["主形式"] == "D"]
    if len(drama) != 124:
        fail(f"drama {len(drama)}")
    drama_status = Counter((r["剧情严格同场"] or "").strip() for r in drama)
    expect_drama = {"开头局部": 60, "持续": 10, "排除或不适用": 47, "待判": 7}
    if dict(drama_status) != expect_drama:
        fail(f"drama status {dict(drama_status)} != {expect_drama}")
    if 60 + 10 + 47 + 7 != 124:
        fail("drama parts do not sum to 124")
    if pct(70, 124) != "56.5" or pct(77, 124) != "62.1":
        fail(f"drama bounds {pct(70,124)} {pct(77,124)}")
    if pct(60, 124) != "48.4" or pct(10, 124) != "8.1" or pct(47, 124) != "37.9" or pct(7, 124) != "5.6":
        fail("drama inner percents")
    # 56/70 from Foundation+Tiles; 10 continuous all from those two — verify
    ft = {"Foundation: Galactic Frontier", "Tiles Survive!"}
    proven = [r for r in drama if r["剧情严格同场"] in ("开头局部", "持续")]
    proven_ft = [r for r in proven if r["产品"] in ft]
    continuous = [r for r in drama if r["剧情严格同场"] == "持续"]
    if len(proven) != 70 or len(proven_ft) != 56:
        fail(f"proven {len(proven)} from FT {len(proven_ft)}")
    if len(continuous) != 10 or any(r["产品"] not in ft for r in continuous):
        fail("continuous not all from Foundation/Tiles")

    # Product video / gameplay / drama totals
    expect_prod = {
        "Whiteout Survival": (77, 72, 0, 60, 60, 12, 17),
        "Kingshot": (79, 34, 25, 28, 58, 6, 21),
        "Lords Mobile: Kingdom Wars": (85, 73, 12, 48, 60, 25, 25),
        "Viking Rise": (68, 55, 3, 48, 60, 7, 8),
        "Total Battle: War Strategy": (75, 75, 0, 60, 60, 15, 15),
        "Foundation: Galactic Frontier": (79, 12, 50, 5, 60, 7, 19),
        "X-Clash: Survival Challenge": (96, 92, 2, 58, 60, 34, 36),
        "Tiles Survive!": (86, 26, 32, 6, 60, 20, 26),
    }
    for name, exp in expect_prod.items():
        pv = [r for r in videos if r["产品"] == name]
        fb = [r for r in pv if r["渠道"] == "Facebook"]
        al = [r for r in pv if r["渠道"] == "AppLovin"]
        got = (
            len(pv),
            sum(1 for r in pv if r["主形式"] == "G"),
            sum(1 for r in pv if r["主形式"] == "D"),
            sum(1 for r in fb if r["主形式"] == "G"),
            len(fb),
            sum(1 for r in al if r["主形式"] == "G"),
            len(al),
        )
        if got != exp:
            fail(f"product {name} {got} != {exp}")

    # Foundation / Tiles channel drama
    f_fb_d = sum(1 for r in videos if r["产品"] == "Foundation: Galactic Frontier" and r["渠道"] == "Facebook" and r["主形式"] == "D")
    f_al_d = sum(1 for r in videos if r["产品"] == "Foundation: Galactic Frontier" and r["渠道"] == "AppLovin" and r["主形式"] == "D")
    t_fb_d = sum(1 for r in videos if r["产品"] == "Tiles Survive!" and r["渠道"] == "Facebook" and r["主形式"] == "D")
    t_al_d = sum(1 for r in videos if r["产品"] == "Tiles Survive!" and r["渠道"] == "AppLovin" and r["主形式"] == "D")
    if (f_fb_d, f_al_d, t_fb_d, t_al_d) != (43, 7, 32, 0):
        fail(f"channel drama {(f_fb_d,f_al_d,t_fb_d,t_al_d)}")

    # Dedupe
    for group, key, ev, ek, eg in [
        ("八款含对照", None, 645, 340, 224),
        ("七款对比组", SEVEN, 559, 305, 212),
        ("六款外部产品", [p for p in SEVEN if p != "Foundation: Galactic Frontier"], 480, 244, 204),
        ("自家对照", ["Tiles Survive!"], 86, 35, 12),
    ]:
        info = dedupe[group]
        if info["视频席"] != ev or info["视频文件键数"] != ek or info["每席主形式相符的直接玩法文件键"] != eg:
            fail(f"dedupe {group} {info}")
    if pct(212, 305) != "69.5":
        fail(f"dedupe seven gameplay pct {pct(212,305)}")
    # recompute file keys for seven
    seven_keys = {}
    for r in seven_v:
        seven_keys.setdefault(r["文件键"], set()).add(r["主形式"])
    if len(seven_keys) != 305:
        fail(f"recomputed seven keys {len(seven_keys)}")
    conflict = sum(1 for forms_set in seven_keys.values() if len(forms_set) > 1)
    if conflict != 0:
        fail(f"seven form conflicts {conflict}")
    g_keys = sum(1 for forms_set in seven_keys.values() if forms_set == {"G"})
    # The official number is "每席主形式相符的直接玩法文件键" = 212, meaning keys whose every seat is G
    if g_keys != 212:
        # maybe some keys have only G among their forms; that's the same if no conflict
        fail(f"recomputed G keys {g_keys} != 212")

    # FB Foundation drama 17->10
    f_fb_sep = sum(1 for r in videos if r["产品"] == "Foundation: Galactic Frontier" and r["渠道"] == "Facebook" and r["月份"] == "2026-09" and r["主形式"] == "D")
    f_fb_oct = sum(1 for r in videos if r["产品"] == "Foundation: Galactic Frontier" and r["渠道"] == "Facebook" and r["月份"] == "2026-10" and r["主形式"] == "D")
    if (f_fb_sep, f_fb_oct) != (17, 10):
        fail(f"Foundation FB drama Sep/Oct {(f_fb_sep,f_fb_oct)}")

    # New product arithmetic
    npm = {
        "messages": 1723,
        "year_sum": 443 + 518 + 448 + 314,
        "readable_sum": 1655 + 30 + 38,
        "y2026_parts": 306 + 3 + 5,
        "fulltext": 21 + 37,
        "fetch": 55 + 7,
        "matrix": 830 + 6,
    }
    if npm["year_sum"] != 1723:
        fail(f"year sum {npm['year_sum']}")
    if npm["readable_sum"] != 1723:
        fail(f"readable sum {npm['readable_sum']}")
    if npm["y2026_parts"] != 314:
        fail(f"2026 parts {npm['y2026_parts']}")
    if npm["fulltext"] != 58:
        fail("21+37 != 58")
    if npm["fetch"] != 62:
        fail("55+7 != 62")
    if npm["matrix"] != 836:
        fail("830+6 != 836")

    # Gemini sha
    gemini_path = NPM / "GEMINI_ANALYSIS_RAW.md"
    gemini_sha = sha256_file(gemini_path)
    expected_gemini = "3677c03a55c5f3adddbadb102c9ac82aa259b058d0f240d175c71e4f1e08ccac"
    if gemini_sha != expected_gemini:
        fail(f"gemini sha {gemini_sha} != {expected_gemini}")

    grok_path = NPM / "GROK_ANALYSIS.md"
    grok_sha = sha256_file(grok_path)
    expected_grok = "9c0d73308472c4c3e822b084777e51489f4e1e06a71e99bd8e858a09526221fb"
    if grok_sha != expected_grok:
        fail(f"grok sha {grok_sha} != {expected_grok}")

    integrated_path = NPM / "INTEGRATED_MODULE.md"
    integrated_sha = sha256_file(integrated_path)
    expected_integrated = "9874f85536a95a9900fc45e2651a0af295a34773cb8514fe1ee0b2904e1e98c2"
    if integrated_sha != expected_integrated:
        fail(f"integrated sha {integrated_sha} != {expected_integrated}")
    if integrated_path.stat().st_size != 26910:
        fail(f"integrated bytes {integrated_path.stat().st_size} != 26910")

    # 48 aggregates and 24 product aggregates vs monthly/product csv
    monthly_rows = list(csv.DictReader(monthly_csv.splitlines()))
    product_rows = list(csv.DictReader(product_csv.splitlines()))
    if len(monthly_rows) != 48:
        fail(f"monthly aggregate rows {len(monthly_rows)} != 48")
    if len(product_rows) != 24:
        fail(f"product aggregate rows {len(product_rows)} != 24")

    # Recompute a monthly row from ranking to confirm match: 七款对比组 Facebook 2026-08
    def agg_match():
        groups = {
            "八款含对照": [p[0] for p in PRODUCTS],
            "七款对比组": SEVEN,
            "六款外部产品": [p for p in SEVEN if p != "Foundation: Galactic Frontier"],
            "自家对照": ["Tiles Survive!"],
        }
        channels = {
            "双渠道": ["Facebook", "AppLovin"],
            "Facebook": ["Facebook"],
            "AppLovin": ["AppLovin"],
        }
        month_map = {
            "三月合计": MONTHS,
            "2026-08": ["2026-08"],
            "2026-09": ["2026-09"],
            "2026-10": ["2026-10"],
        }
        mism = 0
        for row in monthly_rows:
            prods = groups[row["产品组"]]
            chs = channels[row["渠道"]]
            mos = month_map[row["月份"]]
            sub = [r for r in rows if r["产品"] in prods and r["渠道"] in chs and r["月份"] in mos]
            vids = [r for r in sub if r["广告容器"] == "video"]
            if int(row["原榜席"]) != len(sub) or int(row["视频"]) != len(vids):
                mism += 1
                continue
            if int(row["G"]) != sum(1 for r in vids if r["主形式"] == "G"):
                mism += 1
        return mism

    mism = agg_match()
    if mism:
        fail(f"{mism} monthly aggregate rows mismatch underlying data")

    audit = {
        "ok": not failures,
        "failures": failures,
        "notes": notes,
        "rows": 927,
        "videos": 645,
        "forms": {"G": 439, "U": 41, "D": 124, "X": 41},
        "form_percents_one_decimal": {"G": 68.1, "D": 19.2, "U": 6.4, "X": 6.4},
        "form_percents_sum_due_to_rounding": 100.1,
        "subtypes": expect_sub,
        "top3_gameplay": {"count": 364, "percent_of_439": 82.9},
        "seven_product_videos": 559,
        "seven_product_gameplay": 413,
        "seven_product_gameplay_percent": 73.9,
        "seven_product_drama": 92,
        "seven_product_drama_percent": 16.5,
        "six_external_videos": 480,
        "six_external_gameplay": 401,
        "tiles_videos": 86,
        "tiles_gameplay": 26,
        "dedupe_seven": {"videos": 559, "file_keys": 305, "gameplay_keys": 212, "percent": 69.5},
        "applovin_equal_weight_six_percent": eq,
        "facebook_positions": 480,
        "facebook_videos": 478,
        "applovin_positions": 447,
        "applovin_videos": 167,
        "non_video": 282,
        "all_48_aggregate_rows_match_underlying_data": mism == 0,
        "all_24_product_aggregate_rows_counted": len(product_rows) == 24,
        "candidate_files_added_to_sample": 0,
        "new_research": False,
        "new_video_reviews": False,
        "independent_research_validation_claimed": False,
        "original_stage_results_preserved": True,
        "b1_b11_remain_partial": True,
        "gemini_sha256": gemini_sha,
        "gemini_session": "https://gemini.google.com/app/3bc3d1db7a4f4614",
        "grok_analysis_sha256": grok_sha,
        "integrated_module_sha256": integrated_sha,
        "integrated_module_bytes": 26910,
        "new_product_coverage": {
            "messages": 1723,
            "years": {"2023": 443, "2024": 518, "2025": 448, "2026": 314},
            "readable_system_deleted": [1655, 30, 38],
            "primary_2026": 188,
            "all_2026_labels": 274,
            "matrix_rows": 836,
            "fulltexts": 58,
            "read": 21,
            "unread": 37,
            "public_pages": 19,
            "public_products": 13,
            "gemini_public_pages": 15,
        },
    }
    return audit


def write_support_files(audit: dict, html_path: Path, downloads: list[dict]) -> None:
    numeric_path = OUT / "NUMERIC_CHECK.json"
    numeric = {k: v for k, v in audit.items() if k not in ("notes",)}
    numeric_path.write_text(json.dumps(numeric, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    sources = {
        "assembled_at": "2026-12-02T18:10:00+08:00",
        "timezone": "Asia/Shanghai",
        "scope_advertising": {
            "country": "US",
            "system": "iOS",
            "months": MONTHS,
            "channels": ["Facebook", "AppLovin"],
            "products": [{"name": n, "ios_id": i} for n, i in PRODUCTS],
        },
        "inputs": [],
        "gemini": {
            "path": str(NPM / "GEMINI_ANALYSIS_RAW.md"),
            "sha256": sha256_file(NPM / "GEMINI_ANALYSIS_RAW.md"),
            "session": "https://gemini.google.com/app/3bc3d1db7a4f4614",
            "public_sources_in_brief": 15,
            "later_public_pages_not_resubmitted": 4,
        },
        "integrated_module": {
            "path": str(NPM / "INTEGRATED_MODULE.md"),
            "sha256": sha256_file(NPM / "INTEGRATED_MODULE.md"),
            "bytes": (NPM / "INTEGRATED_MODULE.md").stat().st_size,
            "used_to_upgrade_chapter": 12,
            "claims_sources": [
                str(NPM / "GROK_ANALYSIS.md"),
                str(NPM / "GEMINI_ANALYSIS_RAW.md"),
            ],
            "independent_process_claim_verified": False,
        },
        "previous_integrated_report": {
            "path": str(ROOT / "FINAL_INTEGRATED_20261127" / "FINAL_INTEGRATED_REPORT.html"),
            "sha256": sha256_file(ROOT / "FINAL_INTEGRATED_20261127" / "FINAL_INTEGRATED_REPORT.html"),
        },
        "embedded_from_main_report": [
            {"download": d["download"], "sha256": sha256_bytes(decode_data_uri(d["href"]))}
            for d in downloads
        ],
    }
    input_files = [
        ORIG,
        ROOT / "FINAL_20261125" / "SELF_CHECK.md",
        ROOT / "FINAL_20261125" / "NUMERIC_CHECK.json",
        ROOT / "FINAL_20261125" / "SOURCE_REFERENCES.json",
        NPM / "GROK_ANALYSIS.md",
        NPM / "GEMINI_ANALYSIS_RAW.md",
        NPM / "SELF_CHECK.md",
        NPM / "SOURCE_COVERAGE.md",
        NPM / "PUBLIC_SOURCES.md",
        NPM / "GEMINI_PUBLIC_ADDITIONS_NOT_SUBMITTED.txt",
        ROOT / "TASK.md",
        ROOT / "BRIEF_NEW_PRODUCT_MODULE.md",
        NPM / "INTEGRATED_MODULE.md",
        ROOT / "FINAL_INTEGRATED_20261127" / "FINAL_INTEGRATED_REPORT.html",
        ROOT / "FINAL_INTEGRATED_20261127" / "SELF_CHECK.md",
        ROOT / "FINAL_INTEGRATED_20261127" / "NUMERIC_CHECK.json",
    ]
    for p in input_files:
        sources["inputs"].append({
            "path": str(p),
            "bytes": p.stat().st_size,
            "sha256": sha256_file(p),
        })
    (OUT / "SOURCE_REFERENCES.json").write_text(
        json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    self_check = f"""# 总稿合成自检（2026-12-02，北京时间 / Asia/Shanghai）

## 范围
- 合成对象：2026-11-25 主体报告、11-27 合成总稿基座、新品模块（Grok 独立稿 + 来源覆盖）、Gemini 独立判断原文，以及 2026-12-02 对照整合稿 `INTEGRATED_MODULE.md`。
- 本轮用对照整合稿升级 / 替换原第 12 章「合成取舍」，不是另起一份报告。没有重做 8 款广告窗口研究，没有新采集、新看片、新 Codex 轮次；没有上传 AdClaw，没有发飞书，没有联系浩洋或其他 agent。
- 原始 B1–B11 官方结果仍为 PARTIAL，本总稿未改口，也不把本次数字自检冒充独立研究验收。
- Gemini 原文 SHA256 已实核为 `{sha256_file(NPM / "GEMINI_ANALYSIS_RAW.md")}`，与 11-25 / 11-27 记录一致；官方会话 https://gemini.google.com/app/3bc3d1db7a4f4614 。后补 4 个公开商店页未写入 Gemini 已评范围。
- Grok 独立稿 SHA256 已实核为 `{sha256_file(NPM / "GROK_ANALYSIS.md")}`，与 11-27 记录一致；两份 11-25 原稿本轮未改。
- 对照整合稿 SHA256 已再次实核为 `{sha256_file(NPM / "INTEGRATED_MODULE.md")}`（26910 字节），与父端交待一致。本轮核的是落盘文件哈希，不把「只用了两份 11-25 独立稿、没进 Codex、没传 AdClaw、没交浩洋」写成已经独立过程核证的事实。

## 口径保持
- 广告窗口：8 款 × 2026 年 8–10 月 × 美国 iOS × Facebook / AppLovin。
- 占比是榜内视频构成，不是花费；剧情不等于 AI；不能由榜位推消耗或 ROI；三个月不能回答全年趋势；无我方库存映射，故不能称「从未做过」。
- 事实与判断在版式上分开；要点前置。第 12 章把共同判断、分歧并列保留、仅 Gemini / 仅 Grok 各自待核证、缺证据不能写进结论分开书写，没有把分歧捉成一条执行计划，也没有把待核事项写进结论。
- 保留口径：分化在入口 / 承诺 / 承接；Farm Rise 与 Ant Survival 公开页不能证实大地图；承诺能否兑现比开场好看更关键；没有消耗留存回本就不能比哪类入口更有效；不能写成只往更轻更融合前进；只建议研究不是执行授权；6–12 月三种情景切分和权重不能一一对应；建议落点 Grok 按 K1/K2/孵化、Gemini 按产品类型漏斗，两套分层不要混用。
- 广告窗口关键数字以 11-25 / 11-27 已复算一致的数为准，本轮未改数。

## 关键数字复算
- 数字审计：{"通过" if audit["ok"] else "失败"}。失败项：{audit["failures"] if audit["failures"] else "无"}。
- 927 行 = Facebook 480 + AppLovin 447；视频 645 = 478 + 167。非视频 282 = 147 试玩 + 73 全屏单元 + 60 横幅 + 2 静态图。
- 四主形式 439 + 124 + 41 + 41 = 645。比例 68.1%、19.2%、6.4%、6.4%；一位小数相加 100.1%，正文已提示四舍五入。
- 439 直接玩法子类：198 + 92 + 74 + 39 + 32 + 4 + 0，前三类合计 364/439 = 82.9%。
- 七款比较组 413/559 = 73.9%，人物剧情 92/559 = 16.5%；六款外部 401/480 = 83.5%；Tiles 26/86 = 30.2%。
- 七款按文件键去重 212/305 = 69.5%；主形式冲突文件键为 0。
- AppLovin 固定六款（不含 Whiteout，因其 10 月榜内无视频）产品等权：73.9%、77.1%、76.7%。已用内嵌全部可复核榜位逐月重算。
- 全部 48 行组别/月份/渠道聚合已与 927 行底表核对{("一致" if audit.get("all_48_aggregate_rows_match_underlying_data") else "不一致")}。
- 新品覆盖加减：443+518+448+314=1723；1655+30+38=1723；306+3+5=314；21+37=58；55+7=62；830+6=836。
- 与 11-27 `NUMERIC_CHECK.json` 对照：广告窗口关键计数与百分比应完全一致。

## 第 12 章升级要点（相对 11-27）
- 用四类结构替换原先较早期的「择优合并」叙述：共同判断、分歧并列保留、仅 Gemini / 仅 Grok 各自待核证、缺证据不能写进结论，在正文中分开可见。
- 增加「证据层级不同的产品对照」表，只对照、不互相补写新事实。
- 删除把 Grok 的 K1/K2/孵化建议与 Gemini 的产品类型漏斗合成一张执行表的做法；两套分层分列。
- 主体报告自己的三条广告窗口情景，与新品两稿情景分开保留，不压成一条预测。
- 保留《游戏新知》既有交叉阅读，以及广告主体全部关键判断与数字。

## 仍存在的缺口
- 37 份已回收全文未精读；188 个 2026 主帖目录未完成实体/版本消歧；7 个广告剧情榜位仍待判；上半年附件与旧年 94 个文档未取正文。
- 无实际花费、留存、成熟回本；无我方库存映射；无 AI 工艺逐条核验。
- Gemini 未评后补 4 页公开商店，也未读内部 UX 正文和广告窗口底表。
- 本轮未独立核证 UX 整合过程（是否只用两份 11-25 稿、是否进过 Codex / 上传 / 交浩洋），只核了对接文件的 SHA 与字节数。
"""
    (OUT / "SELF_CHECK.md").write_text(self_check, encoding="utf-8")

    # Manifest written later after PDF, but write a partial now.
    manifest = {
        "assembled_at_beijing": "2026-12-02",
        "timezone": "Asia/Shanghai",
        "files": [],
        "numeric_audit_ok": audit["ok"],
        "adclaw_upload": False,
        "feishu_send": False,
        "new_research": False,
        "b1_b11_remain_partial": True,
        "integrated_module_sha256": audit["integrated_module_sha256"],
    }
    (OUT / "DELIVERY_MANIFEST.partial.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
