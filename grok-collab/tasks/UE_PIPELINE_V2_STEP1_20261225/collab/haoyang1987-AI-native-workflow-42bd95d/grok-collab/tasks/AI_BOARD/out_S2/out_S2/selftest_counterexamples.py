#!/usr/bin/env python3
"""S2 规格 §7 的七条必 FAIL 反例回归。"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from gen_board import generate, parse_iso  # noqa: E402

NOW = parse_iso("2026-11-04T23:30:00+08:00")
FIXTURES = HERE / "fixtures"
RUNS = HERE / ".selftest_runs"


def one(data):
    return data["tasks"][0]


def main() -> int:
    if RUNS.exists():
        shutil.rmtree(RUNS)
    rows = []

    def case(case_id, name, expected, fn):
        out = RUNS / f"case{case_id}"
        try:
            data = generate(FIXTURES / f"case{case_id}", out, NOW)
            got, passed = fn(data)
        except Exception as exc:  # C9：真实记录，不假 PASS
            got, passed = f"执行错误：{type(exc).__name__}: {exc}", False
        rows.append({"id": case_id, "name": name, "expect": expected, "got": got, "pass": bool(passed)})

    case(1, "心跳 91 分钟的运行锁", "state4=异常，原因含 heartbeat_timeout", lambda d: (
        f"state4={one(d)['state4']}；alerts={[x['type'] for x in one(d)['alerts']]}",
        one(d)["state4"] == "异常" and any(x["type"] == "heartbeat_timeout" for x in one(d)["alerts"]),
    ))
    case(2, "EXIT PASS 但卡未关单", "state4=等你拍板", lambda d: (
        f"state4={one(d)['state4']}；exit={one(d)['exit_latest']['verdict']}",
        one(d)["state4"] == "等你拍板",
    ))
    case(3, "没有 taskboard 与状态字段的卡", "任务仍保留，state4=其他进行中", lambda d: (
        f"tasks={len(d['tasks'])}；state4={one(d)['state4']}；taskboard_id={one(d)['taskboard_id']}",
        len(d["tasks"]) == 1 and one(d)["state4"] == "其他进行中" and one(d)["taskboard_id"] is None,
    ))
    case(4, "锁没有 heartbeat 字段", "heartbeat_src=mtime 且不报解析错误", lambda d: (
        f"heartbeat_src={one(d)['run']['heartbeat_src']}；age_min={one(d)['run']['age_min']}",
        one(d)["run"]["heartbeat_src"] == "mtime" and one(d)["run"]["age_min"] is not None,
    ))
    case(5, "只有 EXIT.flag.tmp", "临时 EXIT 不算最新，exit_latest.verdict=null", lambda d: (
        f"exit_latest={one(d)['exit_latest']}；exit_flags={one(d)['exit_flags']}",
        one(d)["exit_latest"]["verdict"] is None and not one(d)["exit_flags"],
    ))
    case(6, "没有 taskboard feed", "taskboard.status=未接入，A 路仍有 1 张卡", lambda d: (
        f"taskboard={d['taskboard']}；tasks={len(d['tasks'])}",
        d["taskboard"].get("status") == "未接入" and len(d["tasks"]) == 1,
    ))

    source = (HERE / "index.html").read_text(encoding="utf-8")
    forbidden = re.compile(r"(?:taskboard[^\n]{0,160}(?:token=<REDACTED>", re.I)
    match = forbidden.search(source)
    rows.append({
        "id": 7,
        "name": "页面源码不得含令牌 URL、账号或个人绝对路径",
        "expect": "index.html 通过源码禁用模式检查",
        "got": "命中=" + (match.group(0) if match else "无"),
        "pass": match is None,
    })

    log_lines = ["AI BOARD S2 · 7 条必 FAIL 反例自测", "now=2026-11-04T23:30:00+08:00"]
    for row in rows:
        log_lines.extend([
            f"\n案例 {row['id']}：{row['name']}",
            f"输入：fixtures/case{row['id']}（页面源码检查除外）",
            f"期望：{row['expect']}",
            f"实际：{row['got']}",
            "结果：PASS" if row["pass"] else "结果：FAIL",
        ])
    (HERE / "selftest_counterexamples.log").write_text("\n".join(log_lines) + "\n", encoding="utf-8")
    (HERE / "selftest_counterexamples.json").write_text(json.dumps({"cases": rows}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"cases": rows}, ensure_ascii=False, indent=2))
    shutil.rmtree(RUNS, ignore_errors=True)
    return 0 if all(row["pass"] for row in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
