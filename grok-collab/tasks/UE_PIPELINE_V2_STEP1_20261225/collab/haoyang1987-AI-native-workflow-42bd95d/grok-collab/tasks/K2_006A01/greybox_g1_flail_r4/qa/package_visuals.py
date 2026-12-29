"""Package K2 G1_FLAIL_r4 review images from exact source frames.

Run --reference-only to extract 0-9s reference frames and reference contact sheet.
Run --package after out/frames/000001.png through 000270.png exist.
Source videos, Blender state and the official live-playback script are read-only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "qa" / "ref_frames"
FFMPEG = Path(r"C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe")
REFERENCES = {
    "original": (ROOT / "ref" / "1614_3588154883786494088.mp4",
                 "42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671"),
    "r2": (ROOT / "ref" / "K2_006A01_g1_flail_r2_L7.mp4",
           "493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50"),
}
CONTACT_FRAMES = [1, 31, 61, 106, 151, 226, 268]
SHOT_FRAMES = {"S01": 46, "S02": 121, "S03": 226}
EXTRACT_FRAMES = sorted(set(CONTACT_FRAMES + list(SHOT_FRAMES.values())))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def font(size: int):
    return ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", size)


def ref_frame(source: str, frame: int) -> Path:
    return REF_DIR / f"{source}_f{frame:06d}.png"


def film_frame(frame: int) -> Path:
    return ROOT / "out" / "frames" / f"{frame:06d}.png"


def label(frame: int) -> str:
    return f"F{frame:03d} | {(frame - 1) / 30:.3f}s"


def paste_fit(canvas: Image.Image, path: Path, box: tuple[int, int, int, int]):
    x, y, w, h = box
    with Image.open(path) as source:
        pic = source.convert("RGB")
        pic.thumbnail((w, h), Image.Resampling.LANCZOS)
        canvas.paste(pic, (x + (w - pic.width) // 2, y + (h - pic.height) // 2))


def extract_references():
    REF_DIR.mkdir(parents=True, exist_ok=True)
    selection = "+".join(f"eq(n\\,{frame - 1})" for frame in EXTRACT_FRAMES)
    manifest = {"fps": 30, "frame_number_convention": "1-based Blender; source timestamp=(frame-1)/30", "sources": {}}
    for source, (video, expected_sha) in REFERENCES.items():
        actual_sha = sha256(video)
        if actual_sha != expected_sha:
            raise RuntimeError(f"Reference SHA mismatch: {source}")
        temporary_pattern = REF_DIR / f"extract_{source}_%03d.png"
        command = [str(FFMPEG), "-hide_banner", "-loglevel", "error", "-y",
                   "-i", str(video), "-t", "9", "-an", "-vf", f"select={selection}",
                   "-fps_mode", "vfr", "-frames:v", str(len(EXTRACT_FRAMES)), str(temporary_pattern)]
        subprocess.run(command, check=True, timeout=60)
        rows = []
        for index, frame in enumerate(EXTRACT_FRAMES, 1):
            temporary = REF_DIR / f"extract_{source}_{index:03d}.png"
            destination = ref_frame(source, frame)
            with Image.open(temporary) as source_image:
                source_image.verify()
            temporary.replace(destination)
            rows.append({"frame": frame, "timestamp_sec": (frame - 1) / 30,
                         "path": str(destination.relative_to(ROOT)), "sha256": sha256(destination)})
        manifest["sources"][source] = {"video": str(video.relative_to(ROOT)),
                                         "sha256": actual_sha, "frames": rows}
    (REF_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")


def make_reference_contact():
    w, h, header, row_title = 256, 320, 30, 34
    row_height = row_title + header + h
    canvas = Image.new("RGB", (len(CONTACT_FRAMES) * w, row_height * 2), "#202020")
    draw = ImageDraw.Draw(canvas)
    for row, source in enumerate(("original", "r2")):
        y = row * row_height
        title = "ORIGINAL REFERENCE | exact source frames, 0-9s only" if source == "original" else "VERIFIED R2 | comparison only, unchanged source video"
        draw.text((10, y + 5), title, fill="white", font=font(21))
        for col, frame in enumerate(CONTACT_FRAMES):
            x = col * w
            draw.text((x + 8, y + row_title + 4), label(frame), fill="white", font=font(18))
            paste_fit(canvas, ref_frame(source, frame), (x, y + row_title + header, w, h))
    path = ROOT / "qa" / "reference_contact.png"
    canvas.save(path)
    return path


def package_outputs():
    frames = [film_frame(frame) for frame in range(1, 271)]
    missing = [str(path.relative_to(ROOT)) for path in frames if not path.is_file()]
    if missing:
        raise RuntimeError(f"All 270 film frames required; missing {len(missing)}. First: {missing[0]}")
    for frame, path in enumerate(frames, 1):
        with Image.open(path) as pic:
            if pic.size != (800, 1000):
                raise RuntimeError(f"Frame {frame} has size {pic.size}, expected 800x1000")
            pic.verify()
    compare = ROOT / "out" / "compare"
    compare.mkdir(parents=True, exist_ok=True)
    for shot, frame in SHOT_FRAMES.items():
        canvas = Image.new("RGB", (1600, 1056), "#202020")
        draw = ImageDraw.Draw(canvas)
        draw.text((12, 14), f"{shot} | ORIGINAL | {label(frame)}", fill="white", font=font(25))
        draw.text((812, 14), f"{shot} | R4 GREYBOX | {label(frame)}", fill="white", font=font(25))
        paste_fit(canvas, ref_frame("original", frame), (0, 56, 800, 1000))
        paste_fit(canvas, film_frame(frame), (800, 56, 800, 1000))
        canvas.save(compare / f"K2_006A01_g1_flail_{shot}_sidebyside.png")
    selected = [1, 16, 31, 46, 61, 91, 106, 121, 151, 181, 226, 270]
    for name, w, h, header in [("keyframes_contact.png", 320, 400, 32),
                                ("smallscreen_contact.png", 160, 200, 26)]:
        canvas = Image.new("RGB", (4 * w, 3 * (h + header)), "#202020")
        draw = ImageDraw.Draw(canvas)
        for index, frame in enumerate(selected):
            x, y = (index % 4) * w, (index // 4) * (h + header)
            draw.text((x + 5, y + 4), label(frame), fill="white", font=font(18 if w == 320 else 13))
            paste_fit(canvas, film_frame(frame), (x, y + header, w, h))
        canvas.save(ROOT / "qa" / name)
    return compare


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--reference-only", action="store_true")
    action.add_argument("--package", action="store_true")
    args = parser.parse_args()
    if args.reference_only:
        extract_references()
        print(make_reference_contact())
    else:
        for frame in SHOT_FRAMES.values():
            if not ref_frame("original", frame).is_file():
                raise RuntimeError("Run --reference-only before --package")
        print(package_outputs())


if __name__ == "__main__":
    main()
