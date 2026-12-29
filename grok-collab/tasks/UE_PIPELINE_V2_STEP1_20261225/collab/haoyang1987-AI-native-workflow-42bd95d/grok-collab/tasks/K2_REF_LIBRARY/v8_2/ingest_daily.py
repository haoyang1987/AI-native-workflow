#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations
import hashlib, json, re
from collections import OrderedDict
from datetime import datetime
from pathlib import Path

ROOT = Path("/workspace/tasks")
REPORT_DIR = ROOT / "SLG_INTEL/reports"
OUT_DIR = ROOT / "K2_REF_LIBRARY/v8_2"
SRC_HTML = ROOT / "K2_REF_LIBRARY/v8_1/K2_新包装与新孵化_参考原型库_v8.1_2026-11-13.html"
OUT_JSON = OUT_DIR / "daily_items_v8_2.json"
OUT_LOG = OUT_DIR / "INGEST_LOG.md"

DAILY_DATES = ["2026-11-16", "2026-11-17", "2026-11-18", "2026-11-19", "2026-11-20"]
TOPIC_ORDER = ["K1", "K2", "NEO", "孵化"]
ITEM_RE = re.compile(r"^##\s+(\d+)\s*·\s*(.+?)\s*$", re.M)
FIELD_RE = {
    "saw": re.compile(r"\*\*看到了什么\*\*：\s*(.*?)(?=\n\*\*|\Z)", re.S),
    "relation": re.compile(r"\*\*和我们有什么关系\*\*：\s*(.*?)(?=\n\*\*|\Z)", re.S),
    "how": re.compile(r"\*\*我们能怎么用\*\*：\s*(.*?)(?=\n\*\*|\Z)", re.S),
    "board": re.compile(r"\*\*要不要浩洋拍板\*\*：\s*(.*?)(?=\n\*\*|\Z)", re.S),
}
LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
YT_RE = re.compile(r"(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/|youtube\.com/shorts/)([A-Za-z0-9_-]{11})")
GAP_HINT = re.compile(r"(未核实|待核|先并存|片源缺口|未把其中一种当成|先核后再当|未声称|待验证)")

def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def compact(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip())

def youtube_id(url: str):
    m = YT_RE.search(url or "")
    return m.group(1) if m else None

def source_key(links):
    for lk in links:
        yid = youtube_id(lk["url"])
        if yid:
            return "youtube:" + yid
    if links:
        return "url:" + re.sub(r"[#?].*$", "", links[0]["url"]).rstrip("/")
    return ""

def topics_of(relation: str):
    return [t for t in TOPIC_ORDER if t in (relation or "")]

def extract_source(saw: str, links):
    lead = compact(LINK_RE.sub("", saw or ""))
    if "，" in lead:
        lead = lead.split("，", 1)[0]
    if "。" in lead:
        lead = lead.split("。", 1)[0]
    labels = "；".join(lk["label"] for lk in links)
    if labels and labels not in lead:
        return compact(f"{lead}（{labels}）") if lead else labels
    return lead or labels or "来源见原文链接"

def item_gap_text(body: str) -> str:
    sents = re.split(r"(?<=[。；])", compact(body))
    hits = [s.strip() for s in sents if s.strip() and GAP_HINT.search(s)]
    return "".join(hits)

def parse_report(date: str) -> dict:
    md_path = REPORT_DIR / f"slg_intel_{date.replace('-', '')}.md"
    text = md_path.read_text(encoding="utf-8")
    rec = {"date": date, "path": str(md_path), "sha256": sha256_file(md_path), "lead": "", "items": []}
    first = ITEM_RE.search(text)
    rec["lead"] = compact(text[: first.start()] if first else text)
    matches = list(ITEM_RE.finditer(text))
    for i, m in enumerate(matches):
        body = text[m.end(): matches[i+1].start() if i+1 < len(matches) else len(text)].strip()
        fields = {k: compact(rx.search(body).group(1) if rx.search(body) else "") for k, rx in FIELD_RE.items()}
        blob = fields["saw"] + "\n" + fields["relation"] + "\n" + fields["how"]
        links = [{"label": a, "url": b} for a, b in LINK_RE.findall(blob)]
        rec["items"].append({
            "date": date,
            "n": int(m.group(1)),
            "title": compact(m.group(2)),
            "saw": fields["saw"],
            "relation": fields["relation"],
            "how": fields["how"],
            "board": fields["board"],
            "links": links,
            "topics": topics_of(fields["relation"]),
            "source": extract_source(fields["saw"], links),
            "source_key": source_key(links),
            "item_gaps": item_gap_text(body),
        })
    return rec

def ingest():
    days = [parse_report(d) for d in DAILY_DATES]
    seen = OrderedDict()
    deduped = []
    kept = []
    for day in days:
        for it in day["items"]:
            key = it["source_key"] or f"{it['date']}:{it['n']}:{it['title']}"
            it["dedup_key"] = key
            if key in seen:
                prev = seen[key]
                deduped.append({
                    "key": key,
                    "title": it["title"],
                    "url": it["links"][0]["url"] if it["links"] else "",
                    "skipped_date": it["date"],
                    "skipped_n": it["n"],
                    "kept_date": prev["date"],
                    "kept_n": prev["n"],
                    "reason": f"与 {prev['date']} 第 {prev['n']} 条来源相同（{key}），按日期及条目来源去重，保留较早原文。",
                })
                continue
            seen[key] = it
            kept.append(it)
    for it in kept:
        it["id"] = f"daily-{it['date'].replace('-', '')}-{it['n']:02d}"
    history = [
        {"date": "2026-11-11", "status": "未按灵感卡补录", "reason": "当日仍是旧版式（TopN / 竞品变化 / 选题候选），正文没有「看到了什么 / 能怎么用」四行结构，不能改写成新口径条目。"},
        {"date": "2026-11-12", "status": "无条目", "reason": "正文仅为「今日无重点」，没有可入库灵感卡。"},
        {"date": "2026-11-13", "status": "无条目", "reason": "正文仅为「今日无重点」，没有可入库灵感卡。"},
        {"date": "2026-11-14", "status": "无本地日报", "reason": "周六，任务卡与 reports/ 下没有当日日报文件。"},
        {"date": "2026-11-15", "status": "无本地日报", "reason": "周日，任务卡与 reports/ 下没有当日日报文件。"},
    ]
    day_notes = {
        "2026-11-16": "新口径首发，正文 8 条，均为视频原型；附录未写数量缺口。",
        "2026-11-17": "正文 7 条，附录写明无数量缺口。当日已在公司 PC 成稿，当时未推送飞书；11-18 补推了其中 3 条，入库按来源去重，保留 11-17 原文。",
        "2026-11-18": "正文 8 条，附录写明数量达标、无须写数量缺口。其中 Topdeck Automat、Bannerlings、Clicky Islands 注明为 11-17 补入，已去重。",
        "2026-11-19": "正文 6 条，均为已核开的视频原型；6 条在 6–8 口径内，正文未写数量缺口。附录写明与 11-18 已推送的 Cash & Ammo 去重，该条未进当日正文，本轮也未另计。",
        "2026-11-20": "正文 6 条，均为已核开的视频原型；6 条在 6–8 口径内，正文未写数量缺口。",
    }
    data = {
        "built_at": datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z"),
        "base_html": str(SRC_HTML),
        "base_sha256": sha256_file(SRC_HTML),
        "days": [{"date": d["date"], "path": d["path"], "sha256": d["sha256"], "lead": d["lead"], "raw_item_count": len(d["items"]), "note": day_notes[d["date"]]} for d in days],
        "history_notes": history,
        "deduped": deduped,
        "items": kept,
        "counts": {
            "raw_items": sum(len(d["items"]) for d in days),
            "kept": len(kept),
            "deduped": len(deduped),
            "by_date_kept": {d: sum(1 for it in kept if it["date"] == d) for d in DAILY_DATES},
        },
    }
    return data

def write_log(data):
    lines = [
        "# 灵感日报入库日志 · v8.2",
        "",
        f"- 生成时间：{data['built_at']}",
        f"- 基底 HTML：`{data['base_html']}`",
        f"- 基底 sha256：`{data['base_sha256']}`",
        f"- 入库日期范围：{DAILY_DATES[0]} ～ {DAILY_DATES[-1]}（另核 11-11 至 11-15，见下）",
        f"- 正文原始条数：{data['counts']['raw_items']}",
        f"- 去重后入库：{data['counts']['kept']}",
        f"- 去重跳过：{data['counts']['deduped']}",
        "",
        "## 按日保留条数",
        "",
    ]
    for d in data["days"]:
        kept_n = data["counts"]["by_date_kept"][d["date"]]
        lines.append(f"- {d['date']}：原文 {d['raw_item_count']} 条，入库 {kept_n} 条。{d['note']} 源 `{d['path']}` sha256 `{d['sha256']}`")
    lines += ["", "## 去重（有原文证据）", ""]
    if data["deduped"]:
        for x in data["deduped"]:
            lines.append(f"- 跳过 {x['skipped_date']} 第 {x['skipped_n']} 条「{x['title']}」，保留 {x['kept_date']} 第 {x['kept_n']} 条。{x['reason']} 链接：{x['url']}")
    else:
        lines.append("- 无。")
    lines += ["", "## 未按灵感卡补录的历史日报", ""]
    for h in data["history_notes"]:
        lines.append(f"- {h['date']}：{h['status']}。{h['reason']}")
    lines += [
        "",
        "## 处理原则",
        "",
        "- 只转录已出日报正文，不重新采集，不编数据，不改原有孵化内容。",
        "- 每条保留日期、原始来源、可点击视频/试玩链接、「能怎么用」和原文里已写的缺口。",
        "- 用日期及条目来源（优先 YouTube 视频 ID）去重，保留较早日期的原文。",
        "- 11-19 附录已对 Cash & Ammo 新链做的去重属于原日报，不计入本轮去重条数。",
        "",
    ]
    OUT_LOG.write_text("\n".join(lines), encoding="utf-8")

if __name__ == "__main__":
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    data = ingest()
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_log(data)
    print(json.dumps({"counts": data["counts"], "deduped": data["deduped"], "json": str(OUT_JSON)}, ensure_ascii=False, indent=2))
