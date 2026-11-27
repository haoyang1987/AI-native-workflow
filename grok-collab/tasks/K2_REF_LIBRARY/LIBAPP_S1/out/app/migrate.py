#!/usr/bin/env python3
"""Migrate the frozen K2 v8.3.2 HTML into the standalone prototype database."""

import argparse
import hashlib
import json
import re
import sqlite3
import tempfile
from collections import Counter
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


WORKSPACE = Path(__file__).resolve().parents[2]
INPUTS = WORKSPACE / "inputs"
SOURCE = "k2_ref_library_v8_3_2.html"
CLIP_REFERENCE = "w6_clip_method_20261123.html"
VALIDATION = "VALIDATION.json"
SOURCE_HASHES = {
    SOURCE: "bc8db484cd9b79c08cfc4263a3864aa28600052ed5fb47e457ff81b8912113d7",
    "PRESERVATION.md": "0f56b377e5746cda0633078a069568489e933bd5c1702b18ab1874df0832ca13",
    VALIDATION: "c87e09a44d74dbcd111c1901ca97f0d2fae65771abc35ee358a078e5ca068270",
    CLIP_REFERENCE: "cf5d7bf97a2c881057b0975e965dd4696d23981c93c8e9dc69afa5ddecd5fd99",
}
KINDS = {"direction": 64, "video": 207, "daily": 40, "research": 4}
VOID_TAGS = set("area base br col embed hr img input link meta param source track wbr".split())
BLOCK_TAGS = set(
    "article blockquote dd details div dl dt h1 h2 h3 h4 h5 h6 li ol p "
    "pre section summary table td th tr ul".split()
)
MEDIA_ATTRIBUTES = {"src", "srcset", "poster", "data-thumbnail", "data-thumb", "data-poster"}
FIELD_TAGS = {"p", "li", "blockquote", "pre", "dt", "dd", "summary", "h4", "h5", "td", "th"}
EXPORT_COLUMNS = (
    "项目", "方向", "机制分类", "参考原型视频", "视频链接", "优先级", "备注",
    "观察片段", "原作事实", "项目改造启发", "目标助手", "标记状态", "证据级",
)
MARKS_KEY = "k2IncubationReferenceVideoMarksV1"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(content):
    return hashlib.sha256(content).hexdigest()


def json_text(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def normalize(text):
    return " ".join(text.split())


@dataclass
class Element:
    tag: str
    attributes: dict
    start: int
    end: int
    line: int
    parent: "Element | None" = field(repr=False)
    children: list = field(default_factory=list, repr=False)

    def descendants(self, *, own=False, skip_clip=False):
        for element in self.children:
            if not isinstance(element, Element):
                continue
            if own and element.tag == "article":
                continue
            if skip_clip and "data-w6-clip" in element.attributes:
                continue
            yield element
            yield from element.descendants(own=own, skip_clip=skip_clip)

    def markup(self, source):
        return source[self.start:self.end]

    def plain(self, *, own=False):
        return "\n".join(
            line for raw_line in "".join(text_parts(self.children, own=own)).splitlines()
            if (line := normalize(raw_line))
        )

    def has_class(self, name):
        return name in self.attributes.get("class", "").split()


def text_parts(parts, *, own):
    for part in parts:
        if isinstance(part, str):
            yield part
            continue
        if part.tag in {"script", "style"} or (own and part.tag == "article"):
            continue
        block = part.tag in BLOCK_TAGS or part.tag == "br"
        if block:
            yield "\n"
        yield from text_parts(part.children, own=own)
        if block:
            yield "\n"


class Document(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.source = source
        self.line_starts = [0] + [match.end() for match in re.finditer("\n", source)]
        self.root = Element("document", {}, 0, len(source), 1, None)
        self.stack = [self.root]
        self.feed(source)
        self.close()
        check(len(self.stack) == 1, "底稿 HTML 存在未闭合节点")

    def open_element(self, tag, attributes, closes):
        line, column = self.getpos()
        start = self.line_starts[line - 1] + column
        values = {name: value if value is not None else "" for name, value in attributes}
        check(len(values) == len(attributes), f"第 {line} 行有重复 HTML 属性")
        parent = self.stack[-1]
        element = Element(tag, values, start, start + len(self.get_starttag_text()), line, parent)
        parent.children.append(element)
        if not closes:
            self.stack.append(element)

    def handle_starttag(self, tag, attrs):
        self.open_element(tag, attrs, tag in VOID_TAGS)

    def handle_startendtag(self, tag, attrs):
        self.open_element(tag, attrs, True)

    def handle_endtag(self, tag):
        line, column = self.getpos()
        check(self.stack[-1].tag == tag, f"第 {line} 行 HTML 闭合顺序不符：{tag}")
        start = self.line_starts[line - 1] + column
        self.stack.pop().end = self.source.index(">", start) + 1

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def card_id(element):
    attributes = element.attributes
    id_attribute = {
        "direction": "data-dir-id",
        "video": "data-video-id",
        "daily": "id",
        "research": "id",
    }[attributes["data-kind"]]
    return attributes[id_attribute]


def enclosing(element, tag):
    parent = element.parent
    while parent is not None and parent.tag != tag:
        parent = parent.parent
    return parent


def fields_from(node, *, skip_clip=False, heading=None):
    fields = []
    pending_label = ""
    for block in node.descendants(own=True, skip_clip=skip_clip):
        if block is heading or block.tag not in FIELD_TAGS:
            continue
        content = normalize(block.plain(own=True))
        if not content:
            continue
        if block.tag in {"h4", "h5", "dt"}:
            if pending_label:
                fields.append({"label": "", "text": pending_label})
            pending_label = content
            continue
        if block.tag not in {"p", "li", "dd"}:
            fields.append({"label": "", "text": content})
            continue
        label = pending_label
        pending_label = ""
        parts = []
        for part in block.children:
            bold = isinstance(part, Element) and part.tag in {"b", "strong"}
            value = normalize(part.plain()) if bold else ""
            before = normalize("".join(text_parts(parts, own=True)))
            if bold and (value.endswith(("：", ":")) or (not label and not before)):
                if before or label:
                    fields.append({"label": label, "text": before.rstrip(" ·")})
                label = value.rstrip("：:")
                parts = []
            else:
                parts.append(part)
        value = normalize("".join(text_parts(parts, own=True)))
        if label or value:
            fields.append({"label": label, "text": value})
    if pending_label:
        fields.append({"label": "", "text": pending_label})
    return fields


def field_text(fields, *labels):
    return next((entry["text"] for entry in fields if entry["label"] in labels), "")


def anchor(element):
    return {"href": element.attributes["href"], "label": normalize(element.plain())}


def youtube_id(url):
    parts = urlsplit(url)
    values = parse_qs(parts.query).get("v", []) if parts.hostname == "www.youtube.com" else []
    if parts.path == "/watch" and len(values) == 1 and re.fullmatch(r"[A-Za-z0-9_-]{11}", values[0]):
        return values[0]
    return ""


def read_script(document):
    scripts = [element for element in document.root.descendants() if element.tag == "script"]
    check(len(scripts) == 1, "底稿导出脚本数量不符")
    script = "".join(scripts[0].children)
    prefix = re.search(r"(?m)^const payload\s*=\s*", script)
    check(prefix is not None, "找不到底稿内联索引")
    legacy, end = json.JSONDecoder().raw_decode(script, prefix.end())
    tail = script[end:]
    appended = re.findall(r"(?m)^payload\.(\w+)\.push\(\.\.\.(\[.*\])\);$", tail)
    check([name for name, _ in appended] == ["directions", "videos"], "内联索引追加语法变动")
    for name, records in appended:
        legacy[name].extend(json.loads(records))
    check(f"const storageKey='{MARKS_KEY}'" in tail, "底稿标记键变动")
    columns = re.search(r"keys=(\[[^\]]+\]),q=", tail)
    check(columns is not None, "找不到底稿导出列")
    check(tuple(re.findall(r"'([^']+)'", columns[1])) == EXPORT_COLUMNS, "底稿导出列变动")
    return legacy


def build_clip(node):
    title_node = next(child for child in node.descendants() if child.tag == "h5")
    fields = fields_from(node, heading=title_node)
    return {
        "key": node.attributes["data-w6-clip"],
        "id": node.attributes["id"],
        "title": title_node.plain(),
        "hook": field_text(fields, "首 3 秒"),
        "body": field_text(fields, "主体"),
        "ending": field_text(fields, "结尾"),
        "coverage": field_text(fields, "核片范围"),
        "risks": field_text(fields, "裁切、菜单、水印与版本风险"),
        "usable": field_text(fields, "可用段【创意定】"),
        "fields": fields,
        "text": node.plain(),
    }


def build_card(node):
    attributes = node.attributes
    kind = attributes["data-kind"]
    own = list(node.descendants(own=True))
    title_node = next(child for child in own if child.tag == ("h4" if kind == "video" else "h3"))
    fields = fields_from(node, skip_clip=True, heading=title_node)
    links = [anchor(child) for child in own if child.tag == "a" and "href" in child.attributes]
    preferred = next((link for link in links if urlsplit(link["href"]).scheme in {"http", "https"}), {})
    images = [dict(child.attributes) for child in own if child.tag == "img"]
    kicker = next((child.plain() for child in own if child.has_class("kicker")), "")
    return {
        "id": card_id(node),
        "kind": kind,
        "domId": attributes.get("id", ""),
        "title": title_node.plain(),
        "project": attributes["data-project"],
        "priority": attributes.get("data-priority", ""),
        "evidence": attributes.get("data-evidence", ""),
        "evidenceLabel": next((child.plain() for child in own if child.has_class("ev")), ""),
        "sourceUrl": preferred.get("href", ""),
        "sourceLabel": field_text(fields, "原始来源") or preferred.get("label", ""),
        "thumbnail": images[0].get("src", "") if images else "",
        "images": images,
        "searchText": attributes.get("data-search", ""),
        "tags": [child.plain() for child in own if child.has_class("chip")],
        "kicker": kicker,
        "status": next((child.plain() for child in own if child.has_class("status")), ""),
        "fact": field_text(fields, "原作品事实", "参考原型事实", "可验证素材", "看到了什么"),
        "inference": field_text(fields, "项目改造启发", "孵化启发", "我们能怎么用"),
        "observe": field_text(fields, "建议观察片段", "UX 历史观察片段"),
        "date": attributes.get("data-date", ""),
        "sourceKey": attributes.get("data-source-key", ""),
        "topics": attributes.get("data-topics", "").split(),
        "text": node.plain(own=True),
        "attributes": attributes,
        "fields": fields,
        "links": links,
    }


def populate_card_relationships(nodes, cards):
    for node in nodes:
        entry = cards[card_id(node)]
        if entry["kind"] == "direction":
            entry["videoIds"] = [
                card_id(child) for child in node.descendants()
                if child.attributes.get("data-kind") == "video"
            ]
            entry["category"] = field_text(entry["fields"], "玩法系统")
        if entry["kind"] != "video":
            continue
        direction = cards[card_id(enclosing(node, "article"))]
        direction_id = direction["id"]
        suffix = f"-{direction_id}"
        check(entry["id"].endswith(suffix), f"视频标记 ID 无法关联方向：{entry['id']}")
        check(entry["domId"] == f"video-{entry['id']}", f"视频 DOM ID 不符：{entry['id']}")
        clip = next((child for child in node.descendants() if "data-w6-clip" in child.attributes), None)
        entry.update({
            "legacyId": entry["id"][:-len(suffix)],
            "directionId": direction_id,
            "directionTitle": direction["title"],
            "directionTags": direction["tags"],
            "category": entry["kicker"].removesuffix(" · 候选"),
            "clip": build_clip(clip) if clip is not None else None,
            "exportIndexed": False,
        })


def build_export_rows(legacy, cards):
    first_video = {}
    for video in legacy["videos"]:
        first_video.setdefault(video["id"], video)
    export = {}
    for direction in legacy["directions"]:
        direction_card = cards[direction["id"]]
        for key in ("project", "priority", "title", "evidence"):
            if key in direction:
                check(direction[key] == direction_card[key], f"方向索引字段差异：{direction['id']}/{key}")
        for video_id in direction["videos"]:
            video = first_video[video_id]
            mark_id = f"{video_id}-{direction['id']}"
            entry = cards[mark_id]
            check(
                (entry["project"], entry["priority"], entry["title"], entry["sourceUrl"], entry["evidence"])
                == (direction["project"], direction["priority"], video["title"], video["url"], video["evidence"]),
                f"导出索引和视频卡的关键字段差异：{mark_id}",
            )
            check(mark_id not in export, f"重复导出标记 ID：{mark_id}")
            export[mark_id] = dict(zip(EXPORT_COLUMNS, (
                direction["project"], direction["title"], video["category"], video["title"],
                video["url"], direction["priority"], "", video["observe"], video["fact"],
                video.get("inference") or video.get("inspiration") or "", "Ignis / Sozai", "未选",
                video.get("evidence") or "",
            )))
            entry["exportIndexed"] = True
            entry["category"] = video["category"]
            entry["fact"] = entry["fact"] or video["fact"]
            if entry["clip"] is not None:
                entry["observe"] = video["observe"]
    for research in legacy["research"]:
        entry = cards[research["id"]]
        check(all(entry[key] == research[key] for key in ("title", "priority", "evidence")),
              f"研究索引字段差异：{research['id']}")
    return export


def verify_clips(cards, reference, expected):
    reference_rows = {}
    for row in reference.root.descendants():
        if row.tag != "tr":
            continue
        cells = [child for child in row.children if isinstance(child, Element) and child.tag == "td"]
        if len(cells) == 12:
            key = f"{cells[0].plain()}_{cells[2].plain()}"
            reference_rows[key] = (row.line, cells)
    crosswalk = expected["links"]["w6_video_crosswalk"]
    clips = {entry["clip"]["key"]: entry for entry in cards.values() if entry.get("clip")}
    check(set(clips) == set(reference_rows) == {row["key"] for row in crosswalk}, "W6 剪法索引差异")
    check(len(clips) == expected["w6"]["integrated"], "W6 剪法数量差异")

    proof = []
    for original in crosswalk:
        key = original["key"]
        entry = clips[key]
        clip = entry["clip"]
        line, cells = reference_rows[key]
        href = next(anchor(node)["href"] for node in cells[3].descendants() if node.tag == "a")
        check(
            (entry["id"], entry["domId"], entry["sourceUrl"], entry["title"], entry["directionTitle"],
             entry["evidence"], clip["coverage"], line, href)
            == (original["mark_id"], original["card_dom_id"], original["url"], original["title"],
                original["direction"], original["evidence"], original["coverage"], original["source_line"],
                original["url"]),
            f"W6 剪法与原片不匹配：{key}",
        )
        comparisons = (
            (field_text(clip["fields"], "原建议与核片修订"), cells[4].plain()),
            (clip["usable"], cells[5].plain()),
            (clip["hook"], cells[6].plain()),
            (field_text(clip["fields"], "视频可表现（创意判断）"), cells[7].plain()),
            (clip["risks"], cells[8].plain()),
            (clip["coverage"], cells[9].plain()),
            (field_text(clip["fields"], "已知限制") or "—", cells[11].plain()),
        )
        check(all(normalize(left) == normalize(right) for left, right in comparisons),
              f"W6 剪法字段与参考行不匹配：{key}")
        check(all(clip[name] for name in ("hook", "body", "ending")), f"W6 剪法缺段：{key}")
        check(entry["exportIndexed"], f"W6 84–86 剪法未进导出：{key}")
        proof.append({
            "key": key,
            "mark_id": entry["id"],
            "clip_dom_id": clip["id"],
            "url": entry["sourceUrl"],
            "source_line": line,
            "coverage": clip["coverage"],
        })
    return proof


def audit_document(document, expected, cards):
    ids, links, notes, media_refs = [], [], [], []
    seen_ids = set()
    for node in document.root.descendants():
        attributes = node.attributes
        owner = node if node.tag == "article" else enclosing(node, "article")
        owner_id = card_id(owner) if owner is not None else None
        if dom_id := attributes.get("id"):
            check(dom_id not in seen_ids, f"重复的底稿 DOM ID：{dom_id}")
            ids.append((len(ids) + 1, dom_id, node.tag, node.line, owner_id))
            seen_ids.add(dom_id)
        if node.tag == "a" and "href" in attributes:
            value = anchor(node)
            links.append((len(links) + 1, value["href"], value["label"], node.line, owner_id, json_text(attributes)))
        for name in sorted(attributes.keys() & MEDIA_ATTRIBUTES):
            media_refs.append((node.tag, name, attributes[name], node.line, owner_id))
        if node.tag in {"details", "section"}:
            child_heading = next(
                (child for child in node.children if isinstance(child, Element) and child.tag in {"summary", "h2"}),
                None,
            )
            title = child_heading.plain() if child_heading is not None else ""
            category = ""
            if attributes.get("id", "").startswith("changelog"):
                category = "version_history"
            elif attributes.get("id") == "daily-history-notes":
                category = "daily_history"
            elif attributes.get("id") == "w6-clip-scope":
                category = "w6_clip_scope"
            elif node.has_class("discarded"):
                category = "historical_exclusion"
            elif title == "工作区来源盘点与边界":
                category = "source_inventory"
            if category:
                notes.append((len(notes) + 1, category, title, node.line, node.plain(), node.markup(document.source)))

    link_values = [row[1] for row in links]
    external, internal = [], []
    for href in link_values:
        if href.startswith("#"):
            check(href[1:] in seen_ids, f"底稿锚点无目标：{href}")
            internal.append(href)
        else:
            parsed = urlsplit(href)
            check(parsed.scheme in {"http", "https"} and parsed.hostname, "底稿存在非 HTTP(S) 原链接")
            external.append(href)
    targets = expected["links"]
    link_counts = {
        "external_occurrences": len(external),
        "external_unique": len(set(external)),
        "internal_occurrences": len(internal),
        "internal_unique": len(set(internal)),
    }
    check(all(count == targets[key] for key, count in link_counts.items()), "底稿链接次数或唯一地址数不符")
    check(len(ids) == expected["html_structure"]["new_ids"], "底稿 DOM ID 数差异")
    check(not media_refs and not re.search(r"\burl\s*\(", document.source, re.I),
          "底稿媒体或 CSS 图片引用基线发生变化")
    check(all(not card["thumbnail"] and not card["images"] for card in cards.values()), "缩略图占位偏离底稿")

    historical = expected["preservation"]
    history_text = next(row[4] for row in notes if row[1] == "daily_history")
    lines = history_text.splitlines()[1:]
    history_count = sum(line.startswith("2026-") for line in lines)
    dedupe_count = sum(line.startswith("跳过") for line in lines)
    exclusion_count = sum(row[1] == "historical_exclusion" for row in notes)
    check(history_count == historical["daily_history_records"], "历史日报核对记录数差异")
    check(dedupe_count == historical["daily_deduplication_records"], "历史日报去重记录数差异")
    check(exclusion_count == historical["historical_exclusion_lists"], "历史剔除组数差异")
    scope = next(row[4] for row in notes if row[1] == "w6_clip_scope")
    check(all(re.search(rf"(?m)^\({number}\) ", scope) for number in expected["w6"]["theory"]),
          "W6 剪法理论范围有差异")
    references = historical["weekly_source_references"]
    inventory = next(row[4] for row in notes if row[1] == "source_inventory")
    for reference in references:
        directory, separator, filename = reference.rpartition("/")
        split_reference = separator and any(
            directory + "/" in line and filename in line for line in inventory.splitlines()
        )
        check(reference in document.source or split_reference, f"周次来源引用缺失：{reference}")
    return ids, links, notes, {
        "dom_ids": len(ids),
        "links": link_counts,
        "original_thumbnail_urls": 0,
        "original_html_media_source_attributes": len(media_refs),
        "daily_history_records": history_count,
        "daily_deduplication_notes": dedupe_count,
        "historical_exclusion_lists": exclusion_count,
        "archived_note_sections": len(notes),
        "weekly_source_references": references,
    }


def audit_cards(nodes, cards, export, expected):
    counts = dict(Counter(card["kind"] for card in cards.values()))
    check(counts == KINDS, "底稿卡片种类或数量不符")
    check(len(cards) == len(nodes), "有重复或缺失的卡片原始 ID")
    check(all(card["title"] and card["id"] and card["fields"] and card["text"] for card in cards.values()),
          "有卡片缺少原始 ID、标题或正文")
    by_date = Counter()
    source_keys = set()
    sources = Counter()
    youtube_paths = Counter()
    for node in nodes:
        card = cards[card_id(node)]
        if card["kind"] == "daily":
            check(card["date"] and card["topics"] == card["tags"], f"日报日期或主题缺失：{card['id']}")
            check(card["sourceKey"] == f"youtube:{youtube_id(card['sourceUrl'])}" and youtube_id(card["sourceUrl"]),
                  f"日报来源链接与来源键不符：{card['id']}")
            check(enclosing(node, "section").attributes.get("id") == f"daily-{card['date']}",
                  f"日报日期归属不符：{card['id']}")
            source_keys.add(card["sourceKey"])
            by_date[card["date"]] += 1
        elif card["kind"] == "video":
            check(len(card["links"]) == 1 and card["sourceUrl"], f"视频来源链接数量异常：{card['id']}")
            parts = urlsplit(card["sourceUrl"])
            sources[parts.hostname] += 1
            if parts.hostname == "www.youtube.com":
                path_type = "/embed" if parts.path.startswith("/embed/") else parts.path
                youtube_paths[path_type] += 1
    check(len(source_keys) == KINDS["daily"], "日报来源键重复")
    check(dict(by_date) == expected["preservation"]["daily_by_date"], "逐日条目数不符")
    videos = {entry["id"] for entry in cards.values() if entry["kind"] == "video"}
    missing = sorted(videos - export.keys())
    baseline = expected["export"]
    check(len(export) == baseline["current_indexed_cards"] == 186, "导出覆盖数不符")
    check(missing == baseline["unindexed_w6_87_to_93"] and len(missing) == 21, "导出缺口 ID 差异")
    field_names = ("domId", "title", "project", "priority", "evidence", "sourceUrl", "thumbnail",
                   "tags", "text", "searchText", "fields", "links", "clip")
    return {
        "cards": counts,
        "nonempty_fields_by_kind": {
            kind: {
                name: sum(bool(card.get(name)) for card in cards.values() if card["kind"] == kind)
                for name in field_names
            }
            for kind in KINDS
        },
        "daily_by_date": dict(by_date),
        "daily_distinct_source_keys": len(source_keys),
        "video_source_hosts": dict(sources),
        "youtube_watch_links": sum(bool(youtube_id(cards[mark]["sourceUrl"])) for mark in videos),
        "youtube_url_paths": dict(youtube_paths),
        "export": {
            "indexed": len(export),
            "columns": list(EXPORT_COLUMNS),
            "missing_mark_ids": missing,
            "legacy_storage_key": MARKS_KEY,
        },
    }


def read_inputs():
    inputs = {}
    for filename, expected_sha in SOURCE_HASHES.items():
        content = (INPUTS / filename).read_bytes()
        check(sha256(content) == expected_sha, f"输入 SHA-256 与冻结值不符：{filename}")
        inputs[filename] = content
    html = inputs[SOURCE]
    expected = json.loads(inputs[VALIDATION])
    check(len(html) == expected["artifact"]["bytes"] == 1107127, "底稿字节数不符")
    document = Document(html.decode("utf-8-sig"))
    reference = Document(inputs[CLIP_REFERENCE].decode("utf-8-sig"))
    nodes = [node for node in document.root.descendants() if node.tag == "article"]
    cards = {card_id(node): build_card(node) for node in nodes}
    populate_card_relationships(nodes, cards)
    legacy = read_script(document)
    export = build_export_rows(legacy, cards)
    audit = audit_cards(nodes, cards, export, expected)
    ids, links, notes, provenance = audit_document(document, expected, cards)
    clip_rows = verify_clips(cards, reference, expected)
    audit.update(provenance)
    audit["clips"] = clip_rows
    raw_legacy_video_ids = Counter(record["id"] for record in legacy["videos"])
    audit["legacy_video_duplicate_ids"] = {
        source_id: count for source_id, count in raw_legacy_video_ids.items() if count > 1
    }
    check(audit["legacy_video_duplicate_ids"] == {"v-riftbreaker": 2}, "底稿原型索引重复情况差异")
    audit["legacy_payload_records"] = {name: len(records) for name, records in legacy.items()}
    audit["frozen_inputs"] = SOURCE_HASHES
    audit["source_bytes"] = len(html)

    tables = {
        "metadata": [
            ("source_version", "v8.3.2"),
            ("source_file", SOURCE),
            ("source_sha256", SOURCE_HASHES[SOURCE]),
            ("marks_storage_key", MARKS_KEY),
            ("export_columns", json_text(EXPORT_COLUMNS)),
            ("export_gap_mark_ids", json_text(audit["export"]["missing_mark_ids"])),
        ],
        "source_documents": [(SOURCE, SOURCE_HASHES[SOURCE], html)],
        "items": [
            (entry["id"], entry["kind"], position, node.line, json_text(entry), node.markup(document.source))
            for position, node in enumerate(nodes, 1) for entry in [cards[card_id(node)]]
        ],
        "export_index": [(mark, position, json_text(row)) for position, (mark, row) in enumerate(export.items(), 1)],
        "source_dom_ids": ids,
        "source_links": links,
        "source_notes": notes,
        "source_payload": [
            (name, position, json_text(value))
            for name, records in legacy.items() for position, value in enumerate(records, 1)
        ],
    }
    return tables, audit


SCHEMA = """
PRAGMA foreign_keys = ON;
PRAGMA user_version = 1;
CREATE TABLE metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE source_documents (filename TEXT PRIMARY KEY, sha256 TEXT NOT NULL, html BLOB NOT NULL);
CREATE TABLE items (
    id TEXT PRIMARY KEY,
    kind TEXT NOT NULL CHECK (kind IN ('direction', 'video', 'daily', 'research')),
    position INTEGER NOT NULL UNIQUE,
    source_line INTEGER NOT NULL,
    payload TEXT NOT NULL,
    raw_html TEXT NOT NULL
);
CREATE INDEX items_by_kind_and_position ON items(kind, position);
CREATE TABLE export_index (
    id TEXT PRIMARY KEY REFERENCES items(id),
    position INTEGER NOT NULL UNIQUE,
    payload TEXT NOT NULL
);
CREATE TABLE source_dom_ids (
    position INTEGER PRIMARY KEY,
    dom_id TEXT UNIQUE NOT NULL,
    tag TEXT NOT NULL,
    source_line INTEGER NOT NULL,
    item_id TEXT REFERENCES items(id)
);
CREATE TABLE source_links (
    position INTEGER PRIMARY KEY,
    href TEXT NOT NULL,
    label TEXT NOT NULL,
    source_line INTEGER NOT NULL,
    item_id TEXT REFERENCES items(id),
    attributes TEXT NOT NULL
);
CREATE TABLE source_notes (
    position INTEGER PRIMARY KEY,
    category TEXT NOT NULL,
    title TEXT NOT NULL,
    source_line INTEGER NOT NULL,
    text TEXT NOT NULL,
    raw_html TEXT NOT NULL
);
CREATE TABLE source_payload (
    collection TEXT NOT NULL,
    position INTEGER NOT NULL,
    payload TEXT NOT NULL,
    PRIMARY KEY (collection, position)
);
"""


def write_database(path, tables):
    connection = sqlite3.connect(path)
    try:
        connection.executescript(SCHEMA)
        with connection:
            for table, rows in tables.items():
                placeholders = ",".join("?" for _ in rows[0])
                connection.executemany(f"INSERT INTO {table} VALUES ({placeholders})", rows)
    finally:
        connection.close()


def verify_database(path, tables):
    connection = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)
    try:
        check(connection.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "SQLite 完整性检查失败")
        check(not connection.execute("PRAGMA foreign_key_check").fetchall(), "SQLite 外键检查失败")
        check(connection.execute("PRAGMA user_version").fetchone() == (1,), "SQLite schema 版本不符")
        for table, expected_rows in tables.items():
            observed = connection.execute(f"SELECT * FROM {table} ORDER BY rowid").fetchall()
            check(len(observed) == len(expected_rows), f"SQLite 回读表行数不符：{table}")
            for position, (actual, expected) in enumerate(zip(observed, expected_rows), 1):
                check(actual == expected, f"SQLite 回读字段有差异：{table} 第 {position} 行")
        return {
            "integrity_check": "ok",
            "foreign_key_check": "ok",
            "schema_version": 1,
            "sha256": sha256(path.read_bytes()),
            "bytes": path.stat().st_size,
            "exact_readback_rows": {table: len(rows) for table, rows in tables.items()},
            "item_payload_sha256": {
                kind: sha256("\n".join(row[4] for row in tables["items"] if row[1] == kind).encode("utf-8"))
                for kind in KINDS
            },
            "export_payload_sha256": sha256("\n".join(row[2] for row in tables["export_index"]).encode("utf-8")),
        }
    finally:
        connection.close()


def main():
    parser = argparse.ArgumentParser(description="迁移并核对 K2 v8.3.2 SQLite")
    parser.add_argument("--database", type=Path, default=WORKSPACE / "out/data/library.sqlite")
    parser.add_argument("--verification", type=Path, default=WORKSPACE / "out/data/verify.json")
    parser.add_argument("--verify-only", action="store_true", help="只读复核已有 SQLite")
    args = parser.parse_args()
    targets = {args.database.resolve(), args.verification.resolve()}
    if len(targets) != 2:
        parser.error("SQLite 和核对报告必须使用不同文件")
    if targets & {(INPUTS / name).resolve() for name in SOURCE_HASHES}:
        parser.error("输出路径不可覆盖冻结输入")
    tables, audit = read_inputs()
    if args.verify_only:
        audit["sqlite"] = verify_database(args.database, tables)
    else:
        args.database.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=".migration-", dir=args.database.parent) as temporary:
            staged = Path(temporary) / args.database.name
            write_database(staged, tables)
            audit["sqlite"] = verify_database(staged, tables)
            staged.replace(args.database)
    audit["result"] = "PASS"
    args.verification.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".verification-", dir=args.verification.parent) as temporary:
        staged = Path(temporary) / args.verification.name
        staged.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        staged.replace(args.verification)
    print(f"PASS {args.database} | {args.verification}")


if __name__ == "__main__":
    main()
