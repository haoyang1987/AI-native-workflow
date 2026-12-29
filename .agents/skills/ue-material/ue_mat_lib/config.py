"""本机配置读取。

查找顺序：
  1. 命令行 --config
  2. 环境变量 UE_MAT_CONFIG
  3. 当前目录 local.config.json
  4. ue-mat 安装目录 local.config.json
  5. 用户目录 .agents/skills/ue-material/local.config.json（团队 skill 的本机配置）

命令行参数可以覆盖配置里的单个路径。配置文件不入库。
"""
import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent

# 配置键 -> 说明。required 表示 doctor 里缺失算 FAIL，否则算 WARN。
KNOWN_KEYS = {
    "member_alias": ("制作人代号", False),
    "ue_editor_path": ("本机 UE 编辑器可执行文件", False),
    "asset_library_root": ("本机 UE 资产库根目录", False),
    "nas_readonly_source": ("NAS 只读资产源（KOA 工程压缩包）", True),
    "nas_writable_index_root": ("NAS 可写资产库和日志区", True),
    "local_temp_project_dir": ("本机临时解压工程目录（按本机剩余空间大的本地盘填写，不放 NAS）", True),
    "output_root": ("成片输出目录", False),
    "repo_root": ("工作流仓库本机克隆目录", False),
    "usage_logs_branch": ("使用记录分支", False),
    "usage_logs_remote": ("使用记录远端名", False),
    "skill_install_dir": ("ue-material skill 安装目录", False),
    "skill_version": ("skill 版本", False),
}

DEFAULTS = {
    "usage_logs_branch": "ue-usage-logs",
    "usage_logs_remote": "origin",
}


def is_placeholder(value):
    if value is None:
        return True
    s = str(value).strip()
    return (not s) or s.startswith("<") or "<" in s and ">" in s


def candidates(explicit=None):
    out = []
    if explicit:
        out.append(("命令行 --config", Path(explicit).expanduser()))
    env = os.environ.get("UE_MAT_CONFIG")
    if env:
        out.append(("环境变量 UE_MAT_CONFIG", Path(env).expanduser()))
    out.append(("当前目录", Path.cwd() / "local.config.json"))
    out.append(("ue-mat 安装目录", HERE / "local.config.json"))
    out.append(("团队 skill 目录", Path.home() / ".agents" / "skills" / "ue-material" / "local.config.json"))
    return out


def find_config(explicit=None):
    """返回 (路径或 None, 来源说明, 错误说明或 None)。显式指定但不存在时报错。"""
    for label, path in candidates(explicit):
        if path.is_file():
            return path, label, None
        if label in ("命令行 --config", "环境变量 UE_MAT_CONFIG"):
            return None, label, "%s 指定的配置文件不存在：%s" % (label, path)
    return None, None, None


def load_config(explicit=None):
    path, source, err = find_config(explicit)
    cfg = dict(DEFAULTS)
    if err:
        return cfg, path, source, err
    if path is None:
        return cfg, None, None, None
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        return cfg, path, source, "配置文件无法解析：%s（%s）" % (path, e)
    if not isinstance(data, dict):
        return cfg, path, source, "配置文件顶层必须是 JSON 对象：" + str(path)
    cfg.update(data)
    return cfg, path, source, None


def pick(cli_value, cfg, key):
    """命令行覆盖 > 配置。占位符视为未配置。"""
    if cli_value not in (None, ""):
        return str(cli_value)
    v = cfg.get(key)
    if is_placeholder(v):
        return None
    return str(v)


# ---------------------------------------------------------------- 本机临时解压目录
NETWORK_FS = {"cifs", "smb", "smb2", "smb3", "nfs", "nfs4", "smbfs", "afs", "ncpfs", "9p", "fuse.sshfs", "davfs"}


def _linux_mount_fstype(path):
    """返回 path 所在挂载点的文件系统类型（仅 Linux）。"""
    try:
        target = os.path.realpath(str(path))
        best = None
        with open("/proc/mounts", "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                parts = line.split()
                if len(parts) < 3:
                    continue
                mp = parts[1].replace("\\040", " ")
                if target == mp or target.startswith(mp.rstrip("/") + "/") or mp == "/":
                    if best is None or len(mp) > len(best[0]):
                        best = (mp, parts[2])
        return best[1] if best else None
    except OSError:
        return None


def is_network_path(path, cfg=None):
    """判断路径是否在 NAS / 网络盘上。返回 (是否网络路径, 原因)。"""
    s = str(path).strip().strip('"')
    norm = s.replace("/", "\\")
    if norm.startswith("\\\\"):
        return True, "是 UNC 网络路径"
    if os.name == "nt" and len(s) >= 2 and s[1] == ":":
        try:
            import ctypes
            if ctypes.windll.kernel32.GetDriveTypeW(s[:2] + "\\") == 4:  # DRIVE_REMOTE
                return True, "盘符映射的是网络盘"
        except Exception:
            pass
    elif os.name != "nt":
        fstype = _linux_mount_fstype(s)
        if fstype and (fstype in NETWORK_FS or fstype.startswith("fuse.smb")):
            return True, "位于网络文件系统 " + fstype
    if cfg:
        target = os.path.normcase(os.path.abspath(os.path.expanduser(s)))
        for key in ("nas_readonly_source", "nas_writable_index_root"):
            root = cfg.get(key)
            if is_placeholder(root):
                continue
            r = os.path.normcase(os.path.abspath(os.path.expanduser(str(root))))
            if target == r or target.startswith(r.rstrip("\\/") + os.sep):
                return True, "位于 NAS 配置目录 " + key + " 之下"
    return False, ""


def validate_temp_dir(path, cfg=None):
    """校验本机临时解压目录。返回 (是否通过, 说明)。目录可以尚不存在，但上级目录要可达。"""
    if is_placeholder(path):
        return False, "路径为空或仍是占位符"
    s = str(path).strip().strip('"')
    net, why = is_network_path(s, cfg)
    if net:
        return False, "不能用 NAS 或网络盘做临时解压目录（%s）：%s。请选本机剩余空间大的本地盘。" % (why, s)
    p = Path(s).expanduser()
    if not p.is_absolute():
        return False, "请填绝对路径：" + s
    if p.exists():
        if not p.is_dir():
            return False, "路径已存在但不是目录：" + str(p)
        if not os.access(str(p), os.W_OK):
            return False, "目录不可写：" + str(p)
        return True, "本机目录可写：" + str(p)
    probe = p.parent
    while not probe.exists() and probe.parent != probe:
        probe = probe.parent
    if not probe.exists() or not probe.is_dir():
        return False, "路径不可达（盘符或上级目录不存在）：" + str(p)
    net, why = is_network_path(probe, cfg)
    if net:
        return False, "上级目录在 NAS 或网络盘上（%s）：%s" % (why, probe)
    if not os.access(str(probe), os.W_OK):
        return False, "上级目录不可写：" + str(probe)
    return True, "目录尚不存在，上级目录可写，使用时会创建：" + str(p)


def default_config_target(explicit=None):
    """没有现成配置文件时，local.config.json 应该写到哪里。"""
    if explicit:
        return Path(explicit).expanduser()
    env = os.environ.get("UE_MAT_CONFIG")
    if env:
        return Path(env).expanduser()
    skill = Path.home() / ".agents" / "skills" / "ue-material"
    if skill.is_dir():
        return skill / "local.config.json"
    return HERE / "local.config.json"


def save_config_value(path, key, value):
    """只改一个键，保留其他内容和顺序。先写临时文件再替换。"""
    path = Path(path)
    data = {}
    if path.is_file():
        with open(path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            raise ValueError("配置文件顶层必须是 JSON 对象：" + str(path))
    elif (HERE / "config.example.json").is_file():
        with open(HERE / "config.example.json", "r", encoding="utf-8-sig") as f:
            data = json.load(f)
    data[key] = value
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(str(tmp), str(path))
    return path
