#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2_SCN01 v3 街道布局示意图 — 顶视展开（房间冻结 v2.3；只扩街）"""
from PIL import Image, ImageDraw, ImageFont
import math, os, subprocess
from pathlib import Path

OUT = Path("/workspace/tasks/K2_SCN01/v3_street_plan/LAYOUT_street_v3.png")
W, H = 2200, 1600

def iso(x, y, z=0):
    sx = (x - y) * 26
    sy = (x + y) * 13 - z * 20
    return sx, sy

OX, OY = 820, 220
def P(x, y, z=0):
    sx, sy = iso(x, y, z)
    return (OX + sx, OY + sy)

BG=(26,28,36); FLOOR1=(78,82,96); FLOOR2=(70,74,88); FLOOR_BR=(64,58,62)
STREET=(46,50,58); SIDEWALK=(68,72,80); CURB_C=(110,114,122)
WALL=(168,172,180); WALL_IN=(140,144,152); WINDOW=(90,175,220); DOOR=(80,150,210)
GREEN=(70,140,90); TREE=(55,120,75); FENCE=(120,100,70)
CAR=(210,180,60); CAR2=(90,85,80); CONT=(120,85,55); DUMP=(80,90,70)
LAMP=(200,200,160); TEXT=(235,238,245); MUTED=(155,162,175)
ENEMY_C=(255,90,160); PANEL=(34,38,48); PANEL_BD=(70,78,95)
ASSUME=(255,200,80); LABEL_BG=(20,22,30,180)

img=Image.new("RGB",(W,H),BG)
d=ImageDraw.Draw(img)

r=subprocess.run(["fc-list",":lang=zh","file"],capture_output=True,text=True)
cjk=None
for line in r.stdout.splitlines():
    p=line.split(":")[0].strip()
    if p and os.path.exists(p):
        cjk=p; break
print("CJK", cjk)
def F(sz):
    for path in [cjk,
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"]:
        if path and os.path.exists(path):
            try: return ImageFont.truetype(path, sz)
            except Exception: pass
    return ImageFont.load_default()

f_title=F(34); f_h=F(22); f_b=F(16); f_s=F(13); f_xs=F(11)

def text(xy,s,font=f_b,fill=TEXT,anchor="lt"):
    if "\n" in s:
        lines=s.split("\n"); x0,y0=xy
        sizes=[d.textbbox((0,0),ln,font=font) for ln in lines]
        hs=[b[3]-b[1] for b in sizes]; gap=2; total=sum(hs)+gap*(len(lines)-1)
        if anchor.endswith("m"): y=y0-total/2
        elif anchor.endswith("b"): y=y0-total
        else: y=y0
        for ln,h,bb in zip(lines,hs,sizes):
            w=bb[2]-bb[0]
            if anchor.startswith("m"): d.text((x0-w/2,y),ln,font=font,fill=fill)
            elif anchor.startswith("r"): d.text((x0-w,y),ln,font=font,fill=fill)
            else: d.text((x0,y),ln,font=font,fill=fill)
            y+=h+gap
    else:
        d.text(xy,s,font=font,fill=fill,anchor=anchor)

def filled_poly(pts3, fill, outline=(40,42,50), width=1):
    pts=[P(*p) if len(p)==3 else P(p[0],p[1],0) for p in pts3]
    d.polygon(pts, fill=fill, outline=outline)
    if outline and width>1:
        d.line(pts+[pts[0]], fill=outline, width=width)

def draw_floor_rect(x0,y0,x1,y1,fill,z=0):
    filled_poly([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)], fill)

def wall_seg(a,b,h=1.2,fill=WALL,width=3):
    x0,y0=a; x1,y1=b
    filled_poly([(x0,y0,0),(x1,y1,0),(x1,y1,h),(x0,y0,h)], fill, outline=(40,42,50), width=1)

def arrow(p0,p1,color,width=5,head=16):
    a=P(p0[0],p0[1],p0[2] if len(p0)>2 else 0.08)
    b=P(p1[0],p1[1],p1[2] if len(p1)>2 else 0.08)
    d.line([a,b],fill=color,width=width)
    ang=math.atan2(b[1]-a[1],b[0]-a[0])
    pL=(b[0]-head*math.cos(ang-0.45), b[1]-head*math.sin(ang-0.45))
    pR=(b[0]-head*math.cos(ang+0.45), b[1]-head*math.sin(ang+0.45))
    d.polygon([b,pL,pR],fill=color)

def label_box(xy, s, font=f_s, fill=TEXT, pad=4):
    x,y=xy
    bb=d.textbbox((0,0),s,font=font); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    d.rectangle([x-pad,y-pad,x+tw+pad,y+th+pad],fill=(18,20,28),outline=PANEL_BD)
    d.text((x,y),s,font=font,fill=fill)

def rect_mark(x,y,sx,sy,fill,outline=(30,30,35),z=0.05):
    filled_poly([(x-sx/2,y-sy/2,z),(x+sx/2,y-sy/2,z),(x+sx/2,y+sy/2,z),(x-sx/2,y+sy/2,z)], fill, outline=outline)

def cyl_mark(x,y,r,fill,z=0.1):
    c=P(x,y,z); rr=r*18
    d.ellipse([c[0]-rr,c[1]-rr,c[0]+rr,c[1]+rr],fill=fill,outline=(30,30,35))

# ========== SCENE ==========
# Building frozen v2.3: X0..10, Y0..14; R1 Y0..7; R2 Y7..14; R1a X0..3.2 Y3.5..6.5
# Street expansion to the EAST (+X) and slightly SOUTH / NORTH

# expanded street extents
draw_floor_rect(10.0, -3.0, 20.0, 16.0, STREET)          # asphalt broad
draw_floor_rect(10.0, -3.0, 12.0, 14.5, SIDEWALK)         # right sidewalk along building
draw_floor_rect(-2.5, -3.0, 10.0, 0.0, SIDEWALK)          # front sidewalk
draw_floor_rect(-2.5, 0.0, 0.0, 14.5, SIDEWALK)           # left strip
draw_floor_rect(12.0, -3.0, 12.25, 14.5, CURB_C)          # curb line hint

# building floors (frozen)
draw_floor_rect(0,0,10,7,FLOOR1)
draw_floor_rect(0,7,10,14,FLOOR2)
draw_floor_rect(0.0,3.5,3.2,6.5,FLOOR_BR)

# 1m grid on street + building light
for x in range(0,11):
    d.line([P(x,0,0.02),P(x,14,0.02)],fill=(55,58,68),width=1)
for y in range(0,15):
    d.line([P(0,y,0.02),P(10,y,0.02)],fill=(55,58,68),width=1)
for x in range(10,21,2):
    d.line([P(x,-3,0.02),P(x,16,0.02)],fill=(42,45,52),width=1)
for y in range(-2,17,2):
    d.line([P(10,y,0.02),P(20,y,0.02)],fill=(42,45,52),width=1)

# walls cutaway 1.2m
WH=1.2
# front y=0
wall_seg((0,0),(3.5,0),WH); wall_seg((6.5,0),(10,0),WH)
# back y=14
wall_seg((0,14),(10,14),WH)
# left x=0
wall_seg((0,0),(0,14),WH)
# right x=10 with W3 (y~2) and W4 (y~10)
wall_seg((10,0),(10,2.0),WH)
wall_seg((10,4.0),(10,10.0),WH)
wall_seg((10,12.0),(10,14),WH)
# mid wall y=7 with breach
wall_seg((0,7),(3,7),WH,WALL_IN); wall_seg((6,7),(10,7),WH,WALL_IN)
# R1a
wall_seg((0,3.5),(3.2,3.5),WH,WALL_IN); wall_seg((0,6.5),(3.2,6.5),WH,WALL_IN)
wall_seg((3.2,3.5),(3.2,6.5),WH,WALL_IN)

# openings markers
def opening(x0,y0,x1,y1,col,lab):
    filled_poly([(x0,y0,0.02),(x1,y0,0.02),(x1,y1,0.02),(x0,y1,0.02)], col, outline=col)
    mx,my=(x0+x1)/2,(y0+y1)/2
    text(P(mx,my,0.3),lab,f_xs,TEXT,"mm")

opening(3.5,-0.15,6.5,0.15,DOOR,"E1正门")
opening(10,2.0,10.15,4.0,WINDOW,"W3窗")
opening(10,10.0,10.15,12.0,WINDOW,"W4窗")
opening(3,6.85,6,7.15,(200,90,70),"B1破墙")

# room labels
text(P(5,3.5,0.2),"R1 前厅\n(v2.3 冻结)",f_b,TEXT,"mm")
text(P(5,10.5,0.2),"R2 后厅\n(v2.3 冻结)",f_b,TEXT,"mm")
text(P(1.6,5.0,0.2),"R1a",f_s,TEXT,"mm")

# ===== STREET ELEMENTS (expanded) =====
# asphalt label band
text(P(16,6,0.05),"马路 FLOOR_ASPHALT_2M\n约 8×17 m 铺装区",f_s,MUTED,"mm")
text(P(11.0,8,0.08),"人行道\nFLOOR_SIDEWALK_2M\n≈2 m 宽",f_xs,(200,205,215),"mm")

# curb ticks
for y in range(-2,15,2):
    rect_mark(12.1, y+0.5, 0.25, 1.8, CURB_C)
label_box(P(12.6,-1.2,0.2),"路缘 CURB_2M ≈2.0×0.2×0.15",f_xs)

# zebra / crosswalk near front-right (south of W3 approach) — expand strips
for i,yy in enumerate([0.4,1.0,1.6,2.2,2.8]):
    rect_mark(13.5, yy, 3.0, 0.35, (200,200,210))
label_box(P(15.2,1.6,0.15),"斑马线 CROSSWALK_STRIP\n≈3.0×0.4 条带 ×5",f_xs)

# lane marks (NEW module suggestion visual)
for y in range(4,14,2):
    rect_mark(15.5, y, 0.25, 1.2, (180,180,190))
label_box(P(16.8,8.5,0.15),"车道线 ROAD_LANE_MARK【新增】\n≈2.0×0.2×0.02",f_xs,ASSUME)

# container — C spawn cover, near W3 (moved vs sparse v2.3 y=9.5)
rect_mark(14.5, 4.2, 2.1, 4.4, CONT)
label_box(P(14.5,6.8,0.3),"集装箱 CONTAINER_20FT\n≈2.1×4.4×2.2（占位）\nC出生掩体",f_xs)

# cars
rect_mark(13.6, 8.5, 4.2, 1.8, CAR)
label_box(P(13.6,9.7,0.2),"轿车 CAR_SEDAN\n≈4.2×1.8×1.4",f_xs)
rect_mark(17.2, 11.5, 4.0, 1.7, CAR2)
label_box(P(17.2,12.7,0.2),"毁损车 CAR_WRECK【新增】\n≈4.0×1.8×1.3",f_xs,ASSUME)

# dumpster + small bins
rect_mark(14.8, 7.0, 1.2, 0.85, DUMP)
label_box(P(16.3,7.0,0.2),"垃圾箱 DUMPSTER\n≈1.2×0.8×1.0",f_xs)
cyl_mark(11.4, 5.5, 0.28, (70,75,65))
cyl_mark(11.4, 6.3, 0.28, (70,75,65))
label_box(P(11.5,7.2,0.2),"小垃圾桶 TRASH_BIN_S【新增】\n≈Ø0.45×0.9",f_xs,ASSUME)

# lamp
cyl_mark(12.5, 5.0, 0.18, LAMP)
c=P(12.5,5.0,3.0); d.line([P(12.5,5.0,0.1),c],fill=LAMP,width=3)
d.ellipse([c[0]-10,c[1]-6,c[0]+10,c[1]+6],fill=(230,230,180))
label_box(P(12.5,3.5,0.2),"路灯 LAMP_STREET\n杆高≈3.5 m ×2+",f_xs)
cyl_mark(12.5, 12.0, 0.18, LAMP)
d.line([P(12.5,12.0,0.1),P(12.5,12.0,3.0)],fill=LAMP,width=3)

# fence left + street far side
for y in range(0,14,2):
    rect_mark(-1.2, y+1, 0.15, 1.8, FENCE)
label_box(P(-2.2,7,0.2),"木栅栏 FENCE_WOOD_2M\n≈2.0×0.1×1.0",f_xs)
for y in range(-2,16,2):
    rect_mark(19.5, y+1, 0.15, 1.8, FENCE)
label_box(P(19.6,4,0.2),"街对面围栏\nFENCE_WOOD_2M 复用",f_xs)

# trees & bushes
for p in [( -2.0,2),( -2.0,10),(3,15.5),(9,15.5),(18.5,2),(18.5,14),(15,-2.2)]:
    cyl_mark(p[0],p[1],0.9,TREE)
label_box(P(18.5,0.2,0.2),"中树 TREE_BLOB_M\n冠径≈1.8 高≈2.5",f_xs)
for p in [(2.2,-0.9),(6.5,-0.9),(9.2,-0.9),(11.2,-1.5),(11.2,13.5)]:
    cyl_mark(p[0],p[1],0.4,GREEN)
label_box(P(6.5,-2.0,0.2),"灌木 BUSH_S ≈0.8³",f_xs)

# sidewalk clutter reuse
rect_mark(11.3, 1.2, 0.7, 0.55, (55,55,50))
label_box(P(11.3,0.2,0.15),"纸箱 BOX_STACK 复用",f_xs)

# scale bar
sb0=P(0,-4.2,0); sb1=P(5,-4.2,0)
d.line([sb0,sb1],fill=TEXT,width=4)
d.line([sb0,(sb0[0],sb0[1]-8)],fill=TEXT,width=3)
d.line([sb1,(sb1[0],sb1[1]-8)],fill=TEXT,width=3)
text(((sb0[0]+sb1[0])/2, sb0[1]+12),"5 m",f_b,TEXT,"mt")

# ===== C PATH =====
# spawn near container street side → along sidewalk/street → through W3 into R1
spawn=(16.2, 4.2)
# ring spawn
sc=P(*spawn,0.15); d.ellipse([sc[0]-16,sc[1]-16,sc[0]+16,sc[1]+16],outline=ENEMY_C,width=3)
d.ellipse([sc[0]-6,sc[1]-6,sc[0]+6,sc[1]+6],fill=ENEMY_C)
text((sc[0],sc[1]-28),"C出生点",f_s,ENEMY_C,"mm")

arrow((16.0,4.2),(14.5,4.0),ENEMY_C,5,14)   # from spawn to container side
arrow((14.2,3.8),(12.2,3.2),ENEMY_C,5,14)   # along street toward W3
arrow((12.0,3.0),(10.2,3.0),ENEMY_C,6,16)   # into W3
arrow((10.0,3.0),(7.5,3.2),ENEMY_C,5,14)    # into R1 combat clear
text(P(13.5,2.2,0.2),"来怪C路径\n街道货柜 → 经窗 W3 进屋\nT5–10s（任务卡）",f_s,ENEMY_C,"mm")
text(P(7.2,2.5,0.2),"→ R1 交战空地",f_xs,ENEMY_C,"mm")

# camera note (frozen)
text(P(5,-1.5,0.2),"机位沿用 v2.3：ORTHO 俯角55° 方位-20° ortho_scale=25.5\n本图为顶视规划示意（非渲染帧）",f_xs,ASSUME,"mm")

# title + panels
d.rectangle([20,20,980,150],fill=PANEL,outline=PANEL_BD)
text((40,32),"K2_SCN01 v3 街道布局示意图",f_title,TEXT)
text((40,78),"房间冻结 v2.3｜街道外扩对照 ref1 + ref2｜网格 1 m｜全灰阶无贴图｜soft-poly",f_s,MUTED)
text((40,105),"C 路：街道货柜侧出生 → 经右侧窗 W3（x=10,y≈2–4）进入 R1｜不改室内比例/墙/灰阶/镜头",f_s,MUTED)

# legend
d.rectangle([20,H-320,620,H-20],fill=PANEL,outline=PANEL_BD)
text((40,H-305),"图例",f_h,TEXT)
legend=[
    (FLOOR1,"R1/R2/R1a 室内（冻结）"),
    (SIDEWALK,"人行道 SIDEWALK"),
    (STREET,"马路 ASPHALT"),
    (WINDOW,"窗洞 W3/W4"),
    (DOOR,"正门 E1"),
    (ENEMY_C,"来怪C 出生点与路径"),
    (CONT,"集装箱 / 车辆 / 街具"),
    (ASSUME,"【新增】模块（黄字标签）"),
]
y=H-270
for col,lab in legend:
    d.rectangle([40,y,70,y+18],fill=col,outline=(20,20,20))
    text((82,y),lab,f_s,TEXT)
    y+=28

# right info panel
d.rectangle([W-520,20,W-20,520],fill=PANEL,outline=PANEL_BD)
text((W-500,35),"街道元素清单（对照 ref1）",f_h,TEXT)
items=[
    "✓ 马路 FLOOR_ASPHALT_2M（复用）",
    "✓ 人行道 FLOOR_SIDEWALK_2M（复用）",
    "✓ 路缘 CURB_2M（复用）",
    "✓ 斑马线 CROSSWALK_STRIP（复用）",
    "✓ 路灯 LAMP_STREET（复用，建议≥2）",
    "✓ 围栏 FENCE_WOOD_2M（复用，双侧）",
    "✓ 停放车辆 CAR_SEDAN（复用）",
    "★ 毁损车 CAR_WRECK（新增）",
    "✓ 树 TREE_BLOB_M / 灌木 BUSH_S（复用）",
    "✓ 集装箱 CONTAINER_20FT（复用，C掩体）",
    "✓ 垃圾箱 DUMPSTER（复用）",
    "★ 小垃圾桶 TRASH_BIN_S（新增）",
    "★ 车道线 ROAD_LANE_MARK（新增）",
    "",
    "窗 W3：右立面 R1，y≈2–4 m",
    "C 出生：货柜东侧街道 (≈16.2,4.2)",
    "C 路径：货柜→人行道→W3→R1",
]
yy=75
for it in items:
    col=ASSUME if it.startswith("★") else (MUTED if not it.startswith("✓") else TEXT)
    text((W-500,yy),it,f_s,col); yy+=22

d.rectangle([W-520,540,W-20,720],fill=PANEL,outline=PANEL_BD)
text((W-500,555),"坐标约定（与 v0/v2.3 一致）",f_h,TEXT)
text((W-500,595),"建筑：X0..10 × Y0..14 m\nR1 Y0..7｜R2 Y7..14｜R1a X0..3.2 Y3.5..6.5\n街道主扩：X10..20（东侧），前侧人行道 Y<0\n灰阶沿用 v2.3：墙G1=0.78/G2=0.66；街G8≈0.52；植G9≈0.40",f_s,MUTED)

d.rectangle([W-520,740,W-20,880],fill=PANEL,outline=PANEL_BD)
text((W-500,755),"待定 / 假设",f_h,ASSUME)
text((W-500,795),"① 集装箱最终锚点是否紧贴 W3 南侧（本图取 y≈4 便于C路）\n② 毁损车、小垃圾桶、车道线：浩洋批后再建\n③ ref2 日式鸟居/摊位/灯笼本试点不建，仅借拆分组织",f_xs,ASSUME)

img.save(OUT, quality=95)
print("wrote", OUT, img.size)
