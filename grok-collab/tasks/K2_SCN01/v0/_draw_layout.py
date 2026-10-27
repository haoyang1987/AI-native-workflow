#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2_SCN01 v0 ASH Studio 布局示意图 — 斜45°俯视切顶"""
from PIL import Image, ImageDraw, ImageFont
import math
import os

OUT = "/workspace/tasks/K2_SCN01/v0/layout_ash_studio_v0.png"
W, H = 1920, 1440  # 1080宽以上

# --- isometric helpers (2:1 classic) ---
def iso(x, y, z=0):
    """world meters -> screen; x right, y depth (into scene), z up"""
    sx = (x - y) * 28
    sy = (x + y) * 14 - z * 22
    return sx, sy

# origin offset for building placement
OX, OY = 780, 280

def P(x, y, z=0):
    sx, sy = iso(x, y, z)
    return (OX + sx, OY + sy)

def poly(pts):
    return [P(*p) if len(p) == 3 else P(p[0], p[1], 0) for p in pts]

# colors
BG = (28, 30, 38)
FLOOR1 = (72, 78, 92)      # front room gray
FLOOR2 = (110, 92, 70)     # back room warm
FLOOR_BR = (90, 50, 55)    # breakroom red-tint
STREET = (48, 52, 60)
SIDEWALK = (62, 66, 74)
WALL = (160, 165, 175)
WALL_IN = (130, 135, 145)
BREACH = (200, 90, 70)
DOOR = (90, 160, 210)
WINDOW = (100, 180, 220)
SQUAD = (80, 220, 140)
ENEMY_A = (255, 120, 80)
ENEMY_B = (255, 180, 60)
ENEMY_C = (255, 90, 160)
ENEMY_D = (180, 120, 255)
CAM = (255, 230, 80)
ARROW_SQUAD = (60, 230, 160)
TEXT = (235, 238, 245)
MUTED = (160, 168, 180)
PANEL = (36, 40, 50)
PANEL_BD = (70, 78, 95)
ASSUME = (255, 200, 80)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# fonts
def load_font(size):
    candidates = [
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJKsc-Regular.otf",
        "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/PingFang.ttc",
    ]
    for p in candidates:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    # try fc-list
    return ImageFont.load_default()

# find CJK font
import subprocess
r = subprocess.run(["fc-list", ":lang=zh", "file"], capture_output=True, text=True)
cjk = None
for line in r.stdout.splitlines():
    path = line.split(":")[0].strip()
    if path and os.path.exists(path):
        cjk = path
        break
print("CJK font:", cjk)

def F(size):
    if cjk:
        try:
            return ImageFont.truetype(cjk, size)
        except Exception:
            pass
    return load_font(size)

f_title = F(36)
f_h = F(22)
f_b = F(16)
f_s = F(13)
f_xs = F(11)

def text(xy, s, font=f_b, fill=TEXT, anchor="lt"):
    if "\n" in s:
        # multiline: manual layout, ignore exotic anchors beyond lt/mm approx
        lines = s.split("\n")
        sizes = [d.textbbox((0, 0), ln, font=font) for ln in lines]
        heights = [bb[3] - bb[1] for bb in sizes]
        widths = [bb[2] - bb[0] for bb in sizes]
        total_h = sum(heights) + 2 * (len(lines) - 1)
        if anchor == "mm":
            x0 = xy[0]
            y = xy[1] - total_h / 2
            for ln, w, h in zip(lines, widths, heights):
                d.text((x0 - w / 2, y), ln, font=font, fill=fill)
                y += h + 2
        elif anchor in ("ra", "rm"):
            x0 = xy[0]
            y = xy[1] if anchor == "ra" else xy[1] - total_h / 2
            for ln, w, h in zip(lines, widths, heights):
                d.text((x0 - w, y), ln, font=font, fill=fill)
                y += h + 2
        else:
            x0, y = xy
            for ln, h in zip(lines, heights):
                d.text((x0, y), ln, font=font, fill=fill)
                y += h + 2
    else:
        d.text(xy, s, font=font, fill=fill, anchor=anchor)

def filled_poly(pts3, fill, outline=None, width=1):
    pts = poly(pts3)
    d.polygon(pts, fill=fill, outline=outline)
    if outline and width > 1:
        d.line(pts + [pts[0]], fill=outline, width=width)

def wall_seg(a, b, h=2.4, fill=WALL, width=3):
    """draw a short wall ribbon between two ground points"""
    x0, y0 = a
    x1, y1 = b
    # top edge
    pts = [
        (x0, y0, 0), (x1, y1, 0), (x1, y1, h), (x0, y0, h)
    ]
    filled_poly(pts, fill, outline=(40, 42, 50), width=1)

def draw_floor_rect(x0, y0, x1, y1, fill, z=0):
    filled_poly([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], fill)

def arrow_iso(p0, p1, color, width=4, head=14, label=None, label_off=(0, -12)):
    """arrow from world p0 to p1 on ground"""
    a = P(p0[0], p0[1], p0[2] if len(p0) > 2 else 0.05)
    b = P(p1[0], p1[1], p1[2] if len(p1) > 2 else 0.05)
    d.line([a, b], fill=color, width=width)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    pL = (b[0] - head * math.cos(ang - 0.45), b[1] - head * math.sin(ang - 0.45))
    pR = (b[0] - head * math.cos(ang + 0.45), b[1] - head * math.sin(ang + 0.45))
    d.polygon([b, pL, pR], fill=color)
    if label:
        text((b[0] + label_off[0], b[1] + label_off[1]), label, f_s, color, "mm")

def dashed_line(p0, p1, color, width=2, dash=8, gap=6):
    a = P(*p0)
    b = P(*p1)
    dx, dy = b[0] - a[0], b[1] - a[1]
    dist = math.hypot(dx, dy) or 1
    ux, uy = dx / dist, dy / dist
    t = 0
    while t < dist:
        t2 = min(t + dash, dist)
        d.line([(a[0] + ux * t, a[1] + uy * t), (a[0] + ux * t2, a[1] + uy * t2)], fill=color, width=width)
        t += dash + gap

def circle_w(x, y, r_m, fill, outline=None, z=0.1):
    c = P(x, y, z)
    # approximate screen radius
    r = r_m * 18
    d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=fill, outline=outline)

# ===================== SCENE GEOMETRY (meters, 1m grid) =====================
# Building footprint: front room + back room along +Y (depth)
# X: 0..10 width; Y: 0..14 depth
# Front room R1: y 0..7 ; Back room R2: y 7..14
# Breakroom R1a: x 0..3, y 0..3 (inside front, SW corner)

BX0, BX1 = 0.0, 10.0
# front
FY0, FY1 = 0.0, 7.0
# back
BY0, BY1 = 7.0, 14.0
# breakroom
BRX0, BRX1 = 0.0, 3.2
BRY0, BRY1 = 0.0, 3.0

WH = 2.2  # wall height shown (cutaway low wall)

# --- outdoor street (right of building) ---
draw_floor_rect(10.5, -2, 18, 16, STREET)
draw_floor_rect(-2, -2.5, 10.5, 0, SIDEWALK)  # front sidewalk
draw_floor_rect(-2.5, 0, 0, 14, SIDEWALK)     # left strip
draw_floor_rect(10, -2, 10.5, 14, SIDEWALK)   # right sidewalk strip

# building floors
draw_floor_rect(BX0, FY0, BX1, FY1, FLOOR1)   # R1
draw_floor_rect(BX0, BY0, BX1, BY1, FLOOR2)   # R2
draw_floor_rect(BRX0, BRY0, BRX1, BRY1, FLOOR_BR)  # breakroom

# floor grid hints (1m)
def grid_floor(x0, y0, x1, y1, color=(255, 255, 255, 30)):
    for x in range(int(x0), int(x1) + 1):
        a, b = P(x, y0, 0.02), P(x, y1, 0.02)
        d.line([a, b], fill=(55, 58, 68), width=1)
    for y in range(int(y0), int(y1) + 1):
        a, b = P(x0, y, 0.02), P(x1, y, 0.02)
        d.line([a, b], fill=(55, 58, 68), width=1)

grid_floor(0, 0, 10, 14)

# --- exterior walls (low cutaway) ---
# Front wall y=0, with door opening x=3.5..6.5 and windows
# left segment
wall_seg((0, 0), (3.5, 0), WH, WALL)
# right segment
wall_seg((6.5, 0), (10, 0), WH, WALL)
# left wall x=0
wall_seg((0, 0), (0, 14), WH, WALL)
# right wall x=10 — with window gaps
wall_seg((10, 0), (10, 2.5), WH, WALL)
wall_seg((10, 4.5), (10, 9.5), WH, WALL)
wall_seg((10, 11.5), (10, 14), WH, WALL)
# back wall y=14
wall_seg((0, 14), (10, 14), WH, WALL)

# internal partition y=7, with breach x=3.5..6.5
wall_seg((0, 7), (3.5, 7), WH * 0.95, WALL_IN)
wall_seg((6.5, 7), (10, 7), WH * 0.95, WALL_IN)

# breakroom walls
wall_seg((3.2, 0), (3.2, 3.0), WH * 0.9, WALL_IN)
wall_seg((0, 3.0), (3.2, 3.0), WH * 0.9, WALL_IN)
# breakroom doorway on +x wall of BR: open 1.0..2.2 at y=3? actually door on east wall
# leave opening on east wall mid: skip wall_seg full — redraw with gap
# already drew full east wall; overlay opening mark

# --- openings markers ---
def opening_marker(x0, y0, x1, y1, color, label, z=0.15):
    a, b = P(x0, y0, z), P(x1, y1, z)
    d.line([a, b], fill=color, width=6)
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    text((mx, my - 14), label, f_s, color, "mm")

# Main door E1
opening_marker(3.5, 0, 6.5, 0, DOOR, "E1 正门双开")
# Breach B1
opening_marker(3.5, 7, 6.5, 7, BREACH, "B1 破墙口")
# Windows front
opening_marker(1.0, 0, 2.8, 0, WINDOW, "W1窗")
opening_marker(7.2, 0, 9.0, 0, WINDOW, "W2窗")
# Side windows right
opening_marker(10, 2.5, 10, 4.5, WINDOW, "W3窗")
opening_marker(10, 9.5, 10, 11.5, WINDOW, "W4窗")
# Breakroom door (on east wall of BR)
opening_marker(3.2, 1.0, 3.2, 2.2, DOOR, "E2隔间门")

# jagged breach visual
for i, (dx, dy) in enumerate([(-0.3, 0.15), (0.2, -0.2), (-0.15, 0.25), (0.25, -0.1)]):
    cx = 3.5 + i * 0.75
    circle_w(cx + dx, 7 + dy, 0.25, (180, 70, 55), None)

# --- furniture placeholders (gray boxes) ---
def furniture(x, y, w, dpth, h, fill, label=None):
    # box on floor
    pts = [(x, y, 0), (x + w, y, 0), (x + w, y + dpth, 0), (x, y + dpth, 0)]
    filled_poly(pts, fill)
    # simple top
    pts_t = [(x, y, h), (x + w, y, h), (x + w, y + dpth, h), (x, y + dpth, h)]
    filled_poly(pts_t, tuple(min(255, c + 25) for c in fill), outline=(30, 30, 35))
    if label:
        c = P(x + w / 2, y + dpth / 2, h)
        text(c, label, f_xs, MUTED, "mm")

G = (95, 98, 105)
# Front room workstations (3)
furniture(1.0, 4.0, 1.6, 0.8, 0.75, G, "工位")
furniture(4.2, 4.2, 1.6, 0.8, 0.75, G, "工位")
furniture(7.2, 4.0, 1.6, 0.8, 0.75, G, "工位")
# filing cabinets left
furniture(0.3, 3.5, 0.5, 1.2, 1.3, (85, 88, 95), "柜")
furniture(0.3, 5.0, 0.5, 1.2, 1.3, (85, 88, 95), "")
# fire/boxes corner
furniture(0.4, 0.3, 1.0, 0.8, 0.6, (120, 70, 50), "箱/火")
# Back room: sofa, desk, shelves, safe
furniture(1.0, 10.5, 2.4, 0.9, 0.8, (100, 85, 70), "沙发")
furniture(1.2, 11.6, 1.0, 0.6, 0.4, (90, 80, 65), "茶几")
furniture(6.5, 9.5, 2.2, 1.0, 0.75, (95, 80, 60), "办公桌")
furniture(0.3, 8.0, 0.5, 2.0, 1.8, (80, 75, 70), "书架")
furniture(0.3, 10.2, 0.5, 2.0, 1.8, (80, 75, 70), "")
furniture(8.8, 12.2, 0.9, 0.9, 1.2, (70, 90, 70), "保险柜")
furniture(8.5, 8.2, 0.6, 0.6, 0.9, (70, 110, 70), "盆栽")

# outdoor props
furniture(12.0, 3.0, 2.0, 4.5, 2.2, (70, 75, 55), "货柜")
furniture(14.5, 9.0, 2.2, 1.2, 1.2, (180, 150, 40), "黄车")
furniture(11.2, 11.5, 1.2, 0.8, 1.0, (60, 90, 60), "垃圾箱")
# trees
for tx, ty in [(-1.5, 2), (-1.5, 6), (-1.5, 11), (12, 0), (16, 14), (4, -1.8), (8, -1.8)]:
    circle_w(tx, ty, 0.9, (45, 100, 55), (30, 70, 40))
    text(P(tx, ty, 1.5), "树", f_xs, (180, 220, 180), "mm")

# fence hint left
for yi in range(0, 14, 2):
    wall_seg((-2.0, yi), (-2.0, yi + 1.5), 1.0, (120, 100, 70))

# ===================== SQUAD ROUTE =====================
# footprints path: door -> R1 center -> breach -> R2 center
route = [(5.0, -1.2), (5.0, 1.5), (5.0, 3.8), (5.0, 6.2), (5.0, 8.5), (5.0, 11.0)]
for i in range(len(route) - 1):
    arrow_iso(route[i], route[i + 1], ARROW_SQUAD, width=5, head=16)
text(P(5.8, 3.5, 0.5), "小队推进路线", f_b, ARROW_SQUAD, "lt")

# squad markers
circle_w(5.0, 4.2, 0.7, SQUAD, (20, 80, 40))
text(P(5.0, 4.2, 1.2), "小队①\n前厅集结", f_s, (20, 40, 30), "mm")
circle_w(5.0, 10.5, 0.7, SQUAD, (20, 80, 40))
text(P(5.0, 10.5, 1.2), "小队②\n后厅推进", f_s, (20, 40, 30), "mm")

# ===================== ENEMY WAVES (假设 multi-dir) =====================
# A: main door T0-3s
arrow_iso((5.0, -3.5), (5.0, -0.3), ENEMY_A, width=5, head=14)
text(P(6.8, -2.5, 0.3), "来怪A\n正门涌入\nT0–3s【假设】", f_s, ENEMY_A, "mm")
for i in range(4):
    circle_w(4.2 + i * 0.5, -2.8, 0.28, ENEMY_A, (100, 40, 20))

# B: left flank via breakroom / left (T2-6s) — from left outdoor through? 
# Use W1 area / breakroom side as flank — enemies from left sidewalk into front via imagined side, or through W1 after break
arrow_iso((-2.5, 2.0), (0.3, 2.0), ENEMY_B, width=5, head=14)
arrow_iso((0.5, 2.0), (2.0, 3.5), ENEMY_B, width=4, head=12)
text(P(-2.8, 3.5, 0.3), "来怪B\n左侧翼\n经隔间/W1\nT2–6s【假设】", f_s, ENEMY_B, "mm")
for i in range(3):
    circle_w(-2.0, 1.2 + i * 0.6, 0.25, ENEMY_B, (120, 80, 20))

# C: street right — through W3 / climb from container (T5-10s)
arrow_iso((14.5, 3.5), (10.3, 3.5), ENEMY_C, width=5, head=14)
text(P(15.5, 5.5, 0.3), "来怪C\n街道右侧\n经货柜→W3\nT5–10s【假设】", f_s, ENEMY_C, "mm")
for i in range(4):
    circle_w(13.5 + (i % 2) * 0.5, 2.5 + i * 0.45, 0.25, ENEMY_C, (120, 30, 70))

# D: back room rear/side after squad enters (T8-14s)
arrow_iso((5.0, 16.5), (5.0, 14.3), ENEMY_D, width=5, head=14)
arrow_iso((12.0, 12.5), (10.2, 11.0), ENEMY_D, width=4, head=12)
text(P(7.5, 16.0, 0.3), "来怪D\n后厅后方+W4\nT8–14s【假设】", f_s, ENEMY_D, "mm")
for i in range(3):
    circle_w(4.2 + i * 0.55, 15.5, 0.25, ENEMY_D, (80, 40, 120))

# ===================== CAMERA =====================
# Cam1 establish: southwest looking NE isometric (matches view)
# Cam2 push toward back room
def cam_icon(x, y, label, color=CAM):
    c = P(x, y, 3.5)
    d.ellipse([c[0] - 12, c[1] - 12, c[0] + 12, c[1] + 12], fill=color, outline=(40, 40, 20), width=2)
    # lens triangle
    d.polygon([(c[0] + 10, c[1]), (c[0] + 28, c[1] - 10), (c[0] + 28, c[1] + 10)], fill=color)
    text((c[0], c[1] - 22), label, f_s, color, "mm")

# Camera path in "director space" — show as elevated path outside SW
cam_icon(-3.5, -3.0, "Cam1 建立全景")
cam_icon(1.0, 5.0, "Cam2 跟推前厅")
cam_icon(2.5, 10.0, "Cam3 跟进后厅")
# camera path dashed
dashed_line((-3.5, -3.0, 3.5), (1.0, 5.0, 3.5), CAM, width=3, dash=10, gap=6)
dashed_line((1.0, 5.0, 3.5), (2.5, 10.0, 3.5), CAM, width=3, dash=10, gap=6)
text(P(-1.0, 1.0, 4), "镜头动线 ▶", f_b, CAM, "mm")

# frustum hint for Cam1 (view cone toward building)
dashed_line((-3.5, -3.0, 2), (0, 0, 1), (200, 180, 60), 1, 4, 4)
dashed_line((-3.5, -3.0, 2), (10, 0, 1), (200, 180, 60), 1, 4, 4)

# ===================== ROOM LABELS =====================
text(P(5.0, 2.0, 0.3), "R1 前厅·办公区\n灰砖地板 10×7m", f_h, TEXT, "mm")
text(P(5.0, 12.5, 0.3), "R2 后厅·会客办公\n暖色六角砖 10×7m", f_h, TEXT, "mm")
text(P(1.6, 1.4, 0.3), "R1a 隔间\n红灯「GET OUT」", f_s, (255, 180, 180), "mm")

# ===================== TITLE / LEGEND PANEL =====================
# top banner
d.rectangle([0, 0, W, 72], fill=(22, 24, 32))
text((24, 36), "K2_SCN01 v0  布局示意图 — ASH Studio 两间房试点（斜45°俯视·切顶）", f_title, TEXT, "lm")
text((W - 24, 36), "网格基准 1m｜Blender 全灰阶无贴图", f_b, MUTED, "rm")

# bottom legend panel
d.rectangle([0, H - 260, W, H], fill=PANEL)
d.line([(0, H - 260), (W, H - 260)], fill=PANEL_BD, width=2)

legend_y = H - 245
text((24, legend_y), "图例", f_h, TEXT, "lt")

# color chips
chips = [
    (SQUAD, "小队集结/推进"),
    (ARROW_SQUAD, "小队推进路线"),
    (ENEMY_A, "来怪A 正门 T0–3s"),
    (ENEMY_B, "来怪B 左侧翼 T2–6s"),
    (ENEMY_C, "来怪C 街道右 T5–10s"),
    (ENEMY_D, "来怪D 后厅后 T8–14s"),
    (CAM, "镜头机位/动线"),
    (DOOR, "门洞"),
    (BREACH, "破墙口"),
    (WINDOW, "窗"),
]
cx0, cy0 = 24, legend_y + 36
for i, (col, lab) in enumerate(chips):
    col_i = i % 5
    row_i = i // 5
    x = cx0 + col_i * 360
    y = cy0 + row_i * 32
    d.rectangle([x, y, x + 22, y + 16], fill=col)
    text((x + 30, y + 8), lab, f_s, TEXT, "lm")

# assumptions box
text((24, H - 100), "【假设｜待浩洋确认】", f_b, ASSUME, "lt")
assumptions = (
    "① 玩法按「室内清剿推进」：小队从正门进→破墙口→后厅，非塔防占点。"
    "② 来怪四路分时多向（非单向）：A正门→B左侧翼→C街道货柜侧→D后厅后方，时序可重叠。"
    "③ 镜头三段：Cam1建立全景 → Cam2跟推前厅战 → Cam3跟进后厅；固定斜45°俯视，轻微前推。"
    "④ 卡内无分镜表，本图一张总览；若后续拆分镜再出每镜一张。"
    "⑤ 建筑外轮廓与家具相对位置按 ref1 目测，尺寸按 1m 网格取整（前/后厅各约 10×7m）。"
)
# wrap
import textwrap
wrapped = textwrap.fill(assumptions, width=95)
text((24, H - 72), wrapped, f_xs, MUTED, "lt")

# north/axis hint
text((W - 24, 100), "视角：斜45°等距｜+X右 +Y深 +Z上｜屋顶已切", f_s, MUTED, "ra")

# scale bar
sb0 = P(12, -1, 0)
# draw 5m scale in screen space along X
s0 = P(12, 15.5, 0)
s1 = P(17, 15.5, 0)
d.line([s0, s1], fill=TEXT, width=3)
d.line([(s0[0], s0[1] - 6), (s0[0], s0[1] + 6)], fill=TEXT, width=2)
d.line([(s1[0], s1[1] - 6), (s1[0], s1[1] + 6)], fill=TEXT, width=2)
text(((s0[0] + s1[0]) / 2, s0[1] + 16), "5 m", f_s, TEXT, "mm")

img.save(OUT, "PNG", optimize=True)
print("saved", OUT, img.size)
