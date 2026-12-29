#!/usr/bin/env python3
"""Prepare RG2 delivery records; never run Blender or the official validator.

Usage: python qa/finalize_rg2.py prepare
       python qa/finalize_rg2.py confirm --official-pass
Only prepare writes after-hash records, a frame manifest, STATUS and candidate EXIT.
Confirm changes only STATUS's conclusion and its corresponding EXIT checksum.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import re
import struct
import sys
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_ROOT = Path(r"C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2")
SESSION = "01a1cf51-0841-7c50-abeb-b5a3fdee5c88"
WORK = ROOT / "work/K2_007A01_rerender_rg2.blend"
EXIT = ROOT / "EXIT_RG2.json"
STATUS = ROOT / "STATUS.md"
PENDING = "已完成 RG2 交付与自检，待官方验收器核验。"
START = 481
END = 780
FRAME_SET = set(range(START, END + 1))
WORK_START_SHA = "c7c796e05353c1f546da7c7b0acf9af71e917a8b01950e4e92f5620e2aa001d0"
MOTHER_A = "9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297"
MOTHER_M = "17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399"


class PreparationError(RuntimeError):
    pass


def require(condition, message):
    if not condition:
        raise PreparationError(message)


def norm(path):
    return os.path.normcase(os.path.abspath(os.fspath(path)))


def now():
    return datetime.now().astimezone().isoformat()


def iso_ns(value):
    """Keep Windows' seventh fractional digit instead of truncating to microseconds."""
    match = re.fullmatch(r"(.+T\d{2}:\d{2}:\d{2})(?:\.(\d+))?(Z|[+-]\d{2}:\d{2})", value)
    require(match is not None, f"无法解析时间：{value!r}")
    whole, fraction, zone = match.groups()
    second = datetime.fromisoformat(whole + ("+00:00" if zone == "Z" else zone))
    return int(second.timestamp()) * 1_000_000_000 + int((fraction or "").ljust(9, "0")[:9])


def ns_iso(value):
    seconds, nanos = divmod(value, 1_000_000_000)
    whole = datetime.fromtimestamp(seconds, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
    # Windows file timestamps have 100 ns precision, matching the before snapshot.
    digits = f"{nanos:09d}"
    return whole + "." + (digits[:7] if nanos % 100 == 0 else digits) + "Z"


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_json(path):
    with Path(path).open("r", encoding="utf-8-sig") as stream:
        return json.load(stream)


def local_path(value):
    path = Path(value)
    if not path.is_absolute():
        path = ROOT / path
    path = path.resolve()
    require(path.is_relative_to(ROOT), f"交付证据不得指向 W 之外：{path}")
    return path


def fresh(path, start_ns):
    path = local_path(path)
    require(path.is_file(), f"缺少交付文件：{path}")
    require(path.stat().st_size > 0, f"交付文件为空：{path}")
    require(path.stat().st_mtime_ns > start_ns, f"交付文件早于会话：{path}")
    return path


def session_of(data, label, required=True):
    require(not required or "session" in data, f"{label} 缺少 session")
    if "session" in data:
        require(data["session"] == SESSION, f"{label} session 不属于本轮")


def write_json_once(path, data):
    """One json.dump, UTF-8 without BOM, then replace the destination atomically."""
    path = local_path(path)
    temporary = path.with_name(path.name + ".writing")
    require(not temporary.exists(), f"存在未确认的临时文件：{temporary}")
    try:
        with temporary.open("x", encoding="utf-8", newline="\n") as stream:
            json.dump(data, stream, ensure_ascii=False, indent=2, allow_nan=False)
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def numeric(value, label):
    try:
        number = float(value)
    except (TypeError, ValueError) as error:
        raise PreparationError(f"{label} 不是数值：{value!r}") from error
    require(math.isfinite(number), f"{label} 不是有限数值")
    return number


def exact(value, expected, label):
    require(numeric(value, label) == expected, f"{label}={value!r}，应为 {expected}")


def close(value, expected, label, tolerance=1e-9):
    require(abs(numeric(value, label) - expected) <= tolerance, f"{label} 与预期不一致")


def prerequisite_records(start_ns):
    """Read existing evidence only; this is not a replacement for official acceptance."""
    paths = {
        "col": "qa/K2_007A01_rg2_collision_summary.json",
        "cam": "qa/camera_vs_l3.json",
        "squad": "qa/squad_vs_l3.json",
        "horde": "qa/horde_motion.json",
        "changes": "qa/scene_changes.json",
        "review": "qa/greybox_review.json",
        "g5": "qa/g5_playback.json",
        "probe": "qa/media_probe.json",
        "inventory": "qa/scene_inventory.json",
    }
    data = {name: read_json(fresh(path, start_ns)) for name, path in paths.items()}
    for name in ("col", "cam", "squad", "horde", "changes", "review"):
        session_of(data[name], paths[name])
    session_of(data["g5"], paths["g5"], required=False)
    col, cam, squad = data["col"], data["cam"], data["squad"]
    for field, expected in (("frame_start", START), ("frame_end", END), ("frames_checked", 300), ("hits", 0), ("horde_wall_hits", 0)):
        exact(col.get(field), expected, "collision." + field)
    for field in ("min_clearance_m", "squad_min_clearance_lower_bound_m", "horde_min_clearance_lower_bound_m"):
        require(numeric(col.get(field), "collision." + field) > 0, f"{field} 必须是正的保守净空下界")

    csv_path = fresh("qa/K2_007A01_rg2_collision_per_frame.csv", start_ns)
    with csv_path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    require(len(rows) == 300 and {int(row["frame"]) for row in rows} == FRAME_SET, "collision CSV 必须完整覆盖 481–780 共300帧")
    for row in rows:
        frame = int(row["frame"])
        for key in ("hits", "horde_wall_hits"):
            exact(row.get(key), 0, f"CSV 第{frame}帧 {key}")
        for key in ("squad_count", "expected_squad_count"):
            exact(row.get(key), 4 if frame < 651 else 7, f"CSV 第{frame}帧 {key}")
        exact(row.get("horde_instances"), 4441, f"CSV 第{frame}帧尸潮数量")
        for key in ("squad_min_clearance_lower_bound_m", "horde_min_clearance_lower_bound_m"):
            require(numeric(row.get(key), key) > 0, f"CSV 第{frame}帧 {key} 非正")
    for key in ("squad_min_clearance_lower_bound_m", "horde_min_clearance_lower_bound_m"):
        close(min(float(row[key]) for row in rows), float(col[key]), "CSV/summary " + key)

    exact(cam.get("all_frames_checked"), 300, "camera.all_frames_checked")
    exact(cam.get("camera_cut_count"), 0, "camera_cut_count")
    require(cam.get("projection") == "PERSP" and cam.get("camera_changed") is False, "相机投影或改动标记不符")
    for key in ("max_location_delta_m", "max_rotation_delta_deg", "max_lens_delta_mm"):
        exact(cam.get(key), 0, "camera." + key)
    sample = cam.get("frame_481_vs_rg1", {})
    exact(sample.get("frame"), 481, "camera 接续帧")
    for key in ("location_delta_norm_m", "rotation_max_abs_deg", "lens_delta_mm"):
        exact(sample.get(key), 0, "camera 第481帧 " + key)
    require(sample.get("location") == [24.309999465942383, 29.399999618530273, 8.979999542236328], "第481帧位置未精确接续")
    require(sample.get("rotation_euler_rad") == [0.7853982448577881, 3.893860878179112e-08, 1.5707964897155762], "第481帧旋转未精确接续")
    exact(sample.get("lens_mm"), 31.799999237060547, "第481帧焦距")
    require(any(point.get("frame") == 481 for point in cam.get("samples", [])), "camera.samples 缺少官方验收器所需第481帧")
    for point in cam.get("samples", []):
        for key in ("location_delta_norm_m", "rotation_max_abs_deg", "lens_delta_mm"):
            exact(point.get(key), 0, f"camera 样本 {point.get('frame')} {key}")

    for field, expected in (("frame_start", START), ("frame_end", END), ("frames_checked", 300), ("actual_event_frame", 651)):
        exact(squad.get(field), expected, "squad." + field)
    require(squad.get("mismatches") == [], "小队存在未消除的时点差异")
    points = squad.get("per_frame", [])
    require(len(points) == 300 and {point["frame"] for point in points} == FRAME_SET, "squad.per_frame 不完整")
    for point in points:
        expected = 4 if point["frame"] < 651 else 7
        exact(point.get("count"), expected, f"小队第{point['frame']}帧")
        exact(point.get("expected"), expected, f"小队第{point['frame']}帧预期")
    close(squad.get("semantic_event_time_s"), 21.65, "加三语义拍点")
    close(squad.get("actual_event_time_s"), 650 / 30, "加三实际帧时间")

    horde, changes = data["horde"], data["changes"]
    require(horde.get("walk_action_reused") is False, "不得声称已复用骨骼走路 action")
    require(horde.get("samples"), "缺少尸潮相邻帧动态实测")
    for sample in horde["samples"]:
        require(numeric(sample.get("toward_squad_relative_step_min_m"), "尸潮推进") > 0, "尸潮动态没有向小队推进")
        require(numeric(sample.get("moving_instances"), "尸潮移动实例") > 0, "尸潮移动实例为零")
    require(changes.get("camera_redesigned") is False, "scene_changes 声称重新设计了相机")
    exact(changes.get("image_texture_nodes"), 0, "ImageTexture 数量")
    raised = {row.get("object"): row for row in changes.get("changes", [])}
    for name in ("K2_RG1_路外空地左", "K2_RG1_路外空地右"):
        require(name in raised, f"缺少地面修改记录：{name}")
        close(raised[name].get("new_local_z"), 0.285, name + " 高度")

    review = data["review"]
    require(review.get("result") == "PASS" and review.get("performed") is True and review.get("visual_review_performed") is True, "灰模视觉复核未真实完成或未通过")
    for key in ("small_screen_review", "keyframe_review"):
        section = review.get(key, {})
        require(section.get("performed") is True and section.get("result") == "PASS", f"{key} 未完成或未通过")

    g5 = data["g5"]
    silent = g5.get("silent_playback", g5)
    def playback_value(key):
        return silent[key] if key in silent else g5.get(key)
    require(silent.get("performed") is True, "G5 silent_playback.performed 必须为 true")
    require(playback_value("muted") is True, "G5 未静音")
    require(numeric(playback_value("wall_clock_sec"), "G5 墙钟") >= 10.0, "G5 墙钟不足10秒")
    exact(playback_value("speed"), 1.0, "G5 播放速度")
    require(playback_value("seeking_performed") is False, "G5 发生跳播或缺少跳播记录")
    exact(playback_value("frame_log_count"), 300, "G5 帧日志数")
    exact(playback_value("dropped_frames_reported"), 0, "G5 丢帧数")
    require(Path(str(playback_value("player"))).stem.lower() == "ffplay", "G5 播放器必须是 ffplay")
    require(playback_value("command"), "G5 缺少播放命令")
    for key in ("start_capture", "end_capture"):
        require(g5.get(key, {}).get("visible") is True, f"G5 {key} 未确认可见窗口")
    screenshots = []
    for key in ("start_screenshot", "end_screenshot"):
        value = playback_value(key)
        require(isinstance(value, str) and value, f"G5 缺少 {key}")
        screenshots.append(fresh(value, start_ns))
    require(screenshots[0] != screenshots[1], "G5 起止截图不能为同一文件")
    data["screenshots"] = screenshots
    data["g5_wall"] = float(playback_value("wall_clock_sec"))

    movie = fresh("out/K2_007A01_rg2_S05-S06.mp4", start_ns)
    probe_path = ROOT / paths["probe"]
    require(probe_path.stat().st_mtime_ns >= movie.stat().st_mtime_ns, "media_probe 早于成片，需重新生成")
    probe = data["probe"]
    streams = probe.get("streams", [])
    media_format = probe.get("format", {})
    require(len(streams) == 1 and streams[0].get("codec_type") == "video", "ffprobe 必须包含全部 streams 且只有一条视频流，无音轨")
    exact(media_format.get("nb_streams"), 1, "ffprobe format.nb_streams")
    video = streams[0]
    require(video.get("codec_name") == "h264", "视频不是 H.264")
    for key, value in (("width", 720), ("height", 900), ("nb_frames", 300)):
        exact(video.get(key), value, "ffprobe " + key)
    rates = [video.get("r_frame_rate"), video.get("avg_frame_rate")]
    require(any(rate and rate != "0/0" and Fraction(rate) == 30 for rate in rates), "视频不是30fps")
    close(media_format.get("duration"), 10.0, "视频时长", 0.08)
    if media_format.get("filename"):
        require(norm(local_path(media_format["filename"])) == norm(movie), "ffprobe 指向了不同成片")
    if media_format.get("size"):
        exact(media_format["size"], movie.stat().st_size, "ffprobe 文件大小")
    return data


def after_hashes(before):
    session_of(before, "base_sha_before")
    require(before.get("verdict") == "PASS" and before.get("locked_hashes_pass") is True, "输入 before 未通过")
    require(before.get("mother_assembled") == MOTHER_A and before.get("mother_modules") == MOTHER_M, "before 母版锁错误")
    rows = []
    work_seen = False
    for old in before.get("inputs", []):
        path = Path(old["path"])
        require(path.is_absolute() and path.is_file(), f"冻结输入不存在或不是绝对路径：{path}")
        require(old.get("ok") is True and re.fullmatch(r"[0-9a-f]{64}", old.get("sha256", "")), f"无效 before 输入记录：{path}")
        actual = sha256(path)
        is_work = norm(path) == norm(WORK)
        if is_work:
            work_seen = True
            require(old["sha256"] == WORK_START_SHA, "工作副本初始 SHA 错误")
        else:
            require(actual == old["sha256"] == old.get("expected_sha256"), f"冻结输入被改动：{path}")
        stat = path.stat()
        rows.append({"check": old["check"], "path": str(path), "expected_sha256": None if is_work else old["sha256"], "sha256": actual, "before_sha256": old["sha256"], "exists": True, "ok": True, "allowed_change": is_work, "size": stat.st_size, "mtime_utc": ns_iso(stat.st_mtime_ns)})
    require(work_seen and len(rows) >= 28, "before 输入清单缺少工作副本或补核参考锁")
    return {"schema": "K2_RG2_input_hashes_v1", "checked": now(), "session": SESSION, "stage": "RG2", "session_start": before["session_start"], "mother_assembled": MOTHER_A, "mother_modules": MOTHER_M, "inputs": rows, "hashes_by_absolute_path": {row["path"]: row["sha256"] for row in rows}, "locked_hashes_pass": True, "working_copy_mutation_allowed": True, "verdict": "PASS"}


def frozen_after(before, start_ns):
    require(before.get("schema") == "K2_frozen_tree_metadata_v1", "冻结树快照 schema 不符")
    session_of(before, "frozen_tree_before")
    require(iso_ns(before["session_start"]) == start_ns, "冻结树会话开始时间不符")
    require(before.get("writes_after_session_start") == [] and before.get("missing_trees") == [], "冻结树 before 有异常")
    trees = before.get("trees", [])
    require(len(trees) == 6 and {tree["label"] for tree in trees} == {"M", "RG1", "L3", "G1", "G2", "L2"}, "必须核对完整六棵冻结树")
    output = []
    for tree in trees:
        root = Path(tree["root"])
        require(root.is_absolute() and root.is_dir(), f"冻结树不存在：{root}")
        expected = {norm(row["path"]): row for row in tree["files"]}
        require(len(expected) == tree["file_count"] == len(tree["files"]), "before 文件数量不一致")
        current = []
        for directory, _, names in os.walk(root):
            for name in names:
                path = Path(directory) / name
                stat = path.stat()
                key = norm(path)
                require(key in expected, f"冻结树新增文件：{path}")
                old = expected[key]
                require(stat.st_size == old["size"], f"冻结文件大小变化：{path}")
                require(stat.st_mtime_ns == iso_ns(old["mtime_utc"]), f"冻结文件 mtime 变化：{path}")
                require(stat.st_mtime_ns <= start_ns, f"冻结树会话后写入：{path}")
                current.append({"path": str(path), "size": stat.st_size, "mtime_utc": ns_iso(stat.st_mtime_ns)})
        require({norm(row["path"]) for row in current} == set(expected), f"冻结树有删除文件：{root}")
        current.sort(key=lambda row: norm(row["path"]))
        output.append({"label": tree["label"], "root": str(root), "file_count": len(current), "files": current})
    return {"schema": before["schema"], "checked": now(), "session": SESSION, "hop": before.get("hop", 2), "session_start": before["session_start"], "method": before["method"], "trees": output, "writes_after_session_start": [], "missing_trees": [], "comparison_to_before": "路径、文件大小、100纳秒精度mtime完全一致", "verdict": "PASS"}


def frame_manifest(start_ns):
    frames = sorted((ROOT / "out/frames").glob("f*.png"))
    require(len(frames) == 300, f"渲染帧数量应为300，实际{len(frames)}")
    rows = []
    for path in frames:
        match = re.fullmatch(r"f(\d{4})\.png", path.name)
        require(match is not None, f"无法识别帧名：{path.name}")
        frame = int(match.group(1))
        fresh(path, start_ns)
        with path.open("rb") as stream:
            header = stream.read(24)
        require(header[:8] == b"\x89PNG\r\n\x1a\n" and len(header) == 24 and header[12:16] == b"IHDR", f"无效PNG帧：{path}")
        require(struct.unpack(">II", header[16:24]) == (720, 900), f"帧尺寸不是720x900：{path}")
        rows.append({"frame": frame, "time_s": (frame - 1) / 30, "path": str(path), "sha256": sha256(path), "size": path.stat().st_size})
    require({row["frame"] for row in rows} == FRAME_SET, "渲染帧必须恰为481–780，不能包含781")
    return {"session": SESSION, "created_at": now(), "frame_start": START, "frame_end": END, "frame_count": 300, "width": 720, "height": 900, "frames": rows}


def evidence_row(check, path, start_ns):
    path = fresh(path, start_ns)
    return {"check": check, "path": str(path), "sha256": sha256(path)}


def status_text(data, before, after, frozen, manifest, evidence):
    col, cam, squad = data["col"], data["cam"], data["squad"]
    initial = next(row for row in before["inputs"] if norm(row["path"]) == norm(WORK))
    final = next(row for row in after["inputs"] if norm(row["path"]) == norm(WORK))
    sample = cam["frame_481_vs_rg1"]
    total_frozen = sum(tree["file_count"] for tree in frozen["trees"])
    # C18 asset availability is inherited and reported with the actual local inventory names.
    inventory = data["inventory"]
    c18_names = [row["name"] for row in inventory if "K2_G1_C18_工作资产" in row.get("collections", [])]
    require("对象001" in c18_names and any("kulou" in name.lower() for name in c18_names), "场景清单未能支持 C18 主角及骷髅资产命中说明")
    lines = [
        "# K2_007A01 RG2 交付状态", "", PENDING, "",
        f"会话：`{SESSION}`；阶段：`RG2`；会话开始：`{before['session_start']}`。", "",
        "## 事实", "",
        "交付范围为场景帧481–780，对应16.000000–25.966667秒，共300帧；不含26.000秒的第781帧。成片为H.264、无音轨、30fps、720×900、10.000秒；规格以本轮 media_probe.json 的 ffprobe 结果为证。S05/S06交付分组为16–21秒、21–26秒，L3原计划标签边界为20秒；分组标签没有改动相机轨迹。", "",
        f"逐帧角色碰撞 hits={col['hits']}，尸潮对护栏 horde_wall_hits={col['horde_wall_hits']}。检查300帧、尸潮胶囊{col.get('horde_capsules_checked')}次、小队胶囊{col.get('squad_capsules_checked')}次。小队保守净空下界为{col['squad_min_clearance_lower_bound_m']!r}米，尸潮/整体最小保守下界为{col['horde_min_clearance_lower_bound_m']!r}米。它们是胶囊采样与半间距扣除后的算法保守下界，不是实际几何最小距离。", "",
        f"小队在第481–650帧为4人，自第651帧为7人；语义拍点为21.65秒，实际离散帧时间为{squad['actual_event_time_s']!r}秒。尸潮逐帧为4441实例；相邻帧实测有朝小队推进的位移。沿用RG1整体位移、轻微起伏（bob）与扰动驱动，walk_action_reused=false，没有复用骨骼走路action。", "",
        f"镜头为PERSP，camera_cut_count={cam['camera_cut_count']}。第481帧接续位置={json.dumps(sample['location'])}，欧拉旋转rad={json.dumps(sample['rotation_euler_rad'])}，焦距={sample['lens_mm']!r}mm；位置差={sample['location_delta_norm_m']!r}米，最大旋转差={sample['rotation_max_abs_deg']!r}度，焦距差={sample['lens_delta_mm']!r}mm。L3锁定采样点最大位置差={cam['max_location_delta_m']!r}米、最大旋转差={cam['max_rotation_delta_deg']!r}度、最大焦距差={cam['max_lens_delta_mm']!r}mm；另逐帧检查300帧相机连续性和单相机使用，最大相邻帧位置步长={cam['max_adjacent_location_step_m']!r}米。采样点对比不等同于逐帧双读原始blend比较。", "",
        "仅在工作副本把左右两处护栏外灰色地面的局部高度从0.181米抬到0.285米，遮盖低矮路缘；相机、道路及冻结旧树未改。ImageTexture节点为0，保持无贴图灰模。", "",
        f"C18主角资产命中（本地对象“对象001”）、骷髅代理命中（{', '.join(name for name in c18_names if 'kulou' in name.lower())}）；证据为本轮scene_inventory。走路action仍缺，位移与bob不能记成骨骼走路复用。门和武器仍为L2非实体占位锚点，未正式入库；UI/FX只保留锚点。", "",
        f"G5已使用可见ffplay窗口、静音、1.0倍速连续播放，无跳播；墙钟实测{data['g5_wall']!r}秒，帧日志300，丢帧0。起止截图、本轮关键帧联系表、小屏联系表与人工视觉复核记录均列入证据。", "",
        f"母版assembled开工前SHA：`{before['mother_assembled']}`；收尾SHA：`{after['mother_assembled']}`。", "",
        f"母版modules开工前SHA：`{before['mother_modules']}`；收尾SHA：`{after['mother_modules']}`。", "",
        f"RG2工作副本初始SHA：`{initial['sha256']}`；最终SHA：`{final['sha256']}`。其余{len(after['inputs']) - 1}个锁定输入全部一致；M/RG1/L3/G1/G2/L2六树共{total_frozen}个文件的路径、大小及mtime与开工快照一致，SESSION_START之后写入数为0。", "",
        "## 假设与软注", "",
        "尸潮200–380为旧估计口径，未作为本轮硬门；本轮实际实例数以逐帧证据为4441。31.8mm、45度、路面上8.8米是单目反推的一组可行解，不是真实摄影内参。S06尸潮比参考略近，量测口径不同；非实体门板可能短暂遮挡队员，小屏下门/武器文字仍偏淡。这些软注不替代已执行的硬门检查。", "",
        "## 待验证", "",
        "官方验收器尚未核验本候选EXIT；正式PASS结论只能在本轮官方验收记录通过后，由confirm --official-pass写入。后续正式资产、骨骼走路动作、Seedance与最终包装不属于本轮完成范围；本轮未拼接、上传、发布或对外发消息。", "",
        "## 交付与证据SHA256", "",
        "以下均为绝对路径和完整SHA256。STATUS自身的SHA写入EXIT，避免文件自引用；EXIT为证据索引，不把自身哈希写入自身。", "",
        "| 检查 | 绝对路径 | SHA256 |", "|---|---|---|",
    ]
    for row in evidence:
        lines.append(f"| {row['check']} | `{row['path']}` | `{row['sha256']}` |")
    lines += ["", "## 全部300帧清单", "", "该表与qa/frame_manifest.json中的帧路径和SHA一致。", "", "| 场景帧 | 绝对路径 | SHA256 |", "|---|---|---|"]
    for row in manifest["frames"]:
        lines.append(f"| {row['frame']} | `{row['path']}` | `{row['sha256']}` |")
    return "\n".join(lines) + "\n"


def prepare():
    require(not EXIT.exists(), "EXIT_RG2.json 已存在；先由主代理审阅或备份，不自动覆盖既有EXIT")
    start_text = (ROOT / "logs/SESSION_RG2_START.txt").read_text(encoding="utf-8-sig").strip()
    start_ns = iso_ns(start_text)
    before = read_json(ROOT / "qa/base_sha_before.json")
    require(before["session_start"] == start_text, "base before 的session start不符")
    data = prerequisite_records(start_ns)
    after = after_hashes(before)
    frozen = frozen_after(read_json(ROOT / "qa/frozen_tree_before.json"), start_ns)
    manifest = frame_manifest(start_ns)
    fixed = [
        ("RG2无声H264成片", "out/K2_007A01_rg2_S05-S06.mp4"),
        ("逐帧穿插汇总", "qa/K2_007A01_rg2_collision_summary.json"),
        ("逐帧穿插明细", "qa/K2_007A01_rg2_collision_per_frame.csv"),
        ("L3镜头及RG1接续", "qa/camera_vs_l3.json"),
        ("L3人数与加三拍点", "qa/squad_vs_l3.json"),
        ("S05俯视动线", "out/K2_007A01_rg2_top_S05.png"),
        ("S06俯视动线", "out/K2_007A01_rg2_top_S06.png"),
        ("俯视总览", "out/K2_007A01_rg2_top_overview.png"),
        ("S05参考灰模对照", "out/compare/K2_007A01_rg2_S05_sidebyside.png"),
        ("S06参考灰模对照", "out/compare/K2_007A01_rg2_S06_sidebyside.png"),
        ("灰模图像复核", "qa/greybox_review.json"),
        ("G5实时静音回放", "qa/g5_playback.json"),
        ("G5起始可见截图", data["screenshots"][0]),
        ("G5结束可见截图", data["screenshots"][1]),
        ("RG2最终工作副本", WORK),
        ("RG1源复制起点SHA", "qa/src_copy_sha_before.json"),
        ("全部输入开工SHA", "qa/base_sha_before.json"),
        ("冻结树开工元数据", "qa/frozen_tree_before.json"),
        ("成片ffprobe规格", "qa/media_probe.json"),
        ("尸潮动态实测", "qa/horde_motion.json"),
        ("工作副本改动记录", "qa/scene_changes.json"),
        ("本轮场景与C18资产清单", "qa/scene_inventory.json"),
        ("关键帧联系表", "qa/keyframe_contact.png"),
        ("小屏联系表", "qa/small_screen_contact.png"),
        ("可视证据生成记录", "qa/visual_evidence_manifest.json"),
        ("本地C18动作与骨架名录", "qa/asset_reuse.json"),
        ("本轮MCP与接续烟测", "qa/mcp_smoke.json"),
        ("本轮工作副本保存记录", "qa/work_save.json"),
        ("俯视图场景几何", "qa/scene_geometry.json"),
        ("逐帧动线记录", "qa/motion_per_frame.json"),
        ("开工与补核详情", "qa/preflight_findings.json"),
        ("碰撞检测法向误报排查记录", "qa/collision_probe_diagnostic.json"),
        ("本轮场景处理与检测脚本", "qa/rg2_scene.py"),
        ("本轮可视证据脚本", "qa/create_visual_evidence.py"),
        ("本轮交付整理脚本", "qa/finalize_rg2.py"),
        ("原样复制的实时回放脚本", "qa/g5_playback/run_live_playback.py"),
        ("实时回放原始结果", "qa/g5_playback/result.json"),
        ("实时回放播放器日志", "qa/g5_playback/ffplay_stderr.log"),
    ]
    # Check all existing deliverables before creating after-hash records or STATUS.
    evidence = [evidence_row(check, path, start_ns) for check, path in fixed]
    generated = [
        ("全部输入收尾SHA", "qa/base_sha_after.json", after),
        ("冻结树收尾元数据", "qa/frozen_tree_after.json", frozen),
        ("全部300渲染帧SHA清单", "qa/frame_manifest.json", manifest),
    ]
    # Ensure the descriptive facts are supportable before writing any generated output.
    status_text(data, before, after, frozen, manifest, evidence)
    for check, path, payload in generated:
        write_json_once(ROOT / path, payload)
        evidence.append(evidence_row(check, path, start_ns))
    text = status_text(data, before, after, frozen, manifest, evidence)
    STATUS.write_text(text, encoding="utf-8", newline="\n")
    require(STATUS.read_text(encoding="utf-8") == text and "???" not in text, "STATUS UTF-8回读失败")
    evidence.append(evidence_row("简体中文交付状态", STATUS, start_ns))
    payload = {"result": "PASS", "stage": "RG2", "session": SESSION, "prepared_at": now(), "acceptance_state": "候选交付，待官方验收器核验", "base_sha_before": before, "base_sha_after": after, "evidence": evidence}
    write_json_once(EXIT, payload)
    print("PREPARED：交付记录与候选EXIT已写入；请由主代理调用官方 _runner/validate_exit.ps1。")


def confirm(official_pass):
    require(official_pass, "confirm必须显式提供 --official-pass")
    validation_path = ROOT / "EXIT_RG2.validation.json"
    require(validation_path.is_file() and EXIT.is_file() and STATUS.is_file(), "缺少本轮官方validation、EXIT或STATUS")
    validation = read_json(validation_path)
    candidate = read_json(EXIT)
    session_of(candidate, "EXIT_RG2")
    require(candidate.get("stage") == "RG2" and candidate.get("result") == "PASS", "候选EXIT不是本轮RG2 PASS")
    require(validation.get("verdict") == "PASS" and validation.get("fails") == [], "官方验收器未返回无失败项的PASS")
    start_text = (ROOT / "logs/SESSION_RG2_START.txt").read_text(encoding="utf-8-sig").strip()
    require(validation.get("session_start") == start_text, "官方validation不是本轮session start")
    require(validation_path.stat().st_mtime_ns >= EXIT.stat().st_mtime_ns, "官方validation早于候选EXIT")
    checked = {norm(row["path"]): row for row in validation.get("checked", [])}
    status_rows = []
    for row in candidate.get("evidence", []):
        path = local_path(row["path"])
        require(path.is_file() and sha256(path) == row["sha256"], f"官方验收后证据改变：{path}")
        proof = checked.get(norm(path), {})
        require(proof.get("ok") is True and proof.get("fresh") is True and proof.get("actual") == row["sha256"] and proof.get("claimed") == row["sha256"], f"官方validation未确认此证据：{path}")
        if norm(path) == norm(STATUS):
            status_rows.append(row)
    require(len(status_rows) == 1, "EXIT中STATUS证据项数量不为1")
    text = STATUS.read_text(encoding="utf-8")
    require(text.count(PENDING) == 1, "STATUS不处于待官方核验状态")
    conclusion = f"结论：PASS。官方验收器已核验本轮交付，已读通过时间：`{validation.get('validated_at')}`；记录：`{validation_path}`。"
    text = text.replace(PENDING, conclusion, 1)
    text = text.replace("官方验收器尚未核验本候选EXIT；正式PASS结论只能在本轮官方验收记录通过后，由confirm --official-pass写入。", "本轮官方验收记录已通过；STATUS结论已据此更新，EXIT仅同步STATUS的新SHA。", 1)
    STATUS.write_text(text, encoding="utf-8", newline="\n")
    status_rows[0]["sha256"] = sha256(STATUS)
    candidate["acceptance_state"] = "官方验收器已核验PASS；仅更新STATUS结论及其SHA"
    candidate["confirmed_at"] = now()
    write_json_once(EXIT, candidate)
    print("CONFIRMED：已依据官方PASS更新STATUS结论及EXIT内STATUS的SHA；其他证据未改。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare", "confirm"))
    parser.add_argument("--official-pass", action="store_true")
    args = parser.parse_args()
    require(norm(ROOT) == norm(EXPECTED_ROOT), "脚本只能用于授权的RG2工作目录")
    if args.mode == "prepare":
        require(not args.official_pass, "--official-pass只适用于confirm")
        prepare()
    else:
        confirm(args.official_pass)


if __name__ == "__main__":
    try:
        main()
    except (PreparationError, OSError, ValueError, KeyError, TypeError) as error:
        print(f"PREPARATION_STOP：{error}", file=sys.stderr)
        sys.exit(2)
