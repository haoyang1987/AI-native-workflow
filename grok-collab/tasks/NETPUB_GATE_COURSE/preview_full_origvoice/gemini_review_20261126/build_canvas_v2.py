#!/usr/bin/env python3
"""Build v2 canvases: page numbers 1-24, p3/p8 notes, p23 card title.
Sources are copies of film canvases; originals are not overwritten."""
from __future__ import annotations
from pathlib import Path
from collections import Counter
import shutil
import json

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

SRC = Path("/workspace/tasks/NETPUB_GATE_COURSE/preview_full_origvoice/alignment")
DST = Path("/workspace/tasks/NETPUB_GATE_COURSE/preview_full_origvoice/gemini_review_20261126/canvas_v2")
QA = Path("/tmp/netpub_v2/qa")
FONT_W3 = Path("/home/box/.local/share/fonts/netpub-tencent/腾讯体 W3.ttf")
FONT_W7 = Path("/home/box/.local/share/fonts/netpub-tencent/腾讯体 W7.ttf")

DST.mkdir(parents=True, exist_ok=True)
QA.mkdir(parents=True, exist_ok=True)

# --- digit sprite extraction ---
# Current footer numbers on content pages (video page -> printed number)
CURRENT = {
    2: 3, 3: 4, 4: 5, 5: 6, 6: 7, 7: 8, 8: 9,
    9: 10, 10: 11, 11: 12, 12: 13, 13: 14, 14: 15,
    15: 16, 16: 17, 17: 18, 18: 19, 19: 20, 20: 21,
    21: 22, 22: 17, 23: 24,
}

RIGHT_EDGE = 1754  # typical right ink edge
SEARCH = (1710, 886, 1768, 910)  # x0,y0,x1,y1


def load(i: int) -> Image.Image:
    return Image.open(SRC / f"canvas{i}.png").convert("RGB")


def ink_mask(arr: np.ndarray, thresh: int = 225) -> np.ndarray:
    return (arr[:, :, 0] < thresh) & (arr[:, :, 1] < thresh) & (arr[:, :, 2] < thresh)


def find_number_bbox(im: Image.Image, thresh: int = 225):
    x0, y0, x1, y1 = SEARCH
    arr = np.array(im.crop((x0, y0, x1, y1)))
    ink = ink_mask(arr, thresh)
    ys, xs = np.where(ink)
    if len(xs) == 0:
        return None
    return xs.min() + x0, ys.min() + y0, xs.max() + x0, ys.max() + y0


def extract_rgba_digit_from_bbox(im: Image.Image, box, pad=1):
    """Crop number/digit with white made transparent; keep antialiasing."""
    x0, y0, x1, y1 = box
    x0, y0 = x0 - pad, y0 - pad
    x1, y1 = x1 + pad, y1 + pad
    crop = im.crop((x0, y0, x1 + 1, y1 + 1)).convert("RGBA")
    arr = np.array(crop)
    # alpha: more transparent as closer to white
    rgb = arr[:, :, :3].astype(np.int16)
    # distance from white
    dist = 255 - rgb.min(axis=2)
    alpha = np.clip(dist * 3, 0, 255).astype(np.uint8)
    # keep original rgb for antialiased gray pixels
    arr[:, :, 3] = alpha
    return Image.fromarray(arr), (x0, y0, x1, y1)


def split_two_digits(im: Image.Image, box):
    """Split a two-digit bbox into left/right glyph bboxes using an x-gap or midpoint."""
    x0, y0, x1, y1 = box
    arr = np.array(im.crop((x0, y0, x1 + 1, y1 + 1)))
    ink = ink_mask(arr)
    proj = ink.any(axis=0)
    # find a gap in the middle third
    w = proj.shape[0]
    mid0, mid1 = w // 3, 2 * w // 3
    gap_start = None
    best = None
    i = 0
    while i < w:
        if not proj[i]:
            j = i
            while j < w and not proj[j]:
                j += 1
            length = j - i
            # gap strictly inside
            if i > 1 and j < w - 1:
                cand = (length, i, j)
                if best is None or (mid0 <= i < mid1 and cand[0] >= 0):
                    # prefer gap near center
                    center_dist = abs((i + j) / 2 - w / 2)
                    score = (0 if mid0 <= (i + j) / 2 <= mid1 else 50) + center_dist - length
                    if best is None or score < best[0]:
                        best = (score, i, j)
            i = j
        else:
            i += 1
    if best is None:
        split = w // 2
        left = (x0, y0, x0 + split - 1, y1)
        right = (x0 + split, y0, x1, y1)
        return left, right
    _, gs, ge = best
    # left ink end before gap, right start after
    left = (x0, y0, x0 + gs - 1, y1)
    right = (x0 + ge, y0, x1, y1)
    # tighten each
    def tighten(b):
        a = np.array(im.crop((b[0], b[1], b[2] + 1, b[3] + 1)))
        ink = ink_mask(a)
        ys, xs = np.where(ink)
        if len(xs) == 0:
            return b
        return (xs.min() + b[0], ys.min() + b[1], xs.max() + b[0], ys.max() + b[1])
    return tighten(left), tighten(right)


def collect_glyphs():
    """Return dict digit_char -> RGBA image (tight + 1px pad)."""
    glyphs = {}
    sources = {}
    # single digits 3-9 from pages 2-8
    for page, num in [(2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9)]:
        im = load(page)
        box = find_number_bbox(im)
        img, _ = extract_rgba_digit_from_bbox(im, box)
        glyphs[str(num)] = img
        sources[str(num)] = f"p{page}:{num}"
    # two-digit sources
    # 10 -> 1, 0
    im = load(9)
    box = find_number_bbox(im)
    b1, b0 = split_two_digits(im, box)
    glyphs["1"], _ = extract_rgba_digit_from_bbox(im, b1)
    glyphs["0"], _ = extract_rgba_digit_from_bbox(im, b0)
    sources["1"] = f"p9:10-left {b1}"
    sources["0"] = f"p9:10-right {b0}"
    # 2 from the RIGHT of "12" (p11). Left of "12" is "1".
    im = load(11)
    box = find_number_bbox(im)  # 12
    b1, b2 = split_two_digits(im, box)
    glyphs["2"], _ = extract_rgba_digit_from_bbox(im, b2)
    sources["2"] = f"p11:12-right {b2}"
    sources["2_split_left_should_be_1"] = str(b1)
    # spacing: gap between 1 and 0 on page 9
    gap = b0[0] - b1[2]  # start of 0 minus end of 1
    # also measure 1 width vs 0
    info = {
        "sources": sources,
        "gap_10": gap,
        "b1": b1,
        "b0": b0,
        "page9_box": box,
        "sizes": {k: v.size for k, v in glyphs.items()},
    }
    return glyphs, info


def erase_old_number(im: Image.Image) -> Image.Image:
    """Fill the footer number area with white, leaving the hairline and icon untouched."""
    out = im.copy()
    # white rectangle covering typical number area, below hairline (hairline ~ y=876)
    # y=886-910, x=1720-1762 is safe (right margin, no icon)
    draw = ImageDraw.Draw(out)
    draw.rectangle((1720, 886, 1764, 912), fill=(255, 255, 255))
    return out


def paste_number(im: Image.Image, glyphs, text: str, gap: int, right_edge: int = RIGHT_EDGE) -> Image.Image:
    """Right-align sprites so last digit's ink right edge ~ right_edge."""
    out = im.copy()
    # build a row
    parts = [glyphs[ch] for ch in text]
    # compute total width with gaps
    widths = [p.size[0] for p in parts]
    # gap is between ink boxes, but sprites already have 1px pad. Use measured gap
    # between tight boxes, then account for pad: each sprite has pad=1 so
    # adjacent sprites should be placed with (gap - 2) extra? We'll place by
    # ink tight alignment.
    # Simpler: paste right-to-left, using each sprite's actual width and a fixed advance.
    # Measure advance from the "10" pair later after seeing sizes.
    # For now: place with `gap` as pixels between tight ink, sprites include 1px pad
    # so offset between sprite lefts = width_left - 2*pad + gap + 0? 
    # If pad=1, sprite width = ink_w+2. Distance from left-ink-start to next-ink-start
    # = ink_w + gap. Sprite paste x advance = (ink_w+2) + gap - 2 = ink_w + gap.
    # That's sprite_w + gap - 2.
    pad = 1
    # vertical: align bottoms of ink. We'll paste so sprite bottoms share a baseline.
    # Original digits sit at y around 890-905. Use a common top from first collected.
    # Let's align the bottom of each sprite (all cropped with same y pad from ink bottom).
    # We'll compute y so that ink bottom ~ 905 (typical).
    # Actually sprites include pad around tight ink, so if we place sprite such that
    # sprite.bottom = 905+pad = 906, ink bottom = 905.
    baseline_bottom = 905 + pad  # sprite bottom
    # right edge: last sprite's ink right = right_edge, sprite right = right_edge + pad
    x_right = right_edge + pad + 1  # exclusive? sprite crop is (x0, y0, x1+1, y1+1) so width=x1-x0+1
    # We'll paste with the last sprite's right at right_edge+pad+1 (PIL paste x is left)
    xs = []
    cursor = x_right
    for p in reversed(parts):
        left = cursor - p.size[0]
        xs.append(left)
        cursor = left + pad  # remove right pad of this, then
        cursor = left + pad - (gap - 1) if gap else left
        # wait, let's do cleaner:
        # after placing this glyph, next (to the left) should end at:
        # this_ink_left - gap - 1? 
        # this ink left = paste_x + pad
        # prev ink right = this ink left - gap - 1? If gap is 2 empty pixels between ink:
        # prev_ink_right + 1 + gap = this_ink_left  => prev_ink_right = this_ink_left - gap - 1
        # prev sprite right = prev_ink_right + pad + 1 (because crop end is x1+1 and x1 is ink max)
        # This is getting messy. Use ink-based placement.
    # Redo properly below in the caller after I print sizes.
    return out  # placeholder


def compose_number(im: Image.Image, glyphs, text: str, gap: int, right_edge: int, ink_bottom: int) -> Image.Image:
    out = im.copy()
    # Get tight ink rect of each glyph (alpha>0)
    infos = []
    for ch in text:
        g = glyphs[ch]
        a = np.array(g)
        ys, xs = np.where(a[:, :, 3] > 40)
        infos.append((g, xs.min(), ys.min(), xs.max(), ys.max()))
    # place from right
    cursor_ink_right = right_edge
    placements = []
    for g, ix0, iy0, ix1, iy1 in reversed(infos):
        # we want ink right (paste_x + ix1) = cursor_ink_right
        paste_x = cursor_ink_right - ix1
        # ink bottom (paste_y + iy1) = ink_bottom
        paste_y = ink_bottom - iy1
        placements.append((paste_x, paste_y, g))
        # next digit to the left: its ink right = this ink left - gap
        this_ink_left = paste_x + ix0
        cursor_ink_right = this_ink_left - gap - 1
    for x, y, g in reversed(placements):
        out.paste(g, (x, y), g)
    return out, placements


def add_note(im: Image.Image, text: str) -> Image.Image:
    """Small annotation in the white band above the footer hairline (y≈828-875)."""
    out = im.copy()
    font = ImageFont.truetype(str(FONT_W7), 18)
    # measure text
    dummy = ImageDraw.Draw(out)
    bbox = dummy.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    # padding
    pad_x, pad_y = 12, 5
    box_w, box_h = tw + pad_x * 2, th + pad_y * 2
    # center in content area x=144..1776, vertical in 832-872
    cx = (144 + 1776) // 2
    x0 = cx - box_w // 2
    y0 = 836
    x1 = x0 + box_w
    y1 = y0 + box_h
    # keep inside the white band
    assert y1 < 875, (y0, y1)
    # rounded cream pill
    overlay = Image.new("RGBA", out.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    fill = (255, 246, 229, 255)
    outline = (210, 160, 80, 255)
    od.rounded_rectangle((x0, y0, x1, y1), radius=8, fill=fill, outline=outline, width=1)
    out = out.convert("RGBA")
    out = Image.alpha_composite(out, overlay)
    d = ImageDraw.Draw(out)
    # text position: Pillow textbbox offset
    tx = x0 + pad_x - bbox[0]
    ty = y0 + pad_y - bbox[1]
    d.text((tx, ty), text, font=font, fill=(90, 55, 16, 255))
    return out.convert("RGB")


def replace_card_title(im: Image.Image) -> Image.Image:
    """Replace 系统 with 技能 on card 05 only."""
    out = im.copy()
    # measured: 系统 ink x=413-451, y=646-671, bg=(242,246,253)
    bg = (242, 246, 253)
    # cover a slightly padded box, not overlapping 新 (ends 411)
    # 新: 393-411, 系: 413-430, 统: 433-451
    cover = (412, 644, 454, 674)
    draw = ImageDraw.Draw(out)
    draw.rectangle(cover, fill=bg)
    font = ImageFont.truetype(str(FONT_W7), 19)
    # Solid strokes of neighbouring title chars are dark navy, not the bright
    # brand blue used on the cover. Sampled core of 「新」「装」≈ (0, 28, 76).
    fill = (0, 28, 76)
    target_left = 413
    target_top = 646
    best = None
    for y in range(628, 652):
        tmp = Image.new("RGB", (80, 50), bg)
        ImageDraw.Draw(tmp).text((10, y - 640), "技能", font=font, fill=fill)
        a = np.array(tmp)
        # ink: clearly darker than card bg
        ink = (a[:, :, 2] < 180) & (a[:, :, 0] < 80)
        ys, xs = np.where(ink)
        if len(xs) == 0:
            continue
        # tmp x=10 corresponds to canvas x=413 when paste at 413-10=403? 
        # We'll compute the text's ink left relative to the draw x.
        ink_left_rel = xs.min() - 10  # usually slightly >0 or <0 due to font bearing
        ink_top = ys.min() + 640
        score = abs(ink_top - target_top)
        if best is None or score < best[0]:
            best = (score, y, ink_top, ink_left_rel, xs.max() - 10, ys.max() + 640)
    y = best[1]
    # draw so that ink left lands on 413: draw_x + ink_left_rel = 413
    draw_x = target_left - best[3]
    ImageDraw.Draw(out).text((draw_x, y), "技能", font=font, fill=fill)
    best = best + (draw_x,)
    return out, best


def main():
    glyphs, info = collect_glyphs()
    print("GLYPHS", info)
    # save glyph previews
    sheet = Image.new("RGBA", (400, 80), (255, 255, 255, 255))
    x = 8
    for ch in "0123456789":
        g = glyphs[ch]
        sheet.paste(g, (x, 20), g)
        x += g.size[0] + 8
        g.save(QA / f"glyph_{ch}.png")
    sheet.resize((sheet.size[0] * 4, sheet.size[1] * 4), Image.Resampling.NEAREST).save(QA / "glyphs_x4.png")

    # measure typical ink bottom and right from several pages
    rights, bottoms, gaps = [], [], []
    for p, num in CURRENT.items():
        im = load(p)
        box = find_number_bbox(im)
        rights.append(box[2])
        bottoms.append(box[3])
        if num >= 10:
            b1, b2 = split_two_digits(im, box)
            gaps.append(b2[0] - b1[2] - 1)
    print("rights", Counter(rights), "min/max", min(rights), max(rights))
    print("bottoms", Counter(bottoms), "min/max", min(bottoms), max(bottoms))
    print("gaps", gaps, "median", sorted(gaps)[len(gaps)//2] if gaps else None)

    # Use mode right and bottom
    right_edge = Counter(rights).most_common(1)[0][0]
    ink_bottom = Counter(bottoms).most_common(1)[0][0]
    gap = sorted(gaps)[len(gaps)//2]
    print("using right_edge", right_edge, "ink_bottom", ink_bottom, "gap", gap)

    # Process all pages
    notes = {
        3: "注：本页表内原例数值待核，未改表内数字。",
        8: "注：本图最高一键10次，口播另举50次档。",
    }
    report_placements = {}
    for i in range(1, 25):
        im = load(i)
        actions = []
        if i in CURRENT:
            # should become i
            new = str(i)
            old = str(CURRENT[i])
            if new != old:
                im = erase_old_number(im)
                im, places = compose_number(im, glyphs, new, gap, right_edge, ink_bottom)
                actions.append(f"pagenum {old}->{new} places={places}")
            else:
                actions.append(f"pagenum already {new}")
        else:
            actions.append("no footer number (cover or endcard)")
        if i in notes:
            im = add_note(im, notes[i])
            actions.append("added note")
        if i == 23:
            im, best = replace_card_title(im)
            actions.append(f"card05 系统->技能 best={best}")
        dest = DST / f"canvas{i}.png"
        im.save(dest, "PNG")
        report_placements[i] = actions
        print(f"wrote {dest.name}: {actions}")
        # QA crops
        if i in CURRENT or i in (1, 24):
            im.crop((1688, 870, 1776, 918)).resize((88 * 4, 48 * 4), Image.Resampling.NEAREST).save(QA / f"p{i:02d}_num_x4.png")
        if i in notes:
            im.crop((144, 800, 1776, 918)).save(QA / f"p{i:02d}_note.png")
        if i == 23:
            im.crop((200, 635, 700, 680)).resize((500 * 3, 45 * 3), Image.Resampling.NEAREST).save(QA / "p23_title_x3.png")
            im.crop((144, 500, 1000, 900)).save(QA / "p23_card05_full.png")

    (DST / "build_log.json").write_text(json.dumps({
        "info": {k: (str(v) if not isinstance(v, dict) else {kk: str(vv) for kk, vv in v.items()}) for k, v in info.items()},
        "right_edge": int(right_edge),
        "ink_bottom": int(ink_bottom),
        "gap": int(gap),
        "actions": report_placements,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE", DST)


if __name__ == "__main__":
    main()
