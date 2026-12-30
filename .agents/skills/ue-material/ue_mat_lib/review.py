"""知识包依据版 AI 看片：解析规则置信度，生成抽帧提示，并输出便于扫读的看片卡片。

命令：
  ue-mat review catalog   列出规则编号、标题、置信度和分级
  ue-mat review prepare   按 layout / final 生成抽帧联系表和看片提示
  ue-mat review render    校验观察 JSON，写出看片卡片

只负责构图、可读性和节奏。开火同步、受击反馈、打击感交给 qc 事件检查。
输出只给制作人参考，制作人自行决定是否采纳，不卡流程。
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path
import shutil

from . import rules as rule_catalog
from .config import load_config

RULE_FILES = ("creative-playbook.md", "ue-production-lessons.md")
HEADING = re.compile(r"^### ((?:UE|CP)-\d+)\s+(.+)$", re.M)
FIELD = re.compile(r"^-\s*(适用范围|结论|反例或边界|置信度)\s*[:：]\s*(.+)$", re.M)

PRIORITY = "建议优先改"
REFERENCE = "方向参考（制作人自决）"
EXCLUDED = "不作为修改建议"
QC_OWNED = {"UE-15", "UE-16", "UE-17"}
MAX_ITEMS = 5
NON_BLOCKING = "制作人自决，不卡流程"
HEADLINE_LIMIT = 22

MODES = {
    "layout": {
        "label": "layout 并行参考",
        "when": "layout / 短试片阶段，默认与制作人审片并行跑，只出参考意见",
        "focus": [
            "前 3 秒能否看清谁、遇到什么阻碍、哪里可以操作（CP-01）",
            "节奏：节点之后局面有没有变，交锋后有没有留一拍（CP-03、CP-04）",
            "救人、升级或增援节点是否和场景结合（UE-09、UE-10、CP-27，仅救援或升级类）",
            "镜头与构图：手机宽度下主体和关键数字是否可读（CP-04）",
        ],
    },
    "final": {
        "label": "final 修改后可选",
        "when": "成片或修改后，由制作人选择是否再跑一轮，不默认跑",
        "focus": [
            "对照规格卡假设和已通过的上一版，看构图、可读性、节奏有没有偏离或退化",
            "结尾结果是否一眼能看懂（CP-02、CP-03）",
            "手机宽度下关键标识是否仍可读（CP-04）",
        ],
    },
}


def tier_of(confidence: str) -> str:
    text = confidence.strip()
    if text.startswith("已证伪") or text.startswith("已废止"):
        return EXCLUDED
    if text.startswith("已定规则") or text.startswith("L3") or text.startswith("L4"):
        return PRIORITY
    if text.startswith("L1") or text.startswith("L2"):
        return REFERENCE
    return REFERENCE


def parse_rules(knowledge: Path) -> dict:
    rules = {}
    for name in RULE_FILES:
        text = (knowledge / name).read_text(encoding="utf-8-sig")
        matches = list(HEADING.finditer(text))
        if not matches:
            raise ValueError("没有规则标题：" + name)
        for i, m in enumerate(matches):
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            body = text[m.end():end]
            fields = {k: v.strip() for k, v in FIELD.findall(body)}
            key = m.group(1)
            if key in rules:
                raise ValueError("规则编号重复：" + key)
            conf = fields.get("置信度", "")
            rules[key] = {
                "id": key,
                "title": m.group(2).strip(),
                "scope": fields.get("适用范围", ""),
                "conclusion": fields.get("结论", ""),
                "boundary": fields.get("反例或边界", ""),
                "confidence": conf,
                "tier": tier_of(conf),
                "source_file": name,
                "qc_owned": key in QC_OWNED,
            }
    return rules


def load_snapshot(knowledge: Path, project: str) -> dict:
    path = knowledge / "project-snapshots" / (project.upper() + ".md")
    if not path.is_file():
        raise ValueError("没有项目快照：" + str(path))
    return {"project": project.upper(), "path": str(path), "text": path.read_text(encoding="utf-8-sig")}




def confidence_label(confidence: str) -> str:
    text = (confidence or '').strip()
    for prefix in ('已定规则', '已证伪', '已废止', 'L1', 'L2', 'L3', 'L4'):
        if text.startswith(prefix):
            return prefix
    return text or '未标注'


def resolve_knowledge(cfg, explicit=None) -> Path:
    return Path(rule_catalog.knowledge_dir(cfg, explicit))


def _cell(text) -> str:
    return str(text).replace('|', '\\|').replace('\n', ' ').strip()


def _clip_name(clip: str) -> str:
    text = str(clip or '').strip().replace('\\', '/')
    if not text:
        return '未填写'
    return text.rsplit('/', 1)[-1]


def headline_of(item) -> str:
    given = str(item.get('headline', '')).strip()
    if given:
        return given
    seen = str(item.get('seen', '')).strip()
    first = re.split(r'[。；;！!？?\n]', seen, maxsplit=1)[0].strip()
    first = re.sub(r'^第\s*\d+(?:\.\d+)?\s*秒[，,]?', '', first).strip()
    if len(first) > HEADLINE_LIMIT:
        first = first[:HEADLINE_LIMIT].rstrip('，,、 ') + '…'
    return first or '待看的画面问题'


def _knowledge_from_args(args) -> Path:
    cfg, _, _, error = load_config(getattr(args, 'config', None))
    if error:
        raise ValueError(error)
    return resolve_knowledge(cfg, getattr(args, 'knowledge', None))


def cmd_catalog(args):
    knowledge = _knowledge_from_args(args)
    rules = parse_rules(knowledge)
    snap = load_snapshot(knowledge, args.project)
    rows = []
    for key in sorted(rules, key=lambda k: (k[:2], int(k.split("-")[1]))):
        r = rules[key]
        rows.append({k: r[k] for k in ("id", "title", "confidence", "tier", "scope", "qc_owned")})
    print(json.dumps({
        "rule_count": len(rows),
        "project_snapshot": snap["project"],
        "snapshot_chars": len(snap["text"]),
        "rules": rows,
    }, ensure_ascii=False, indent=2))
    return 0



FONT_CANDIDATES = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
    "C:/Windows/Fonts/msyhbd.ttc",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
)


def find_font():
    for candidate in FONT_CANDIDATES:
        if Path(candidate).is_file():
            return candidate
    return None


def _label_filter(fps, font):
    base = "fps=%s,scale=240:-2" % fps
    if not font:
        return base
    safe = font.replace(chr(92), chr(47)).replace(chr(58), chr(92) + chr(58))
    return base + ",drawtext=fontfile=%s:text='%%{pts\\:hms}':x=6:y=6:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.7" % safe


def run_ffmpeg(cmd):
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        raise ValueError(proc.stderr[-800:])


def probe_duration(video: Path) -> float:
    proc = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(video)],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    if proc.returncode != 0:
        raise ValueError(proc.stderr[-400:])
    return float(proc.stdout.strip())


def cmd_prepare(args):
    video = Path(args.video)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if not video.is_file():
        raise ValueError("找不到片子")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise ValueError("需要 ffmpeg 和 ffprobe 才能抽帧")
    knowledge = _knowledge_from_args(args)
    rules = parse_rules(knowledge)
    snap = load_snapshot(knowledge, args.project)
    duration = probe_duration(video)
    font = find_font()
    sheet = out / "contact_1fps.jpg"
    first = out / "first3s.jpg"
    cols = 6 if duration <= 26 else 8
    rows = int(duration // cols) + 2
    label = _label_filter(1, font)
    run_ffmpeg([
        "ffmpeg", "-y", "-v", "error", "-i", str(video),
        "-vf", label + ",tile=%dx%d:padding=3:margin=3" % (cols, rows),
        "-frames:v", "1", str(sheet),
    ])
    label3 = _label_filter(3, font)
    run_ffmpeg([
        "ffmpeg", "-y", "-v", "error", "-i", str(video), "-t", "3.2",
        "-vf", label3 + ",tile=5x2:padding=3:margin=3",
        "-frames:v", "1", str(first),
    ])
    mode = MODES[args.mode]
    usable = [r for r in rules.values() if r["tier"] != EXCLUDED and not r["qc_owned"]]
    lines = [
        "# AI 看片提示 · " + mode["label"],
        "",
        "- 片子：`%s`" % video.name,
        "- 时长：%.2f 秒" % duration,
        "- 模式：%s。%s" % (args.mode, mode["when"]),
        "- 项目快照：%s" % snap["project"],
        "- 观察：只根据抽帧和联系表写看到的现象。抽帧之间看不到的过程写「证据不足」。",
        "- 分工：开火同步、受击反馈、打击感交给 qc 事件检查，这里不写。",
        "- " + NON_BLOCKING,
        "",
        "## 本模式重点",
        "",
    ]
    lines += ["- " + x for x in mode["focus"]]
    lines += ["", "## 可引用规则", ""]
    for r in sorted(usable, key=lambda x: (x["id"][:2], int(x["id"].split("-")[1]))):
        lines.append("- %s %s｜%s｜%s" % (r["id"], r["title"], r["confidence"], r["tier"]))
        if r["conclusion"]:
            lines.append("  - 结论：" + r["conclusion"])
        if r["boundary"]:
            lines.append("  - 边界：" + r["boundary"])
        if r["scope"]:
            lines.append("  - 适用范围：" + r["scope"])
    lines += ["", "## 项目快照摘录", "", snap["text"].strip(), ""]
    lines += [
        "## 输出要求",
        "",
        "- 问题最多 5 条，不为凑数写空泛审美评价。",
        "- 已定规则、L3、L4 放入「建议优先改」；L1、L2 放入「方向参考（制作人自决）」。分级由置信度决定，不由写的人指定。",
        "- 每条必须有：时间点、画面看到的现象、规则编号、一句话改法。可另写一句短标题 headline，方便卡片标题扫读。",
        "- 另写一句已经成立的地方，能挂规则编号就挂上。",
        "- 写完观察 JSON 后运行 review render。卡片先列改动建议一览，再逐条把怎么改放在画面和依据前面。",
        "",
    ]
    prompt = out / "prompt.md"
    prompt.write_text("\n".join(lines), encoding="utf-8")
    meta = {
        "video": video.name,
        "mode": args.mode,
        "project": snap["project"],
        "duration": duration,
        "contact_sheet": str(sheet),
        "first3s": str(first),
        "prompt": str(prompt),
        "rule_count": len(rules),
    }
    (out / "prepare.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(meta, ensure_ascii=False, indent=2))
    return 0


def validate_findings(data, rules):
    errors = []
    if not isinstance(data, dict):
        return ["观察 JSON 必须是对象"]
    if data.get("mode") not in MODES:
        errors.append("mode 只能是 layout 或 final")
    items = data.get("items")
    if not isinstance(items, list):
        errors.append("items 必须是列表")
        items = []
    if len(items) > MAX_ITEMS:
        errors.append("问题超过 %d 条" % MAX_ITEMS)
    works = data.get("works") or {}
    if not isinstance(works, dict) or not str(works.get("text", "")).strip():
        errors.append("缺少已经成立的一句")
    for i, item in enumerate(items, 1):
        if not isinstance(item, dict):
            errors.append("第 %d 条必须是对象" % i)
            continue
        for field in ("time", "seen", "rule_id", "fix"):
            if not str(item.get(field, "")).strip():
                errors.append("第 %d 条缺少 %s" % (i, field))
        rid = str(item.get("rule_id", "")).strip()
        if rid and rid not in rules:
            errors.append("第 %d 条规则不存在：%s" % (i, rid))
        elif rid:
            rule = rules[rid]
            if rule["tier"] == EXCLUDED:
                errors.append("第 %d 条引用了已证伪或已废止规则：%s" % (i, rid))
            if rule["qc_owned"]:
                errors.append("第 %d 条属于 qc 事件检查范围：%s" % (i, rid))
        if item.get("tier"):
            errors.append("第 %d 条不要手写 tier，分级由规则置信度决定" % i)
    return errors


def _ordered_items(data, rules):
    buckets = {PRIORITY: [], REFERENCE: []}
    for item in data.get("items") or []:
        rule = rules[item["rule_id"]]
        buckets[rule["tier"]].append((item, rule))
    ordered = []
    n = 0
    for tier in (PRIORITY, REFERENCE):
        for item, rule in buckets[tier]:
            n += 1
            ordered.append((n, tier, item, rule))
    return ordered, buckets


def render_markdown(data, rules, snap) -> str:
    mode = MODES[data["mode"]]
    ordered, buckets = _ordered_items(data, rules)
    tick = chr(96)
    lines = [
        "# AI 看片 · %s" % mode["label"],
        "",
        "| 片子 | 时长 / 画幅 | 模式 | 项目快照 | 流程 |",
        "|---|---|---|---|---|",
        "| %s%s%s | %s | %s | %s | %s |" % (
            tick,
            _cell(_clip_name(data.get("clip", ""))),
            tick,
            _cell(data.get("spec", "") or "未填写"),
            mode["label"],
            _cell(snap["project"]),
            NON_BLOCKING,
        ),
        "",
        "## 改动建议一览",
        "",
    ]
    if not ordered:
        lines += ["本轮没有改动建议。", ""]
    else:
        counts = []
        if buckets[PRIORITY]:
            counts.append("%s %d 条" % (PRIORITY, len(buckets[PRIORITY])))
        if buckets[REFERENCE]:
            counts.append("方向参考 %d 条" % len(buckets[REFERENCE]))
        lines += [
            "共 %d 条：%s。先看「怎么改」，再决定勾选哪几条。" % (len(ordered), "，".join(counts)),
            "",
            "| # | 优先级 | 时间点 | 怎么改（一句话） | 依据 |",
            "|---|---|---|---|---|",
        ]
        for n, tier, item, rule in ordered:
            lines.append("| %d | %s | %s%s%s | %s | %s · %s |" % (
                n,
                "方向参考" if tier == REFERENCE else tier,
                tick,
                _cell(item["time"]),
                tick,
                _cell(item["fix"]),
                rule["id"],
                confidence_label(rule["confidence"]),
            ))
        lines.append("")

    for tier in (PRIORITY, REFERENCE):
        group = [row for row in ordered if row[1] == tier]
        if not group:
            continue
        lines += ["## " + tier, ""]
        for n, _, item, rule in group:
            lines += [
                "### [ ] %d. %s%s%s %s" % (n, tick, item["time"], tick, headline_of(item)),
                "",
                "> **怎么改**：%s" % str(item["fix"]).strip(),
                "",
                "- **画面**：%s" % str(item["seen"]).strip(),
                "- **依据**：%s%s%s %s（%s%s%s）" % (
                    tick, rule["id"], tick, rule["title"],
                    tick, rule["confidence"].strip() or "未标注", tick),
                "",
            ]

    lines += [
        "## 已经成立",
        "",
        str(data["works"]["text"]).strip(),
        "",
        "<details>",
        "<summary>静音复述</summary>",
        "",
        str(data.get("retell", "")).strip() or "未填写。",
        "",
        "</details>",
        "",
        "## 说明",
        "",
    ]
    notes = [str(x).strip() for x in (data.get("notes") or []) if str(x).strip()]
    if not any("开火同步" in n for n in notes):
        notes.append("开火同步、受击反馈、打击感不在本看片范围，交给 qc 事件检查。")
    notes.append(mode["when"] + "。制作人自行决定是否采纳，不卡流程。")
    if data.get("observation_method"):
        notes.append("观察方式：" + str(data["observation_method"]).strip())
    if data.get("snapshot_note"):
        notes.append("项目快照：" + str(data["snapshot_note"]).strip())
    seen = set()
    for note in notes:
        if note in seen:
            continue
        seen.add(note)
        lines.append("- " + note)
    lines.append("")
    return "\n".join(lines)


def cmd_render(args):
    data = json.loads(Path(args.findings).read_text(encoding="utf-8"))
    knowledge = _knowledge_from_args(args)
    rules = parse_rules(knowledge)
    snap = load_snapshot(knowledge, data.get("project") or args.project)
    errors = validate_findings(data, rules)
    if errors:
        raise ValueError("\n".join(errors))
    text = render_markdown(data, rules, snap)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print("wrote", out)
    return 0


def add_parser(sub):
    group = sub.add_parser(
        "review",
        help="知识包依据版 AI 看片",
        description="生成抽帧提示，并按知识包置信度输出便于扫读的看片卡片。只给制作人参考，不卡流程。",
    )
    actions = group.add_subparsers(dest="action", required=True)

    c = actions.add_parser("catalog", help="列出知识包规则的置信度和分级")
    c.add_argument("--knowledge", help="指定 knowledge 目录")
    c.add_argument("--project", default="K1", help="项目快照，默认 K1")
    c.add_argument("--config", default=argparse.SUPPRESS)
    c.set_defaults(func=run)

    prep = actions.add_parser("prepare", help="生成抽帧联系表和看片提示")
    prep.add_argument("--video", required=True)
    prep.add_argument("--mode", required=True, choices=sorted(MODES))
    prep.add_argument("--project", default="K1")
    prep.add_argument("--knowledge", help="指定 knowledge 目录")
    prep.add_argument("--out", required=True)
    prep.add_argument("--config", default=argparse.SUPPRESS)
    prep.set_defaults(func=run)

    ren = actions.add_parser("render", help="校验观察 JSON 并写出看片卡片")
    ren.add_argument("--findings", required=True)
    ren.add_argument("--knowledge", help="指定 knowledge 目录")
    ren.add_argument("--project", default="K1")
    ren.add_argument("--out", required=True)
    ren.add_argument("--config", default=argparse.SUPPRESS)
    ren.set_defaults(func=run)


def run(args):
    import sys
    try:
        if args.action == "catalog":
            return cmd_catalog(args)
        if args.action == "prepare":
            return cmd_prepare(args)
        if args.action == "render":
            return cmd_render(args)
        raise ValueError("未知的 review 子命令")
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print("错误：" + str(exc), file=sys.stderr)
        return 2
