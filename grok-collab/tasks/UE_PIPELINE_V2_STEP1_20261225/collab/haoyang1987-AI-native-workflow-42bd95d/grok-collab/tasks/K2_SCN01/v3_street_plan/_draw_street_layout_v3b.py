#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2_SCN01 v3b 街道布局 — 竖版 1080×1920 手机可读编号图"""
from PIL import Image, ImageDraw, ImageFont
import math, os, subprocess
from pathlib import Path

OUT = Path("/workspace/tasks/K2_SCN01/v3_street_plan/LAYOUT_street_v3b.png")
PREVIEW = Path("/workspace/tasks/K2_SCN01/v3_street_plan/_preview_540.png")
W, H = 1080, 1920

BG=(22,24,30); FLOOR1=(82,86,100); FLOOR2=(72,76,90); FLOOR_BR=(68,60,64)
STREET=(48,52,60); SIDEWALK=(78,82,90); CURB_C=(130,134,142)
WALL=(175,178,186); WINDOW=(70,190,235); DOOR=(70,160,230)
GREEN=(55,145,85); TREE=(45,125,70); FENCE=(140,115,75)
CAR=(220,185,55); CAR2=(95,90,85); CONT=(145,95,55); DUMP=(85,95,75); BIN=(75,80,70)
LAMP=(220,220,170); TEXT=(245,247,250); MUTED=(175,182,195)
ENEMY_C=(255,55,140); PANEL=(30,34,44); PANEL_BD=(90,100,120)
OK=(90,220,140); NEW=(255,210,70); NUM_FG=(255,255,255); BLUE=(35,110,255)

img=Image.new("RGB",(W,H),BG)
d=ImageDraw.Draw(img)

r=subprocess.run(["fc-list",":lang=zh","file"],capture_output=True,text=True)
cjk=None
for line in r.stdout.splitlines():
    p=line.split(":")[0].strip()
    if p and os.path.exists(p): cjk=p; break
print("CJK",cjk)

def F(sz):
    for path in [cjk,"/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc","/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"]:
        if path and os.path.exists(path):
            try: return ImageFont.truetype(path,sz)
            except Exception: pass
    return ImageFont.load_default()

# 1080 * 2.2% = 23.76 → user said 横版≥40; for portrait use ≥ max(24, 2.2%*W)=24, but also "手机不用放大可读"
# Aim body ≥28–32 on 1080; title ≥40. At 540 preview these become ~14–16 — borderline.
# Boost: body 34, title 44, legend 30 so 540 preview ≈17/22/15 still tight.
# Better: make preview check at 540 width of portrait → height 960. Fonts 34→17px.
# Use body 40 on 1080 (=3.7%) so 540 preview ≈20px — readable.

f_title=F(44)
f_h=F(36)
f_b=F(32)
f_leg=F(28)   # legend primary — 540 preview ~14; bump to 30
f_leg=F(30)
f_sub=F(24)
f_num=F(28)

MIN_BODY=30  # documented

# Layout regions
TITLE_H=100
SCENE_TOP=TITLE_H
SCENE_BOT=int(H*0.62)   # ~1190 — scene ~56% ; user wanted scene ~65-70% of visual - adjust
SCENE_BOT=int(H*0.68)   # 1305
LEG_TOP=SCENE_BOT+8

# world bounds
WX0,WY0,WX1,WY1=-2.8,-3.8,20.8,16.2
PAD=28
sw=W-PAD*2
sh=SCENE_BOT-SCENE_TOP-PAD
S=min(sw/(WX1-WX0), sh/(WY1-WY0))*0.98
# center in scene
off_x=PAD+(sw-(WX1-WX0)*S)/2
off_y=SCENE_TOP+PAD+(sh-(WY1-WY0)*S)/2

def WP(x,y):
    return (off_x+(x-WX0)*S, off_y+(WY1-y)*S)

def rect_w(x0,y0,x1,y1,fill,outline=None,width=2):
    a,b=WP(x0,y0),WP(x1,y1)
    box=[min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1])]
    d.rectangle(box,fill=fill,outline=outline,width=width)

def circle_w(x,y,r_m,fill,outline=None,width=2):
    c=WP(x,y); rr=max(4,r_m*S)
    d.ellipse([c[0]-rr,c[1]-rr,c[0]+rr,c[1]+rr],fill=fill,outline=outline,width=width)

def text(xy,s,font,fill=TEXT,anchor="lt"):
    d.text(xy,s,font=font,fill=fill,anchor=anchor)

# title
d.rectangle([0,0,W,TITLE_H],fill=PANEL)
text((PAD,18),"K2_SCN01 v3b 街道布局",f_title,TEXT)
text((PAD,66),"房间冻结 v2.3 · 顶视编号 · 见图例",f_sub,MUTED)

# scene bg strip
d.rectangle([0,SCENE_TOP,W,SCENE_BOT],fill=(18,20,26))

# grounds
rect_w(10,-3,20.5,16,STREET)
rect_w(10,-3,12.0,14.5,SIDEWALK)
rect_w(-2.5,-3,10,0,SIDEWALK)
rect_w(-2.5,0,0,14.5,SIDEWALK)
rect_w(12.0,-3,12.3,14.5,CURB_C)
rect_w(0,0,10,7,FLOOR1,(40,42,50),2)
rect_w(0,7,10,14,FLOOR2,(40,42,50),2)
rect_w(0,3.5,3.2,6.5,FLOOR_BR,(40,42,50),2)

def wall_line(x0,y0,x1,y1,col=WALL,w=5):
    d.line([WP(x0,y0),WP(x1,y1)],fill=col,width=w)
wall_line(0,0,3.5,0); wall_line(6.5,0,10,0)
wall_line(0,14,10,14); wall_line(0,0,0,14)
wall_line(10,0,10,2); wall_line(10,4,10,10); wall_line(10,12,10,14)
wall_line(0,7,3,7); wall_line(6,7,10,7)
wall_line(0,3.5,3.2,3.5); wall_line(0,6.5,3.2,6.5); wall_line(3.2,3.5,3.2,6.5)
rect_w(3.5,-0.2,6.5,0.2,DOOR)
rect_w(9.85,2.0,10.25,4.0,WINDOW)
rect_w(9.85,10.0,10.25,12.0,WINDOW)

for x in range(0,11):
    d.line([WP(x,0),WP(x,14)],fill=(55,58,68),width=1)
for y in range(0,15):
    d.line([WP(0,y),WP(10,y)],fill=(55,58,68),width=1)

# street props
for yy in (0.5,1.1,1.7,2.3,2.9):
    rect_w(12.3,yy-0.18,15.3,yy+0.18,(205,205,215))
for y in range(5,14,2):
    rect_w(15.35,y,15.55,y+1.1,(190,190,200))
rect_w(13.4,2.2,15.5,6.6,CONT)
rect_w(12.6,7.6,16.8,9.4,CAR)
rect_w(15.5,10.6,19.5,12.4,CAR2)
rect_w(14.2,6.7,15.4,7.5,DUMP)
circle_w(11.35,5.4,0.28,BIN); circle_w(11.35,6.2,0.28,BIN)
circle_w(12.45,4.8,0.22,LAMP); circle_w(12.45,11.8,0.22,LAMP)
for y in range(0,14,2):
    rect_w(-1.45,y+0.2,-1.15,y+1.8,FENCE)
for y in range(-2,16,2):
    rect_w(19.7,y+0.2,20.0,y+1.8,FENCE)
for p in [(-2.0,2),(-2.0,10),(3,15.0),(9,15.0),(18.6,1.5),(18.6,14),(15.2,-2.0)]:
    circle_w(p[0],p[1],0.85,TREE)
for p in [(2.0,-0.9),(6.5,-0.9),(9.0,-0.9),(11.2,-1.3)]:
    circle_w(p[0],p[1],0.4,GREEN)
rect_w(11.0,0.9,11.7,1.5,(60,60,55))

text(WP(5,3.5),"R1",f_h,TEXT,"mm")
text(WP(5,10.5),"R2",f_h,TEXT,"mm")
text(WP(1.6,5.0),"R1a",f_leg,MUTED,"mm")
text(WP(5.0,-0.55),"E1",f_leg,DOOR,"mm")

# C path
path=[(17.8,3.5),(16.5,1.9),(14.6,1.4),(12.4,2.2),(10.3,3.0),(6.8,3.5)]
pix=[WP(x,y) for x,y in path]
for i in range(len(pix)-1):
    d.line([pix[i],pix[i+1]],fill=(90,0,45),width=22)
for i in range(len(pix)-1):
    d.line([pix[i],pix[i+1]],fill=ENEMY_C,width=14)
a,b=pix[-2],pix[-1]
ang=math.atan2(b[1]-a[1],b[0]-a[0]); head=32
pL=(b[0]-head*math.cos(ang-0.5),b[1]-head*math.sin(ang-0.5))
pR=(b[0]-head*math.cos(ang+0.5),b[1]-head*math.sin(ang+0.5))
d.polygon([b,pL,pR],fill=ENEMY_C)
text(WP(13.5,0.15),"C路→W3→R1",f_leg,ENEMY_C,"mm")

# markers — spaced, large
R_NUM=20
markers=[
    (1,17.8,7.5),
    (2,11.0,10.5),
    (3,12.15,13.2),
    (4,13.8,1.6),
    (5,12.45,3.5),
    (6,-1.3,7.0),
    (7,14.7,8.5),
    (8,17.5,11.5),
    (9,14.45,4.4),
    (10,15.7,7.1),
    (11,11.35,7.0),
    (12,16.5,5.6),
    (13,18.6,14.0),
    (14,6.5,-0.9),
    (15,10.0,3.0),
    (16,17.8,3.5),
]

def draw_num(n,x,y):
    c=WP(x,y)
    fill=ENEMY_C if n==16 else (WINDOW if n==15 else BLUE)
    d.ellipse([c[0]-R_NUM,c[1]-R_NUM,c[0]+R_NUM,c[1]+R_NUM],fill=fill,outline=TEXT,width=3)
    text(c,str(n),f_num,NUM_FG,"mm")

for n,x,y in markers:
    draw_num(n,x,y)

# scale
a,b=WP(0,-3.2),WP(5,-3.2)
d.line([a,b],fill=TEXT,width=5)
text(((a[0]+b[0])/2,a[1]+16),"5m",f_sub,TEXT,"mt")

# ===== LEGEND + 已定 (below scene) =====
d.rectangle([0,LEG_TOP,W,H],fill=PANEL)
d.line([(0,LEG_TOP),(W,LEG_TOP)],fill=PANEL_BD,width=3)
text((PAD,LEG_TOP+12),"编号图例（复用=现有43　新增✓=已批）",f_h,TEXT)

legend=[
    (1,"马路","ASPHALT_2M","复用"),
    (2,"人行道","SIDEWALK_2M","复用"),
    (3,"路缘","CURB_2M","复用"),
    (4,"斑马线","CROSSWALK","复用"),
    (5,"路灯","LAMP_STREET","复用"),
    (6,"围栏","FENCE_WOOD","复用"),
    (7,"轿车","CAR_SEDAN","复用"),
    (8,"毁损车","CAR_WRECK","新增✓"),
    (9,"集装箱","CONTAINER","复用"),
    (10,"垃圾箱","DUMPSTER","复用"),
    (11,"小垃圾桶","TRASH_BIN_S","新增✓"),
    (12,"车道线","LANE_MARK","新增✓"),
    (13,"树(全合并)","TREE_BLOB_M","复用"),
    (14,"灌木(全合并)","BUSH_S","复用"),
    (15,"窗W3","WINDOW","复用"),
    (16,"C出生","绕柜→W3→R1","路径"),
]

# 2-column legend
cols=2
col_w=(W-PAD*2)//cols
start_y=LEG_TOP+58
row_h=36
for i,(n,name,mod,st) in enumerate(legend):
    col=i%cols; row=i//cols
    x=PAD+col*col_w
    y=start_y+row*row_h
    fill=ENEMY_C if n==16 else (WINDOW if n==15 else BLUE)
    d.ellipse([x,y+2,x+30,y+32],fill=fill,outline=TEXT,width=2)
    text((x+15,y+17),str(n),f_num,NUM_FG,"mm")
    st_col=NEW if "新增" in st else (ENEMY_C if st=="路径" else OK)
    text((x+38,y+2),f"{name}",f_leg,TEXT)
    text((x+38,y+20),f"{mod} · {st}",f_sub,st_col)

# 已定 box
box_top=start_y+((len(legend)+1)//cols)*row_h+16
d.rectangle([PAD,box_top,W-PAD,H-PAD],fill=(26,42,34),outline=OK,width=4)
text((PAD+16,box_top+12),"已定",f_h,OK)
dec=[
    "① 集装箱位置不动，怪绕柜再进窗",
    "② 3个新增全批：CAR_WRECK / TRASH_BIN_S / ROAD_LANE_MARK",
    "③ 机位俯角55°、方位-20°；只调 target 与 ortho 收街道进画",
    "④ 鸟居、摊位、灯笼这次不做",
]
yy=box_top+56
for line in dec:
    text((PAD+16,yy),line,f_leg,TEXT)
    yy+=38

img.save(OUT)
print("wrote",OUT,img.size,"fonts title/leg/sub",44,MIN_BODY,24,"scene_frac",round((SCENE_BOT-SCENE_TOP)/H,2))

# phone preview: width 540
pw=540; ph=int(H*pw/W)
prev=img.resize((pw,ph),Image.Resampling.LANCZOS)
prev.save(PREVIEW)
print("preview",prev.size,"leg_at_540",round(30*pw/W,1),"px")
