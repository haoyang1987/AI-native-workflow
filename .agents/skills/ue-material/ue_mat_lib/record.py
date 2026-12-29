"""ue-mat record build：通用制作档案。

从原制作档案工具的「新素材」模式（--asset + --round 阶段=目录）抽离：
轮次起止、token、回执状态、BRIEF 里的反馈原话提取逻辑保持一致；
去掉了历史素材专用的目录预设和固定输出位置，输出目录由参数或配置决定。
另外把规格卡、自动检查报告、AI 看片结果和产物目录清单汇总进同一份档案。
"""
import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timezone, timedelta
from pathlib import Path

from .ledger import working_id

MISSING = "无记录"
CN = timezone(timedelta(hours=8))
MAIN_STAGES = ("示意图", "layout", "成片")
NON_PRODUCTION = ("审片试验", "派活未证实")
ASSET_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
SOURCES = {}


class RecordError(Exception):
    pass


def read(file):
    file = Path(file)
    if not file.is_file():
        return ""
    data = file.read_bytes()
    SOURCES[str(file)] = hashlib.sha256(data).hexdigest()
    return data.decode("utf-8-sig")


def reference(file, indexes):
    return str(file) + "#" + ",".join("L%d" % i for i in indexes)


def stamp(file, key):
    match = re.search(r"\b" + key + r"=(\S+)", read(file))
    if match:
        try:
            value = datetime.fromisoformat(match.group(1))
        except ValueError:
            return None
        if value.tzinfo is None:
            value = value.replace(tzinfo=CN)
        return value.astimezone(CN)
    return None


def token_usage(log):
    # 只读日志尾部的 CLI 统计行，不把工具输出中提到的 token 当成结算。
    with log.open("rb") as fh:
        fh.seek(max(0, log.stat().st_size - 4096))
        tail = fh.read()
    m = re.search(rb"(?im)^tokens used\s+([0-9,]+)\s*\Z", tail)
    if m:
        return int(m.group(1).replace(b",", b""))
    return None


def execution(directory):
    """一轮可有多个独立起止对。中间停机不记为运行时间。"""
    pairs = [("_exec_start.txt", "_exec_exit.txt", "_exec")]
    if (directory / "_exec_start_resume1.txt").exists():
        asks = sorted(directory.glob("_exec_exit_ASK_*.txt"))
        if len(asks) != 1:
            raise RecordError("不能确定 ASK 起止对 %s" % directory)
        pairs = [("_exec_start.txt", asks[0].name, "_exec"),
                 ("_exec_start_resume1.txt", "_exec_exit.txt", "_exec_resume1")]
    if (directory / "_resume_start.txt").exists():
        pairs.append(("_resume_start.txt", "_resume_exit.txt", "_resume_exec"))
    result = []
    for a, b, prefix in pairs:
        start, end = stamp(directory / a, "start"), stamp(directory / b, "end")
        if start and end and end < start:
            raise RecordError("时间倒置 %s" % directory)
        spent = (end - start).total_seconds() if start and end else None
        log, tokens = "", None
        for ext in (".err", ".log"):
            f = directory / (prefix + ext)
            if f.is_file():
                tokens = token_usage(f)
                if tokens is not None:
                    log = str(f)
                    break
        if start or end or log:
            result.append(dict(start=start.isoformat() if start else None,
                               end=end.isoformat() if end else None, seconds=spent, tokens=tokens,
                               start_file=str(directory / a) if start else "",
                               end_file=str(directory / b) if end else "",
                               token_file=log))
    return result


def make(stage, title, path):
    receipt = "review/EXIT.txt" if (path / "review/EXIT.txt").exists() else "EXIT.txt"
    status = re.search(r"(?im)^result=(\w+)", read(path / receipt))
    runs = execution(path)
    seconds = sum(r["seconds"] for r in runs) if runs and all(r["seconds"] is not None for r in runs) else None
    record = dict(stage=stage, title=title, directory=str(path),
                  status=status[1] if status else MISSING, receipt=str(path / receipt) if status else "",
                  runs=runs, seconds=seconds, notes="", feedback=[], evidence=[],
                  delivered=MISSING, delivery_source="", delivery_kind="")
    if runs and runs[-1]["end"]:
        last = runs[-1]
        record.update(delivered=datetime.fromisoformat(last["end"]).strftime("%Y-%m-%d %H:%M:%S"),
                      delivery_source=last["end_file"], delivery_kind="执行结束")
    if status:
        for i, line in enumerate(read(path / receipt).splitlines(), 1):
            if re.match(r"^(?:completed|time|delivered)=20\d\d-", line):
                m = re.search(r"(20\d\d-\d\d-\d\d)[T ](\d\d:\d\d(?::\d\d)?)", line)
                if m:
                    record.update(delivered=m.group(1) + " " + m.group(2),
                                  delivery_source=reference(path / receipt, [i]), delivery_kind="本地交付")
                    record["evidence"].append(reference(path / receipt, [i]))
                break
    return record


def collect_feedback(r, f, cited, reviewer="制作人"):
    lines = read(f).splitlines()
    for i, line in enumerate(lines):
        lead = " ".join(lines[max(0, i - 3):i])
        if line.startswith(">"):
            explicit = reviewer in lead and re.search(r"原话|看过|说：|回复：", lead) and "转述" not in lead
        else:
            explicit = re.search(reviewer + r"[^「]*(?:原话|说：|回复：|指出：)[^「]*「[^」]+」", line) and "转述" not in line
        if explicit and line not in cited:
            if line.startswith(">"):
                msg = line.lstrip("> ").strip()
                if msg.startswith("「") and msg.endswith("」"):
                    msg = msg[1:-1]
            else:
                found = re.findall("「([^」]+)」", line)
                if not found:
                    continue
                msg = " / ".join(found)
            r["feedback"].append(dict(type="引文", text=msg, source=reference(f, [i + 1])))
            r["evidence"].append(reference(f, [i + 1]))
            cited.add(line)


def rounds_from_manifest(path):
    obj = json.loads(read(path) or "null")
    if isinstance(obj, dict):
        obj = obj.get("rounds")
    if not isinstance(obj, list):
        raise RecordError("轮次清单必须是数组或含 rounds 数组的对象：" + str(path))
    out = []
    base = Path(path).resolve().parent
    for item in obj:
        if not isinstance(item, dict) or not item.get("stage") or not item.get("dir"):
            raise RecordError("轮次清单每项需要 stage 和 dir：" + str(item))
        d = Path(item["dir"])
        if not d.is_absolute():
            d = base / d
        out.append((str(item["stage"]), d, item.get("title")))
    return out


def parse_rounds(tokens_, manifest=None):
    items = []
    if manifest:
        items += rounds_from_manifest(manifest)
    for token in tokens_ or []:
        stage, eq, path = token.partition("=")
        if not eq or not stage.strip() or not path.strip():
            raise RecordError("轮次参数格式应为 阶段=目录，当前：" + token)
        items.append((stage.strip(), Path(path.strip()), None))
    if not items:
        raise RecordError("至少给一个轮次：--round 阶段=目录，或 --rounds-manifest 清单.json")
    rows, seen, cited = [], set(), set()
    for stage, d, title in items:
        d = d.expanduser().resolve()
        if not d.is_dir():
            raise RecordError("轮次目录不存在：" + str(d))
        if d in seen:
            raise RecordError("轮次目录重复：" + str(d))
        seen.add(d)
        r = make(stage, title or d.name, d)
        collect_feedback(r, d / "BRIEF.md", cited)
        collect_feedback(r, d / "BRIEF.md", cited, reviewer="浩洋")  # 兼容旧档案的明确引文
        rows.append(r)
    return rows


def elapsed(row):
    return "%.2f" % (row["seconds"] / 60) if row["seconds"] is not None else MISSING


def tokens_text(row):
    return " / ".join(str(s["tokens"]) if s["tokens"] is not None else MISSING for s in row["runs"]) or MISSING


def esc(s):
    return str(s).replace("|", "&#124;").replace("\n", " ")


def list_artifacts(folder, limit=200):
    folder = Path(folder)
    files = []
    for p in sorted(folder.rglob("*")):
        if p.is_file() and not p.is_symlink():
            files.append((str(p.relative_to(folder)), p.stat().st_size))
    return files[:limit], len(files)


def qc_section(path):
    p = Path(path)
    text = read(p)
    if not text:
        return None, ["自动检查报告读不到：`%s`" % p]
    if p.suffix.lower() == ".json":
        try:
            obj = json.loads(text)
        except ValueError:
            return None, ["自动检查报告不是合法 JSON：`%s`" % p]
        counts = obj.get("counts", {})
        lines = ["报告：`%s`" % p, "",
                 "结论：%s。PASS %s，FAIL %s，数据不足 %s。" % (obj.get("verdict", MISSING), counts.get("PASS", "?"),
                                                        counts.get("FAIL", "?"), counts.get("数据不足", "?")), ""]
        bad = [c for c in obj.get("checks", []) if c.get("status") not in ("PASS", "N/A")]
        if bad:
            lines += ["| 规则 | 检查项 | 问题 | 状态 | 证据或仍缺 |", "| --- | --- | --- | --- | --- |"]
            for c in bad:
                lines.append("|" + "|".join(esc(x) for x in (c.get("rule_id", MISSING), c.get("id"), c.get("title"), c.get("status"),
                                                             c.get("evidence") or c.get("missing"))) + "|")
        else:
            lines.append("全部脚本检查项通过。")
        return obj, lines
    heads = [l for l in text.splitlines() if l.strip()][:15]
    return None, ["报告：`%s`" % p, ""] + ["> " + l for l in heads]


def build(asset_id, rounds, spec_card=None, qc_reports=None, ai_reviews=None, artifacts=None,
          material_id=None, project=None, notes=None, cfg=None):
    if material_id:
        raise RecordError("material_id 仅预留，等正式叫号 skill 自动回填，不手工填写")
    if not ASSET_ID_RE.match(asset_id or ""):
        raise RecordError("素材编号缺失或含不允许的字符：" + repr(asset_id))
    try:
        key, _ = working_id(asset_id, cfg)
    except ValueError as e:
        raise RecordError(str(e)) from e
    if project and key.partition("-")[0] != project:
        raise RecordError("asset_id 的项目前缀须与 project 一致")
    counts = Counter(r["stage"] for r in rounds)
    production = [r for r in rounds if r["stage"] not in NON_PRODUCTION]
    measured = [r for r in production if r["seconds"] is not None]
    minutes = sum(r["seconds"] for r in measured) / 60
    full = len(measured) == len(production) and bool(measured)

    board = {"素材编号": asset_id, "material_id": material_id or MISSING}
    for s in MAIN_STAGES:
        board[s + "轮数"] = counts.get(s, 0)
    board["其他轮数"] = sum(n for s, n in counts.items() if s not in MAIN_STAGES)
    board["Codex分钟"] = "%.2f" % minutes if full else MISSING
    board["有起止对轮数"] = "%d/%d" % (len(measured), len(production))

    out = ["# %s 制作档案" % asset_id, ""]
    meta = []
    if project:
        meta.append("项目：" + project)
    meta.append("正式编号 material_id：" + (material_id or "未叫号 / 未回填"))
    meta.append("生成时间：" + datetime.now(CN).strftime("%Y-%m-%d %H:%M") + "（北京时间）")
    out += [" · ".join(meta), "", " · ".join("%s %d" % (s, n) for s, n in counts.items()), ""]
    if measured:
        out.append("可核制作耗时 %.2f 分（%d/%d 轮有起止记录）。分钟按可配对的执行起止计算，token 分段列出；执行结束只表示本地任务退出。" % (
            minutes, len(measured), len(production)))
    else:
        out.append("没有可配对的执行起止记录，耗时无记录。")
    out.append("")

    # 规格卡
    out += ["## 规格卡", ""]
    if spec_card:
        text = read(spec_card)
        if text:
            out += ["来源：`%s`" % spec_card, ""]
            body = [l for l in text.splitlines()]
            out += ["> " + l if l.strip() else ">" for l in body[:80]]
            if len(body) > 80:
                out.append("> ……（后略，见原文件）")
        else:
            out.append("规格卡读不到：`%s`" % spec_card)
    else:
        out.append(MISSING)
    out.append("")

    # 轮次表
    out += ["## 逐轮记录", "", "|序|步骤|轮次|执行分钟|token|本地时间|依据|回执|",
            "|---:|---|---|---:|---:|---|---|---|"]
    for i, r in enumerate(rounds, 1):
        out.append("|" + "|".join(esc(v) for v in (
            i, r["stage"], r["title"], elapsed(r), tokens_text(r), r["delivered"],
            r["delivery_kind"] or MISSING, r["status"])) + "|")
    out.append("")

    # 检查
    out += ["## 自动检查", ""]
    qc_objs = []
    if qc_reports:
        for q in qc_reports:
            obj, lines = qc_section(q)
            qc_objs.append(obj)
            out += lines + [""]
    else:
        out += [MISSING, ""]
    out += ["## AI 看片", ""]
    if ai_reviews:
        for a in ai_reviews:
            text = read(a)
            out.append("来源：`%s`" % a)
            out.append("")
            if text:
                body = text.splitlines()
                out += ["> " + l if l.strip() else ">" for l in body[:60]]
                if len(body) > 60:
                    out.append("> ……（后略，见原文件）")
            else:
                out.append("读不到。")
            out.append("")
    else:
        out += [MISSING, ""]

    # 产物
    out += ["## 产物目录", ""]
    artifact_info = {}
    if artifacts:
        for a in artifacts:
            p = Path(a)
            if not p.is_dir():
                out.append("- `%s`：目录不存在" % a)
                continue
            files, total = list_artifacts(p)
            artifact_info[str(p)] = [{"path": f, "bytes": b} for f, b in files]
            out.append("- `%s`：%d 个文件" % (a, total))
            for f, b in files[:40]:
                out.append("  - %s（%d 字节）" % (f, b))
            if total > 40:
                out.append("  - ……其余 %d 个见证据文件" % (total - 40))
    else:
        out.append(MISSING)
    out.append("")

    # 反馈
    out += ["## 逐轮反馈和出处", ""]
    for i, r in enumerate(rounds, 1):
        out += ["### %d. %s · %s" % (i, r["stage"], r["title"]), "", "轮次目录 `%s`" % r["directory"], ""]
        if not r["feedback"]:
            out += ["反馈原话无记录。", ""]
        for v in r["feedback"]:
            out += ["反馈原话 · `%s`" % v["source"], "", "> " + v["text"], ""]
        if r["delivery_source"]:
            out += ["%s · `%s`" % (r["delivery_kind"], r["delivery_source"]), ""]

    if notes:
        out += ["## 备注", "", notes, ""]

    evidence = dict(schema=1, asset_id=asset_id, material_id=material_id, rounds=rounds,
                    spec_card=spec_card, qc_reports=list(qc_reports or []), ai_reviews=list(ai_reviews or []),
                    artifacts=artifact_info, board=board, document_sha256=dict(SOURCES))
    return "\n".join(out) + "\n", evidence, board
