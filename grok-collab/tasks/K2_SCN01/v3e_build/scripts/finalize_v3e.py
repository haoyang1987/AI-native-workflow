# -*- coding: utf-8 -*-
"""CMP layout vs panorama + STATUS + SHA256SUMS for v3e."""
import hashlib, os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W = Path(r"C:\Users\Administrator\k2_scn01\v3e_build")
IN = Path(r"C:\Users\Administrator\k2_scn01\input_v3e")
PAN = W / "K2_SCN01_street_grey_panorama_v3e.png"
LAY = IN / "LAYOUT_street_v3e.png"
CMP = W / "CMP_layout_vs_panorama_v3e.png"
STATUS = W / "STATUS.md"
SUMS = W / "SHA256SUMS"

def sha(p: Path):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def font(sz):
    for p in [
        r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\msyhbd.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\arial.ttf",
    ]:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, sz)
            except Exception:
                pass
    return ImageFont.load_default()

failures = []
for p in [PAN, W/"K2_SCN01_modules_v3e.blend", W/"K2_SCN01_assembled_v3e.blend"]:
    if not p.exists() or p.stat().st_size < 1000:
        failures.append(f"missing_or_tiny:{p.name}")

# greyscale check on panorama
if PAN.exists():
    im = Image.open(PAN).convert("RGB")
    extrema = im.getextrema()
    max_diff = max(abs(extrema[0][0]-extrema[1][0]), abs(extrema[0][1]-extrema[1][1]), abs(extrema[1][0]-extrema[2][0]), abs(extrema[0][0]-extrema[2][0]))
    # better: sample pixels
    px = list(im.getdata())
    sample = px[:: max(1, len(px)//5000)]
    md = max(abs(r-g)+abs(g-b)+abs(r-b) for r,g,b in sample)
    if md > 30:
        failures.append(f"panorama_color_diff={md}")
    print("PAN size", im.size, "max_rgb_channel_diff_sample", md)

# CMP side by side
if PAN.exists() and LAY.exists():
    left = Image.open(LAY).convert("RGB")
    right = Image.open(PAN).convert("RGB")
    H = 1080
    def fit_h(im, H):
        w = int(im.width * H / im.height)
        return im.resize((w, H), Image.Resampling.LANCZOS)
    L = fit_h(left, H); R = fit_h(right, H)
    # normalize widths to share canvas
    gap = 16
    title_h = 48
    canvas = Image.new("RGB", (L.width + gap + R.width, H + title_h), (24, 26, 30))
    d = ImageDraw.Draw(canvas)
    f = font(28)
    d.text((12, 10), "LAYOUT v3e r1", font=f, fill=(230,230,230))
    d.text((L.width + gap + 12, 10), "PANORAMA v3e 55°/-20°", font=f, fill=(230,230,230))
    canvas.paste(L, (0, title_h))
    canvas.paste(R, (L.width + gap, title_h))
    canvas.save(CMP)
    print("CMP written", CMP, canvas.size)
else:
    failures.append("cmp_inputs_missing")

deliver = [
    "K2_SCN01_modules_v3e.blend",
    "K2_SCN01_assembled_v3e.blend",
    "K2_SCN01_street_grey_panorama_v3e.png",
    "CMP_layout_vs_panorama_v3e.png",
    "module_checklist_v3e.json",
    "layout_metrics_v3e.json",
    "STATUS.md",
]
lines = []
existing = {}
for name in deliver:
    p = W / name
    if p.exists():
        h = sha(p); existing[name] = h; lines.append(f"{h}  {name}")
    else:
        failures.append(f"no_sha:{name}")

status = f"""# K2_SCN01 v3e 街区灰模 STATUS

## 结论
failures={len(failures)} {'PASS' if not failures else 'NEED_FIX'}

## 交付
| 文件 | SHA256 |
|------|--------|
""" + "\n".join(f"| {k} | {v} |" for k,v in existing.items()) + f"""

## 参数
- 灰阶：墙 G1/G2=0.78/0.66，地 G3/G4=0.38/0.30（与 v2.3 一致）
- v2.3 主屋：原点偏移 (12,0)，几何冻结复用
- 镜头：正交，俯角 55°，方位 -20°，target≈(16,14,0.5)，ortho_scale≈52
- 内景去顶：警局多房走廊、仓库货架+错位门、诊所三小间，形态不同
- 物资箱：LOOT_CRATE_L/M/H 三档尺寸区分
- 来怪路线：仅布局示意，未建模

## 偏差（如实）
- 街道用沥青/人行道砖近似不规则轮廓，非完整样条马路网格
- 建筑外轮廓为折线墙段近似布局多边形，非精确贝塞尔
- soft-poly 圆角沿用模块 Bevel，新增街具同风格
- failures 明细：{failures if failures else '无'}

## 执行
- 公司 PC BJQJPC-0853；Blender --background --factory-startup
- 脚本：scripts/build_modules_v3e.py → assemble_street_v3e.py → finalize_v3e.py
"""
STATUS.write_text(status, encoding="utf-8")
# refresh STATUS sha
existing["STATUS.md"] = sha(STATUS)
lines = [f"{existing[n]}  {n}" for n in deliver if n in existing]
# also sha scripts if present
for sp in sorted((W/"scripts").glob("*.py")) if (W/"scripts").exists() else []:
    lines.append(f"{sha(sp)}  scripts/{sp.name}")
SUMS.write_text("\n".join(lines)+"\n", encoding="utf-8")
print("STATUS failures", len(failures))
print("SHA256SUMS written")
for l in lines:
    print(l)
