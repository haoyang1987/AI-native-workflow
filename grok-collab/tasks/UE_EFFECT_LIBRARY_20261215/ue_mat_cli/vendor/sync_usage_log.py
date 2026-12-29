#!/usr/bin/env python3
"""整理 UE 素材使用记录，做脱敏检查，并可推送到 ue-usage-logs 分支。

只用 Python 3 标准库，兼容 Windows / macOS / Linux。

示例：
  python sync_usage_log.py --config local.config.json --input 记录草稿.json --dry-run
  python sync_usage_log.py --config local.config.json --input 记录草稿.json --push

草稿可以是 JSON，也可以是「字段: 值」形式的 Markdown / 文本。
命令行参数（--member-alias、--outcome 等）可以补全或覆盖草稿里的字段。
"""
import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

SKILL_VERSION = "0.1.0"
FIELDS = [
    "member_alias", "date", "project", "asset_id", "stage_reached", "assets_used",
    "rounds", "duration_minutes", "qc_summary", "outcome", "blockers",
    "lesson_learned", "skill_version",
]
PROJECTS = {"K1", "K2", "K3"}
OUTCOMES = {"pass", "rework", "dropped"}
STAGES = {"spec_card", "schematic", "layout", "final", "audio", "sizes", "delivered"}
SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# 脱敏规则：命中任意一条就拒绝写入。
SENSITIVE_RULES = [
    ("网址或链接", re.compile(r"(?i)\b(?:https?|ftp)://|\bwww\.")),
    ("内网域名", re.compile(r"(?i)\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:funplus(?:-inc)?\.(?:com|io|cn)|feishu\.cn|larksuite\.com)\b")),
    ("飞书或内部分享链接", re.compile(r"(?i)feishu\.cn|larksuite\.com|share\?t=")),
    ("Windows 盘符路径", re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:[\\\\/]")),
    ("UNC 网络路径", re.compile(r"\\\\[^\s\\]+\\")),
    ("NAS 或资产库路径", re.compile(r"(?i)\bnas[a-z0-9_-]*[\\\\/]|[\\\\/]nas[\\\\/]|K2_UE_AssetLib|K2_AssetLib")),
    ("IPv4 地址", re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])")),
    ("疑似密钥或 token", re.compile(
        r"(?i)(?:token|secret|passw(?:or)?d|api[_-]?key|access[_-]?key|authorization|bearer|cookie)"
        r"|\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|xox[abpr]-[A-Za-z0-9-]{10,})"
        r"|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    )),
    ("金额", re.compile(r"(?i)[¥￥$]\s*\d|\d[\d,.]*\s*(?:元|美元|人民币|usd|cny|rmb)\b|\b(?:usd|cny|rmb)\s*\d")),
]


def die(msg, code=2):
    print("错误：" + msg, file=sys.stderr)
    sys.exit(code)


def load_json(path):
    with open(path, "r", encoding="utf-8-sig") as f:
        return json.load(f)


def parse_text_draft(text):
    """读取 Markdown / 文本草稿里的「字段: 值」行。值像 JSON 时按 JSON 解析。"""
    data = {}
    for raw in text.splitlines():
        line = raw.strip().lstrip("-*").strip()
        m = re.match(r"^`?([a-z_]+)`?\s*[:：]\s*(.*)$", line)
        if not m or m.group(1) not in FIELDS:
            continue
        key, val = m.group(1), m.group(2).strip().strip("`")
        if val[:1] in "[{":
            try:
                val = json.loads(val)
            except ValueError:
                pass
        data[key] = val
    return data


def read_draft(path):
    with open(path, "r", encoding="utf-8-sig") as f:
        text = f.read()
    if path.lower().endswith(".json") or text.lstrip()[:1] == "{":
        try:
            data = json.loads(text)
        except ValueError as e:
            die("草稿不是合法 JSON：%s" % e)
        if not isinstance(data, dict):
            die("草稿 JSON 顶层必须是对象")
        return data
    return parse_text_draft(text)


def split_list(val):
    if isinstance(val, list):
        return val
    if val in (None, ""):
        return []
    return [s.strip() for s in re.split(r"[;；\n]", str(val)) if s.strip()]


def parse_assets(val):
    """assets_used 统一成 [{"type": ..., "id": ...}]。文本写法：scene:K-SCN-0002; character:K-CHR-0001"""
    out = []
    for item in split_list(val):
        if isinstance(item, dict):
            out.append({"type": str(item.get("type", "")).strip(), "id": str(item.get("id", "")).strip()})
        else:
            s = str(item).strip()
            if ":" in s or "：" in s:
                t, i = re.split(r"[:：]", s, maxsplit=1)
                out.append({"type": t.strip(), "id": i.strip()})
            else:
                out.append({"type": "", "id": s})
    return out


def parse_rounds(val):
    if isinstance(val, dict):
        return val
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        return {"total": val}
    if val in (None, ""):
        return {}
    s = str(val).strip()
    if s[:1] == "{":
        try:
            return json.loads(s)
        except ValueError:
            pass
    if re.fullmatch(r"\d+(?:\.\d+)?", s):
        return {"total": int(float(s))}
    out = {}
    for part in re.split(r"[,，;；]", s):
        if re.search(r"[:：=]", part):
            k, v = re.split(r"[:：=]", part, maxsplit=1)
            try:
                out[k.strip()] = int(float(v.strip()))
            except ValueError:
                out[k.strip()] = v.strip()
    return out or {"note": s}


def normalize(data, cfg):
    rec = {}
    for k in FIELDS:
        if k in data and data[k] not in (None, ""):
            rec[k] = data[k]
    rec.setdefault("member_alias", cfg.get("member_alias", ""))
    rec.setdefault("date", datetime.date.today().isoformat())
    rec.setdefault("skill_version", cfg.get("skill_version") or SKILL_VERSION)
    rec["project"] = str(rec.get("project", "")).strip().upper()
    rec["outcome"] = str(rec.get("outcome", "")).strip().lower()
    rec["stage_reached"] = str(rec.get("stage_reached", "")).strip().lower()
    rec["assets_used"] = parse_assets(rec.get("assets_used"))
    rec["rounds"] = parse_rounds(rec.get("rounds"))
    rec["blockers"] = [str(b).strip() for b in split_list(rec.get("blockers"))]
    if "duration_minutes" in rec:
        try:
            d = float(rec["duration_minutes"])
            rec["duration_minutes"] = int(d) if d.is_integer() else d
        except (TypeError, ValueError):
            pass
    else:
        rec["duration_minutes"] = None
    for k in ("member_alias", "date", "asset_id", "qc_summary", "lesson_learned", "skill_version"):
        if k in rec:
            rec[k] = str(rec[k]).strip()
    rec.setdefault("qc_summary", "")
    rec.setdefault("lesson_learned", "")
    return {k: rec.get(k) for k in FIELDS}


def validate(rec):
    errs = []
    for k in ("member_alias", "asset_id"):
        v = rec.get(k) or ""
        if not SAFE_NAME.match(v) or "<" in v:
            errs.append("%s 缺失或含不允许的字符（只允许字母、数字、点、下划线、连字符）：%r" % (k, v))
    if not DATE_RE.match(rec.get("date") or ""):
        errs.append("date 必须是 YYYY-MM-DD")
    else:
        try:
            datetime.date.fromisoformat(rec["date"])
        except ValueError:
            errs.append("date 不是有效日期")
    if rec.get("project") not in PROJECTS:
        errs.append("project 必须是 K1 / K2 / K3")
    if rec.get("outcome") not in OUTCOMES:
        errs.append("outcome 必须是 pass / rework / dropped")
    if rec.get("stage_reached") and rec["stage_reached"] not in STAGES:
        errs.append("stage_reached 必须是 " + " / ".join(sorted(STAGES)))
    if rec.get("duration_minutes") is not None and not isinstance(rec["duration_minutes"], (int, float)):
        errs.append("duration_minutes 必须是数字")
    return errs


def walk_strings(obj, path=""):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk_strings(v, path + "." + str(k) if path else str(k))
            if isinstance(k, str):
                yield path + ".<key>", k
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_strings(v, "%s[%d]" % (path, i))


def redact_preview(s):
    """报告里只显示片段，避免把敏感内容再抄一遍。"""
    s = s.strip()
    return s if len(s) <= 10 else s[:5] + "…"


def desensitize_check(rec):
    hits = []
    for path, s in walk_strings(rec):
        for name, rx in SENSITIVE_RULES:
            m = rx.search(s)
            if m:
                hits.append((path, name, redact_preview(m.group(0))))
                break
    return hits


def git(args, cwd=None, check=True):
    p = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and p.returncode != 0:
        raise RuntimeError("git %s 失败：%s" % (" ".join(args), (p.stderr or p.stdout).strip()))
    return p


def push_record(rec, repo_root, remote, branch, replace=False):
    if not repo_root or not os.path.isdir(repo_root):
        die("repo_root 不存在，请检查 local.config.json")
    if branch in ("main", "master"):
        die("使用记录分支不能是 main")
    git(["fetch", remote, branch], cwd=repo_root)
    tmp = tempfile.mkdtemp(prefix="ue_usage_log_")
    wt = os.path.join(tmp, "wt")
    rel = "usage-logs/%s/%s_%s.json" % (rec["member_alias"], rec["date"], rec["asset_id"])
    try:
        git(["worktree", "add", "--detach", wt, "%s/%s" % (remote, branch)], cwd=repo_root)
        target = os.path.join(wt, *rel.split("/"))
        if os.path.exists(target) and not replace:
            die("记录已存在：%s。要覆盖请加 --replace" % rel, 3)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            json.dump(rec, f, ensure_ascii=False, indent=2)
            f.write("\n")
        git(["add", "--", rel], cwd=wt)
        if git(["diff", "--cached", "--quiet"], cwd=wt, check=False).returncode == 0:
            print("记录内容没有变化，不提交。")
            return rel
        msg = "usage log: %s %s %s" % (rec["member_alias"], rec["date"], rec["asset_id"])
        git(["commit", "-m", msg], cwd=wt)
        # 普通推送，不强推；被别人先推了就取回远端、rebase 后再试一次。
        p = git(["push", remote, "HEAD:refs/heads/%s" % branch], cwd=wt, check=False)
        if p.returncode != 0:
            git(["fetch", remote, branch], cwd=wt)
            git(["rebase", "%s/%s" % (remote, branch)], cwd=wt)
            git(["push", remote, "HEAD:refs/heads/%s" % branch], cwd=wt)
        print("已推送：%s -> %s/%s" % (rel, remote, branch))
        return rel
    finally:
        git(["worktree", "remove", "--force", wt], cwd=repo_root, check=False)
        shutil.rmtree(tmp, ignore_errors=True)
        git(["worktree", "prune"], cwd=repo_root, check=False)


def main(argv=None):
    ap = argparse.ArgumentParser(description="整理并同步 UE 素材使用记录")
    ap.add_argument("--config", help="local.config.json 路径")
    ap.add_argument("--input", help="记录草稿（JSON 或 Markdown/文本）")
    ap.add_argument("--out", help="把整理后的记录另存到这个本地文件")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="只预览，不写入、不推送（默认）")
    mode.add_argument("--push", action="store_true", help="通过检查后推送到使用记录分支")
    ap.add_argument("--replace", action="store_true", help="远端已有同名记录时允许覆盖")
    for k in FIELDS:
        ap.add_argument("--" + k.replace("_", "-"), dest=k)
    a = ap.parse_args(argv)

    cfg = {}
    if a.config:
        if not os.path.isfile(a.config):
            die("找不到配置文件：" + a.config)
        cfg = load_json(a.config)
    data = read_draft(a.input) if a.input else {}
    for k in FIELDS:
        v = getattr(a, k)
        if v is not None:
            data[k] = v
    if not data:
        die("没有输入：请提供 --input 或命令行字段")

    rec = normalize(data, cfg)
    errs = validate(rec)
    hits = desensitize_check(rec)
    text = json.dumps(rec, ensure_ascii=False, indent=2)

    if errs or hits:
        print("未通过检查，不会写入或推送。")
        for e in errs:
            print("  字段问题：" + e)
        for path, name, frag in hits:
            print("  脱敏拦截：字段 %s 含%s（%s），请删掉后再跑" % (path, name, frag))
        return 1

    print("脱敏检查通过。整理后的记录：")
    print(text)
    branch = cfg.get("usage_logs_branch", "ue-usage-logs")
    rel = "usage-logs/%s/%s_%s.json" % (rec["member_alias"], rec["date"], rec["asset_id"])
    print("目标位置：%s 分支的 %s" % (branch, rel))

    if a.out:
        with open(a.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
        print("已另存：" + a.out)

    if a.push:
        push_record(rec, cfg.get("repo_root", ""), cfg.get("usage_logs_remote", "origin"),
                    branch, a.replace)
    else:
        print("dry-run：没有写入远端。确认无误后加 --push 推送。")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except RuntimeError as e:
        print("错误：" + str(e), file=sys.stderr)
        sys.exit(2)
    except OSError as e:
        print("错误：" + str(e), file=sys.stderr)
        sys.exit(2)
