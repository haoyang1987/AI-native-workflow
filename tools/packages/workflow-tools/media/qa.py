"""Six independent checks against a delivered MP4, including Apple Vision on decoded pixels."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import unicodedata


HERE = Path(__file__).resolve().parent
FFMPEG = Path.home() / ".local/bin/ffmpeg"
FFPROBE = FFMPEG.with_name("ffprobe")
# Output defaults. A template may override them with an "output" block:
#   {"output": {"fps": 30, "sizes": {"9x16": [1080, 1920], "1x1": [1080, 1080]}}}
DEFAULT_FPS = 60
DEFAULT_SIZES = {"4x5": (1080, 1350), "9x16": (1080, 1920), "1x1": (1080, 1080), "16x9": (1920, 1080)}
# The K2 007 matrix renders exactly these two rigs; verify_matrix iterates over them.
SIZES = {rig: DEFAULT_SIZES[rig] for rig in ("4x5", "9x16")}


def parse_size(text):
    w, h = (int(x) for x in str(text).lower().split("x"))
    return check_size((w, h))


def check_size(size):
    w, h = (int(x) for x in size)
    if w <= 0 or h <= 0 or w % 2 or h % 2:
        raise ValueError(f"Output size must be positive even numbers, got {w}x{h}")
    return w, h


def output_profile(template=None):
    """Return {"fps", "sizes"} from a template.json or game.spec.json "output" block, else defaults."""
    fps, sizes = DEFAULT_FPS, dict(DEFAULT_SIZES)
    if template:
        block = json.loads(Path(template).read_text(encoding="utf-8")).get("output") or {}
        if "fps" in block:
            fps = block["fps"]
        for rig, size in (block.get("sizes") or {}).items():
            sizes[rig] = check_size(size)
    if type(fps) is not int or fps <= 0:
        raise ValueError(f"Output fps must be a positive integer, got {fps!r}")
    return {"fps": fps, "sizes": sizes}


def write(path, value):
    tmp = path.with_suffix(".writing")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def run(args):
    p = subprocess.run(list(map(str, args)), capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"{Path(args[0]).name} exited {p.returncode}: {p.stderr[-2200:]}")
    return p


def vision_tool():
    import fcntl
    src = HERE / "vision.swift"
    cache = Path.home() / ".cache/ainw-factory/vision"
    cache.mkdir(parents=True, exist_ok=True)
    binary = cache / ("vision-" + digest(src)[:16])
    with (cache / "compile.lock").open("a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        if not binary.is_file():
            tmp = binary.with_suffix(".partial")
            run(["swiftc", "-O", src, "-o", tmp])
            os.replace(tmp, binary)
    return binary


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFKC", s).casefold() if c.isalnum())


MAX_FINAL_VIDEO_BYTES = 100_000_000


def file_size_check(video):
    video = Path(video)
    size = video.stat().st_size
    result = {"pass": size <= MAX_FINAL_VIDEO_BYTES, "bytes": size, "max_bytes": MAX_FINAL_VIDEO_BYTES}
    if not result["pass"]:
        result["error"] = (f"已拦截最终成片 {video.name}：{size:,} 字节，超过单个文件上限 100 MB（100,000,000 字节）。"
            "请保持原分辨率和帧率，用 ffmpeg -c:v libx264 -preset slow -b:v <按时长计算的码率> "
            "-pix_fmt yuv420p -fps_mode passthrough -c:a aac -b:a 192k -movflags +faststart 另存新文件，"
            "再运行 ue-mat qc size 复查；详细二遍压制命令见 workflow/lines/ue.md。")
    return result


def inspect(video, rig, out, samples, expected_seconds=None, regions=None, fps=None, size=None, final=False):
    if not samples or any(not norm(s) for s in samples.values()):
        raise ValueError("At least one timestamp and nonempty expected OCR text required")
    fps = DEFAULT_FPS if fps is None else fps
    if type(fps) is not int or fps <= 0:
        raise ValueError(f"Output fps must be a positive integer, got {fps!r}")
    if size is None and rig not in DEFAULT_SIZES:
        raise ValueError(f"Unknown rig {rig!r}: pass an explicit size or declare it in the template")
    width, height = check_size(size) if size is not None else DEFAULT_SIZES[rig]
    video, out = Path(video).resolve(), Path(out).resolve()
    size_check = file_size_check(video) if final else None
    if size_check is not None and not size_check["pass"]:
        result = {"ok": False, "video": str(video), "checks": {"file_size": size_check}, "error": size_check["error"]}
        out.mkdir(parents=True, exist_ok=True)
        write(out / "qa.json", result)
        return result
    out.mkdir(parents=True, exist_ok=True)
    probe = json.loads(run([FFPROBE, "-v", "error", "-show_format", "-show_streams", "-of", "json", video]).stdout)
    v = next(s for s in probe["streams"] if s["codec_type"] == "video")
    a = next((s for s in probe["streams"] if s["codec_type"] == "audio"), {})
    dur = float(v["duration"])
    if any(t < 0 or t >= dur for t in samples):
        raise ValueError(f"OCR timestamp outside video of {dur} s")
    keys = [0, min(3, dur - 1/fps), dur/2, max(0, dur - 0.5)]
    times = list(dict.fromkeys([*keys, *samples]))
    with ThreadPoolExecutor(3) as pool:
        scan = pool.submit(run, [FFMPEG, "-nostdin", "-xerror", "-nostats", "-hide_banner", "-v", "info",
            "-threads", "2", "-filter_threads", "1", "-i", video, "-vf",
            "blackdetect=d=0:pix_th=0.10:pic_th=0.98,freezedetect=n=-60dB:d=0.5",
            "-af", "loudnorm=I=-16:print_format=json", "-f", "null", "-"])
        pts = pool.submit(run, [FFPROBE, "-v", "error", "-select_streams", "v", "-show_packets",
            "-show_entries", "packet=pts,duration", "-of", "json", video])
        read = pool.submit(run, [vision_tool(), video, out,
            *[str(t) + ((":zh" if any(ord(c) > 127 for c in samples[t]) else ":en") if t in samples else "") for t in times]])
        packets = json.loads(pts.result().stdout)["packets"]
        raw = scan.result().stderr
        reads = json.loads(read.result().stdout)
    hz_num, hz_den = map(int, v["time_base"].split("/"))
    ticks = hz_den / hz_num / fps
    seq = sorted((int(p["pts"]), int(p["duration"])) for p in packets)
    rotation = [d.get("rotation", 0) for d in v.get("side_data_list", [])]
    measured = re.search(r'\{\s*"input_i"[^}]+\}', raw)
    lufs = float(json.loads(measured[0])["input_i"]) if measured else None
    black = re.findall(r"black_start:(\S+) black_end:(\S+)", raw)
    freeze = re.findall(r"lavfi\.freezedetect\.freeze_start: (\S+)", raw)
    expectation = []
    for i, time in enumerate(times):
        if time in samples:
            strings = reads[i]["texts"]
            expected = samples[time]
            match=any(norm(expected) in norm(s) for s in strings)
            sample={"time":time, "expected":expected, "read":strings, "pass":match}
            if not match and regions and time in regions:
                subdir=out/"ocr-region"
                subdir.mkdir(exist_ok=True)
                lang="zh" if any(ord(c)>127 for c in expected) else "en"
                arg=f"{time}:{lang}:{regions[time]}"
                focused=json.loads(run([vision_tool(),video,subdir,arg]).stdout)[0]["texts"]
                sample.update(roi_y=regions[time],roi_read=focused,
                              **{"pass":any(norm(expected) in norm(s) for s in focused)})
            expectation.append(sample)
    checks = {
        "format": {"pass": v["codec_name"] == "h264" and "mp4" in probe["format"]["format_name"]
            and (v["width"], v["height"]) == (width, height) and v.get("sample_aspect_ratio") == "1:1"
            and not any(rotation), "size":[v["width"], v["height"]], "expected_size":[width, height],
            "codec":v["codec_name"]},
        "cadence": {"pass": v["r_frame_rate"] == v["avg_frame_rate"] == f"{fps}/1" and dur > 0
            and all(p == i*ticks and d == ticks for i,(p,d) in enumerate(seq))
            and abs(len(packets)/fps - dur) < 0.0001
            and (expected_seconds is None or abs(dur - expected_seconds) < 0.0001),
            "frames":len(packets), "rate": v["avg_frame_rate"], "expected_fps": fps, "seconds":dur},
        "bitrate": {"pass": int(v["bit_rate"]) >= 8_000_000, "bps": int(v["bit_rate"])},
        "picture": {"pass":not black and not freeze, "black":black, "freeze":freeze},
        "audio": {"pass": a.get("codec_name") == "aac" and a.get("sample_rate") == "48000" and a.get("channels") == 2
            and abs(float(a.get("duration", -10))-dur) < 1/fps and lufs is not None and abs(lufs+16)<=1,
            "lufs":lufs, "seconds":a.get("duration"),"channels":a.get("channels")},
        "ocr": {"pass": all(e["pass"] for e in expectation), "engine":"Swift Vision accurate zh-Hans/en-US", "samples":expectation},
    }
    if final:
        checks["file_size"] = file_size_check(video)
    tile_w = 320
    tile_h = round(tile_w * height / width)
    from PIL import Image, ImageDraw
    sheet = Image.new("RGB", (tile_w*4, tile_h+32), "#102030")
    pen = ImageDraw.Draw(sheet)
    for i,t in enumerate(keys):
        with Image.open(reads[times.index(t)]["path"]) as img:
            sheet.paste(img.resize((tile_w,tile_h),Image.Resampling.LANCZOS), (tile_w*i,0))
        pen.text((tile_w*i+8,tile_h+8), f"{video.stem} | {t:.2f}s", fill="white")
    png = out/"contact_sheet.png"
    sheet.save(png, optimize=False)
    result = {"ok":all(c["pass"] for c in checks.values()), "video":str(video),"sha256":digest(video),
        "checks":checks,"contact_sheet":str(png),"contact_sheet_sha256":digest(png),
        "thumbnails":[reads[times.index(t)]["path"] for t in keys]}
    write(out/"qa.json", result)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser(__doc__)
    ap.add_argument("--video", required=True, type=Path)
    ap.add_argument("--rig", required=True, help="9x16, 4x5, 1x1, 16x9, or a rig declared in --template")
    ap.add_argument("--template", type=Path, help="template.json or game.spec.json with an optional output block")
    ap.add_argument("--fps", type=int, help="override the template or default frame rate")
    ap.add_argument("--size", help="override the output size, e.g. 1080x1920")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--sample", action="append", required=True, help="seconds=expected text")
    ap.add_argument("--seconds", type=float)
    ap.add_argument("--final", action="store_true", help="final delivery video: each file must be <= 100,000,000 bytes")
    opt = ap.parse_args()
    profile = output_profile(opt.template)
    size = parse_size(opt.size) if opt.size else profile["sizes"].get(opt.rig)
    result = inspect(opt.video, opt.rig, opt.out, {float(t):s for t,s in (x.split("=",1) for x in opt.sample)},
                     opt.seconds, fps=opt.fps or profile["fps"], size=size, final=opt.final)
    if result.get("error"):
        print(result["error"], file=sys.stderr)
    print(json.dumps({"ok":result["ok"],"qa":str((opt.out/"qa.json").resolve())}))
    sys.exit(0 if result["ok"] else 1)
