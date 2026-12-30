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
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

if Path(__file__).resolve().parent.name == "vendor":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ue_mat_lib import VERSION, rules
from ue_mat_lib.ledger import MATERIAL, base_id, working_id
from ue_mat_lib.usage_weekly import weekly_summary
from ue_mat_lib.adoption import validate_adoptions

V1_FIELDS = [
    "member_alias", "date", "project", "asset_id", "stage_reached", "assets_used",
    "rounds", "duration_minutes", "qc_summary", "outcome", "blockers",
    "lesson_learned", "skill_version",
]
LIST_FIELDS = ("referenced_rule_ids", "confirmation_nodes", "qc_rule_ids", "ai_rule_ids")
V2_FIELDS = ["material_id", "tested_hypothesis", *LIST_FIELDS]
OPTIONAL_V2_FIELDS = ["material_ids"]
FIELDS = V1_FIELDS + ["schema_version"] + V2_FIELDS
REASONS = {"构图", "节奏", "资产", "动作", "特效", "声音", "其他"}
UPSTREAM = "haoyang1987/AI-native-workflow"
BRANCH = "ue-usage-logs"
PROJECTS = {"K1", "K2", "K3"}
OUTCOMES = {"pass", "rework", "dropped"}
STAGES = {"spec_card", "asset", "schematic", "layout", "final", "audio", "sizes", "delivered"}
SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MONEY_UNIT = r"(?:[¥￥$]|美元|人民币|usd|cny|rmb|元)"
MONEY_GAP = r"[\s:：=＝;；,，、。()（）【】]*"
MONEY_LABEL = re.compile(r"(?i)(?:[¥￥$]|美元|人民币|(?<![a-z])(?:usd|cny|rmb)(?![a-z])"
                         r"|(?:^|[_（(])元(?:$|[_）)])|金额|单价|花费)")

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
    ("金额", re.compile(MONEY_UNIT + MONEY_GAP + r"[-+＋−]?\s*[.．]?\d"
                      + r"|\d[\d,.]*\s*[万亿]?" + MONEY_GAP + MONEY_UNIT, re.I)),
    ("内部路径或分享标识", re.compile(r"(?i)(?:/(?:Users|home|Volumes)/|//[^/\s]+/|webhook|app[_-]?token|"
                               r"(?:app|tbl)[A-Za-z0-9]{14,})")),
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
        if not m or m.group(1) not in FIELDS + ["review_adoptions"]:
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
    out = _normalize(data, cfg)
    if data.get("review_adoptions") is not None:
        value = data["review_adoptions"]
        if isinstance(value, str):
            try:
                value = json.loads(value)
            except ValueError:
                pass
        out["review_adoptions"] = value
    return out


def _normalize(data, cfg):
    rec = {}
    for k in FIELDS:
        if k in data and data[k] not in (None, ""):
            rec[k] = data[k]
    if "material_ids" in data:
        rec["material_ids"] = data["material_ids"]
    rec.setdefault("member_alias", cfg.get("member_alias", ""))
    rec.setdefault("date", datetime.date.today().isoformat())
    rec.setdefault("skill_version", VERSION)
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
    # 旧记录缺少版本和 v2 字段时保持原形，不能将历史记录升级成虚构的制作过程。
    if not any(k in data for k in V2_FIELDS):
        if "schema_version" not in data or str(data["schema_version"]) == "1":
            return {k: rec.get(k) for k in V1_FIELDS + (["schema_version"] if "schema_version" in data else [])}
    version = data.get("schema_version", 2)
    rec["schema_version"] = 2 if str(version) == "2" else version
    rec.setdefault("material_id", "")
    if rec.get("material_id") is None:
        rec["material_id"] = ""
    for key in LIST_FIELDS:
        if isinstance(rec.get(key), str):
            try:
                rec[key] = json.loads(rec[key])
            except ValueError:
                pass  # validate_v2 会指出具体字段
    out = {k: rec.get(k) for k in FIELDS}
    # 同一内部编号有多个投放变体时，pool assign 把其余正式编号记在 material_ids。
    if "material_ids" in rec:
        out["material_ids"] = rec["material_ids"]
    return out


def string_list(value):
    return isinstance(value, list) and all(isinstance(x, str) and x.strip() for x in value)


def validate_asset_id(rec, cfg, *, historical=False):
    value = rec.get("asset_id")
    try:
        identifier = base_id(value, allow_legacy=True) if historical else working_id(value, cfg)[0]
    except (ValueError, OSError) as e:
        return [str(e)]
    if identifier.partition("-")[0] != rec.get("project"):
        return ["asset_id 的项目前缀须与 project 一致"]
    return []


def validate_v2(rec, cfg=None, *, historical=False):
    errs = []
    if rec.get("schema_version") != 2:
        errs.append("含确认节点或规则字段时 schema_version 必须为 2")
    mid = rec.get("material_id")
    if mid not in ("", None) and not MATERIAL.fullmatch(str(mid)):
        errs.append("material_id 留空，或填正式号池回填的正式编号（例如 19351A01），不手工编造")
    if "material_ids" in rec:
        ids = rec["material_ids"]
        if not isinstance(ids, list) or not all(isinstance(i, str) and MATERIAL.fullmatch(i) for i in ids):
            errs.append("material_ids 必须是正式编号数组，例如 19351A01")
        elif mid and mid not in ids:
            errs.append("material_ids 应包含 material_id")
    errs.extend(validate_asset_id(rec, cfg, historical=historical))
    if not isinstance(rec.get("tested_hypothesis"), str) or not rec["tested_hypothesis"].strip():
        errs.append("tested_hypothesis 须填写本次验证的假设")
    for key in ("referenced_rule_ids", "qc_rule_ids", "ai_rule_ids"):
        ids = rec.get(key)
        if not string_list(ids) or any(not re.fullmatch(r"(?:CP|UE)-[0-9]{2,}", i) for i in ids):
            errs.append(key + " 必须是规则编号数组，例如 CP-02、UE-16，没有时填 []")
    nodes = rec.get("confirmation_nodes")
    if not isinstance(nodes, list) or not nodes:
        return errs + ["confirmation_nodes 至少填写一个实际确认节点"]
    for index, node in enumerate(nodes):
        label = "confirmation_nodes[%d]." % index
        if not isinstance(node, dict) or set(node) != {
            "stage", "ai_suggestions", "selected_suggestions", "actual_changes", "reason_category"
        }:
            errs.append(label + "请按模板填写且只保留规定字段")
            continue
        if not isinstance(node["stage"], str) or node["stage"] not in STAGES:
            errs.append(label + "stage 须为 " + " / ".join(sorted(STAGES)))
        if not isinstance(node["reason_category"], str) or node["reason_category"] not in REASONS:
            errs.append(label + "reason_category 须为 " + " / ".join(sorted(REASONS)))
        choices, selected = node["ai_suggestions"], node["selected_suggestions"]
        if not string_list(choices) or not string_list(selected) or not set(selected).issubset(choices):
            errs.append(label + "selected_suggestions 必须从 ai_suggestions 字符串数组中勾选")
        changes = node["actual_changes"]
        if not isinstance(changes, list) or any(
            not isinstance(c, dict) or set(c) != {"param", "old_value", "new_value"}
            or not isinstance(c["param"], str) or not c["param"].strip()
            for c in changes
        ):
            errs.append(label + "actual_changes 必须为含 param、old_value、new_value 的数组")
    return errs


def validate(rec, cfg=None, *, historical=False):
    errs = []
    for k in ("member_alias", "asset_id"):
        v = rec.get(k) or ""
        if not SAFE_NAME.match(v) or "<" in v:
            errs.append("%s 缺失或含不允许的字符（只允许字母、数字、点、下划线、连字符）" % k)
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
    minutes = rec.get("duration_minutes")
    if minutes is not None and (not isinstance(minutes, (int, float)) or not math.isfinite(minutes)):
        errs.append("duration_minutes 必须是有限数字")
    if any(k in rec for k in V2_FIELDS) or str(rec.get("schema_version", 1)) != "1":
        errs.extend(validate_v2(rec, cfg, historical=historical))
        # 只核对本次新提交。历史周报不依赖当前版本的知识包。
        if not errs and cfg is not None:
            try:
                catalog = rules.catalog(cfg)
            except FileNotFoundError:
                pass  # 兼容单独安装、没有知识包的团队包
            else:
                for key in ("referenced_rule_ids", "qc_rule_ids", "ai_rule_ids"):
                    if any(i not in catalog for i in rec[key]):
                        errs.append(key + " 含当前知识包未收录的编号，请先用 ue-mat rule show 核对")
    if "review_adoptions" in rec:
        adoption_errors = validate_adoptions(rec["review_adoptions"])
        errs.extend(adoption_errors)
        if rec.get("schema_version") != 2:
            errs.append("review_adoptions 只能写入 schema_version 为 2 的使用记录")
        if not adoption_errors and cfg is not None and rec["review_adoptions"]:
            try:
                catalog = rules.catalog(cfg)
            except FileNotFoundError:
                pass
            else:
                if any(e["rule_id"] not in catalog for e in rec["review_adoptions"]):
                    errs.append("review_adoptions 含当前知识包未收录的编号，请先用 ue-mat rule show 核对")
    try:
        json.dumps(rec, allow_nan=False)
    except ValueError:
        errs.append("记录内有无效数值")
    return errs


def split_amount(obj):
    """识别单位和金额分列的参数改动、字典项，避免只扫独立字符串漏判。"""
    pairs = list(obj.items())
    if isinstance(obj.get("param"), str):
        pairs.extend((obj["param"], obj.get(k)) for k in ("old_value", "new_value"))
    return any(MONEY_LABEL.search(k) and re.search(r"\d", str(v)) for k, v in pairs)


def walk_strings(obj, path=""):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        if split_amount(obj):
            yield path, None
        for k, v in obj.items():
            yield from walk_strings(v, path + "." + str(k) if path else str(k))
            if isinstance(k, str):
                yield path + ".<key>", k
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_strings(v, "%s[%d]" % (path, i))


def desensitize_check(rec):
    hits = []
    for path, s in walk_strings(rec):
        if s is None:
            hits.append((path.split(".")[0], "分列金额"))
            continue
        # 中英文紧挨时也要识别域名、链接与凭据的英文边界。
        ascii_text = None if s.isascii() else s.encode("ascii", "replace").decode()
        for name, rx in SENSITIVE_RULES:
            if rx.search(s) or (ascii_text and rx.search(ascii_text)):
                hits.append((path.split(".")[0], name))
                break
    return hits


def check_draft(data, cfg, historical=False):
    # 原值先扫一遍，避免资产路径、金额等被文本解析器拆成若干看似安全的字段。
    hits = desensitize_check({k: data[k] for k in FIELDS + ["review_adoptions"] if k in data})
    rec = normalize(data, cfg)
    hits.extend(desensitize_check(rec))
    return rec, validate(rec, None if historical else cfg, historical=historical), list(dict.fromkeys(hits))


def git(args, cwd=None, check=True):
    p = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and p.returncode != 0:
        raise RuntimeError("git %s 失败，请检查本地仓库、远端连接与权限" % args[0])
    return p


def manual_steps(commit, head):
    print("手动回退（将 LOGIN 替换为自己的 GitHub 用户名）")
    print("1. 在 https://github.com/%s/fork 创建或打开自己的 Fork。" % UPSTREAM)
    print("2. 在本机工作流仓库目录执行以下命令，推送本次已校验的记录提交。")
    print("git push https://github.com/LOGIN/AI-native-workflow.git %s:refs/heads/%s" % (commit, head))
    print("3. 打开下方地址，核对只改一份记录，向 %s 提 PR，不合并。" % BRANCH)
    print("https://github.com/%s/compare/%s...LOGIN:%s?expand=1" % (UPSTREAM, BRANCH, head))


def fork_pr(wt):
    commit = git(["rev-parse", "HEAD"], cwd=wt).stdout.strip()
    head = "ue-log-" + commit[:12]

    def gh(*args):
        result = subprocess.run(["gh", *args], cwd=wt, capture_output=True, text=True,
                                encoding="utf-8", errors="replace")
        if result.returncode:
            raise RuntimeError("gh %s 失败" % args[0])
        return result.stdout.strip()

    try:
        if not shutil.which("gh"):
            raise RuntimeError("未找到 gh")
        login = gh("api", "user", "--jq", ".login")
        if not re.fullmatch(r"[A-Za-z0-9-]+", login):
            raise RuntimeError("无法确认 Fork 所属账号")
        gh("repo", "fork", UPSTREAM, "--clone=false", "--remote=false")
        url = "https://github.com/%s/AI-native-workflow.git" % login
        git(["push", url, "HEAD:refs/heads/" + head], cwd=wt)
        pr = gh("pr", "create", "--repo", UPSTREAM, "--base", BRANCH, "--head", login + ":" + head,
                "--title", "同步 UE 使用记录 " + head, "--body", "仅提交本次已脱敏的使用记录。")
        print("已提交使用记录 PR：" + pr)
    except (RuntimeError, OSError) as exc:
        manual_steps(commit, head)
        raise RuntimeError("无法自动提 PR，请检查 gh 登录、Fork 与推送状态后按提示继续。") from exc


def fetch_logs(repo, remote):
    # 仅克隆了 main 的工作流仓库也需要能取到使用记录分支。
    target = "refs/remotes/%s/%s" % (remote, BRANCH)
    git(["fetch", remote, "refs/heads/%s:%s" % (BRANCH, target)], cwd=repo)
    return target


def publish(wt, remote, route):
    if route == "fork":
        return fork_pr(wt)
    for attempt in range(2):
        p = git(["push", remote, "HEAD:refs/heads/" + BRANCH], cwd=wt, check=False)
        if p.returncode == 0:
            print("已直接推送到 " + BRANCH)
            return
        reason = (p.stderr + p.stdout).lower()
        if route == "auto" and re.search(
            r"permission to .+ denied|write access .+not granted|permission denied \(publickey\)|"
            r"returned error: 403|gh006|protected branch|must be made through a pull request", reason
        ):
            print("直接写入受限，改为向使用记录分支提交 Fork PR。")
            return fork_pr(wt)
        if attempt or not re.search(r"non-fast-forward|fetch first", reason):
            raise RuntimeError("直推失败，请检查连接、认证或远端冲突，未自动转 Fork。")
        git(["rebase", fetch_logs(wt, remote)], cwd=wt)


def push_record(rec, repo_root, remote, branch, replace=False, route="auto"):
    if not repo_root or not os.path.isdir(repo_root):
        die("repo_root 不存在，请检查 local.config.json")
    if branch != BRANCH or not SAFE_NAME.fullmatch(remote):
        die("请配置正确的 usage_logs_remote 和 ue-usage-logs 分支")
    for flag in ([], ["--push"]):
        urls = git(["remote", "get-url", "--all", *flag, remote], cwd=repo_root).stdout.strip()
        if not re.fullmatch(r"(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)"
                            + re.escape(UPSTREAM) + r"(?:\.git)?/?", urls, re.I):
            die("usage_logs_remote 必须唯一指向 " + UPSTREAM + " 上游仓库")
    target_ref = fetch_logs(repo_root, remote)
    tmp = tempfile.mkdtemp(prefix="ue_usage_log_")
    wt = os.path.join(tmp, "wt")
    rel = "usage-logs/%s/%s_%s.json" % (rec["member_alias"], rec["date"], rec["asset_id"])
    try:
        git(["worktree", "add", "--detach", wt, target_ref], cwd=repo_root)
        target = os.path.join(wt, *rel.split("/"))
        if Path(target).resolve() != Path(wt).resolve() / rel:
            die("记录文件或目录含重定向，拒绝写入")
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
        publish(wt, remote, route)
        return rel
    finally:
        git(["worktree", "remove", "--force", wt], cwd=repo_root, check=False)
        shutil.rmtree(tmp, ignore_errors=True)


def checked_logs(path):
    root = Path(path)
    paths = sorted(root.rglob("*.json")) if root.is_dir() else [root]
    for i, p in enumerate(paths, 1):
        data = load_json(p)
        if not isinstance(data, dict) or not data.get("date"):
            raise ValueError("第 %d 份记录缺少 date 或格式不正确" % i)
        rec, errs, hits = check_draft(data, {}, historical=True)
        if errs or hits:
            raise ValueError("第 %d 份记录未通过校验，请用 log check 复核" % i)
        yield rec


def main(argv=None):
    ap = argparse.ArgumentParser(description="整理并同步 UE 素材使用记录")
    ap.add_argument("--config", help="local.config.json 路径")
    ap.add_argument("--ledger", help="核对已登记旧编号的本机台账，默认读 ledger_path")
    ap.add_argument("--input", help="记录草稿（JSON 或 Markdown/文本）")
    ap.add_argument("--out", help="把整理后的记录另存到这个本地文件")
    ap.add_argument("--week", help="ISO 周，例如 2026-W53，默认本周")
    ap.add_argument("--feedback", help="本地问题反馈表 CSV 或 JSON")
    ap.add_argument("--route", choices=("auto", "direct", "fork"), default="auto")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--weekly-summary", action="store_true", help="只汇总本地使用记录")
    mode.add_argument("--check", action="store_true", help="只校验，不预览同步路径")
    mode.add_argument("--dry-run", action="store_true", help="预览同步路径，不推送（默认）")
    mode.add_argument("--push", action="store_true", help="通过检查后推送到使用记录分支")
    ap.add_argument("--replace", action="store_true", help="远端已有同名记录时允许覆盖")
    for k in FIELDS:
        ap.add_argument("--" + k.replace("_", "-"), dest=k)
    a = ap.parse_args(argv)

    if a.weekly_summary:
        if not a.input:
            die("周报须指定 --input usage-logs 目录或单份记录")
        if a.out and (Path(a.out).suffix.lower() == ".json" or
                      any(v and Path(v).resolve() == Path(a.out).resolve() for v in (a.input, a.feedback))):
            die("周报请另存 Markdown，不能覆盖原始记录或反馈")
        report = weekly_summary(checked_logs(a.input), a.week, a.feedback)
        if a.out:
            Path(a.out).write_text(report, encoding="utf-8")
        print(report, end="")
        return 0

    cfg = {}
    if a.config:
        if not os.path.isfile(a.config):
            die("找不到配置文件：" + a.config)
        cfg = load_json(a.config)
        if not isinstance(cfg, dict):
            die("配置文件顶层必须为对象")
    if a.ledger:
        cfg["ledger_path"] = a.ledger
    data = read_draft(a.input) if a.input else {}
    for k in FIELDS:
        v = getattr(a, k)
        if v is not None:
            data[k] = v
    if not data:
        die("没有输入：请提供 --input 或命令行字段")

    rec, errs, hits = check_draft(data, cfg)
    # 旧 v1 仍可本地校验和汇总，不能借旧格式绕过新提交的编号检查。
    if not a.check and str(rec.get("schema_version", 1)) == "1":
        errs.extend(validate_asset_id(rec, cfg))

    if errs or hits:
        print("未通过检查，不会写入或推送。")
        for e in errs:
            print("  字段问题：" + e)
        for path, name in hits:
            print("  脱敏拦截：字段 %s 含%s，请删掉后再跑" % (path, name))
        return 1

    text = json.dumps(rec, ensure_ascii=False, indent=2)
    print("脱敏检查通过。整理后的记录：")
    print(text)
    branch = cfg.get("usage_logs_branch", BRANCH)
    if branch != BRANCH:
        die("同步仅允许写入 " + BRANCH)
    rel = "usage-logs/%s/%s_%s.json" % (rec["member_alias"], rec["date"], rec["asset_id"])
    print("目标位置：%s 分支的 %s" % (branch, rel))

    if a.out:
        with open(a.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
        print("已另存：" + a.out)

    if a.push:
        push_record(rec, cfg.get("repo_root", ""), cfg.get("usage_logs_remote", "origin"),
                    branch, a.replace, a.route)
    elif not a.check:
        print("dry-run：未联网、未推送。")
        if a.route != "fork":
            print("路径 A：直接推送 %s 的 %s 分支。" % (UPSTREAM, BRANCH))
        if a.route != "direct":
            print("路径 B%s：gh repo fork → git push 到个人分支 → gh pr create --repo %s --base %s" %
                  ("（无写权限时）" if a.route == "auto" else "", UPSTREAM, BRANCH))
            if not shutil.which("gh"):
                print("未找到 gh。正式执行时会提供可用提交号与手动 Fork、推送和 PR 步骤。")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (RuntimeError, OSError, ValueError) as e:
        print("错误：" + str(e), file=sys.stderr)
        sys.exit(2)
