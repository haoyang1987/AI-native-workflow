#!/usr/bin/env python3
"""ue-mat：UE 素材生产流程统一命令行（P1）。

同事仍然只对 Codex 说白话；Codex 按 ue-material skill 决定下一步，遇到固定步骤时调用 ue-mat。
仅使用 Python 3 标准库。所有本机和内网路径从 local.config.json 读取。
"""
import argparse
from contextlib import redirect_stdout
import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from ue_mat_lib import VERSION, config as C, doctor, qc, record  # noqa: E402
from ue_mat_lib import asset_status, assets, storage, ledger, pool, render, rules, video_size, deliver, review  # noqa: E402
from ue_mat_lib.local import local_path  # noqa: E402

VENDOR = HERE / "vendor"

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(errors="replace")
    except (AttributeError, ValueError):
        pass


def err(msg, code=2):
    print("错误：" + msg, file=sys.stderr)
    return code


def add_config_arg(p):
    p.add_argument("--config", default=argparse.SUPPRESS, help="本机配置 local.config.json 路径（也可用环境变量 UE_MAT_CONFIG）")


def get_cfg(a):
    return C.load_config(getattr(a, "config", None))



# ---------------------------------------------------------------- 首次配置本机临时解压目录
TEMP_SETUP_EXIT = 5
TEMP_PROMPT = ("本机临时解压工程目录还没有配置。请选择本机剩余空间大的本地盘上的目录"
               "（例如剩余空间大的本地盘；不要选 NAS 或网络盘）：")


def _write_temp_dir(value, cfg, cfg_path, explicit_config, dry_run=False):
    ok, why = C.validate_temp_dir(value, cfg)
    if not ok:
        print("临时解压目录不可用：" + why)
        return False
    target = cfg_path or C.default_config_target(explicit_config)
    if dry_run:
        print("dry-run：临时解压目录校验通过（%s），正式执行时会写入 %s 的 local_temp_project_dir。" % (why, target))
        return True
    try:
        C.save_config_value(target, "local_temp_project_dir", str(value).strip().strip('"'))
    except (OSError, ValueError) as e:
        print("写入配置失败：%s（%s）" % (target, e))
        return False
    print("已把本机临时解压目录写入 %s：%s（%s）" % (target, str(value).strip().strip('"'), why))
    return True


def ensure_temp_dir(a, cfg, cfg_path, cfg_err, dry_run=False, force_prompt_context=False):
    """确保 local_temp_project_dir 已配置。

    返回 (状态码, cfg, cfg_path)。状态码 0 表示已配置或已写好；TEMP_SETUP_EXIT 表示需要先配置但没拿到有效路径；2 表示给的路径不合格。
    """
    given = getattr(a, "temp_dir", None)
    current = cfg.get("local_temp_project_dir")
    configured = not C.is_placeholder(current)
    if given:
        if configured and os.path.normcase(os.path.abspath(os.path.expanduser(str(current)))) == \
                os.path.normcase(os.path.abspath(os.path.expanduser(str(given).strip().strip('"')))):
            print("本机临时解压目录已配置，继续复用：" + str(current))
            return 0, cfg, cfg_path
        if not _write_temp_dir(given, cfg, cfg_path, getattr(a, "config", None), dry_run):
            return 2, cfg, cfg_path
        if not dry_run:
            cfg, cfg_path, _, _ = C.load_config(getattr(a, "config", None))
        return 0, cfg, cfg_path
    if configured:
        ok, why = C.validate_temp_dir(current, cfg)
        if ok:
            return 0, cfg, cfg_path
        print("已配置的本机临时解压目录不可用：" + why)
    if cfg_err:
        print("配置提示：" + cfg_err)
    interactive = sys.stdin is not None and sys.stdin.isatty() and not getattr(a, "non_interactive", False)
    if interactive and not dry_run:
        for _ in range(3):
            try:
                answer = input(TEMP_PROMPT + " ").strip()
            except EOFError:
                break
            if not answer:
                continue
            if _write_temp_dir(answer, cfg, cfg_path, getattr(a, "config", None)):
                cfg, cfg_path, _, _ = C.load_config(getattr(a, "config", None))
                return 0, cfg, cfg_path
        print("没有配置本机临时解压目录。")
        return TEMP_SETUP_EXIT, cfg, cfg_path
    target = cfg_path or C.default_config_target(getattr(a, "config", None))
    print("需要先配置本机临时解压工程目录 local_temp_project_dir（当前未配置或仍是占位符）。")
    print("请先问制作人：临时解压放在本机哪个剩余空间大的本地盘目录？不要选 NAS 或网络盘。")
    print("拿到路径后重新执行，并加上 --temp-dir <本机目录>。ue-mat 会校验它是本机盘，并写入 " + str(target) + "，以后直接复用。")
    if dry_run:
        print("dry-run：未写入配置。")
    return TEMP_SETUP_EXIT, cfg, cfg_path


# ---------------------------------------------------------------- install / update
def find_installer(explicit):
    if explicit:
        p = Path(explicit).expanduser()
        return p if p.is_file() else None
    cands = [HERE / "install_or_update.ps1",
             VENDOR / "install_or_update.ps1",
             Path.home() / ".agents" / "skills" / "ue-material" / "install_or_update.ps1"]
    for p in cands:
        if p.is_file():
            return p
    return None


def cmd_install(a, mode):
    script = find_installer(a.installer)
    if script is None:
        return err("找不到 install_or_update.ps1。可用 --installer 指定。")
    cfg, cfg_path, _, cfg_err = get_cfg(a)
    ps = a.powershell or shutil.which("powershell") or shutil.which("pwsh") or "powershell"
    cmd = [ps, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script)]
    if not a.source_dir and not a.ref:
        if a.repo_url:
            return err("请指定团队包对应的 --ref 或 --source-dir")
        a.source_dir = HERE
    if a.source_dir:
        cmd += ["-SourceDir", str(Path(a.source_dir).expanduser().resolve())]
    else:
        if a.repo_url:
            cmd += ["-RepoUrl", a.repo_url]
        if a.ref:
            cmd += ["-Ref", a.ref]
    dest = a.dest_root or C.pick(None, cfg, "skill_install_dir")
    if dest:
        cmd += ["-DestRoot", str(Path(dest).expanduser())]
    label = "安装" if mode == "install" else "更新"
    print("ue-mat %s：%s ue-material skill（调用 %s）" % (mode, label, script.name))
    rc, cfg, cfg_path = ensure_temp_dir(a, cfg, cfg_path, cfg_err, dry_run=a.dry_run)
    if rc == 2:
        return rc
    if rc and not a.dry_run:
        return rc
    if rc and a.dry_run:
        print("dry-run：首次配置未完成，正式%s前需要先配置本机临时解压目录。" % label)
    if cfg_path:
        print("配置：" + str(cfg_path) + "（安装脚本会保留已有 local.config.json，不会覆盖）")
    elif cfg_err:
        print("配置提示：" + cfg_err)
    print("命令：" + subprocess.list2cmdline(cmd))
    if a.dry_run:
        print("dry-run：只拼装命令，没有执行。")
        return 0
    if not (shutil.which(ps) or Path(ps).exists()):
        return err("没有找到 PowerShell（%s），无法执行安装脚本。可先用 --dry-run 查看命令。" % ps)
    if not a.source_dir and not shutil.which("git"):
        return err("没有找到 git，无法从仓库下载。可用 --source-dir 指定本地团队包。")
    p = subprocess.run(cmd)
    if p.returncode != 0:
        return err("%s失败，安装脚本退出码 %d" % (label, p.returncode), p.returncode or 1)
    print("%s完成。" % label)
    return 0


# ---------------------------------------------------------------- doctor
def cmd_doctor(a):
    cfg, cfg_path, cfg_source, cfg_err = get_cfg(a)
    if getattr(a, "temp_dir", None) or C.is_placeholder(cfg.get("local_temp_project_dir")):
        with redirect_stdout(sys.stderr if a.json else sys.stdout):
            rc, cfg, cfg_path = ensure_temp_dir(a, cfg, cfg_path, cfg_err)
        if rc == 2:
            return rc
        if rc == 0:
            cfg, cfg_path, cfg_source, cfg_err = get_cfg(a)
    overrides = {k: v for k, v in {
        "nas_readonly_source": a.nas_readonly_source,
        "nas_writable_index_root": a.nas_writable_index_root,
    }.items() if v}
    rows = doctor.run(cfg, cfg_path, cfg_source, cfg_err, overrides)
    text, n_fail, n_warn = doctor.format_rows(rows)
    if a.json:
        print(json.dumps({"items": [dict(status=s, item=i, detail=d) for s, i, d in rows],
                          "fail": n_fail, "warn": n_warn}, ensure_ascii=False, indent=2))
    else:
        print(text)
    return 1 if n_fail else 0


# ---------------------------------------------------------------- log
def cmd_log(a, mode):
    script = HERE / "sync_usage_log.py"
    if not script.is_file():
        script = VENDOR / "sync_usage_log.py"
    if not script.is_file():
        return err("找不到 sync_usage_log.py（应和 ue_mat.py 在同一目录，或在 vendor/ 下）")
    cfg, cfg_path, _, cfg_err = get_cfg(a)
    if cfg_err:
        return err(cfg_err)
    cmd = [sys.executable, str(script)]
    if cfg_path:
        cmd += ["--config", str(cfg_path)]
    if a.input:
        cmd += ["--input", a.input]
    if a.out:
        cmd += ["--out", a.out]
    if mode == "weekly-summary":
        cmd.append("--weekly-summary")
        if a.week:
            cmd += ["--week", a.week]
        if a.feedback:
            cmd += ["--feedback", a.feedback]
        return subprocess.run(cmd).returncode
    if a.ledger:
        cmd += ["--ledger", a.ledger]
    if mode == "sync":
        cmd += ["--route", a.route]
    for k in a.fields or []:
        if k != "--":
            cmd.append(k)
    if mode == "check":
        cmd.append("--check")
    elif a.dry_run:
        cmd.append("--dry-run")
    else:
        cmd.append("--push")
        if a.replace:
            cmd.append("--replace")
    if mode == "check":
        print("ue-mat log check：只做字段校验和脱敏扫描，指定 --out 才另存本地，不推送。")
    elif a.dry_run:
        print("ue-mat log sync --dry-run：校验并预览，不推送。")
    else:
        print("ue-mat log sync：校验通过后推送到使用记录分支。推送前应先让制作人看过脱敏预览。")
    if a.show_command:
        print("命令：" + subprocess.list2cmdline(cmd[:2]) + "（省略路径和记录字段）")
    sys.stdout.flush()
    p = subprocess.run(cmd)
    return p.returncode


# ---------------------------------------------------------------- qc
def cmd_qc(a):
    if a.questions:
        qc.qc_rules.set_questions_file(a.questions)
    try:
        d, loaded = qc.load_inputs(run_dir=a.run_dir, normalized=a.input, frames=a.frames, events=a.events,
                                   spec=a.spec, assets=a.assets, name=a.name)
        result, md, written = qc.run_check(d, loaded, out_json=a.out_json, out_md=a.out_md, report_dir=a.report_dir,
                                           final_videos=getattr(a, "final_video", None))
    except (qc.QcInputError, ValueError, OSError) as e:
        return err(str(e))
    print(md)
    for w in written:
        print("已写出：" + w)
    if result["verdict"] == "PASS":
        return 0
    return 1 if result["verdict"] == "FAIL" else 3


# ---------------------------------------------------------------- record
def cmd_record(a):
    cfg, cfg_path, _, cfg_err = get_cfg(a)
    if cfg_err:
        return err(cfg_err)
    if a.ledger:
        cfg = dict(cfg, ledger_path=a.ledger)
    try:
        rounds = record.parse_rounds(a.round, a.rounds_manifest)
        md, evidence, board = record.build(
            a.asset_id, rounds, spec_card=a.spec_card, qc_reports=a.qc_report, ai_reviews=a.ai_review,
            artifacts=a.artifacts_dir, material_id=a.material_id, project=a.project, notes=a.notes, cfg=cfg)
    except (record.RecordError, ValueError, OSError) as e:
        return err(str(e))
    out_dir = a.out_dir
    if not out_dir:
        root = C.pick(None, cfg, "output_root")
        if root:
            out_dir = str(Path(root) / a.asset_id / "制作档案")
    if not out_dir:
        print(md)
        return err("没有指定输出目录：请加 --out-dir，或在 local.config.json 填写 output_root。档案内容已打印在上方，未落盘。")
    od = Path(out_dir).expanduser()
    od.mkdir(parents=True, exist_ok=True)
    md_path = od / (a.asset_id + "_制作档案.md")
    ev_path = od / (a.asset_id + "_证据.json")
    md_path.write_text(md, encoding="utf-8")
    ev_path.write_text(json.dumps(evidence, ensure_ascii=False, indent=2, default=str) + "\n", encoding="utf-8")
    print("%s 制作档案已生成：%s" % (a.asset_id, " · ".join("%s %s" % (k, v) for k, v in board.items())))
    print("已写出：" + str(md_path))
    print("已写出：" + str(ev_path))
    return 0


# ---------------------------------------------------------------- P1
def p1_temp(a, cfg, cfg_path, cfg_err):
    value = a.temp_dir or C.pick(None, cfg, "local_temp_project_dir")
    ask = not value and not a.dry_run and not a.non_interactive and sys.stdin and sys.stdin.isatty()
    for _ in range(3 if ask else 1):
        if ask:
            try:
                value = input(TEMP_PROMPT + " ").strip()
            except EOFError:
                break
            if not value:
                continue
        if not value:
            break
        try:
            base = local_path(value, cfg)
            ok, reason = C.validate_temp_dir(value, cfg)
            if not ok:
                raise ValueError(reason)
            if a.action == "pull" and a.source:
                local_path(base, dict(cfg, nas_readonly_source=a.source))
            if a.action == "pull" and (a.temp_dir or ask) and not a.dry_run:
                target = local_path(cfg_path or C.default_config_target(a.config), cfg)
                if a.source:
                    local_path(target, dict(cfg, nas_readonly_source=a.source))
                if str(base) != cfg.get("local_temp_project_dir"):
                    C.save_config_value(target, "local_temp_project_dir", str(base))
                    print("已写入本机临时解压目录：" + str(base))
            return base
        except ValueError as exc:
            if not ask:
                raise
            print(exc)
    if cfg_err:
        print("配置提示：" + cfg_err)
    print("请先问制作人：临时解压放在本机哪个本地盘目录？拿到路径后传 --temp-dir，不能选 NAS 或网络盘。")
    return None


def cmd_p1(a):
    cfg, cfg_path, _, cfg_err = get_cfg(a)
    try:
        if cfg_err and (cfg_path or a.action not in ("pull", "clean")):
            raise ValueError(cfg_err)
        if a.command == "record":
            return ledger.run(a, cfg)
        if a.command == "deliver":
            return deliver.run(a, cfg)
        if a.command == "pool":
            return pool.run(a, cfg)
        if a.command == "render":
            return render.run(a, cfg)
        if a.action == "status":
            return asset_status.run(a, cfg)
        if a.action == "index":
            return assets.refresh(a, cfg)
        if a.action == "list":
            return assets.query(a, cfg)
        base = p1_temp(a, cfg, cfg_path, cfg_err)
        if base is None:
            return TEMP_SETUP_EXIT
        return (storage.pull if a.action == "pull" else storage.clean)(a, cfg, base)
    except (ValueError, OSError, KeyError, zipfile.BadZipFile, RuntimeError, subprocess.SubprocessError) as exc:
        return err(str(exc))


def p1_options(p):
    p.add_argument("--config", default=argparse.SUPPRESS, help="本机配置 local.config.json 路径")
    p.add_argument("--non-interactive", action="store_true", default=argparse.SUPPRESS)
    p.set_defaults(func=cmd_p1)


def build_parser():
    ap = argparse.ArgumentParser(prog="ue-mat", description="UE 素材生产流程统一命令行（P1）。路径从 local.config.json 读取。")
    ap.add_argument("--version", action="version", version="ue-mat " + VERSION)
    add_config_arg(ap)
    ap.set_defaults(config=None)
    ap.add_argument("--temp-dir", help="本机临时解压工程目录。首次运行未配置时由 Codex 询问制作人后传入；校验为本机盘后写入 local.config.json")
    ap.add_argument("--non-interactive", action="store_true", help="不在终端里提问，未配置时直接提示并用退出码 5 返回")
    sub = ap.add_subparsers(dest="command", metavar="<命令>")

    for mode, text in (("install", "安装 ue-material skill（封装 install_or_update.ps1）"),
                       ("update", "更新 ue-material skill（封装 install_or_update.ps1，保留本机配置）")):
        p = sub.add_parser(mode, help=text, description=text)
        add_config_arg(p)
        p.add_argument("--dry-run", action="store_true", help="只拼装并打印命令，不执行")
        p.add_argument("--source-dir", help="本地团队包目录（对应安装脚本 -SourceDir）")
        p.add_argument("--dest-root", help="skill 安装根目录（对应 -DestRoot，默认用户目录下 .agents/skills）")
        p.add_argument("--repo-url", help="仓库地址（对应 -RepoUrl，默认安装脚本内置值）")
        p.add_argument("--ref", help="团队包指定的发布引用，默认使用本地包")
        p.add_argument("--installer", help="install_or_update.ps1 路径，优先用同目录脚本，兼容 vendor 副本")
        p.add_argument("--powershell", help="PowerShell 可执行文件，默认 powershell 或 pwsh")
        p.add_argument("--temp-dir", default=argparse.SUPPRESS, help="本机临时解压工程目录，校验为本机盘后写入 local.config.json")
        p.add_argument("--non-interactive", action="store_true", default=argparse.SUPPRESS, help="不在终端里提问")
        p.set_defaults(func=lambda a, m=mode: cmd_install(a, m))

    p = sub.add_parser("doctor", help="环境体检", description="逐项检查团队包版本、知识包、Python、配置、NAS 只读源、缩略图映射和共享状态表、本机临时解压目录和外部工具。有 FAIL 时退出码 1。")
    add_config_arg(p)
    p.add_argument("--nas-readonly-source", help="覆盖配置里的 nas_readonly_source")
    p.add_argument("--nas-writable-index-root", help="缩略图映射和共享状态表目录，不存资产")
    p.add_argument("--temp-dir", "--local-temp-project-dir", dest="temp_dir", default=argparse.SUPPRESS,
                   help="本机临时解压工程目录；未配置时校验为本机盘后写入 local.config.json")
    p.add_argument("--non-interactive", action="store_true", default=argparse.SUPPRESS, help="不在终端里提问")
    p.add_argument("--json", action="store_true", help="以 JSON 输出")
    p.set_defaults(func=cmd_doctor)

    rules.add_parser(sub)
    lg = sub.add_parser("log", help="使用记录脱敏检查与同步", description="收口 sync_usage_log.py。")
    lsub = lg.add_subparsers(dest="action", required=True)
    p = lsub.add_parser("weekly-summary", help="按规则编号汇总一周使用记录与本地问题反馈")
    p.add_argument("--input", required=True, help="usage-logs 目录或单份使用记录 JSON")
    p.add_argument("--week", help="ISO 周，例如 2026-W53，默认本周")
    p.add_argument("--feedback", help="本地反馈导出 CSV 或 JSON 数组，含创建时间、问题、步骤、严重度")
    p.add_argument("--out", help="本地 Markdown 简报，默认仅打印")
    p.set_defaults(func=lambda a: cmd_log(a, "weekly-summary"))
    for mode, text in (("check", "只做字段校验和脱敏扫描，不推送"),
                       ("sync", "校验通过后推送到使用记录分支；加 --dry-run 只预览")):
        p = lsub.add_parser(mode, help=text, description=text)
        add_config_arg(p)
        p.add_argument("--ledger", help="核对已登记旧编号的本机台账，默认读 ledger_path")
        p.add_argument("--input", help="记录草稿（JSON 或 Markdown/文本）")
        p.add_argument("--out", help="把整理后的记录另存到本地文件")
        if mode == "sync":
            p.add_argument("--dry-run", action="store_true", help="只校验和预览，不推送")
            p.add_argument("--route", choices=("auto", "direct", "fork"), default="auto",
                           help="默认先直推，无写权限时转为 Fork 提 PR；可单独指定路径")
            p.add_argument("--replace", action="store_true", help="远端已有同名记录时允许覆盖")
        p.add_argument("--show-command", action="store_true", help="显示调用的脚本，隐藏记录内容")
        p.add_argument("fields", nargs=argparse.REMAINDER, help="透传给 sync_usage_log.py 的字段参数，如 --outcome pass")
        p.set_defaults(func=lambda a, m=mode: cmd_log(a, m))

    q = sub.add_parser("qc", help="自动检查", description="逐帧、事件、规格、资产清单自动检查。")
    qsub = q.add_subparsers(dest="action", metavar="<check>", required=True)
    p = qsub.add_parser("check", help="运行自动检查", description=(
        "读取统一导出的逐帧、事件、规格和资产清单，按问题清单的脚本检查项判定。"
        "退出码：0 全部通过；1 有不通过项；3 无不通过但有数据不足（不放行）；2 输入错误。"))
    p.add_argument("--run-dir", help="导出目录，自动查找 frames/events/spec/assets（或中文文件名）")
    p.add_argument("--export-dir", dest="run_dir", help="同 --run-dir")
    p.add_argument("--input", help="已规范化的单个 JSON（含 frames、spec、assets 等）")
    p.add_argument("--frames", help="逐帧文件（JSON 或 CSV）")
    p.add_argument("--events", help="事件文件（JSON）")
    p.add_argument("--spec", help="规格文件（JSON）")
    p.add_argument("--assets", help="资产清单文件（JSON）")
    p.add_argument("--final-video", action="append", default=[], help="最终三尺寸成片，可重复；每个文件须 ≤ 100,000,000 字节，也可写在 spec.final_videos")
    p.add_argument("--name", help="报告里的轮次名称，默认取目录名")
    p.add_argument("--questions", help="外部问题清单 Markdown，默认用内置清单")
    p.add_argument("--out-json", help="JSON 报告输出路径")
    p.add_argument("--out-md", help="Markdown 报告输出路径")
    p.add_argument("--report-dir", help="报告目录，写出 qc_report.json 和 qc_report.md")
    p.set_defaults(func=cmd_qc)
    p = qsub.add_parser("size", help="检查最终三尺寸成片大小", description=(
        "逐个检查最终三尺寸成片，每个文件须不超过 100,000,000 字节。取正式编号前即可运行。"
        "退出码：0 全部通过；1 有超限或读不到的文件；2 输入错误。"))
    p.add_argument("videos", nargs="+", metavar="VIDEO", help="最终成片文件")
    p.set_defaults(func=video_size.standalone)


    r = sub.add_parser("record", help="制作档案与台账", description="制作档案（P0）与台账回填（P1）。")
    rsub = r.add_subparsers(dest="action", metavar="<build|ledger>", required=True)
    p = rsub.add_parser("build", help="生成制作档案", description="按轮次目录生成标准制作档案和证据文件。")
    add_config_arg(p)
    p.add_argument("--ledger", help="续作时与取号使用同一本机台账，默认读 ledger_path")
    p.add_argument("--asset-id", required=True, help=ledger.ASSET_HELP)
    p.add_argument("--round", action="append", help="轮次，格式 阶段=目录，可重复，按先后顺序")
    p.add_argument("--rounds-manifest", help="轮次清单 JSON：[{\"stage\": ..., \"dir\": ...}]")
    p.add_argument("--spec-card", help="规格卡文件")
    p.add_argument("--qc-report", action="append", help="自动检查报告（qc check 的 JSON 或 Markdown），可重复")
    p.add_argument("--ai-review", action="append", help="AI 看片结果文件，可重复")
    p.add_argument("--artifacts-dir", action="append", help="产物目录，可重复")
    p.add_argument("--material-id", help="预留，等正式叫号 skill 自动回填，不手工填写")
    p.add_argument("--project", help="项目，如 K2")
    p.add_argument("--notes", help="备注")
    p.add_argument("--out-dir", help="输出目录；默认 配置 output_root/<素材编号>/制作档案")
    p.set_defaults(func=cmd_record)

    p = rsub.add_parser("ledger", help="登记内部编号，预留正式号")
    p1_options(p)
    ledger.add_arguments(p)

    s = sub.add_parser("asset", help="NAS 资产只读索引、共享核验状态与本机临时副本")
    ssub = s.add_subparsers(dest="action", required=True)
    status = ssub.add_parser("status", help="查询或更新套件共享核验状态")
    p1_options(status)
    asset_status.add_arguments(status)
    for act, text in (("index", "建立或刷新本机索引"), ("list", "按编号、类型和线索查询"),
                      ("pull", "复制单个包到本机并解压登记"), ("clean", "按登记清理未改动的本机副本")):
        p = ssub.add_parser(act, help=text, description=text)
        p1_options(p)
        if act in ("pull", "clean"):
            p.add_argument("--temp-dir", default=argparse.SUPPRESS, help="本机临时解压根目录")
        assets.add_arguments(p, act)

    pl = sub.add_parser("pool", help="正式号池：导入、查看、取号命名、释放和作废")
    plsub = pl.add_subparsers(dest="action", required=True)
    for act, text in (("import", "批量导入制作人在叫号系统申领的正式编号"),
                      ("list", "查看号池：可用、已分配、已作废"),
                      ("status", "同 list"),
                      ("assign", "取号并按 KOA 规则命名三尺寸成片，回填台账和使用记录"),
                      ("release", "释放已分配但未使用的正式编号，回到可用"),
                      ("void", "作废不再使用的正式编号，保留历史")):
        p = plsub.add_parser(act, help=text, description=text)
        p1_options(p)
        pool.add_arguments(p, act)

    rd = sub.add_parser("render", help="定稿工程三尺寸原生导出")
    rdsub = rd.add_subparsers(dest="action", required=True)
    p = rdsub.add_parser("sizes", help="校验 70_CAM，使用三台相机分别原生重渲")
    p1_options(p)
    render.add_arguments(p)

    deliver.add_parser(sub, p1_options)
    review.add_parser(sub)

    def walk(parser):
        for act in parser._actions:
            if isinstance(act, argparse._SubParsersAction):
                for sp in act.choices.values():
                    if not any("--non-interactive" in x.option_strings for x in sp._actions):
                        sp.add_argument("--non-interactive", action="store_true", default=argparse.SUPPRESS,
                                        help="不在终端里提问")
                    walk(sp)
    walk(ap)
    return ap


def main(argv=None):
    ap = build_parser()
    a = ap.parse_args(argv)
    if not getattr(a, "command", None):
        ap.print_help()
        return 0
    if not hasattr(a, "func"):
        ap.print_help()
        return 2
    return a.func(a)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
