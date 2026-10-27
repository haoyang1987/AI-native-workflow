# -*- coding: utf-8 -*-
"""v3e r1: CMP with numbered keypoint markers on panorama + STATUS/SHA."""
import hashlib, json, os, math, sys
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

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
    for p in [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\simhei.ttf", r"C:\Windows\Fonts\arial.ttf"]:
        if os.path.exists(p):
            try: return ImageFont.truetype(p, sz)
            except Exception: pass
    return ImageFont.load_default()

failures = []
for p in [PAN, W/"K2_SCN01_modules_v3e.blend", W/"K2_SCN01_assembled_v3e.blend", META]:
    if not p.exists() or p.stat().st_size < 500:
        failures.append(f"missing_or_tiny:{p.name}")

meta = {}
if META.exists():
    meta = json.loads(META.read_text(encoding="utf-8"))

# greyscale check
if PAN.exists():
    im = Image.open(PAN).convert("RGB")
    px = list(im.getdata())
    sample = px[:: max(1, len(px)//4000)]
    md = max(abs(r-g)+abs(g-b)+abs(r-b) for r,g,b in sample)
    if md > 40:
        failures.append(f"panorama_color_diff={md}")
    print("PAN", im.size, "rgb_diff", md)

# project world -> image using same ortho camera math as assemble
# Blender ortho: ortho_scale = full width of view; aspect = res_x/res_y
# Camera looks at TARGET with az=-20 dep=55; screen coords via look rotation

def world_to_pan_px(xw, yw, zw, cam):
    """Approximate projection matching Blender ortho look_at -Z/Y."""
    import math
    target = cam["target"]; ortho = float(cam["ortho_scale"])
    az = math.radians(float(cam["azimuth_deg"])); dep = math.radians(float(cam["depression_deg"]))
    # camera location
    H = 70.0
    cl = (
        target[0] + H*math.cos(az),
        target[1] + H*math.sin(az),
        target[2] + H*math.tan(dep),
    )
    # build camera basis: forward = normalize(target-cam), up approx Z then re-ortho
    fx,fy,fz = target[0]-cl[0], target[1]-cl[1], target[2]-cl[2]
    fl = math.sqrt(fx*fx+fy*fy+fz*fz)+1e-9
    fx,fy,fz = fx/fl, fy/fl, fz/fl
    # right = forward × world_up(0,0,1)  — Blender track -Z with Y up is different;
    # use: right = normalize(cross(forward, (0,0,1))); up = cross(right, forward)
    rx,ry,rz = fy*1 - fz*0, fz*0 - fx*1, fx*0 - fy*0  # cross(f, up_z)? wait cross(f,(0,0,1))=(fy,-fx,0)
    rx,ry,rz = fy, -fx, 0.0
    rl = math.sqrt(rx*rx+ry*ry+rz*rz)+1e-9
    rx,ry,rz = rx/rl, ry/rl, rz/rl
    ux,uy,uz = ry*fz-rz*fy, rz*fx-rx*fz, rx*fy-ry*fx
    # vector from cam to point
    dx,dy,dz = xw-cl[0], yw-cl[1], zw-cl[2]
    # camera space: Blender camera looks down local -Z; X right, Y up
    # local_x = dot(d, right); local_y = dot(d, up)
    lx = dx*rx + dy*ry + dz*rz
    ly = dx*ux + dy*uy + dz*uz
    # ortho: NDC x = 2*lx/ortho, y = 2*ly/(ortho/aspect) with aspect=w/h
    Wpx, Hpx = 1920, 1080
    aspect = Wpx/Hpx
    ndc_x = (2.0 * lx) / ortho
    ndc_y = (2.0 * ly) / (ortho / aspect)
    px = (ndc_x * 0.5 + 0.5) * Wpx
    py = (1.0 - (ndc_y * 0.5 + 0.5)) * Hpx
    return px, py

# CMP
if PAN.exists() and LAY.exists():
    left = Image.open(LAY).convert("RGB")
    right = Image.open(PAN).convert("RGB")
    # annotate keypoints on RIGHT copy
    cam = meta.get("camera", {"target":[18.0,16.0,0.5],"ortho_scale":82,"azimuth_deg":-20,"depression_deg":55})
    kps = meta.get("keypoints_world", {})
    labels = {
        "10_spawn":"⑩进场",
        "11_safe_extract":"⑪撤离",
        "12_hot_extract":"⑫撤离",
        "7_main_house":"⑦主屋",
        "4_police":"④警局",
        "5_warehouse":"⑤仓库",
        "6_clinic":"⑥诊所",
    }
    draw = ImageDraw.Draw(right)
    fnum = font(22)
    for key, lab in labels.items():
        if key not in kps: continue
        xw,yw,zw = kps[key]
        px,py = world_to_pan_px(xw,yw,zw,cam)
        px=int(px); py=int(py)
        # clamp into frame with note
        on = 0 <= px < right.width and 0 <= py < right.height
        px=max(8,min(right.width-8,px)); py=max(8,min(right.height-8,py))
        r=14
        draw.ellipse([px-r,py-r,px+r,py+r], outline=(230,230,230), width=2)
        # thin leader line
        draw.line([(px,py),(px+28,py-22)], fill=(200,200,200), width=2)
        draw.text((px+30,py-34), lab, font=fnum, fill=(240,240,240))
        print("mark", key, "px", px, py, "on_frame", on)

    H = 1080
    def fit_h(im, H):
        w = int(im.width * H / im.height)
        return im.resize((w, H), Image.Resampling.LANCZOS)
    L = fit_h(left, H); R = fit_h(right, H)
    gap = 16; title_h = 48
    canvas = Image.new("RGB", (L.width + gap + R.width, H + title_h), (24, 26, 30))
    d = ImageDraw.Draw(canvas)
    f = font(26)
    d.text((12, 10), "LAYOUT v3e r1", font=f, fill=(230,230,230))
    d.text((L.width + gap + 12, 10), "PANORAMA v3e r1  55°/-20°  编号仅对照", font=f, fill=(230,230,230))
    canvas.paste(L, (0, title_h))
    canvas.paste(R, (L.width + gap, title_h))
    canvas.save(CMP)
    print("CMP", canvas.size)
else:
    failures.append("cmp_inputs_missing")

# read codex retry log if any
retry_log = []
att = W / "logs" / "attempts.log"
if att.exists():
    retry_log = att.read_text(encoding="utf-8", errors="replace").splitlines()

deliver = [
    "K2_SCN01_modules_v3e.blend",
    "K2_SCN01_assembled_v3e.blend",
    "K2_SCN01_street_grey_panorama_v3e.png",
    "CMP_layout_vs_panorama_v3e.png",
    "module_checklist_v3e.json",
    "layout_metrics_v3e.json",
]
existing = {}
for name in deliver:
    p = W / name
    if p.exists():
        existing[name] = sha(p)
    else:
        failures.append(f"no_sha:{name}")

status = f"""# K2_SCN01 v3e r1 街区灰模 STATUS

## 结论
failures={len(failures)} {'PASS' if not failures else 'NEED_FIX'}

## Codex 重试记录（UTC+8）
见 `logs/attempts.log` 与下方摘要：
""" + ("\n".join(f"- {line}" for line in retry_log) if retry_log else "- （finalize 时尚未写入，由外层批处理补）") + f"""

## 交付
| 文件 | SHA256 |
|------|--------|
""" + "\n".join(f"| {k} | {v} |" for k,v in existing.items()) + f"""

## 参数
- 灰阶：墙 0.78/0.66，地 0.38/0.30；物资 L=0.42 圆筒 / M=0.16 方盒 / H=0.08 菱锥
- v2.3 主屋：(12,0) 冻结，含 SIGN_ASH
- 镜头：55°/-20°；target≈(17.5,15.5,0.5)；ortho_scale≈68（扩画避免切边）
- CMP：全景上细线标注 ⑩⑪⑫⑦④⑤⑥

## 偏差
- 街道为 LAYOUT 多边形填充近似，非样条马路
- 墙段折线近似建筑轮廓
- failures：{failures if failures else '无'}
"""
STATUS.write_text(status, encoding="utf-8")
existing["STATUS.md"] = sha(STATUS)
lines = [f"{existing[n]}  {n}" for n in list(deliver)+["STATUS.md"] if n in existing]
for sp in sorted((W/"scripts").glob("*.py")) if (W/"scripts").exists() else []:
    lines.append(f"{sha(sp)}  scripts/{sp.name}")
SUMS.write_text("\n".join(lines)+"\n", encoding="utf-8")
print("STATUS failures", len(failures))
for l in lines: print(l)
