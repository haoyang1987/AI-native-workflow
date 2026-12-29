#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 RG2 可视证据；输入不齐立即退出，不运行 Blender，不作肉眼验收结论。"""

from __future__ import annotations

import hashlib
import io
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
FONT = Path(r"C:\Windows\Fonts\msyh.ttc")
FRAMES = (481, 541, 631, 650, 651, 691, 780)
BG = "#f4f6f8"
INK = "#1d2935"
MUTED = "#566573"
WALL = "#6a7178"
SQUAD = "#187453"
CAMERA = "#2767bc"
HORDE = "#ae4142"
ANCHOR = "#9a651b"
MEMBER = ("#168c69", "#479e72", "#307c78", "#589c8e", "#9a7728", "#bc8b25", "#d4a343")


def font(size):
    return ImageFont.truetype(str(FONT), size)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path):
    return path.relative_to(ROOT).as_posix()


def label(draw, xy, text, size=22, fill=INK):
    draw.text(xy, text, font=font(size), fill=fill)


def callout(draw, point, xy, text, color, size=20):
    bounds = draw.textbbox(xy, text, font=font(size))
    draw.line((point, (xy[0]+12, bounds[3]+4)), fill=color, width=1)
    draw.rectangle((bounds[0]-4, bounds[1]-3, bounds[2]+4, bounds[3]+3), fill="#ffffff")
    label(draw, xy, text, size, color)


def arrow(draw, a, b, fill, width=3, head=11):
    if math.dist(a, b) < 2:
        return
    draw.line([a, b], fill=fill, width=width)
    angle = math.atan2(b[1] - a[1], b[0] - a[0])
    draw.polygon([b, (b[0] - head * math.cos(angle - .45), b[1] - head * math.sin(angle - .45)),
                  (b[0] - head * math.cos(angle + .45), b[1] - head * math.sin(angle + .45))], fill=fill)


def dashed(draw, points, fill, width=2, dash=8):
    for a, b in zip(points, points[1:]):
        length = math.dist(a, b)
        if length <= 0:
            continue
        for start in range(0, math.ceil(length), dash * 2):
            end = min(start + dash, length)
            draw.line([(a[0] + (b[0]-a[0])*start/length, a[1] + (b[1]-a[1])*start/length),
                       (a[0] + (b[0]-a[0])*end/length, a[1] + (b[1]-a[1])*end/length)],
                      fill=fill, width=width)


class Plot:
    """等比例世界 XY 正投影；仅显示窗口裁切，不改变几何比例。"""

    def __init__(self, canvas, box, bounds):
        self.canvas, self.box, self.bounds = canvas, box, bounds
        self.image = Image.new("RGB", (box[2]-box[0], box[3]-box[1]), "#ffffff")
        self.draw = ImageDraw.Draw(self.image)
        self.width, self.height = self.image.size
        x0, y0, x1, y1 = bounds
        self.scale = min((self.width-80)/(x1-x0), (self.height-70)/(y1-y0))
        self.cx, self.cy = (x0+x1)/2, (y0+y1)/2
        self.tick_labels = []

    def xy(self, p):
        return (self.width/2 + (p[0]-self.cx)*self.scale,
                self.height/2 - (p[1]-self.cy)*self.scale)

    def visible(self, p, margin=0):
        x, y = self.xy(p)
        return margin <= x <= self.width-margin and margin <= y <= self.height-margin

    def grid(self):
        x0, y0, x1, y1 = self.bounds
        step = 5 if x1-x0 < 80 else 20
        for x in range(math.floor(x0/step)*step, math.ceil(x1/step)*step+1, step):
            a, b = self.xy((x, y0)), self.xy((x, y1))
            self.draw.line([a, b], fill="#e9edf0", width=1)
            if 38 <= a[0] <= self.width-35:
                self.tick_labels.append(((a[0]+3, self.height-27), str(x)))
        for y in range(math.floor(y0/5)*5, math.ceil(y1/5)*5+1, 5):
            a, b = self.xy((x0, y)), self.xy((x1, y))
            self.draw.line([a, b], fill="#e9edf0", width=1)
            if 24 <= a[1] <= self.height-30:
                self.tick_labels.append(((6, a[1]-12), str(y)))

    def geometry(self, walls):
        for obj in walls:
            vertices = obj["vertices"]
            for polygon in obj["polygons"]:
                points = [self.xy(vertices[i]) for i in polygon]
                if len(points) >= 3:
                    self.draw.polygon(points, fill=WALL)
                elif len(points) == 2:
                    self.draw.line(points, fill=WALL, width=1)

    def track(self, points, color, width=4, dotted=False):
        pixels = [self.xy(p) for p in points]
        if len(pixels) < 2:
            return
        if dotted:
            dashed(self.draw, pixels, color, width)
        else:
            self.draw.line(pixels, fill=color, width=width, joint="curve")
        for i in sorted(set((len(pixels)//3, len(pixels)*2//3, len(pixels)-1))):
            a = max(0, i-min(12, len(pixels)//5))
            arrow(self.draw, pixels[a], pixels[i], color, width, 9)

    def finish(self):
        for xy, text in self.tick_labels:
            bounds = self.draw.textbbox(xy, text, font=font(17))
            self.draw.rectangle((bounds[0]-2, bounds[1]-2, bounds[2]+2, bounds[3]+2), fill="#ffffff")
            label(self.draw, xy, text, 17, MUTED)
        self.canvas.paste(self.image, self.box[:2])
        ImageDraw.Draw(self.canvas).rectangle(self.box, outline="#c8d0d8", width=2)


def fit_image(image, box_size):
    image = image.convert("RGB")
    scale = min(box_size[0]/image.width, box_size[1]/image.height)
    return image.resize((round(image.width*scale), round(image.height*scale)), Image.Resampling.LANCZOS)


def paste_center(canvas, image, box):
    fitted = fit_image(image, (box[2]-box[0], box[3]-box[1]))
    xy = (box[0]+(box[2]-box[0]-fitted.width)//2, box[1]+(box[3]-box[1]-fitted.height)//2)
    canvas.paste(fitted, xy)
    return fitted.size


def source_path(frame):
    return ROOT / "out" / "frames" / f"f{frame:04d}.png"


def frame_time(frame):
    return (frame-1)/30


def short_anchor(name):
    for word in ("加三门", "左后武器", "右后武器", "首件武器", "倍增门", "加一门", "加二门"):
        if word in name:
            return word
    return "武器锚点" if "枪" in name or "武器" in name else "占位锚点"


def render_top(geometry, motion, corridor, start, end, sample_frame, title, path):
    rows = [r for r in motion if start <= r["time_s"] < end]
    samples = [s for s in geometry["samples"] if start <= s["time_s"] < end]
    sample = next(s for s in geometry["samples"] if s["frame"] == sample_frame)
    road_y0, road_y1 = corridor["road_bounds"][0][1], corridor["road_bounds"][1][1]
    roots = [r["squad_root"] for r in rows]
    cameras = [r["camera_location"] for r in rows]
    local_bounds = (min(p[0] for p in roots)-18, road_y0-3.6,
                    max(p[0] for p in cameras)+4, road_y1+3.6)
    all_points = [p for wall in geometry["walls"] for p in wall["vertices"]]
    all_points += [p[:3] for p in sample["horde"]] + roots + cameras
    full_bounds = (min(p[0] for p in all_points)-3, min(p[1] for p in all_points)-3,
                   max(p[0] for p in all_points)+3, max(p[1] for p in all_points)+3)
    canvas = Image.new("RGB", (1800, 1320), BG)
    draw = ImageDraw.Draw(canvas)
    label(draw, (45, 24), title, 36)
    label(draw, (45, 75), f"{start:.3f}–{end:.3f} 秒（右端不含）｜世界坐标等比例俯视投影｜第 {rows[0]['frame']}–{rows[-1]['frame']} 帧", 23, MUTED)
    label(draw, (45, 116), "护栏间局部动线：实体网格投影、逐帧根节点与相机轨迹、队员采样连线", 24)
    records = []
    for index, (box, bounds) in enumerate((((45, 155, 1755, 855), local_bounds),
                                            ((45, 935, 1755, 1160), full_bounds))):
        plot = Plot(canvas, box, bounds)
        plot.grid()
        plot.geometry(geometry["walls"])
        for point in sample["horde"]:
            if plot.visible(point):
                x, y = plot.xy(point)
                r = max(1.2, min(3.1, .08*plot.scale))
                plot.draw.ellipse((x-r, y-r, x+r, y+r), fill=HORDE)
        for obj in geometry["anchors"]:
            points = obj["points"]
            if not points:
                continue
            center = [sum(p[k] for p in points)/len(points) for k in range(3)]
            if not plot.visible(center, 20):
                continue
            x, y = plot.xy(center)
            hull = convex_hull([(p[0], p[1]) for p in points])
            pixels = [plot.xy(p) for p in hull]
            if pixels:
                dashed(plot.draw, pixels + pixels[:1], ANCHOR, 2, 5)
            plot.draw.line((x-6, y-6, x+6, y+6), fill=ANCHOR, width=2)
            plot.draw.line((x-6, y+6, x+6, y-6), fill=ANCHOR, width=2)
            if index == 0 and "持枪" not in obj["name"]:
                text = short_anchor(obj["name"]) + "（起始锚点）"
                target = (max(3, min(x+10, plot.width-250)), max(3, y-30))
                if "加三门" in obj["name"]:
                    target = (max(3, x-230), 150)
                callout(plot.draw, (x, y), target, text, ANCHOR, 19)
        names = sorted({member["name"] for s in samples for member in s["squad"]})
        for n, name in enumerate(names):
            points = [member["position"] for s in samples for member in s["squad"] if member["name"] == name]
            plot.track(points, MEMBER[n % len(MEMBER)], 2, True)
        plot.track(roots, SQUAD, 5)
        plot.track(cameras, CAMERA, 5)
        for member in sample["squad"]:
            x, y = plot.xy(member["position"])
            r = max(3.5, member["radius"]*plot.scale)
            plot.draw.ellipse((x-r, y-r, x+r, y+r), fill="#ffffff", outline=SQUAD, width=3)
        center = [sum(m["position"][k] for m in sample["squad"])/len(sample["squad"]) for k in range(3)]
        if index == 0:
            for lane in (.2, .5, .8):
                y = road_y0 + (road_y1-road_y0)*lane
                begin = (center[0]-11, y)
                target = (center[0]-6, y+(center[1]-y)*.3)
                arrow(plot.draw, plot.xy(begin), plot.xy(target), HORDE, 4, 13)
            for r, text, column in ((rows[0], f"起点 {start:.3f} 秒", .76),
                                     (rows[-1], f"末帧 {rows[-1]['time_s']:.3f} 秒", .53)):
                for key, color, suffix, dy in (("squad_root", SQUAD, "·小队", 0),
                                                ("camera_location", CAMERA, "·相机", 35)):
                    x, y = plot.xy(r[key])
                    plot.draw.ellipse((x-6, y-6, x+6, y+6), fill=color)
                    callout(plot.draw, (x, y), (plot.width*column, 42+dy), text+suffix, color)
            transition = next((s for s in samples if s["frame"] == 651), None)
            if transition:
                members = transition["squad"]
                pos = [sum(m["position"][k] for m in members)/len(members) for k in range(3)]
                x, y = plot.xy(pos)
                callout(plot.draw, (x, y), (max(5, x-270), 110), "第 651 帧：加三后 7 人", ANCHOR, 21)
            label(plot.draw, (60, 14), f"尸潮、队员圆圈：{sample['time_s']:.3f} 秒 / 第 {sample_frame} 帧", 20, MUTED)
            label(plot.draw, (18, plot.height-57), "横轴：世界 X（米）　纵轴：世界 Y（米）", 19, MUTED)
        plot.finish()
        records.append({"world_xy_bounds": list(bounds), "pixel_box": list(box), "scale_px_per_m": plot.scale})
    label(draw, (45, 885), f"完整实体与尸潮范围｜点云 {len(sample['horde'])} 个实例｜局部图仅改变显示范围", 24)
    legends = [(WALL, "墙、护栏实体"), (SQUAD, "小队根节点逐帧轨迹"),
               (CAMERA, "相机逐帧轨迹"), (HORDE, "尸潮采样点、朝小队方向示意"), (ANCHOR, "门／武器占位锚点（非实体，起始位置）")]
    positions = [(45, 1190), (345, 1190), (760, 1190), (45, 1232), (760, 1232)]
    for (color, text), (x, y) in zip(legends, positions):
        draw.rectangle((x, y+6, x+24, y+24), fill=color)
        label(draw, (x+34, y), text, 22)
    label(draw, (45, 1277), "锚点取第 481 帧起始位置；分镜边界采用本轮定义；队员虚线为采样连线。本图不替代碰撞检查或实时回放。", 21, MUTED)
    canvas.save(path)
    return {"path": rel(path), "time_interval_s": [start, end], "right_endpoint_included": False,
            "sample_frame": sample_frame, "sample_time_s": sample["time_s"],
            "horde_instance_count": len(sample["horde"]), "panels": records}


def convex_hull(points):
    points = sorted(set(points))
    if len(points) <= 1:
        return points
    def cross(o, a, b):
        return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lower, upper = [], []
    for p in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def extract_reference(ffmpeg, source, time_s):
    command = [ffmpeg, "-hide_banner", "-loglevel", "info", "-i", str(source),
               "-vf", f"select=gte(t\\,{time_s:.6f}),showinfo", "-frames:v", "1",
               "-fps_mode", "passthrough", "-an", "-f", "image2pipe", "-c:v", "png", "pipe:1"]
    result = subprocess.run(command, capture_output=True, check=True, timeout=60)
    report = result.stderr.decode("utf-8", errors="replace")
    times = re.findall(r"n:\s*0\s+pts:.*?pts_time:([\d.\-]+)", report)
    if not times:
        raise ValueError("参考抽帧未返回可核对的时间戳")
    actual = float(times[0])
    if abs(actual-time_s) > .0005:
        raise ValueError(f"参考抽帧时刻不一致：请求 {time_s} 秒，实际 {actual} 秒")
    image = Image.open(io.BytesIO(result.stdout))
    image.load()
    return image.convert("RGB"), actual


def render_comparison(ffmpeg, reference, frame, shot, target):
    time_s = frame_time(frame)
    original, actual = extract_reference(ffmpeg, reference, time_s)
    with Image.open(source_path(frame)) as rendered:
        canvas = Image.new("RGB", (1500, 1120), BG)
        draw = ImageDraw.Draw(canvas)
        label(draw, (35, 20), f"{shot} 同一时刻并排对照 · {time_s:.3f} 秒", 36)
        label(draw, (35, 75), "参考画面", 25)
        label(draw, (775, 75), f"本轮灰模 · 第 {frame} 帧", 25)
        sizes = [paste_center(canvas, original, (25, 120, 735, 1020)),
                 paste_center(canvas, rendered, (765, 120, 1475, 1020))]
        label(draw, (35, 1055), "两侧完整画面等比例缩放，无裁切；此图只提供对照证据，不代表肉眼验收通过。", 23, MUTED)
        canvas.save(target)
        return {"path": rel(target), "shot": shot, "render_frame": frame, "requested_time_s": time_s,
                "reference_pts_s": actual, "reference_original_size": list(original.size),
                "render_original_size": list(rendered.size), "display_sizes": [list(s) for s in sizes], "cropped": False}


def render_contact(target, samples, small):
    tile_w, tile_h = (240, 300) if small else (360, 450)
    pad, gap, header, caption = 30, 22, 120, 78
    cols, rows = 4, 2
    width = pad*2 + cols*tile_w + (cols-1)*gap
    height = header + rows*(tile_h+caption) + gap + 75
    canvas = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(canvas)
    label(draw, (pad, 22), "小屏忠实缩小联系表" if small else "关键帧联系表", 32)
    label(draw, (pad, 72), f"完整画面等比例缩小至 {tile_w}×{tile_h}｜橙框突出加三前后｜时间为场景绝对时间", 18 if small else 22, MUTED)
    records = []
    for i, frame in enumerate(FRAMES):
        x, y = pad+(i % cols)*(tile_w+gap), header+(i//cols)*(tile_h+caption+gap)
        box = (x, y, x+tile_w, y+tile_h)
        with Image.open(source_path(frame)) as im:
            size = paste_center(canvas, im, box)
        count = len(samples[frame]["squad"])
        border = ANCHOR if frame in (650, 651) else "#b9c3cc"
        draw.rectangle((x-3, y-3, x+tile_w+3, y+tile_h+3), outline=border, width=4 if frame in (650,651) else 1)
        label(draw, (x, y+tile_h+10), f"第 {frame} 帧 · {frame_time(frame):.3f} 秒", 18 if small else 22)
        note = "加三前：4 人" if frame == 650 else "加三后：7 人" if frame == 651 else f"场景导出：{count} 人"
        label(draw, (x, y+tile_h+40), note, 18 if small else 22, border if frame in (650,651) else MUTED)
        records.append({"frame": frame, "time_s": frame_time(frame), "squad_count": count, "display_size": list(size)})
    label(draw, (pad, height-47), "关键帧与小屏图仅供检查；动态压迫感、遮挡与连续性须结合完整实时静音回放。", 18 if small else 22, MUTED)
    canvas.save(target)
    return {"path": rel(target), "tile_size": [tile_w,tile_h], "cropped": False, "frames": records}


def main():
    geometry_path = ROOT / "qa" / "scene_geometry.json"
    motion_path = ROOT / "qa" / "motion_per_frame.json"
    reference = ROOT / "ref" / "1614_20260917-150825.mp4"
    plans = {name: ROOT / "ref" / "l3" / f"{name}.json" for name in ("camera_plan", "squad_timeline", "corridor_edits", "horde_plan")}
    required = [geometry_path, motion_path, reference, ROOT/"qa"/"scene_inventory.json", *plans.values(), FONT,
                *[source_path(f) for f in FRAMES]]
    missing = [str(p) for p in required if not p.is_file()]
    if missing:
        raise FileNotFoundError("所需输入缺失，立即退出：\n" + "\n".join(missing))
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise FileNotFoundError("未找到 ffmpeg，立即退出")
    geometry, motion = read_json(geometry_path), read_json(motion_path)
    corridor, camera_plan, squad_plan = (read_json(plans[n]) for n in ("corridor_edits", "camera_plan", "squad_timeline"))
    if not geometry.get("walls") or not geometry.get("anchors") or not geometry.get("samples"):
        raise ValueError("场景导出缺少墙实体、非实体锚点或采样")
    if any(a.get("solid") is not False for a in geometry["anchors"]):
        raise ValueError("占位锚点必须明确标为非实体")
    samples = {s["frame"]: s for s in geometry["samples"]}
    if not set(FRAMES).issubset(samples):
        raise ValueError("场景导出缺少规定关键帧")
    for f in FRAMES:
        sample = samples[f]
        if abs(sample["time_s"]-frame_time(f)) > 1e-5:
            raise ValueError(f"第 {f} 帧的场景时间不一致")
        expected = 4 if f < 651 else 7
        if len(sample["squad"]) != expected or not sample["horde"]:
            raise ValueError(f"第 {f} 帧队员数量或尸潮点云不符合要求")
        with Image.open(source_path(f)) as im:
            if im.size != (720, 900):
                raise ValueError(f"第 {f} 帧尺寸不是 720×900")
    motion = sorted(motion, key=lambda row: row["frame"])
    if [r["frame"] for r in motion] != list(range(481, 781)):
        raise ValueError("逐帧路径必须完整且仅含第 481–780 帧")
    for row in motion:
        if abs(row["time_s"]-frame_time(row["frame"])) > 1e-5:
            raise ValueError("逐帧路径时间与帧号不一致")
        if row["squad_count"] != (4 if row["frame"] < 651 else 7):
            raise ValueError("逐帧路径人数与加三拍点不一致")
    out = ROOT / "out"
    compare = out / "compare"
    compare.mkdir(parents=True, exist_ok=True)
    tops = []
    for shot, start, end, frame, title in (("S05", 16., 21., 541, "S05 俯视动线 · 四人阶段"),
                                          ("S06", 21., 26., 691, "S06 俯视动线 · 四人加三至七人"),
                                          ("overview", 16., 26., 651, "RG2 俯视总览 · 连续镜头与加三拍点")):
        tops.append(render_top(geometry, motion, corridor, start, end, frame, title,
                               out/f"K2_007A01_rg2_top_{shot}.png"))
    comparisons = [render_comparison(ffmpeg, reference, frame, shot, compare/f"K2_007A01_rg2_{shot}_sidebyside.png")
                   for shot, frame in (("S05", 541), ("S06", 691))]
    contacts = [render_contact(ROOT/"qa"/name, samples, small)
                for name, small in (("keyframe_contact.png", False), ("small_screen_contact.png", True))]
    output_paths = [ROOT/item["path"] for item in tops+comparisons+contacts]
    manifest = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "description": "RG2 可视证据生成完成；未进行肉眼验收判定。",
        "visual_review_performed": False,
        "realtime_playback_performed": False,
        "frame_range": [481, 780], "time_range_s": [16., 26.], "end_included": False,
        "delivery_shot_intervals": {"S05": [16.,21.], "S06": [21.,26.]},
        "l3_shot_intervals": {s["shot"]: [s["start"]["time_s"], s["end"]["time_s"]]
                              for s in camera_plan["shots"] if s["shot"] in ("S05", "S06")},
        "shot_boundary_note": "分镜分组采用本轮交付定义；镜头轨迹仍取实际逐帧世界坐标，未改相机。",
        "squad_event": next(e for e in squad_plan["events"] if e.get("layout_frame") == 651),
        "projection_method": "墙及护栏按导出世界顶点与多边形逐面投影至 XY 平面；横纵比例一致。",
        "anchor_method": "占位锚点取第 481 帧起始位置，以虚线和叉号表示，明确非实体；外轮廓为导出点的二维凸包，不代表各时刻动态锚点位置。",
        "anchor_sample_frame": 481,
        "member_paths_method": "同名队员的实际采样世界坐标连线；未独立导出两采样点之间的队员路径。",
        "horde_arrows_method": "尸潮箭头仅表示朝小队方向；无逐实例身份，未据点云推算实际速度。",
        "world_units": "米", "font_path": str(FONT),
        "top_views": tops, "comparisons": comparisons, "contacts": contacts,
        "inputs": [{"path": rel(p), "sha256": sha256(p)} for p in required if p != FONT],
        "outputs": [{"path": rel(p), "sha256": sha256(p), "size_bytes": p.stat().st_size} for p in output_paths],
    }
    manifest_path = ROOT/"qa"/"visual_evidence_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"description": "已生成七张证据图与清单，待肉眼检查", "manifest": rel(manifest_path),
                      "output_count": len(output_paths)}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"证据生成失败：{exc}", file=sys.stderr)
        sys.exit(1)
