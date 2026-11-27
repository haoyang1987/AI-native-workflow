"""Build and verify the local UX1 HTML from the manifest-pinned inputs."""

import hashlib
import json
import re
import subprocess
from collections import Counter
from dataclasses import dataclass
from difflib import SequenceMatcher
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
BASE = ROOT / "raw/base_v8_3_1.html"
SOURCE = ROOT / "raw/w6_clip_method_20261123.html"
HTML = OUT / "k2_ref_library_v8_3_2.html"
PLATFORM = ROOT / "raw/deployed_v3.html"
STORAGE_KEY = "k2IncubationReferenceVideoMarksV1"
EXPORT_FIELDS = [
    "项目", "方向", "机制分类", "参考原型视频", "视频链接", "优先级", "备注",
    "观察片段", "原作事实", "项目改造启发", "目标助手", "标记状态", "证据级",
]
W6 = {
    "84_1": ("Switch 规则对照", "只抽闭合镜头 4–7 / 13–14 / 18–20 / 35–36。",
             "37–44 为原片尾卡。源报告把本片用于主机规则对照，主成片用 84_3。"),
    "84_2": ("备选", "14–44 作连续玩法参考。中央永久水印覆盖主角。",
             "源报告未指定独立结尾。108–145 结算、设置和改名跳过，146–180 第二局另计。"),
    "84_3": ("主推", "独立钩子接同局 21–46。完整因果用 16–46，段内已含 18–21。",
             "独立钩子版可接同局 52–55 闭合并击杀，再接 CTA。完整因果版由 16–46 直接接 CTA。"),
    "85_1": ("备选", "可取 10–17、73–79 或 113–118 观察出兵。7–54 全局参考须剪等待。",
             "45–52 为该局多州压制胜利。另两局胜利点见 100 / 142。源报告未指定跨段拼接，按同局取结果。"),
    "85_2": ("主推", "独立钩子接同局 7–33。完整因果用 3–33，段内已含 4–7。",
             "48–73 只短接合流攻最后红州的行动和胜利结果，再接 CTA，落点逐帧定。119–139 属第二局，独立作备选。"),
    "85_3": ("备选 · 仅中心面板", "裁掉两侧复制画及右侧假 UI 后，22–52 作参考。",
             "75–89、140–157 的合兵胜利可作结果参考。166–168 CapCut 尾卡跳过，源报告未定同局段序。"),
    "86_1": ("手机主推", "独立钩子接同局 13–38。完整因果 8–38 含 Collect Stickmans 提示和钩子。",
             "27–38 踢 Boss ×3.6 后接 CTA，39 起为菜单。72–114、138–175 可各自作后关对照。"),
    "86_2": ("桌面规则对照", "0–33 保留首关完整因果。41–80、85–121、130–176 各自作后关对照。",
             "首关踢 Boss ×3.2。后关结果见 67 起 ×2.4、108 起 ×2.4、164 起 ×2.2。按独立桌面局处理。"),
}
HOOK = {
    "84": "主推 84_3 的 18–21 圈地闭合。备选同片 22–25、35–38。9:16 保留完整竖屏玩法。",
    "85": "主推 85_2 的 4–7 出兵扣驻防、州界变蓝。备选同片 10–13。",
    "86": "手机主推 86_1 的 10–13 收同色小人变大，画面停在变色门前。备选同片 77–80。",
}
RULE_86 = "核片记录显示，收集同色小人会自动变大并升级，撞异色小人会掉级缩小，跑酷到终点踢 Boss。两条片源均无合球或合成决策。"
CLIP_FACT = {
    "84_1": "Nintendo Switch 宣传蒙太奇可见拖线与闭合改色，包含分级、分屏和菜单。",
    "84_2": "Android 手机实录可见圈地闭合与击杀，中间有覆盖主角的永久水印。",
    "84_3": "手机竖屏圈地玩法置于横屏黑边内，闭合后区域改色，后段有同局击杀。",
    "85_1": "可见鼠标操作。出兵扣减驻防数，攻下州后变色。源片包含讲解与多局。",
    "85_2": "可见出兵扣 10 驻防、州界变蓝，以及同局合流攻下最后一州。设备版本未核。",
    "85_3": "中心面板可见出兵占州。两侧为复制画，右侧箭头与 99899 为编辑叠加的假 UI。",
    "86_1": RULE_86 + "该片为手机竖屏，首关踢 Boss ×3.6。",
    "86_2": RULE_86 + "该片可见桌面鼠标及 Space 提示，具体发行版本待核。",
}
CSS = """
.w6-clip{margin:12px 0;padding:11px 12px;border:1px solid #d4e9e6;border-left:3px solid var(--teal);border-radius:8px;background:#f2fbfa;font-size:13px;overflow-wrap:anywhere}
.w6-clip h5{font-size:14px;margin:0 0 7px;color:#086965}
.w6-clip dl{display:grid;grid-template-columns:max-content minmax(0,1fr);gap:5px 9px;margin:0}
.w6-clip dt{font-weight:700}.w6-clip dd{margin:0}
.w6-clip details{margin-top:8px;padding-top:7px}
.w6-clip p{margin:7px 0 0}
.w6-clip-scope{font-size:13px}
"""
SCOPE = """
<details class="w6-clip-scope" id="w6-clip-scope"><summary>W6 剪法的核片范围与理论依据</summary>
<p>依据《孵化 W6 剪法》2026-11-23 与完整分析记录。8 条均按本地副本全长分析，合计 1292.6 秒（21 分 32.6 秒，约 21 分 33 秒）。84_1 为 44.6 秒，85_3 为 168 秒，其余六条各 180 秒。六条较长 YouTube 源片仅覆盖前 3 分钟，完整观看口径限本地副本。</p>
<p>剪段为【创意定】的秒级定位，剪辑落点须逐帧微调。拼接、改造及新包装为【假设】，投放效果与实机承接待验证，产品去留沿用既有候选口径。地块只作辅助认知，85 的动作是出兵扣驻防并使州变色。</p>
<ul class="source-list">
<li><b>(5) 首 3 秒单一动作</b> 主推 84_3 18–21、85_2 4–7、86_1 10–13。86_2 的 6–9 包含两动作，列为桌面对照备选。</li>
<li><b>(16) 货不对板</b> 剪段依据已分析片源。84_1 标 Switch 版本，85_3 右栏假 UI 须去，86_2 发行版本待核。CTA 使用制作尾板并遵循片中玩法。</li>
<li><b>(22) 意见汇总定稿</b> 源报告汇总 UX 清单、核片与创意意见，产品保留、待定和舍弃交产品决策。</li>
<li><b>(23) 完整看片</b> 源报告的完整分析范围是上述 8 份本地副本，时间码待剪辑逐帧微调。</li>
</ul>
<p>额外用到 (14)(15)(24)。(8)(10)(12)(13)(17)(18) 是源脚本对照标注。84_3、85_2、86_1 的独立钩子与完整因果各为一版，均按同局衔接，避免重复动作。</p>
</details>
"""


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_utf8(path):
    return path.read_bytes().decode("utf-8", errors="strict")


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_manifest():
    path = ROOT / "input_manifest.json"
    entries = json.loads(read_utf8(path))
    seen = set()
    records = []
    for entry in entries:
        relative = entry["path"]
        expected = entry["sha256"]
        require(re.fullmatch(r"(?:raw|_rules)/[\w.-]+", relative) and relative not in seen,
                f"Invalid manifest path: {relative}")
        require(re.fullmatch(r"[0-9a-f]{64}", expected), f"Invalid SHA256: {relative}")
        file = ROOT / relative
        require(file.resolve() == file and file.is_file(), f"Invalid manifest file: {relative}")
        data = file.read_bytes()
        actual = digest(data)
        require(actual == expected, f"Manifest SHA256 mismatch: {relative}")
        records.append({"path": relative, "source": entry["source"], "expected_sha256": expected,
                        "sha256": actual, "bytes": len(data)})
        seen.add(relative)
    require({"raw/base_v8_3_1.html", "raw/w6_clip_method_20261123.html",
             "raw/w6_clip_method_20261123.md", "raw/daily_items_v8_3_1.json"} <= seen,
            "Required source missing from manifest")
    return {"manifest_sha256": digest(path.read_bytes()), "entries": records}


@dataclass(eq=False)
class Element:
    tag: str
    attrs: dict
    start: int
    content: int
    parent: object
    close: int = 0
    end: int = 0


class Markup(HTMLParser):
    VOID = set("area base br col embed hr img input link meta param source track wbr".split())

    def __init__(self, text):
        super().__init__()
        self.text = text
        self.line_offsets = [0, *(match.end() for match in re.finditer("\n", text))]
        self.elements = []
        self.stack = []
        self.feed(text)
        self.close()
        require(not self.stack, "Unclosed HTML element")

    def position(self):
        line, col = self.getpos()
        return self.line_offsets[line - 1] + col

    def handle_starttag(self, tag, attrs):
        start = self.position()
        content = start + len(self.get_starttag_text())
        parent = self.stack[-1] if self.stack else None
        require(len(attrs) == len(dict(attrs)), f"Duplicate attributes at {self.getpos()}")
        element = Element(tag, dict(attrs), start, content, parent)
        self.elements.append(element)
        if tag in self.VOID:
            element.close = element.end = content
        else:
            self.stack.append(element)

    def handle_endtag(self, tag):
        require(self.stack and self.stack[-1].tag == tag, f"Mismatched </{tag}> at {self.getpos()}")
        element = self.stack.pop()
        element.close = self.position()
        element.end = self.text.index(">", element.close) + 1

    def outer(self, element):
        return self.text[element.start:element.end]

    def inner(self, element):
        return self.text[element.content:element.close]

    def children(self, element, tag):
        return [item for item in self.elements if item.parent is element and item.tag == tag]

    def within(self, element, tag):
        return [item for item in self.elements if element.content <= item.start < element.close and item.tag == tag]

    def ids(self):
        return {item.attrs["id"]: item for item in self.elements if "id" in item.attrs}


def plain(html):
    return " ".join(unescape(re.sub(r"<[^>]*>", "", html)).split())


def replace_one(text, old, new):
    require(text.count(old) == 1, f"Expected one occurrence: {old[:100]}")
    return text.replace(old, new, 1)


def replace_match(text, pattern, replacement):
    result, count = re.subn(pattern, lambda _: replacement, text)
    require(count == 1, f"Expected one match: {pattern}")
    return result


def clip_source():
    report = Markup(read_utf8(SOURCE))
    table = next(item for item in report.elements if item.tag == "table")
    rows = {}
    for tr in report.children(table, "tr")[1:]:
        cells = report.children(tr, "td")
        require(len(cells) == 12, "Unexpected W6 source table schema")
        fields = [plain(report.inner(cell)) for cell in cells]
        key = f"{fields[0]}_{fields[2]}"
        link, = report.within(cells[3], "a")
        rows[key] = dict(zip(
            ("number", "product", "index", "youtube_id", "ux", "segments", "hook",
             "creative_rating", "risk", "coverage", "theory", "blocker"),
            fields, strict=True))
        rows[key]["url"] = link.attrs["href"]
        rows[key]["source_line"] = 1 + report.text.count("\n", 0, tr.start)
        require(re.fullmatch(r"[A-Za-z0-9_-]{11}", fields[3]) and
                link.attrs["href"] == f"https://www.youtube.com/watch?v={fields[3]}",
                f"Unexpected source link for {key}")
    require(list(rows) == list(W6), "Unexpected W6 source rows")
    summary = read_utf8(ROOT / "raw/w6_clip_method_20261123.md")
    require("1292.6" in summary and all(f"({key})" in summary for key in (5, 16, 22, 23)),
            "W6 summary does not support scope and theory")
    return rows


def add_search(text, words):
    return re.sub(r'( data-search=")([^"]*)"', lambda m: m[1] + m[2] + " " + escape(words) + '"',
                  text, count=1)


def make_clip(key, source):
    seat, body, ending = W6[key]
    refs = [
        ("画面观察", CLIP_FACT[key]),
        ("裁切、菜单、水印与版本风险", source["risk"]),
        ("可用段【创意定】", source["segments"]),
        ("原建议与核片修订", source["ux"]),
        ("核片范围", source["coverage"]),
        ("视频可表现（创意判断）", source["creative_rating"]),
        ("已知限制", source["blocker"]),
    ]
    notes = "\n".join(f"<p><b>{label}</b> {escape(value)}</p>" for label, value in refs if value != "—")
    return f"""
      <div class="w6-clip" id="w6-clip-{key.replace('_', '-')}" data-w6-clip="{key}">
        <h5>W6 剪法【假设】 · {escape(seat)}</h5>
        <dl><dt>首 3 秒</dt><dd>{escape(source['hook'])}</dd>
        <dt>主体</dt><dd>{escape(body)}</dd><dt>结尾</dt><dd>{escape(ending)}</dd></dl>
        <details><summary>裁切风险、核片范围与来源</summary>
        {notes}
        <p><b>来源</b> 《孵化 W6 剪法》2026-11-23 第 1 节 {key} · YouTube {source['youtube_id']}（本卡视频入口）</p>
        <p><b>理论</b> {source['theory']}。意见汇总见本批 (22)。时间码为秒级定位，落点须逐帧微调。</p>
        </details>
      </div>"""


def build(base, rows):
    doc = Markup(base)
    by_id = doc.ids()
    edits = []
    directions, videos = [], []

    def patch(old, new):
        require(base.count(old) == 1, f"Patch target not unique: {old[:100]}")
        start = base.index(old)
        edits.append((start, start + len(old), new))

    def after(marker, added):
        require(base.count(marker) == 1, f"Insertion point not unique: {marker}")
        offset = base.index(marker) + len(marker)
        edits.append((offset, offset, added))

    patch("参考原型库 · v8.3.1 · 2026-11-23</title>", "参考原型库 · v8.3.2 · 2026-11-23</title>")
    patch("<span>版本 <b>v8.3.1</b> · 2026-11-23</span><span>上一版 v8.3 · 2026-11-20</span>",
          "<span>版本 <b>v8.3.2</b> · 2026-11-23</span><span>上一版 v8.3.1 · 2026-11-23</span>")
    patch("<b>当前库（v8.3.1）：</b>", "<b>当前库（v8.3.2）：</b>")
    patch("+W6 待定圈地/合球 10 条，状态均为候选", "+W6 84–93 共 10 条，状态均为候选")
    patch("参考原型库 · v8.2.2 · 2026-11-20 · HTML only</footer>",
          "参考原型库 · v8.3.2 · 2026-11-23 · HTML only</footer>")
    patch('<article class="card direction-card" data-kind="direction" data-evidence="B" data-dir-id="k2-growth"',
          '<article class="card direction-card" id="k2-growth" data-kind="direction" data-evidence="B" data-dir-id="k2-growth"')
    after("</style>", f'<style id="w6-clip-style">{CSS}</style>')
    after("避免把外部机制误写成项目现有功能。</p>", """
<details class="changelog" id="changelog-v8-3-2" open><summary>v8.3.2 变更日志（2026-11-23）</summary><ul>
<li>W6 84–86 的 8 张视频卡加入创意剪法、裁切风险、核片边界与来源，支持原有标记和导出。</li>
<li>86 旧版「合球变大 / 合球堆叠」口径已更正。两条参考片均为收同色小人变大、异色掉级、终点踢 Boss。</li>
</ul></details>""")

    for number, hook in HOOK.items():
        direction = by_id[f"dir-inc-w6-{number}"]
        keys = [key for key in rows if key.startswith(number + "_")]
        first = by_id[f"video-v-w6-{keys[0].replace('_', '-')}-inc-w6-{number}"]
        video_section = first.parent.parent
        require(video_section.tag == "details", f"Missing video group for {number}")
        header = base[direction.start:video_section.start]
        current = header
        if number == "86":
            current = current.replace("合球堆叠/变大对巨人", "收同色变大/终点踢 Boss")
            current = current.replace("待定·圈地扩张/合球成长", "W6 孵化候选")
            current = replace_one(current, "收同色变大/终点踢 Boss（UX 分类）", "收同色变大/终点踢 Boss（核片规则）")
            current = replace_one(current, "【商店/描述归纳，未实机 30 分钟】沿赛道跑、收集并合并色团让角色变大变强，冲到终点后跟巨大怪物对打。", RULE_86)
            current = replace_one(current, "本轮按合球变大+打巨人收入。", "历史 UX 旧称「合球变大 / 合球堆叠」已按本轮核片更正。")
            current = replace_one(current, "原作事实为 UX 按 Google Play / Steam 商店描述归纳（A）",
                                  "玩法按 86_1、86_2 本地核片记录校正，商店信息仍沿用 UX 来源（A）")
            current = replace_one(current, "出征路上合并变大", "出征路上收同色单位变大")
        current = replace_one(current, "待补（创意未连看；机制仅有 UX 商店归纳，见原作品事实）。",
                              "核片规则与具体可用段见下方参考视频。")
        current = replace_match(current, r"<p><b>买量/素材钩子：</b>[^<]*</p>",
                                f"<p><b>买量/素材钩子【假设】</b> {hook}</p>")
        if number == "84":
            current += SCOPE
        search_words = "W6 剪法 " + " ".join(keys)
        if number == "86":
            search_words += " 收同色小人 异色掉级"
        edits.append((direction.start, video_section.start, add_search(current, search_words)))
        title = plain(re.search(r"<h3>(.*?)</h3>", current)[1])
        category = plain(re.search(r"<b>玩法系统：</b>(.*?)<br>", current)[1]).split("（", 1)[0]
        priority = direction.attrs["data-priority"]
        directions.append({"id": direction.attrs["data-dir-id"], "title": title,
                           "project": direction.attrs["data-project"], "priority": priority,
                           "videos": [f"v-w6-{key.replace('_', '-')}" for key in keys]})

        for key in keys:
            row = rows[key]
            video_id = f"v-w6-{key.replace('_', '-')}"
            card = by_id[f"video-{video_id}-inc-w6-{number}"]
            link, = doc.within(card, "a")
            require(link.attrs["href"] == row["url"], f"Video URL differs from source: {key}")
            old = doc.outer(card)
            new = replace_one(old, "<b>参考原型事实：</b>", "<b>UX 历史记录：</b>")
            new = replace_one(new, "创意未连看。UX 建议视频可表现", "核片前 UX 建议视频可表现")
            new = replace_one(new, "<b>建议观察片段：</b>UX 建议观察段", "<b>UX 历史观察片段：</b>观察段")
            if number == "86":
                new = new.replace("合球堆叠/变大对巨人", "收同色变大/终点踢 Boss")
                new = replace_one(new, "出征路上合并变大", "出征路上收同色单位变大")
                new = new.replace("合球变大后对打巨型怪物", "跑酷变大后踢 Boss（历史玩法称呼已更正）")
            end_of_title = re.search(r"</h4><p class=\"small\">.*?</p>", new).end()
            new = new[:end_of_title] + make_clip(key, row) + new[end_of_title:]
            new = add_search(new, "W6 剪法" + (" 收同色小人 异色掉级" if number == "86" else ""))
            edits.append((card.start, card.end, new))
            videos.append({
                "id": video_id, "title": plain(re.search(r"<h4>(.*?)</h4>", new)[1]), "category": category,
                "priority": priority, "direction": title, "url": row["url"], "observe": row["hook"] + "。主体 " + W6[key][1],
                "fact": CLIP_FACT[key],
                "inspiration": plain(re.search(r'<p class="inference"><b>项目改造启发：</b>(.*?)</p>', new)[1]),
                "evidence": card.attrs["data-evidence"],
                "evidence_note": f"《孵化 W6 剪法》2026-11-23 第 1 节 {key}。{row['coverage']}",
            })

    export_data = ("\n// W6 84–86: map the existing card mark IDs to the existing export schema.\n"
                   + f"payload.directions.push(...{json.dumps(directions, ensure_ascii=False)});\n"
                   + f"payload.videos.push(...{json.dumps(videos, ensure_ascii=False)});")
    marker = "function save(){localStorage.setItem(storageKey,JSON.stringify(marks))}"
    pos = base.index(marker)
    edits.append((pos, pos, export_data + "\n"))

    parts, spans = [], []
    end = total = 0
    for start, stop, updated in sorted(edits):
        require(start >= end, "Overlapping build edits")
        kept = base[end:start]
        parts.extend((kept, updated))
        total += len(kept)
        for tag, _, _, a, b in SequenceMatcher(None, base[start:stop], updated, autojunk=False).get_opcodes():
            if tag in {"insert", "replace"}:
                spans.append((total + a, total + b))
        total += len(updated)
        end = stop
    parts.append(base[end:])
    return "".join(parts), spans, directions, videos


def extract_payload(doc):
    script, = (doc.inner(item) for item in doc.elements if item.tag == "script")
    payload, _ = json.JSONDecoder().raw_decode(script.split("const payload = ", 1)[1])
    return script, payload


def http_valid(url):
    try:
        parts = urlsplit(url)
        _ = parts.port
    except ValueError:
        return False
    return (parts.scheme in {"http", "https"} and parts.hostname and
            not re.search(r"[\s\x00-\x1f\\]|%(?![A-Fa-f0-9]{2})", url))


def validate(base, updated, rows, directions, videos):
    old_doc, doc = Markup(base), Markup(updated)
    old_ids, ids = old_doc.ids(), doc.ids()
    id_occurrences = [item.attrs["id"] for item in doc.elements if "id" in item.attrs]
    require(len(id_occurrences) == len(ids) and old_ids.keys() <= ids.keys(), "Duplicate or lost HTML IDs")
    for kind in ("html", "head", "body", "main"):
        require(sum(item.tag == kind for item in doc.elements) == 1, f"Expected exactly one <{kind}>")
    require(updated.startswith("<!doctype html>") and '<meta charset="utf-8">' in updated,
            "HTML document or character encoding marker missing")

    def card_records(markup):
        return [(item.tag, {k: v for k, v in item.attrs.items()
                            if not (k == "id" and v == "k2-growth") and
                            not (k == "data-search" and re.match(r"(?:dir-inc-w6-|video-v-w6-)(?:84|85|86)(?:-|$)",
                                                                item.attrs.get("id", "")))})
                for item in markup.elements if item.attrs.get("data-kind")]

    require(card_records(old_doc) == card_records(doc), "Old card identities, sources or filter attributes changed")
    result = {}
    for name, count in {"direction": 64, "video": 207, "daily": 40, "research": 4, "daily-day": 6}.items():
        sizes = [sum(item.attrs.get("data-kind") == name for item in page.elements) for page in (old_doc, doc)]
        require(sizes == [count, count], f"Wrong old/new card counts for {name}")
        result[name] = {"before": sizes[0], "after": sizes[1]}
    daily = json.loads(read_utf8(ROOT / "raw/daily_items_v8_3_1.json"))
    require(old_doc.outer(old_ids["daily-intel"]) == doc.outer(ids["daily-intel"]),
            "Daily content or history changed")
    daily_cards = [e for e in doc.elements if e.attrs.get("data-kind") == "daily"]
    source_cards = {row["id"]: row for row in daily["items"]}
    require(set(source_cards) == {card.attrs["id"] for card in daily_cards}, "Daily input card IDs differ")
    for card in daily_cards:
        item = source_cards[card.attrs["id"]]
        links = {link.attrs["href"] for link in doc.within(card, "a")}
        require(card.attrs["data-source-key"] == item["source_key"] and
                {link["url"] for link in item["links"]} <= links, f"Daily source mismatch: {item['id']}")
    by_date = Counter(card.attrs["data-date"] for card in daily_cards)
    require(by_date == daily["counts"]["by_date_kept"], "Daily counts differ from source")
    history = doc.outer(ids["daily-history-notes"])
    require(all(item["date"] in history and item["reason"] in history for item in daily["history_notes"]) and
            len(doc.within(ids["daily-history-notes"], "li")) == 10, "Weekly/daily source history differs")
    source_section = next(item for item in old_doc.elements if item.tag == "section" and
                          old_doc.inner(item).startswith("<h2>工作区来源盘点与边界</h2>"))
    require(old_doc.outer(source_section) in updated, "Workspace and weekly candidate source notes changed")
    require(old_doc.outer(old_ids["subnav"]) == doc.outer(ids["subnav"]), "Original tab or filter controls changed")
    discarded = [old_doc.outer(item) for item in old_doc.elements if item.tag == "details" and
                 "discarded" in item.attrs.get("class", "").split()]
    require(all(block in updated for block in discarded), "Historical exclusion lists changed")
    for id_, element in old_ids.items():
        if "changelog" in id_:
            require(old_doc.outer(element) == doc.outer(ids[id_]), f"Version history changed: {id_}")

    def links(markup):
        return Counter(item.attrs["href"] for item in markup.elements if item.tag == "a" and "href" in item.attrs)

    old_links, new_links = links(old_doc), links(doc)
    require(old_links == new_links, "Original link references were changed")
    external = {url: n for url, n in new_links.items() if not url.startswith("#")}
    internal = {url: n for url, n in new_links.items() if url.startswith("#")}
    require(all(http_valid(url) for url in external), "Invalid HTTP(S) link syntax")
    require(all(unquote(url[1:]) in ids for url in internal), "Internal anchor missing")
    require(all(item.attrs["data-goto"] in ids for item in doc.elements if "data-goto" in item.attrs),
            "Scripted anchor missing")
    assets = [item.attrs for item in doc.elements if any(key in item.attrs for key in ("src", "srcset", "poster"))
              or item.tag in {"base", "link", "iframe", "object", "embed"}]
    require(not assets and not re.search(r"@import|url\s*\(", "".join(
        doc.inner(item) for item in doc.elements if item.tag == "style"), re.I), "Self-contained resource check failed")

    old_script, old_payload = extract_payload(old_doc)
    script, payload = extract_payload(doc)
    legacy_script = re.sub(r"\n// W6 84–86:[^\n]*\npayload\.directions\.push[^\n]*\npayload\.videos\.push[^\n]*\n", "", script)
    require(legacy_script == old_script and old_payload == payload, "Legacy JS or inline data changed")
    keys = re.search(r"const storageKey='([^']+)'", script)[1]
    require(keys == STORAGE_KEY, "Wrong localStorage key")
    completed = subprocess.run(["node", "--check", "-"], input=script.encode("utf-8"), capture_output=True, check=True)
    require(not completed.stderr, "node --check emitted diagnostics")

    clip_elements = [item for item in doc.elements if "data-w6-clip" in item.attrs]
    require([item.attrs["data-w6-clip"] for item in clip_elements] == list(rows), "Missing extra or misplaced W6 clip")
    mapping = []
    for item, video in zip(clip_elements, videos, strict=True):
        key = item.attrs["data-w6-clip"]
        row = rows[key]
        parent = item.parent
        url, = [a.attrs["href"] for a in doc.within(parent, "a")]
        require(url == row["url"] == video["url"] and
                parse_qs(urlsplit(url).query)["v"] == [row["youtube_id"]], f"Source video mismatch: {key}")
        require(parent.attrs["data-video-id"] == video["id"] + "-inc-w6-" + row["number"],
                f"W6 clip attached to wrong card: {key}")
        text = plain(doc.inner(item))
        require(all(part in text for part in (*W6[key], row["risk"], row["coverage"], row["hook"],
                                             row["segments"], row["theory"], "【假设】", "【创意定】")),
                f"W6 clip missing source material: {key}")
        mapping.append({"key": key, "card_dom_id": parent.attrs["id"], "mark_id": parent.attrs["data-video-id"],
                        "url": url, "source_line": row["source_line"], "coverage": row["coverage"],
                        "title": video["title"], "direction": video["direction"], "evidence": video["evidence"]})
    current_86 = doc.outer(ids["dir-inc-w6-86"])
    require(RULE_86 in current_86 and all(stale not in current_86 for stale in
            ("合球堆叠/变大对巨人", "合并色团", "沿路吞并色团", "出征路上合并变大", "合球变大后对打")),
            "86 still presents corrected legacy terms as facts")
    require(all(token in plain(doc.inner(ids["w6-clip-scope"])) for token in
                ("1292.6", "21 分 33 秒", "前 3 分钟", "(5)", "(16)", "(22)", "(23)")), "Missing W6 scope or theory")

    def mark_ids(payload_directions):
        return [f"{vid}-{d['id']}" for d in payload_directions for vid in d["videos"]]

    before = mark_ids(payload["directions"])
    revised = before + mark_ids(directions)
    all_video_ids = [item.attrs["data-video-id"] for item in doc.elements if item.attrs.get("data-kind") == "video"]
    require(len(revised) == len(set(revised)) and set(revised) <= set(all_video_ids), "Bad export-to-card mapping")
    return {
        "html_structure": {"doctype": "html", "duplicate_ids": [], "old_ids": len(old_ids), "new_ids": len(ids),
                           "added_ids": sorted(ids.keys() - old_ids.keys()), "node_check_exit_code": completed.returncode,
                           "inline_only": True},
        "preservation": {"cards": result, "daily_by_date": dict(sorted(by_date.items())), "daily_byte_identical": True,
                         "daily_history_records": 7, "daily_deduplication_records": 3,
                         "old_changelogs_and_workspace_source_notes_byte_identical": True,
                         "weekly_source_references": ["weekly_candidates_20261120.md", "weekly_candidates_20261113.md",
                                                      "/workspace/incubate/w4_round_20261106/report_20261106.md"],
                         "weekly_report_full_text": "not supplied as independent reports",
                         "legacy_script_and_payload_unchanged": True,
                         "legacy_script_sha256": digest(old_script.encode("utf-8")),
                         "tab_filter_controls_byte_identical": True, "historical_exclusion_lists": len(discarded),
                         "storage_key": keys},
        "links": {"external_occurrences": sum(external.values()), "external_unique": len(external),
                  "external_lost": 0, "http_s_syntax_valid": True, "external_http_status": "未联网复核",
                  "internal_occurrences": sum(internal.values()), "internal_unique": len(internal),
                  "old_missing_internal": sorted(url for url in internal if unquote(url[1:]) not in old_ids),
                  "new_missing_internal": [], "w6_video_crosswalk": mapping},
        "w6": {"integrated": len(mapping), "by_direction": {"84": 3, "85": 3, "86": 2},
               "corrected_86": RULE_86, "local_copies_seconds": 1292.6, "theory": [5, 16, 22, 23]},
        "export": {"fields": EXPORT_FIELDS, "legacy_indexed_cards": len(before), "current_indexed_cards": len(revised),
                   "w6_cards_added_to_export": mark_ids(directions),
                   "unindexed_w6_87_to_93": sorted(set(all_video_ids) - set(revised))},
    }


def locate(text, offset):
    return {"char_offset_0": offset, "byte_offset_0": len(text[:offset].encode("utf-8")),
            "line_1": 1 + text.count("\n", 0, offset), "column_1": offset - text.rfind("\n", 0, offset)}


MOJIBAKE = re.compile(r"锟斤拷|烫烫烫|屯屯屯|ï¿½|Ã[\x80-\xbf]|Â[\x80-\xbf]|â€[™œž“”¦“]|[\x80-\x9f]")


def encoding_scan(text, segments):
    result = {"utf8_strict": True, "u_fffd": [], "explicit_mojibake": [], "u_fffd_html_references": []}
    for begin, end in segments:
        part = text[begin:end]
        for field, pattern in [("u_fffd", "\ufffd"), ("explicit_mojibake", MOJIBAKE),
                               ("u_fffd_html_references", r"&#(?:65533|[xX][fF][fF][fF][dD]);")]:
            for match in re.finditer(pattern, part):
                result[field].append({"value": match[0], **locate(text, begin + match.start())})
    result["counts"] = {name: len(result[name]) for name in ("u_fffd", "explicit_mojibake", "u_fffd_html_references")}
    return result


def encoding_evidence(base, updated, spans):
    deployed = read_utf8(PLATFORM)
    groups = []
    source_offset = deployed_offset = 0
    for match in re.finditer("\ufffd+", deployed):
        length = match.start() - deployed_offset
        require(len(match[0]) == 3 and base[source_offset:source_offset + length] ==
                deployed[deployed_offset:match.start()], "Platform readback differs outside replacement groups")
        source_offset += length
        original = base[source_offset]
        groups.append({
            "index": len(groups) + 1,
            "platform": {"value": match[0], "context": deployed[max(0, match.start()-18):match.end()+18],
                         **locate(deployed, match.start())},
            "clean_source": {"value": original, "codepoint": f"U+{ord(original):04X}",
                             "context": base[max(0, source_offset-18):source_offset+19], **locate(base, source_offset)},
        })
        source_offset += 1
        deployed_offset = match.end()
    require(len(groups) == 50 and base[source_offset:] == deployed[deployed_offset:], "Unexpected v3 alignment")
    scans = {"base": encoding_scan(base, [(0, len(base))]),
             "local_v8_3_2": encoding_scan(updated, [(0, len(updated))]),
             "inserted_or_replaced_ranges_in_v8_3_2": encoding_scan(updated, spans),
             "cached_platform_v3": encoding_scan(deployed, [(0, len(deployed))])}
    for key in ("base", "local_v8_3_2", "inserted_or_replaced_ranges_in_v8_3_2"):
        require(not any(scans[key]["counts"].values()), f"Encoding anomaly in {key}")
    require(scans["cached_platform_v3"]["counts"] == {
        "u_fffd": 150, "explicit_mojibake": 0, "u_fffd_html_references": 0}, "Unexpected v3 encoding stats")
    evidence = {
        "method": "严格 UTF-8 解码；明显乱码使用常见替换残留、UTF-8 误解码片段与 C1 控制符的保守签名。",
        "mojibake_regex": MOJIBAKE.pattern, "scans": scans, "added_text_ranges": len(spans),
        "base_sha256": digest(base.encode("utf-8")), "local_sha256": digest(updated.encode("utf-8")),
        "cached_platform_sha256": digest(deployed.encode("utf-8")),
        "cached_platform_bytes": len(deployed.encode("utf-8")), "cached_platform_path": str(PLATFORM),
        "platform_replacement_groups": 50, "outside_groups_identical_to_clean_source": True,
        "platform_groups": groups, "current_online_readback": "本轮未联网复核",
    }
    write_json(OUT / "ENCODING_DIFF.json", evidence)
    return {name: scan["counts"] for name, scan in scans.items()}


def main():
    manifest = verify_manifest()
    base = read_utf8(BASE)
    rows = clip_source()
    updated, spans, directions, videos = build(base, rows)
    checks = validate(base, updated, rows, directions, videos)
    OUT.mkdir(exist_ok=True)
    html_bytes = updated.encode("utf-8")
    HTML.write_bytes(html_bytes)
    require(read_utf8(HTML) == updated, "Local HTML UTF-8 readback differs")
    evidence = {
        "stage": "UX1", "result": "PENDING_BROWSER", "input_manifest": manifest,
        "artifact": {"path": str(HTML), "sha256": digest(html_bytes), "bytes": len(html_bytes)},
        **checks, "encoding": encoding_evidence(base, updated, spans),
    }
    write_json(OUT / "VALIDATION.json", evidence)
    print(json.dumps({"state": "STATIC_PASS", "artifact": evidence["artifact"],
                      "link_counts": {key: value for key, value in checks["links"].items()
                                      if key != "w6_video_crosswalk"},
                      "export": {key: checks["export"][key] for key in ("legacy_indexed_cards", "current_indexed_cards")}},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
