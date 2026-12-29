"""ue-mat doctor：环境体检。逐项输出 PASS / OK / WARN / FAIL。"""
import re
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

from . import VERSION, config as C, rules

OK, WARN, FAIL = "OK", "WARN", "FAIL"


def _is_network_path(p):
    s = str(p)
    if s.startswith("\\\\") or s.startswith("//"):
        return True
    if os.name == "nt" and len(s) >= 2 and s[1] == ":":
        try:
            import ctypes
            drive = s[:2] + "\\"
            # DRIVE_REMOTE = 4
            return ctypes.windll.kernel32.GetDriveTypeW(drive) == 4
        except Exception:
            return False
    return False


def _free_gb(p):
    try:
        probe = Path(p)
        while not probe.exists() and probe.parent != probe:
            probe = probe.parent
        return shutil.disk_usage(str(probe)).free / (1024 ** 3)
    except OSError:
        return None


def _tool_version(cmd, args):
    exe = shutil.which(cmd)
    if not exe:
        return None, None
    try:
        p = subprocess.run([exe] + args, capture_output=True, text=True, timeout=20, encoding="utf-8", errors="replace")
        line = ((p.stdout or "") + (p.stderr or "")).strip().splitlines()
        return exe, (line[0].strip() if line else "")
    except (OSError, subprocess.SubprocessError):
        return exe, ""


def version_check(path):
    """比对实际安装的 skill 展示行与 CLI 版本，忽略旧配置残留版本。"""
    try:
        doc = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError):
        doc = ""
    found = re.findall(r"^skill 版本：`([^`\n]+)`[ \t]*$", doc, re.M)
    ok = found == [VERSION]
    detail = "skill %s / CLI %s" % (found[0] if len(found) == 1 else "缺失或重复", VERSION)
    if not ok:
        detail += "，请按团队包重新更新整个 ue-material 目录，再运行 doctor"
    return ("PASS" if ok else FAIL, "skill 与 CLI 版本一致性", detail)


def knowledge_check(cfg):
    """实际解析两张规则表，并读取同一版本的项目快照和制作说明。"""
    item = "知识包可读"
    try:
        folder = rules.knowledge_dir(cfg)
        titles = rules.catalog(cfg, folder)
        for prefix in ("CP-", "UE-"):
            if not any(key.startswith(prefix) for key in titles):
                raise ValueError("缺少 " + prefix + " 规则")
        for name in ("K1.md", "K2.md", "K3.md"):
            path = folder / "project-snapshots" / name
            if not path.read_text(encoding="utf-8-sig").strip():
                raise ValueError("项目快照为空：" + str(path))
        for name in ("ue.md", "ue-spec-card.md", "ue-ai-review.md"):
            path = folder.parent / "workflow" / "lines" / name
            if not path.read_text(encoding="utf-8-sig").strip():
                raise ValueError("UE 说明为空：" + str(path))
    except (OSError, ValueError) as exc:
        return FAIL, item, "%s。请重新安装完整团队包" % exc
    return "PASS", item, "%s，2 张规则表共 %d 条规则，3 份项目快照，3 份 UE 说明" % (folder, len(titles))


def pool_rows(cfg, add):
    """正式号池：路径须为本机路径；已有号池文件须能读取且结构正确。未建号池不算问题。"""
    from . import ledger, pool
    from .local import local_path
    try:
        path = pool.pool_path(None, cfg)
    except (ValueError, OSError) as exc:
        add(WARN, "正式号池", "路径不可用：%s" % exc)
        return
    if not path.exists():
        add(OK, "正式号池", "尚未建立，导入正式编号时会创建：" + str(path))
        return
    try:
        data = pool.load(path)
    except (ValueError, OSError) as exc:
        add(FAIL, "正式号池", "无法读取：%s" % exc)
        return
    c = pool.counts(data)
    add(OK, "正式号池", "%s：可用 %d，已分配 %d，已作废 %d" % (path, c["available"], c["assigned"], c["void"]))
    try:
        led = ledger.ledger_path(None, cfg)
        if led.exists():
            ledger.load(led)
    except (ValueError, OSError) as exc:
        add(WARN, "本机台账", "无法读取：%s" % exc)


def run(cfg, cfg_path, cfg_source, cfg_err, overrides=None):
    overrides = overrides or {}
    rows = [version_check(C.HERE / "SKILL.md"), knowledge_check(cfg)]

    def add(status, item, detail):
        rows.append((status, item, detail))

    v = sys.version_info
    add(OK if v >= (3, 9) else FAIL, "Python 版本", "%d.%d.%d（需要 3.9 及以上）" % (v.major, v.minor, v.micro))
    add(OK, "操作系统", "%s %s" % (platform.system(), platform.release()))

    if cfg_err:
        add(FAIL, "配置文件", cfg_err)
    elif cfg_path is None:
        add(FAIL, "配置文件", "没有找到 local.config.json。可用 --config 或环境变量 UE_MAT_CONFIG 指定，或从 config.example.json 复制后填写。")
    else:
        add(OK, "配置文件", "%s（来自%s）" % (cfg_path, cfg_source))

    if cfg_path is not None and not cfg_err:
        for key, (label, required) in C.KNOWN_KEYS.items():
            if key in ("usage_logs_branch", "usage_logs_remote"):
                continue
            val = overrides.get(key) or cfg.get(key)
            if key not in cfg and not overrides.get(key):
                add(FAIL if required else WARN, "配置项 " + key, "缺少（%s）" % label)
            elif C.is_placeholder(val):
                add(FAIL if required else WARN, "配置项 " + key, "还是占位符，未填写（%s）" % label)
            else:
                add(OK, "配置项 " + key, "已填写（%s）" % label)

    def path_check(key, label, mode):
        val = overrides.get(key) or C.pick(None, cfg, key)
        if not val:
            add(FAIL, label, "未配置 " + key)
            return None
        p = Path(val).expanduser()
        if not p.exists():
            add(FAIL, label, "路径不可达：" + str(p))
            return p
        if mode == "read":
            readable = os.access(str(p), os.R_OK)
            add(OK if readable else FAIL, label, ("可读：" if readable else "存在但不可读：") + str(p))
        else:
            add(OK, label, "可达：" + str(p))
        return p

    ro = path_check("nas_readonly_source", "NAS 只读资产源", "read")
    if ro is not None and ro.is_dir():
        try:
            n = sum(1 for _ in ro.iterdir())
            add(OK, "NAS 只读资产源目录项", "%d 项（只读检查，未写入）" % n)
        except OSError as e:
            add(FAIL, "NAS 只读资产源目录项", "无法列出：" + str(e))

    wr = overrides.get("nas_writable_index_root") or C.pick(None, cfg, "nas_writable_index_root")
    if not wr:
        add(FAIL, "缩略图映射和共享状态表", "未配置 nas_writable_index_root")
    else:
        p = Path(wr).expanduser()
        if ro and (p.resolve() == ro.resolve() or ro.resolve() in p.resolve().parents):
            add(FAIL, "缩略图映射和共享状态表", "共享目录不能位于只读资产源内")
        elif p.is_dir():
            add(OK, "缩略图映射和共享状态表", "可达：" + str(p))
        elif p.parent.exists():
            add(WARN, "缩略图映射和共享状态表", "目录尚不存在，上级目录可达：" + str(p))
        else:
            add(FAIL, "缩略图映射和共享状态表", "路径不可达：" + str(p))

    tmp = overrides.get("local_temp_project_dir") or C.pick(None, cfg, "local_temp_project_dir")
    if not tmp:
        add(FAIL, "本机临时解压目录", "未配置 local_temp_project_dir。请填本机剩余空间大的本地盘目录，不要填 NAS。")
    else:
        p = Path(tmp).expanduser()
        if _is_network_path(p) or (ro is not None and _under(p, ro)) or (wr and _under(p, Path(wr))):
            add(FAIL, "本机临时解压目录", "指向网络盘或 NAS，禁止往 NAS 解压：" + str(p))
        elif p.exists() and p.is_dir():
            writable = os.access(str(p), os.W_OK)
            free = _free_gb(p)
            msg = "%s，剩余 %.1f GB" % (p, free) if free is not None else str(p)
            if not writable:
                add(FAIL, "本机临时解压目录", "不可写：" + msg)
            elif free is not None and free < 60:
                add(WARN, "本机临时解压目录", "可写，但剩余空间偏小（单个工程包可能超过 50 GB）：" + msg)
            else:
                add(OK, "本机临时解压目录", "可写：" + msg)
        elif p.parent.exists():
            free = _free_gb(p)
            add(WARN, "本机临时解压目录", "目录尚不存在，上级目录可达，使用前需创建：%s%s" % (
                p, "，剩余 %.1f GB" % free if free is not None else ""))
        else:
            add(FAIL, "本机临时解压目录", "路径不可达：" + str(p))

    ue = C.pick(None, cfg, "ue_editor_path")
    if not ue:
        add(WARN, "UE 编辑器", "未配置 ue_editor_path")
    else:
        add(OK if Path(ue).expanduser().exists() else WARN, "UE 编辑器", str(ue) + ("" if Path(ue).expanduser().exists() else "（路径不存在）"))

    exe, ver = _tool_version("git", ["--version"])
    add(OK if exe else FAIL, "git", ver if exe else "未找到 git（更新 skill、同步使用记录需要）")

    seven = None
    for name in ("7z", "7za", "7zz"):
        exe, ver = _tool_version(name, [])
        if exe:
            seven = (exe, ver)
            break
    add(OK if seven else WARN, "7z", (seven[0] + " " + seven[1]).strip() if seven else "未找到 7z（P1 解压 KOA 工程包需要）")

    rar = None
    for name in ("WinRAR", "winrar", "Rar", "rar", "unrar", "UnRAR"):
        exe, ver = _tool_version(name, [])
        if exe:
            rar = exe
            break
    if not rar and os.name == "nt":
        for root in ("ProgramFiles", "ProgramFiles(x86)"):
            if not os.environ.get(root):
                continue
            for name in ("WinRAR.exe", "Rar.exe"):
                cand = Path(os.environ[root]) / "WinRAR" / name
                if cand.is_file():
                    rar = str(cand)
                    break
            if rar:
                break
    add(OK if rar else WARN, "WinRAR", rar if rar else "未找到 WinRAR / rar / unrar（P1 解压 rar 工程包时需要）")

    pool_rows(cfg, add)

    ps = shutil.which("powershell") or shutil.which("pwsh")
    add(OK if ps else WARN, "PowerShell", ps if ps else "未找到 PowerShell（Windows 上安装和更新 skill 需要）")

    return rows


def _under(child, parent):
    try:
        c = os.path.normcase(os.path.abspath(str(child)))
        p = os.path.normcase(os.path.abspath(str(parent)))
        return c == p or c.startswith(p.rstrip("\\/") + os.sep)
    except (OSError, ValueError):
        return False


def format_rows(rows):
    width = max(len(r[1]) for r in rows) if rows else 0
    lines = ["[%s] %s：%s" % (s, item.ljust(width), detail) for s, item, detail in rows]
    n_fail = sum(1 for r in rows if r[0] == FAIL)
    n_warn = sum(1 for r in rows if r[0] == WARN)
    lines.append("")
    lines.append("体检结果：PASS/OK %d，WARN %d，FAIL %d" % (len(rows) - n_fail - n_warn, n_warn, n_fail))
    return "\n".join(lines), n_fail, n_warn
