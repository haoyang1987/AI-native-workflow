"""ue-mat qc check：通用自动检查。

输入是 UE 流程 v2 第 1 步 2A 约定的统一导出：逐帧、事件、规格、资产清单。
也接受已经规范化的单个 JSON（与原自动检查工具 --input 的格式相同）。

目录约定（--run-dir 指向导出目录，文件名可用参数覆盖）：
  frames.json / 逐帧.json        逐帧：{"fps": 30, "n": 帧数, "frames": [...]} 或逐帧数组，或 CSV
  events.json / 事件.json        事件：{"shots": [...], "segments": [...], "gates": [...], "unhit": .., "tail_frames": .., "ai": {...}}
  spec.json   / 规格.json        规格：{"max_feedback_frames": .., "combat_end": .., "waves": [[起, 止不含], ...], ...}
  assets.json / 资产清单.json    资产清单：{"scales": [...], "building_meshes": [...], ...}
  qc_input.json / normalized.json 已规范化的单个 JSON（存在时优先作为底稿，其余文件覆盖同名键）

shots 每枪记录唯一 shot_id、shooter、fire_frame、attack_frame、muzzle_frame、
tracer_frame 和 hits 数组（未命中填 []）。每个目标记录 target、hit_frame、
feedback 数组（reaction/flash/spark）、feedback_frame、death_frame（未死亡填 null）。
帧号从 0 起。无射击片仅在规格声明 shooting=false 且逐帧和逐枪均为零时豁免射击项。
"""
import csv
import json
from pathlib import Path

from . import qc_rules, video_size
from .qc_rules import UNKNOWN

FRAME_NAMES = ["frames.json", "逐帧.json", "frames.csv", "逐帧.csv"]
EVENT_NAMES = ["events.json", "事件.json"]
SPEC_NAMES = ["spec.json", "规格.json"]
ASSET_NAMES = ["assets.json", "资产清单.json", "asset_inventory.json"]
NORMALIZED_NAMES = ["qc_input.json", "normalized.json"]

TOP_KEYS = ("name", "fps", "n", "shots", "segments", "gates", "gate_balance_errors", "tail_frames",
            "unhit", "shrink_exits", "ai", "source")


class QcInputError(Exception):
    def __init__(self, message):
        super().__init__("UE-20：" + message)


def _read_json(path):
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            return json.load(f)
    except ValueError as e:
        raise QcInputError("JSON 无法解析：%s（%s）" % (path, e))
    except OSError as e:
        raise QcInputError("文件读不到：%s（%s）" % (path, e))


def _num(v):
    if v is None:
        return None
    s = str(v).strip()
    if s == "":
        return None
    low = s.lower()
    if low in ("true", "yes"):
        return 1
    if low in ("false", "no"):
        return 0
    try:
        f = float(s)
    except ValueError:
        return s
    return int(f) if f.is_integer() and "." not in s and "e" not in low else f


def _read_frames_csv(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        out.append({k.strip(): _num(v) for k, v in r.items() if k is not None})
    return {"frames": out}


def _find(run_dir, names):
    for n in names:
        p = run_dir / n
        if p.is_file():
            return p
    for sub in ("qc", "export", "qc_export"):
        for n in names:
            p = run_dir / sub / n
            if p.is_file():
                return p
    return None


def _merge_frames(d, obj, loaded):
    if isinstance(obj, list):
        d["frames"] = obj
    elif isinstance(obj, dict):
        if "frames" in obj:
            d["frames"] = obj["frames"]
        for k in ("fps", "n"):
            if k in obj:
                d[k] = obj[k]
        for k in TOP_KEYS:
            if k in obj and k not in d:
                d[k] = obj[k]
    else:
        raise QcInputError("逐帧文件格式不对：" + str(loaded))


def _merge_block(d, obj, key, loaded):
    if not isinstance(obj, dict):
        raise QcInputError("%s 文件顶层必须是对象：%s" % (key, loaded))
    if key in obj and isinstance(obj[key], dict):
        d[key] = dict(obj[key])
        extra = {k: v for k, v in obj.items() if k != key}
    else:
        d[key] = {k: v for k, v in obj.items() if k not in TOP_KEYS}
        extra = obj
    for k in TOP_KEYS:
        if k in extra:
            d[k] = extra[k]
    if key == "spec":
        # 事件类顶层字段也可能写在规格文件里
        pass


def _merge_events(d, obj, loaded):
    if isinstance(obj, list):
        d["events"] = obj
        return
    if not isinstance(obj, dict):
        raise QcInputError("事件文件格式不对：" + str(loaded))
    for k, v in obj.items():
        if k in ("spec", "assets") and isinstance(v, dict):
            d.setdefault(k, {}).update(v)
        elif k == "frames":
            continue
        else:
            d[k] = v


def load_inputs(run_dir=None, normalized=None, frames=None, events=None, spec=None, assets=None, name=None):
    d = {}
    loaded = {}
    rd = Path(run_dir).expanduser() if run_dir else None
    if rd is not None and not rd.is_dir():
        raise QcInputError("导出目录不存在：" + str(rd))

    def resolve(explicit, names):
        if explicit:
            p = Path(explicit).expanduser()
            if not p.is_file():
                raise QcInputError("文件不存在：" + str(p))
            return p
        return _find(rd, names) if rd else None

    p_norm = resolve(normalized, NORMALIZED_NAMES)
    if p_norm:
        obj = _read_json(p_norm)
        if not isinstance(obj, dict):
            raise QcInputError("规范化 JSON 顶层必须是对象：" + str(p_norm))
        d.update(obj)
        loaded["normalized"] = str(p_norm)

    p = resolve(frames, FRAME_NAMES)
    if p:
        obj = _read_frames_csv(p) if p.suffix.lower() == ".csv" else _read_json(p)
        _merge_frames(d, obj, p)
        loaded["frames"] = str(p)
    p = resolve(events, EVENT_NAMES)
    if p:
        _merge_events(d, _read_json(p), p)
        loaded["events"] = str(p)
    p = resolve(spec, SPEC_NAMES)
    if p:
        obj = _read_json(p)
        if isinstance(obj, dict) and isinstance(obj.get("qc"), dict):
            obj = obj["qc"]
        _merge_block(d, obj, "spec", p)
        loaded["spec"] = str(p)
    p = resolve(assets, ASSET_NAMES)
    if p:
        _merge_block(d, _read_json(p), "assets", p)
        loaded["assets"] = str(p)

    if not loaded:
        raise QcInputError("没有找到任何检查输入。请给 --run-dir（含逐帧、事件、规格、资产清单），或 --input / --frames 等参数。")

    spec_data = d.get("spec", {})
    if isinstance(spec_data, dict) and "final_videos" in spec_data:
        declared = spec_data["final_videos"]
        if not isinstance(declared, list) or any(not isinstance(x, str) or not x.strip() for x in declared):
            raise QcInputError("spec.final_videos 必须是最终成片路径列表")
        if "spec" in loaded:
            base = Path(loaded["spec"]).expanduser().absolute().parent
        elif rd is not None:
            base = rd.expanduser().absolute()
        elif p_norm:
            base = Path(p_norm).expanduser().absolute().parent
        else:
            base = Path(next(iter(loaded.values()))).expanduser().absolute().parent
        d["_final_videos"] = [str(base / Path(x).expanduser()) for x in declared]
    elif "_final_videos" in d:
        # 只接受规格声明，忽略规范化输入中的内部字段。
        del d["_final_videos"]

    if isinstance(d.get("frames"), list):
        fr = d["frames"]
        # 没有帧号时按顺序补帧号；有帧号则保持原样，由判定逻辑核对连续性。
        if fr and all(isinstance(x, dict) and "f" not in x for x in fr):
            for i, x in enumerate(fr):
                x["f"] = i
        if "n" not in d:
            d["n"] = len(fr)
    if name:
        d["name"] = name
    elif not d.get("name"):
        d["name"] = rd.name if rd else Path(p_norm).stem if p_norm else "run"
    d.setdefault("source", {})
    if isinstance(d["source"], dict):
        d["source"].setdefault("inputs", loaded)
    return d, loaded


def summarize(checks):
    counts = {"PASS": 0, "FAIL": 0, UNKNOWN: 0}
    for t in checks:
        if t["id"] == "Q03":
            continue
        counts[t["status"]] = counts.get(t["status"], 0) + 1
    return counts


def verdict(counts):
    if counts.get("FAIL"):
        return "FAIL"
    if counts.get(UNKNOWN):
        return "INCOMPLETE"
    return "PASS"


def render_markdown(d, checks, counts, loaded):
    v = verdict(counts)
    lines = ["# 自动检查报告 · %s" % d.get("name", "run"), "",
             "结论：**%s**。PASS %d，FAIL %d，数据不足 %d（Q03 直接引用 Q02，另列但不重复计入）。PASS 仅表示相应脚本条件通过；数据不足项不放行。" % (
                 {"PASS": "通过", "FAIL": "有不通过项", "INCOMPLETE": "有数据不足项，不放行"}[v],
                 counts["PASS"], counts["FAIL"], counts[UNKNOWN]), "",
             "输入文件：", ""]
    for k, p in loaded.items():
        lines.append("- %s：`%s`" % (k, p))
    if counts.get(qc_rules.NOT_APPLICABLE):
        lines += ["", "无射击，N/A %d 项，不计入通过数。" % counts[qc_rules.NOT_APPLICABLE]]
    lines += ["", "| 编号 | 规则 | 问题 | 状态 | 证据 | 仍缺 | 清单默认 |", "| --- | --- | --- | --- | --- | --- | --- |"]
    esc = lambda s: str(s if s is not None else "").replace("|", "&#124;").replace("\n", " ")
    for t in checks:
        lines.append("|" + "|".join(esc(x) for x in (t["id"], t["rule_id"], t["title"], t["status"], t["evidence"], t["missing"], t["threshold"])) + "|")
    fails = [t["id"] + "/" + t["rule_id"] for t in checks if t["status"] == "FAIL"]
    miss = [t["id"] + "/" + t["rule_id"] for t in checks if t["status"] == UNKNOWN]
    lines += ["", "不通过：" + ("、".join(fails) if fails else "无"),
              "数据不足：" + ("、".join(miss) if miss else "无"), ""]
    return "\n".join(lines)


def run_check(d, loaded, out_json=None, out_md=None, report_dir=None, final_videos=None):
    checks = qc_rules.measure(d)
    videos = []
    requested = final_videos is not None and len(final_videos) > 0
    if "_final_videos" in d:
        requested = True
        videos.extend(d["_final_videos"])
    elif isinstance(d.get("spec"), dict) and "final_videos" in d["spec"]:
        requested = True
        declared = d["spec"]["final_videos"]
        if not isinstance(declared, list) or any(not isinstance(x, str) or not x.strip() for x in declared):
            raise QcInputError("spec.final_videos 必须是最终成片路径列表")
        videos.extend(declared)
    if final_videos:
        videos.extend(str(Path(x).expanduser().absolute()) for x in final_videos)
    if requested:
        unique = list(dict.fromkeys(videos))
        checks.append(video_size.qc_check(unique))
    counts = summarize(checks)
    v = verdict(counts)
    result = {
        "schema": 1,
        "name": d.get("name"),
        "verdict": v,
        "counts": counts,
        "inputs": loaded,
        "source": d.get("source", {}),
        "spec": d.get("spec", {}),
        "checks": checks,
        "qc_rule_ids": [t["rule_id"] for t in checks if t["status"] == "FAIL" and t["id"] != "Q03"],
    }
    md = render_markdown(d, checks, counts, loaded)
    written = []
    if report_dir:
        rd = Path(report_dir).expanduser()
        rd.mkdir(parents=True, exist_ok=True)
        out_json = out_json or str(rd / "qc_report.json")
        out_md = out_md or str(rd / "qc_report.md")
    if out_json:
        p = Path(out_json).expanduser()
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        written.append(str(p))
    if out_md:
        p = Path(out_md).expanduser()
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(md, encoding="utf-8")
        written.append(str(p))
    return result, md, written
