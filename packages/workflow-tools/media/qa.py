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
SIZES = {"4x5": (1080, 1350), "9x16": (1080, 1920)}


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


def inspect(video, rig, out, samples, expected_seconds=None, regions=None):
    if not samples or any(not norm(s) for s in samples.values()):
        raise ValueError("At least one timestamp and nonempty expected OCR text required")
    video, out = Path(video).resolve(), Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    probe = json.loads(run([FFPROBE, "-v", "error", "-show_format", "-show_streams", "-of", "json", video]).stdout)
    v = next(s for s in probe["streams"] if s["codec_type"] == "video")
    a = next((s for s in probe["streams"] if s["codec_type"] == "audio"), {})
    dur = float(v["duration"])
    if any(t < 0 or t >= dur for t in samples):
        raise ValueError(f"OCR timestamp outside video of {dur} s")
    keys = [0, min(3, dur - 1/60), dur/2, max(0, dur - 0.5)]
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
    width, height = SIZES[rig]
    hz_num, hz_den = map(int, v["time_base"].split("/"))
    ticks = hz_den / hz_num / 60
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
            and not any(rotation), "size":[v["width"], v["height"]], "codec":v["codec_name"]},
        "cadence": {"pass": v["r_frame_rate"] == v["avg_frame_rate"] == "60/1" and dur > 0
            and all(p == i*ticks and d == ticks for i,(p,d) in enumerate(seq))
            and abs(len(packets)/60 - dur) < 0.0001
            and (expected_seconds is None or abs(dur - expected_seconds) < 0.0001),
            "frames":len(packets), "rate": v["avg_frame_rate"], "seconds":dur},
        "bitrate": {"pass": int(v["bit_rate"]) >= 8_000_000, "bps": int(v["bit_rate"])},
        "picture": {"pass":not black and not freeze, "black":black, "freeze":freeze},
        "audio": {"pass": a.get("codec_name") == "aac" and a.get("sample_rate") == "48000" and a.get("channels") == 2
            and abs(float(a.get("duration", -10))-dur) < 1/60 and lufs is not None and abs(lufs+16)<=1,
            "lufs":lufs, "seconds":a.get("duration"),"channels":a.get("channels")},
        "ocr": {"pass": all(e["pass"] for e in expectation), "engine":"Swift Vision accurate zh-Hans/en-US", "samples":expectation},
    }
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
    ap.add_argument("--rig", required=True, choices=SIZES)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--sample", action="append", required=True, help="seconds=expected text")
    ap.add_argument("--seconds", type=float)
    opt = ap.parse_args()
    result = inspect(opt.video, opt.rig, opt.out, {float(t):s for t,s in (x.split("=",1) for x in opt.sample)},opt.seconds)
    print(json.dumps({"ok":result["ok"],"qa":str((opt.out/"qa.json").resolve())}))
    sys.exit(0 if result["ok"] else 1)
