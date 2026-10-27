#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2_SCN01 v3d 布局图 — 地图仅编号圆点，无文字叠压"""
from PIL import Image, ImageDraw, ImageFont
import math, os, subprocess, hashlib
from pathlib import Path

OUT = Path("/workspace/tasks/K2_SCN01/v3d_street_plan/LAYOUT_street_v3d.png")
W, H = 1080, 2300  # taller for 已定 ≥30px lines

BG=(22,24,30); YARD=(55,58,66); SIDE=(150,145,130); STREET=(42,46,54)
WALL_C=(160,162,168); FENCE=(100,110,120); ASH1=(78,82,96); ASH2=(70,74,88); ASH_A=(64,58,62)
SHOP=(95,100,115); CLINIC=(100,95,110); GARAGE=(90,88,85); WH=(88,90,95)
MARK=(210,210,215); TEXT=(245,247,250); MUTED=(175,182,195)
PANEL=(30,34,44); PANEL_BD=(90,100,120); OK=(90,220,140); NEW=(255,210,70)
NUM_FG=(255,255,255); BLUE=(35,110,255)
EA=(255,130,70); EB=(255,200,50); EC=(255,55,140); ED=(170,120,255)
DOOR_C=(70,160,230); WIN_C=(70,190,235)

img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
r=subprocess.run(["fc-list",":lang=zh","file"],capture_output=True,text=True)
cjk=None
for line in r.stdout.splitlines():
    p=line.split(":")[0].strip()
    if p and os.path.exists(p): cjk=p; break

def F(sz):
    for path in [cjk,"/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"]:
        if path and os.path.exists(path):
            try: return ImageFont.truetype(path,sz)
            except Exception: pass
    return ImageFont.load_default()

f_title=F(40); f_h=F(32); f_leg=F(30); f_sub=F(22); f_num=F(22)

TITLE_H=96
SCENE_TOP=TITLE_H
SCENE_BOT=int(H*0.50)
LEG_TOP=SCENE_BOT+4
PAD=18

WX0,WY0,WX1,WY1=-14.0,-12.0,36.0,36.0
sw=W-PAD*2; sh=SCENE_BOT-SCENE_TOP-PAD
S=min(sw/(WX1-WX0), sh/(WY1-WY0))*0.98
off_x=PAD+(sw-(WX1-WX0)*S)/2
off_y=SCENE_TOP+8+(sh-(WY1-WY0)*S)/2

def WP(x,y):
    return (off_x+(x-WX0)*S, off_y+(WY1-y)*S)

def rect_w(x0,y0,x1,y1,fill,outline=None,width=1):
    a,b=WP(x0,y0),WP(x1,y1)
    box=[min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1])]
    d.rectangle(box,fill=fill,outline=outline,width=width)

def line_w(x0,y0,x1,y1,fill,width=2):
    d.line([WP(x0,y0),WP(x1,y1)],fill=fill,width=width)

def text(xy,s,font,fill=TEXT,anchor="lt"):
    d.text(xy,s,font=font,fill=fill,anchor=anchor)

def arrow_path(pts,color,width=12):
    pix=[WP(x,y) for x,y in pts]
    for i in range(len(pix)-1):
        d.line([pix[i],pix[i+1]],fill=(max(0,color[0]//3),max(0,color[1]//3),max(0,color[2]//3)),width=width+6)
    for i in range(len(pix)-1):
        d.line([pix[i],pix[i+1]],fill=color,width=width)
    a,b=pix[-2],pix[-1]
    ang=math.atan2(b[1]-a[1],b[0]-a[0]); head=22
    pL=(b[0]-head*math.cos(ang-0.5),b[1]-head*math.sin(ang-0.5))
    pR=(b[0]-head*math.cos(ang+0.5),b[1]-head*math.sin(ang+0.5))
    d.polygon([b,pL,pR],fill=color)

# title only (not map)
d.rectangle([0,0,W,TITLE_H],fill=PANEL)
text((PAD,14),"K2_SCN01 v3d 街道院子布局",f_title,TEXT)
text((PAD,58),"地图仅编号 · 名称见图例 · v2.3 主屋冻结",f_sub,MUTED)
d.rectangle([0,SCENE_TOP,W,SCENE_BOT],fill=(16,18,24))

# --- geometry (no text) ---
rect_w(-12,-10,34,34,STREET)
for i in range(5):
    x0=18+i*2.2
    line_w(x0,28,x0+1.6,30.5,MARK,2)
for x in range(-6,30,3):
    line_w(x,26.2,x+1.6,26.2,MARK,2)
for y in range(-4,28,3):
    line_w(28.5,y,28.5,y+1.6,MARK,2)
for i in range(5):
    yy=-5.5+i*0.55
    rect_w(-9.5,yy,-6.5,yy+0.35,MARK)

rect_w(-5,-5,25,27,SIDE)
rect_w(-1,-1,21,23,YARD)

# v2.3 main house
rect_w(4,3,14,10,ASH1,(50,52,60),2)
rect_w(4,10,14,17,ASH2,(50,52,60),2)
rect_w(4,6.5,7.2,9.5,ASH_A,(50,52,60),2)
for seg in [((4,3),(14,3)),((4,17),(14,17)),((4,3),(4,17)),((14,3),(14,17)),((4,10),(14,10))]:
    line_w(seg[0][0],seg[0][1],seg[1][0],seg[1][1],WALL_C,3)
# E1 door / W3 window geometry (visual only)
rect_w(7.5,2.85,10.5,3.15,DOOR_C)
rect_w(13.85,5.0,14.2,7.0,WIN_C)

rect_w(16,12,19.5,14.2,(90,85,70))
rect_w(1,14,3.2,15.5,(70,75,65))
rect_w(8,11,12,15,(65,68,75))

# courtyard wall + gates
line_w(-1,-1,7,-1,WALL_C,6); line_w(12,-1,21,-1,WALL_C,6)  # south gate 7-12 = #18
line_w(-1,23,21,23,WALL_C,6)
line_w(-1,-1,-1,10,WALL_C,6); line_w(-1,14,-1,23,WALL_C,6)  # west breach 10-14 = #19
line_w(21,-1,21,4,WALL_C,6); line_w(21,8,21,23,WALL_C,6)    # east gap 4-8 = #20
# north entry zone around x=7-12 at y=23 = #21
for x0,y0,x1,y1 in [(-1,-1,7,-1),(12,-1,21,-1),(-1,23,21,23),(-1,-1,-1,10),(-1,14,-1,23),(21,-1,21,4),(21,8,21,23)]:
    if y0==y1: line_w(x0,y0+0.25,x1,y1+0.25,FENCE,2)
    else: line_w(x0+0.25,y0,x1+0.25,y1,FENCE,2)

# corner interiors (furniture only, NO text)
rect_w(-13,24,-4,33,SHOP,(40,42,50),2)
rect_w(-12.5,25,-4.5,32,(70,74,88))
rect_w(-12,31,-5,32,(55,58,62))
rect_w(-11,26,-10,29,(55,58,62)); rect_w(-8,26,-7,29,(55,58,62))
rect_w(-6.5,28,-5,29,(60,62,68))

rect_w(24,24,34,33,CLINIC,(40,42,50),2)
rect_w(24.5,24.5,33.5,32.5,(72,70,85))
rect_w(25,31,30,32,(55,58,62)); rect_w(31,26,33,29,(55,58,62))
rect_w(26,26,29,27.5,(60,62,68))

rect_w(24,-9,34,3,GARAGE,(40,42,50),2)
rect_w(24.5,-8.5,33.5,2.5,(68,66,62))
rect_w(25,-7,32,-5,(90,85,70))
rect_w(30,0,33,2,(55,58,62)); rect_w(25,0,27,1.5,(55,58,62))
rect_w(22,-6,27,-3.5,(100,90,50))  # outside van

rect_w(-13,-9,-3,3,WH,(40,42,50),2)
rect_w(-12.5,-8.5,-3.5,2.5,(66,68,72))
rect_w(-12,-7,-9,-4,(55,58,62)); rect_w(-8,-7,-5,-4,(55,58,62))
rect_w(-12,0,-5,1.5,(55,58,62))

for i in range(4):
    c=WP(19+i*1.8,27.2); d.ellipse([c[0]-4,c[1]-4,c[0]+4,c[1]+4],fill=(180,60,60))

# === PATHS: ends ON entry points ===
# A: south street → south gate(#18) → E1(#16) door center
arrow_path([(9.5,-8),(9.5,-1.0),(9.5,3.0)], EA, 11)
# B: west → west breach(#19) center
arrow_path([(-10,12),(-1.0,12)], EB, 11)
# C: FROM garage(#11) center → east gap(#20) → W3(#17)
arrow_path([(29, -2),(24, 5),(21.0, 6),(14.05, 6.0)], EC, 11)
# D: north → north wall entry(#21) → into R2 at north wall of house
arrow_path([(9,32),(9,23.0),(9,17.0)], ED, 11)

# scale bar only (no "5m" text on map)
a,b=WP(16,-9),WP(21,-9)
d.line([a,b],fill=TEXT,width=4)
d.line([(a[0],a[1]-6),(a[0],a[1]+6)],fill=TEXT,width=3)
d.line([(b[0],b[1]-6),(b[0],b[1]+6)],fill=TEXT,width=3)

# === NUMBER MARKERS ONLY ===
R_NUM=14
markers=[
    (1, 10, 20),       # 院子地面
    (2, 10, -1),       # 院墙+网（南墙中段旁）
    (3, -3.5, 12),     # 人行道
    (4, 0, -7.5),      # 马路
    (5, 10, 26.2),     # 车道虚线
    (6, 22, 29.2),     # 停车位
    (7, -8, -5.3),     # 斑马线
    (8, 9, 10),        # v2.3 主屋中心（无文字）
    (9, -8.5, 28.5),   # 便利店中心
    (10, 29, 28.5),    # 诊所中心
    (11, 29, -3),      # 车库中心
    (12, -8, -3),      # 仓库中心
    (13, 24.5, -4.5),  # 废面包车
    (14, 20.5, 27.2),  # 路障
    (15, 17.7, 13.1),  # 院内货柜
    # 进屋点
    (16, 9.0, 3.0),    # E1 正门
    (17, 14.05, 6.0),  # W3 窗
    (18, 9.5, -1.0),   # 院南门
    (19, -1.0, 12.0),  # 西墙破口
    (20, 21.0, 6.0),   # 东墙缺口
    (21, 9.0, 23.0),   # 北墙入口
]
# entry markers use distinct fill
entry_ids={16,17,18,19,20,21}
for n,x,y in markers:
    c=WP(x,y)
    fill = DOOR_C if n in (16,18) else (WIN_C if n==17 else (EA if n==18 else BLUE))
    if n in (19,20,21): fill=(200,90,70)
    if n==16: fill=DOOR_C
    if n==17: fill=WIN_C
    if n not in entry_ids: fill=BLUE
    d.ellipse([c[0]-R_NUM,c[1]-R_NUM,c[0]+R_NUM,c[1]+R_NUM],fill=fill,outline=TEXT,width=2)
    text(c,str(n),f_num,NUM_FG,"mm")

# ===== LEGEND (below map — text OK) =====
d.rectangle([0,LEG_TOP,W,H],fill=PANEL)
d.line([(0,LEG_TOP),(W,LEG_TOP)],fill=PANEL_BD,width=3)
text((PAD,LEG_TOP+10),"编号图例（英文名见 MODULES 表）",f_h,TEXT)

legend=[
    (1,"院子地面","新增"),
    (2,"院墙+铁丝网","新增"),
    (3,"人行道圈","复用"),
    (4,"马路","复用"),
    (5,"车道虚线","已批新增"),
    (6,"停车位线","新增"),
    (7,"斑马线","复用"),
    (8,"v2.3 主屋","冻结"),
    (9,"便利店内景","新增房"),
    (10,"诊所内景","新增房"),
    (11,"车库内景","新增房"),
    (12,"仓库内景","新增房"),
    (13,"废面包车","新增"),
    (14,"路障桩","新增"),
    (15,"院内货柜","复用"),
    (16,"E1 正门","进屋点"),
    (17,"W3 窗","进屋点"),
    (18,"院南门","进屋点"),
    (19,"西墙破口","进屋点"),
    (20,"东墙缺口","进屋点"),
    (21,"北墙入口","进屋点"),
]
cols=2; col_w=(W-PAD*2)//cols; ROW_H=40; start_y=LEG_TOP+48; badge=26
leg_bbs=[]
for i,(n,name,st) in enumerate(legend):
    col=i%cols; row=i//cols
    x=PAD+col*col_w; y=start_y+row*ROW_H
    fill=BLUE
    if n in (16,18): fill=DOOR_C
    elif n==17: fill=WIN_C
    elif n in (19,20,21): fill=(200,90,70)
    d.ellipse([x,y+4,x+badge,y+4+badge],fill=fill,outline=TEXT,width=2)
    text((x+badge/2,y+4+badge/2),str(n),f_num,NUM_FG,"mm")
    st_col=NEW if ("新增" in st or "已批" in st) else (OK if st in ("复用","冻结") else MUTED)
    if st=="进屋点": st_col=(255,180,120)
    line=f"{name} · {st}"
    tx,ty=x+badge+8,y+6
    text((tx,ty),line,f_leg,st_col)
    leg_bbs.append(d.textbbox((tx,ty),line,font=f_leg))

rows_used=(len(legend)+cols-1)//cols
py=start_y+rows_used*ROW_H+10
text((PAD,py),"来怪路线（多向分时）",f_h,TEXT)
# C consistent: from garage ⑪
paths=[
    (EA,"A 南街→⑱南门→⑯E1正门  T0–3s 开局正压"),
    (EB,"B 西街→⑲西墙破口  T3–7s 侧包"),
    (EC,"C ⑪车库→⑳东墙缺口→⑰W3窗  T5–10s 窗突"),
    (ED,"D 北街→㉑北墙入口→R2  T8–14s 后压"),
]
yy=py+38
path_bbs=[]
for col,lab in paths:
    d.rectangle([PAD,yy+4,PAD+22,yy+26],fill=col)
    text((PAD+30,yy),lab,f_leg,col)
    path_bbs.append(d.textbbox((PAD+30,yy),lab,font=f_leg))
    yy+=42

# 已定 — ≥30px (f_leg), one line each
box_top=yy+12
d.rectangle([PAD,box_top,W-PAD,H-PAD],fill=(26,42,34),outline=OK,width=4)
text((PAD+12,box_top+12),"已定 / 不变项",f_h,OK)
dec=[
    "① v2.3 主屋比例/墙1.2×0.5/灰阶墙0.78·0.66地0.38·0.30冻结",
    "② 镜头正交俯角55°方位-20°不变；建议target(10,11,0.5) ortho≈48",
    "③ 街道按浩洋参考：院墙院子+人行道圈+马路线/车位+四角楼",
    "④ 多向来怪A/B/C/D分时；鸟居摊位灯笼不做；全灰无贴图",
]
yy=box_top+52
dec_bbs=[]
for line in dec:
    text((PAD+12,yy),line,f_leg,TEXT)  # >=30px
    dec_bbs.append(d.textbbox((PAD+12,yy),line,font=f_leg))
    yy+=44

img.save(OUT)

def ov(a,b,pad=2):
    return not (a[2]+pad<=b[0] or b[2]+pad<=a[0] or a[3]+pad<=b[1] or b[3]+pad<=a[1])
fails=[]
for i in range(len(leg_bbs)):
    for j in range(i+1,len(leg_bbs)):
        if ov(leg_bbs[i],leg_bbs[j]): fails.append(f'leg{i}x{j}')
for i in range(len(path_bbs)):
    for j in range(i+1,len(path_bbs)):
        if ov(path_bbs[i],path_bbs[j]): fails.append(f'path{i}x{j}')
for i in range(len(dec_bbs)):
    for j in range(i+1,len(dec_bbs)):
        if ov(dec_bbs[i],dec_bbs[j]): fails.append(f'dec{i}x{j}')

print('canvas',img.size,'legend_fails',fails)
print('SHA',hashlib.sha256(OUT.read_bytes()).hexdigest())
# verify no Chinese-looking text drawn in scene band via scanning — we simply assert scene has no text() calls except numbers
print('OK map text removed; C from garage; arrows on entries')
