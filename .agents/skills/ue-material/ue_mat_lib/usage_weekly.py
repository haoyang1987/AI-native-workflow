"""把已校验的使用记录和本地问题反馈导出聚合为一页。反馈原文、人名、截图不进简报。"""
import csv
import json
import re
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from .adoption import STATUSES


def week_bounds(week):
    if week:
        if not re.fullmatch(r"[0-9]{4}-W[0-9]{2}", week):
            raise ValueError("周次格式应为 YYYY-Www，例如 2026-W53")
        monday = date.fromisocalendar(int(week[:4]), int(week[-2:]), 1)
    else:
        today = date.today()
        monday = today - timedelta(days=today.weekday())
    return monday, monday + timedelta(days=6)


def feedback_rows(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        if Path(path).suffix.lower() == ".csv":
            yield from csv.DictReader(f)
        else:
            rows = json.load(f)
            if not isinstance(rows, list):
                raise ValueError("反馈 JSON 顶层应为数组")
            yield from rows


def created_day(row):
    # 导出表的本地日期或毫秒时间戳，统一按北京时间归周。
    raw = str(row.get("创建时间") or row.get("date") or "").strip()
    beijing = timezone(timedelta(hours=8))
    if re.fullmatch(r"\d{13}", raw):
        return datetime.fromtimestamp(int(raw) / 1000, beijing).date()
    try:
        if "/" in raw:
            return datetime.strptime(raw.split(" ")[0], "%Y/%m/%d").date()
        dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        return dt.astimezone(beijing).date() if dt.tzinfo else dt.date()
    except ValueError:
        raise ValueError("反馈须包含有效的创建时间或 date（YYYY-MM-DD）") from None


def weekly_summary(records, week=None, feedback=None):
    start, end = week_bounds(week)
    qc, ai, refs, issues, levels = (Counter() for _ in range(5))
    logs = blockers = count = untagged = 0
    adoptions = {}
    for rec in records:
        if start <= date.fromisoformat(rec["date"]) <= end:
            logs += 1
            blockers += len(rec["blockers"])
            refs.update(set(rec.get("referenced_rule_ids", [])))
            qc.update(rec.get("qc_rule_ids", []))
            ai.update(rec.get("ai_rule_ids", []))
            for entry in rec.get("review_adoptions") or []:
                row = adoptions.setdefault(entry["rule_id"], {
                    "counts": Counter(), "modes": Counter(), "reasons": []})
                row["counts"][entry["status"]] += 1
                row["modes"][entry["mode"]] += 1
                reason = (entry.get("reason") or "").strip()
                if reason and entry["status"] in ("partial", "skipped"):
                    note = "%s：%s" % (STATUSES[entry["status"]], reason)
                    if note not in row["reasons"]:
                        row["reasons"].append(note)

    if feedback:
        for row in feedback_rows(feedback):
            if not isinstance(row, dict):
                raise ValueError("反馈的每条记录须为对象")
            if not start <= created_day(row) <= end:
                continue
            count += 1
            levels[str(row.get("严重度", ""))[:2]] += 1
            # 当前反馈表没有编号列，允许把规则编号写在问题中，同一条反馈内去重。
            raw = row.get("rule_ids") or row.get("rule_id") or row.get("问题", "")
            ids = set(re.findall(r"(?<![A-Za-z0-9-])(?:UE|CP)-[0-9]{2,}(?![A-Za-z0-9-])", str(raw)))
            if not ids:
                untagged += 1
            issues.update(ids)

    facts = ("问题反馈 %d 条（P0 %d，P1 %d，P2 %d，未标规则 %d）" %
             (count, levels["P0"], levels["P1"], levels["P2"], untagged)) if feedback else "未提供反馈导出"
    lines = [
        "# UE 使用周报 · %s 至 %s" % (start, end), "",
        "使用记录 %d 条，卡点 %d 个。%s。" % (logs, blockers, facts), "",
        "每个检查问题计一次。同一条记录的重复引用、同一条反馈的重复编号各计一次。", "",
        "| 规则 | 引用记录 | 自动检查 | AI 看片 | 问题反馈 | 合计问题 |", "|---|---:|---:|---:|---:|---:|",
    ]
    totals = qc + ai + issues
    ranking = sorted(totals.keys() | refs.keys(), key=lambda k: (-totals[k], k))
    for key in ranking:
        lines.append("| %s | %d | %d | %d | %s | %d |" %
                     (key, refs[key], qc[key], ai[key], issues[key] if feedback else "—", totals[key]))
    if not ranking:
        lines.append("| 本周无规则编号 | — | — | — | — | — |")
    lines += ["", "## AI 看片建议采纳情况", ""]
    if adoptions:
        lines += [
            "制作人自行选择是否采纳。只统计已记录的建议，供持续学习和每周提炼知识包参考，不作为人员考核。", "",
            "| 规则 | 采纳 | 部分采纳 | 未采纳 | 已记录 | layout / final | 部分采纳或未采纳的原因 |",
            "|---|---:|---:|---:|---:|---|---|",
        ]
        def adoption_order(k):
            c = adoptions[k]["counts"]
            return (-(c["skipped"] + c["partial"]), -sum(c.values()), k)
        for key in sorted(adoptions, key=adoption_order):
            row = adoptions[key]
            c = row["counts"]
            notes = "；".join(row["reasons"][:3])
            if len(row["reasons"]) > 3:
                notes += "；等 %d 条" % len(row["reasons"])
            notes = notes.replace("|", "\\|").replace("\n", " ")
            lines.append("| %s | %d | %d | %d | %d | %d / %d | %s |" % (
                key, c["adopted"], c["partial"], c["skipped"], sum(c.values()),
                row["modes"]["layout"], row["modes"]["final"], notes or "—"))
    else:
        lines.append("本周没有记录采纳情况。")
    lines += ["", "## skill 修订建议", ""]
    suggestions = []
    for key in ranking:
        if not totals[key] or len(suggestions) >= 3:
            break
        if issues[key] >= max(qc[key], ai[key]):
            action = "对照问题反馈，补一条可复现的操作示例与处理办法"
        elif qc[key] >= ai[key]:
            action = "在检查前列明必填字段，补通过和失败各一个样例"
        else:
            action = "在看片模板补一组同机位正反例，注明判断依据"
        suggestions.append("- %s（%d 次）%s。" % (key, totals[key], action))
    if untagged and len(suggestions) < 3:
        suggestions.append("- 在反馈示例的「问题」开头补上规则编号，方便统计。")
    lines.extend(suggestions or ["本周无可归因的问题，暂不提修订。"])
    return "\n".join(lines) + "\n"
