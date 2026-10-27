# -*- coding: utf-8 -*-
"""v3e r5 finalize: CMP uses Blender-projected px; bigger labels; north arrow."""
import hashlib, json, os, math, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

W = Path(r"C:\Users\Administrator\k2_scn01\v3e_build")
IN = Path(r"C:\Users\Administrator\k2_scn01\input_v3e")
PAN = W / "K2_SCN01_street_grey_panorama_v3e.png"
LAY = IN / "LAYOUT_street_v3e.png"
CMP = W / "CMP_layout_vs_panorama_v3e.png"
META = W / "layout_metrics_v3e.json"
STATUS = W / "STATUS.md"
SUMS = W / "SHA256SUMS"

def sha(p: Path):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def font(sz):
    for p in [r"C:\Windows\Fonts\msyhbd.ttc", r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\simhei.ttf"]:
        if os.path.exists(p):
            try: return ImageFont.truetype(p, sz)
            except Exception: pass
    return ImageFont.load_default()

failures = []
for p in [PAN, W/"K2_SCN01_modules_v3e.blend", W/"K2_SCN01_assembled_v3e.blend", META]:
    if not p.exists() or p.stat().st_size < 500:
        failures.append(f"missing:{p.name}")

meta = json.loads(META.read_text(encoding="utf-8")) if META.exists() else {}

if PAN.exists():
    im = Image.open(PAN).convert("RGB")
    px = list(im.getdata())
    sample = px[:: max(1, len(px)//4000)]
    md = max(abs(r-g)+abs(g-b)+abs(r-b) for r,g,b in sample)
    if md > 40: failures.append(f"color_diff={md}")
    print("PAN", im.size, "rgb_diff", md)

labels = {
    "10_spawn": "10 进场",
    "11_safe_extract": "11 西撤离",
    "12_hot_extract": "12 东撤离",
    "7_main_house": "7 主屋",
    "4_police": "4 警局",
    "5_warehouse": "5 仓库",
    "6_clinic": "6 诊所",
}

if PAN.exists() and LAY.exists():
    left = Image.open(LAY).convert("RGB")
    right = Image.open(PAN).convert("RGB")
    draw = ImageDraw.Draw(right)
    fbig = font(36)
    fnote = font(28)
    kp = meta.get("keypoints_px", {})
    for key, lab in labels.items():
        info = kp.get(key)
        if not info:
            failures.append(f"no_px:{key}"); continue
        px, py = info["px"]
        px, py = int(px), int(py)
        on = info.get("on_frame", True)
        print("mark", key, "px", px, py, "on", on)
        px = max(20, min(right.width-20, px))
        py = max(20, min(right.height-20, py))
        r = 18
        draw.ellipse([px-r, py-r, px+r, py+r], outline=(245,245,245), width=3)
        # leader
        lx, ly = px+36, py-28
        draw.line([(px, py), (lx, ly)], fill=(230,230,230), width=3)
        # text bg
        bb = draw.textbbox((lx+4, ly-22), lab, font=fbig)
        pad=4
        draw.rectangle([bb[0]-pad, bb[1]-pad, bb[2]+pad, bb[3]+pad], fill=(20,22,28))
        draw.text((lx+4, ly-22), lab, font=fbig, fill=(250,250,250))

    # North arrow: from house-ish center toward layout_north projected point
    ninfo = kp.get("layout_north")
    cinfo = kp.get("7_main_house")
    if ninfo and cinfo:
        x0,y0 = cinfo["px"]; x1,y1 = ninfo["px"]
        draw.line([(x0,y0),(x1,y1)], fill=(200,220,255), width=3)
        ang = math.atan2(y1-y0, x1-x0)
        ah=22
        for da in (-0.45, 0.45):
            draw.line([(x1,y1),(x1-ah*math.cos(ang+da), y1-ah*math.sin(ang+da))], fill=(200,220,255), width=3)
        note = "布局北向(LAYOUT +Y)  镜头方位-20°致画面旋转"
        draw.rectangle([20, right.height-70, 20+780, right.height-18], fill=(20,22,28))
        draw.text((28, right.height-62), note, font=fnote, fill=(200,220,255))

    H = 1080
    def fit_h(im, H):
        w = int(im.width * H / im.height)
        return im.resize((w, H), Image.Resampling.LANCZOS)
    L = fit_h(left, H); R = fit_h(right, H)
    gap = 16; title_h = 52
    canvas = Image.new("RGB", (L.width + gap + R.width, H + title_h), (24, 26, 30))
    d = ImageDraw.Draw(canvas)
    ft = font(28)
    d.text((12, 12), "LAYOUT v3e r1（北向上）", font=ft, fill=(230,230,230))
    d.text((L.width + gap + 12, 12), "PANORAMA v3e r5  55°/-20°  标注=世界坐标投影", font=ft, fill=(230,230,230))
    canvas.paste(L, (0, title_h))
    canvas.paste(R, (L.width + gap, title_h))
    canvas.save(CMP)
    print("CMP", canvas.size)
else:
    failures.append("cmp_inputs_missing")

retry_log = []
att = W / "logs" / "attempts_r5.log"
if att.exists():
    retry_log = att.read_text(encoding="utf-8", errors="replace").splitlines()

deliver = [
    "K2_SCN01_modules_v3e.blend",
    "K2_SCN01_assembled_v3e.blend",
    "K2_SCN01_street_grey_panorama_v3e.png",
    "CMP_layout_vs_panorama_v3e.png",
    "K2_SCN01_closeup_police_v3e.png",
    "K2_SCN01_closeup_warehouse_v3e.png",
    "K2_SCN01_closeup_clinic_v3e.png",
    "module_checklist_v3e.json",
    "layout_metrics_v3e.json",
]
existing = {n: sha(W/n) for n in deliver if (W/n).exists()}
for n in deliver:
    if n not in existing: failures.append(f"no:{n}")

cam = meta.get("camera", {})
status = f"""# K2_SCN01 v3e r5 STATUS

## 结论
failures={len(failures)} {'PASS' if not failures else 'NEED_FIX'}

## Codex
""" + ("\n".join("- "+x for x in retry_log) if retry_log else "- （见 logs/attempts_r5.log）") + f"""

## 交付 SHA
| 文件 | SHA256 |
|------|--------|
""" + "\n".join(f"| {k} | {v} |" for k,v in existing.items()) + f"""

## 镜头
- 俯角 55° / 方位 -20°（不变）
- target={cam.get('target')} ortho_scale={cam.get('ortho_scale')} H_DIST={cam.get('H_DIST')}

## 街道分层
- 室内地板冻结 0.38/0.30；人行道 0.52；院子 0.46；车行道≈0.16；墙 1.2×0.5 @0.78/0.66
- 人行道挖建筑洞；画幅 1600×1290；近景三张 ortho≈25.5；CMP 阿拉伯数字+北向箭头

## 偏差
{failures if failures else '无（其余见人工自审）'}
"""
STATUS.write_text(status, encoding="utf-8")
existing["STATUS.md"] = sha(STATUS)
lines = [f"{existing[n]}  {n}" for n in list(deliver)+["STATUS.md"] if n in existing]
for sp in sorted((W/"scripts").glob("*.py")) if (W/"scripts").exists() else []:
    lines.append(f"{sha(sp)}  scripts/{sp.name}")
SUMS.write_text("\n".join(lines)+"\n", encoding="utf-8")
print("STATUS failures", len(failures))
for l in lines: print(l)
