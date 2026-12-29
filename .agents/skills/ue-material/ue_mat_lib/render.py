"""Validate an authored three-camera export, then run Unreal's Movie Render Queue."""
import json
import os
import re
import struct
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from .config import pick
from .ledger import ASSET_HELP
from .local import atomic_json, local_path


SIZES = {"9x16": (1080, 1920), "16x9": (1920, 1080), "1x1": (1080, 1080)}
MANIFEST = "ue_mat_cameras.json"


def add_arguments(parser):
    parser.add_argument("--project-dir", required=True, help="本机定稿工程目录或 .uproject")
    parser.add_argument("--manifest", help="相机与序列清单，默认工程根目录下的 " + MANIFEST)
    parser.add_argument("--ue-editor", help="UE 编辑器路径，默认读 ue_editor_path")
    parser.add_argument("--output-root", "--out-dir", help="本机归档根目录，默认读 output_root")
    parser.add_argument("--size", action="append", default=[], help="覆盖单个分辨率，例如 9x16=720x1280，可重复")
    parser.add_argument("--dry-run", action="store_true", help="只校验项目文件、相机清单和尺寸，打印计划，不启动 UE")
    parser.add_argument("--from-pool", action="store_true", help="按正式号池里已分配给该内部编号的正式编号，给出 KOA 正式文件名")
    parser.add_argument("--asset-id", help=ASSET_HELP + "，配合 --from-pool 使用")
    parser.add_argument("--variant", help="投放变体标记，配合 --from-pool 使用")
    parser.add_argument("--language", help="配合 --from-pool 使用，默认按编号末尾语言筛选，无后缀时列出全部语言")
    parser.add_argument("--ledger", help="续作时与取号使用同一本机台账，默认读 ledger_path")
    parser.add_argument("--pool", help="本机正式号池 JSON，配合 --from-pool 使用")


def _sizes(values):
    sizes = dict(SIZES)
    seen = set()
    for option in values:
        match = re.fullmatch(r"(9x16|16x9|1x1)=([1-9][0-9]{0,4})x([1-9][0-9]{0,4})", option)
        if not match:
            raise ValueError("无效 --size，示例 9x16=720x1280")
        aspect, w, h = match.groups()
        if aspect in seen:
            raise ValueError("--size 画幅重复 " + aspect)
        seen.add(aspect)
        width, height = int(w), int(h)
        if width * sizes[aspect][1] != height * sizes[aspect][0]:
            raise ValueError("分辨率比例与画幅不一致 " + option)
        sizes[aspect] = (width, height)
    return sizes


def _unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("清单重复项 " + key)
        obj[key] = value
    return obj


def _project(args, cfg):
    path = local_path(args.project_dir, cfg)
    if path.is_dir():
        projects = list(path.glob("*.uproject"))
        if len(projects) != 1:
            raise ValueError("工程目录需有唯一 .uproject，或用 --project-dir 指向具体文件")
        path = local_path(projects[0], cfg)
    if path.suffix.lower() != ".uproject" or not path.is_file():
        raise ValueError("定稿工程文件不存在 " + str(path))
    descriptor = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(descriptor, dict) or not isinstance(descriptor.get("FileVersion"), int):
        raise ValueError("无效 .uproject，缺少 FileVersion")
    manifest = local_path(args.manifest or path.parent / MANIFEST, cfg)
    if not manifest.is_file():
        raise ValueError("缺少相机清单 " + str(manifest) + "，无法核验 70_CAM 下的 CAM_9x16、CAM_16x9、CAM_1x1")
    data = json.loads(manifest.read_text(encoding="utf-8-sig"), object_pairs_hook=_unique)
    if not isinstance(data, dict) or not isinstance(data.get("cameras"), dict):
        raise ValueError("相机清单需要 cameras 对象，格式见 RENDER.md")
    cameras = data["cameras"]
    missing = ["70_CAM/CAM_" + a for a in SIZES if "70_CAM/CAM_" + a not in cameras]
    if missing:
        raise ValueError("清单缺少相机 " + "、".join(missing))

    def asset(name, ext):
        if not isinstance(name, str) or not re.fullmatch(r"/Game/(?:[\w-]+/)*[\w-]+", name):
            raise ValueError("需要 /Game/ 开头的 UE 包名 " + str(name))
        file = local_path(path.parent / "Content" / (name[6:] + ext), cfg)
        if not file.is_file() or not file.stat().st_size:
            raise ValueError("缺少或为空的工程资产 " + str(file))
        return name

    level = asset(data.get("map"), ".umap")
    sequences = {a: asset(cameras["70_CAM/CAM_" + a], ".uasset") for a in SIZES}
    if len({v.casefold() for v in sequences.values()}) != len(SIZES):
        raise ValueError("每个画幅应指定独立的已绑定相机的 Level Sequence")
    return path, level, sequences


def _verify_frames(plan, count):
    if not isinstance(count, int) or count <= 0:
        raise ValueError("UE 回执缺少有效帧数")
    for job in plan["jobs"]:
        frames = list(Path(job["directory"]).glob("*.png"))
        if len(frames) != count:
            raise ValueError("%s 应有 %d 帧，实际 %d" % (job["camera"], count, len(frames)))
        for file in frames:
            with file.open("rb") as image:
                header = image.read(24)
            if (len(header) != 24 or header[:8] != b"\x89PNG\r\n\x1a\n"
                    or header[12:16] != b"IHDR" or struct.unpack(">II", header[16:]) != job["size"]):
                raise ValueError("PNG 文件头或画幅不符合计划 " + str(file))


def _pool_names(args, cfg):
    from . import pool
    if not args.asset_id:
        raise ValueError("--from-pool 需要 --asset-id")
    if args.ledger:
        cfg = dict(cfg, ledger_path=args.ledger)
    path, hits = pool.assigned_for(cfg, args.asset_id, args.variant, args.language, args.pool)
    if not hits:
        raise ValueError("正式号池 %s 里没有分配给 %s 的正式编号，请先运行 ue-mat pool assign" % (path, args.asset_id))
    return hits


def _print_official(hits):
    for e in hits:
        print("正式编号 %s（%s，变体 %s，语言 %s）归档文件夹 %s/" % (
            e["material_id"], e.get("asset_id"), e.get("variant") or "-", e.get("language") or "-", e["material_id"]))
        for ratio, name in (e.get("files") or {}).items():
            print("  %s  %s" % (ratio, name))


def run(args, cfg):
    sizes = _sizes(args.size)
    official = _pool_names(args, cfg) if getattr(args, "from_pool", False) else None
    if official is None and any(getattr(args, k, None) for k in ("asset_id", "pool", "ledger")):
        raise ValueError("--asset-id、--pool 和 --ledger 需要配合 --from-pool 使用")
    project, level, sequences = _project(args, cfg)
    output = pick(args.output_root, cfg, "output_root")
    if not output:
        raise ValueError("请传 --output-root 或配置 output_root")
    root = local_path(output, cfg)
    if root.exists() and not root.is_dir():
        raise ValueError("输出位置不是目录 " + str(root))
    archive = local_path(root / project.stem / "render_sizes" / datetime.now().strftime("%Y%m%d_%H%M%S_%f"), cfg)
    if any(c in str(archive) for c in "{}"):
        raise ValueError("输出路径不可包含 MRQ 格式占位符")
    editor = pick(args.ue_editor, cfg, "ue_editor_path")
    if editor:
        editor = local_path(editor, cfg)
        if not editor.is_file():
            raise ValueError("找不到 UE 编辑器 " + str(editor))
    elif not args.dry_run:
        raise ValueError("请传 --ue-editor 或配置 ue_editor_path")
    else:
        editor = "UnrealEditor-Cmd"
        print("未指定 UE 编辑器，以下只预览命令，未检查可执行文件。")
    plan = {"project": str(project), "map": level, "jobs": []}
    for aspect, size in sizes.items():
        camera = "70_CAM/CAM_" + aspect
        folder = archive / aspect
        plan["jobs"].append(dict(camera=camera, sequence=sequences[aspect], directory=str(folder), size=size))
        print("%s  %s  %dx%d  -> %s" % (camera, sequences[aspect], *size, folder))

    script = Path(__file__).with_name("ue_render_mrq.py").resolve(strict=True)
    plan_path = archive / "plan.json"
    cmd = [str(editor), str(project), level, "-unattended", "-nop4", "-nosplash", "-RenderOffscreen",
           "-EnablePlugins=PythonScriptPlugin,MovieRenderPipeline,SequencerScripting"]
    # Unreal looks for the opening quote immediately after '=', including when the path has spaces.
    line = subprocess.list2cmdline(cmd) + ' -ExecutePythonScript="' + script.as_posix() + '"'
    print("UE_MAT_RENDER_PLAN=" + str(plan_path))
    print(line, flush=True)
    if args.dry_run:
        print("dry-run 只核对清单名称、文件和分辨率。未启动 UE，未验证实际关卡绑定，未写入输出。")
        if official:
            _print_official(official)
        return 0

    archive.mkdir(parents=True, exist_ok=False)
    atomic_json(plan_path, plan)
    command = line if os.name == "nt" else cmd + ["-ExecutePythonScript=" + script.as_posix()]
    result = subprocess.run(command, env=dict(os.environ, UE_MAT_RENDER_PLAN=str(plan_path)), cwd=archive)
    receipt = archive / "mrq_result.json"
    try:
        if not receipt.is_file():
            raise ValueError("UE 没有生成 MRQ 回执，退出码 %d" % result.returncode)
        data = json.loads(receipt.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or data.get("success") is not True or result.returncode:
            raise ValueError("UE 渲染失败，退出码 %d，回执 %s" % (result.returncode, data))
        _verify_frames(plan, data.get("frames"))
    except (OSError, ValueError) as exc:
        print("错误：" + str(exc), file=sys.stderr)
        return 1
    print("三画幅原生 PNG 序列已归档 " + str(archive))
    if official:
        _print_official(official)
    return 0
