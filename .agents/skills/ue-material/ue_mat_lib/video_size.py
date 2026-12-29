"""最终三尺寸成片的单文件大小限制。"""
import json
import math
import shutil
import stat
import sys
import subprocess
from pathlib import Path


MAX_FINAL_VIDEO_BYTES = 100_000_000
TARGET_BYTES = 90_000_000
AUDIO_KBPS = 192
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".tif", ".tiff"}
RULE_ID = "UE-26"
CHECK_ID = "Q31"


def _duration(path):
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        return None
    try:
        p = subprocess.run([ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10)
        if p.returncode:
            return None
        value = float(json.loads(p.stdout)["format"]["duration"])
        return value if math.isfinite(value) and value > 0 else None
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError):
        return None


def compression_advice(path):
    duration = _duration(path)
    bitrate = "<视频码率>k"
    if duration:
        kbps = math.floor(TARGET_BYTES * 8 / duration / 1000) - AUDIO_KBPS
        if kbps <= 0:
            return "该视频时长过长，无法在保留音轨的同时满足大小限制，请先由制作人确认如何调整视频。"
        budget = "按目标约 90 MB、音频 192 kbps 计算，建议视频码率 %d kbps。" % kbps
        bitrate = "%dk" % kbps
    else:
        budget = "视频码率（kbps）= 90,000,000 × 8 ÷ 视频时长（秒）÷ 1000 − 192（音频码率），取整。"
    common = ('ffmpeg -nostdin -n -i "<原视频>" -map 0:v:0 ')
    video = ('-c:v libx264 -preset slow -b:v %s -pix_fmt yuv420p -fps_mode passthrough '
             '-color_primaries bt709 -color_trc bt709 -colorspace bt709 ' % bitrate)
    first = common + video + '-pass 1 -passlogfile "<临时目录>/ffmpeg2pass" -an -f null -'
    second = (common + '-map 0:a? ' + video +
              '-pass 2 -passlogfile "<临时目录>/ffmpeg2pass" -c:a aac -b:a 192k -ar 48000 -ac 2 '
              '-movflags +faststart "<新文件>.mp4"')
    return "\n".join([
        "建议用 ffmpeg 二遍压制：保持原分辨率、帧率、时长和音轨，保留原片的 BT.709 色彩；原文件保留不动。",
        budget, first, second,
        "压制后重新运行 ue-mat qc size <三个尺寸的最终成片>；仍超限则降低码率重压。",
    ])


def measure(path):
    """返回实际字节数；不存在、非普通文件或读不到时不放行。"""
    p = Path(path).expanduser()
    try:
        info = p.stat()
    except OSError as exc:
        raise ValueError("%s：无法读取最终成片 %s（%s）" % (RULE_ID, p, exc))
    if not stat.S_ISREG(info.st_mode):
        raise ValueError("%s：最终成片不是普通文件：%s" % (RULE_ID, p))
    return info.st_size


def over_limit(path, size):
    return ("%s：已拦截最终成片 %s：%s 字节（%.2f MB），超过单个文件上限 100 MB（%s 字节），不能交付或归档。\n%s"
            % (RULE_ID, path, format(size, ","), size / 1_000_000, format(MAX_FINAL_VIDEO_BYTES, ","),
               compression_advice(path)))


def enforce(paths):
    errors = []
    result = []
    for path in paths:
        size = measure(path)
        if size > MAX_FINAL_VIDEO_BYTES:
            errors.append(over_limit(path, size))
        else:
            result.append((str(path), size))
    if errors:
        raise ValueError("\n".join(errors))
    return result


def applies_to_copy(src, dst):
    # 图片类素材不属于三尺寸视频规则。
    return not (Path(src).suffix.lower() in IMAGE_EXTENSIONS and Path(dst).suffix.lower() in IMAGE_EXTENSIONS)


def qc_check(paths):
    evidence, missing = [], []
    failed = False
    if not paths:
        missing.append("未提供最终三尺寸成片")
    for path in paths:
        try:
            size = measure(path)
        except ValueError as exc:
            missing.append(str(exc))
            continue
        if size > MAX_FINAL_VIDEO_BYTES:
            failed = True
            evidence.append(over_limit(path, size))
        else:
            evidence.append("%s：%s 字节" % (path, format(size, ",")))
    return dict(id=CHECK_ID, rule_id=RULE_ID, title="最终三尺寸成片单文件大小",
                threshold="每个文件 ≤ 100,000,000 字节",
                status="FAIL" if failed else "数据不足" if missing else "PASS",
                evidence="；".join(evidence), missing="；".join(missing))


def standalone(a):
    try:
        rows = enforce(a.videos)
    except ValueError as exc:
        print("错误：" + str(exc), file=sys.stderr)
        return 1
    for path, size in rows:
        print("PASS %s：%s 字节（上限 100,000,000 字节）" % (path, format(size, ",")))
    return 0
