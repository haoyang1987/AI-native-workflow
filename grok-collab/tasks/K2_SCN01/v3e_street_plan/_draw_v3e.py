#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2_SCN01 v3e r1 — 地图放大填满、编号错开、已定完整、FLOW 收紧"""
from PIL import Image, ImageDraw, ImageFont
import math, os, subprocess, hashlib
from pathlib import Path

ROOT = Path("/workspace/tasks/K2_SCN01/v3e_street_plan")
OUT_L = ROOT / "LAYOUT_street_v3e.png"
OUT_F = ROOT / "FLOW_v3e.png"
W = 1080
H_L = 2700

BG=(20,22,28); STREET=(40,44,52); SIDE=(140,136,122); YARD=(58,60,68)
WALL=(155,158,165); TEXT=(245,247,250); MUTED=(170,178,190)
PANEL=(28,32,42); PANEL_BD=(85,95,115); OK=(90,220,140); NEW=(255,210,70)
NUM_FG=(255,255,255); BLUE=(40,115,255)
LOOT_L=(80,200,120); LOOT_M=(240,200,60); LOOT_H=(255,90,70)
SAFE=(70,200,255); HOT=(255,100,60)
EA=(255,140,70); EB=(255,210,50); EC=(255,60,150); ED=(160,120,255)
DOOR=(70,165,230); WIN=(70,195,235)
P_FL=(75,80,95); W_FL=(85,82,70); C_FL=(70,78,88); V_FL=(78,82,96)

def font_load():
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
    return F

F=font_load()

def make_layout():
    f_title=F(36); f_h=F(28); f_leg=F(28); f_sub=F(20); f_num=F(18)
    # note: legend body aim ≥30 — use 30
    f_leg=F(30); f_h=F(30)
    img=Image.new("RGB",(W,H_L),BG); d=ImageDraw.Draw(img)
    TITLE_H=78
    SCENE_BOT=int(H_L*0.72)  # map band ~72% of canvas → (SCENE_BOT-TITLE)/H ≈ 0.69+
    # actually (0.72*H - 78)/H = 0.72 - 78/H; for H=2500 → 0.689. Push higher:
    SCENE_BOT=int(H_L*0.74)
    LEG_TOP=SCENE_BOT+2
    PAD=8  # tight side pad so map fills width

    # tight world crop around content (was -8..42 / -6..38 with lots of empty)
    WX0,WY0,WX1,WY1=-5.5,-4.0,40.0,36.5
    sw=W-PAD*2; sh=SCENE_BOT-TITLE_H-6
    # fill WIDTH first
    Sx=sw/(WX1-WX0); Sy=sh/(WY1-WY0)
    S=min(Sx,Sy)*0.995
    # if height-limited leftover width, still center; prefer width fill:
    if Sx<=Sy:
        S=Sx*0.995
    ox=PAD+(sw-(WX1-WX0)*S)/2
    oy=TITLE_H+4+(sh-(WY1-WY0)*S)/2

    def WP(x,y):
        return (ox+(x-WX0)*S, oy+(WY1-y)*S)
    def rect(x0,y0,x1,y1,fill,outline=None,w=1):
        a,b=WP(x0,y0),WP(x1,y1)
        box=[min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1])]
        d.rectangle(box,fill=fill,outline=outline,width=w)
    def poly(pts,fill,outline=None):
        d.polygon([WP(x,y) for x,y in pts],fill=fill,outline=outline)
    def line(x0,y0,x1,y1,fill,w=2):
        d.line([WP(x0,y0),WP(x1,y1)],fill=fill,width=w)
    def text(xy,s,font,fill=TEXT,anchor="lt"):
        d.text(xy,s,font=font,fill=fill,anchor=anchor)
    def arrow(pts,color,width=10):
        pix=[WP(x,y) for x,y in pts]
        for i in range(len(pix)-1):
            d.line([pix[i],pix[i+1]],fill=(color[0]//3,color[1]//3,color[2]//3),width=width+5)
        for i in range(len(pix)-1):
            d.line([pix[i],pix[i+1]],fill=color,width=width)
        a,b=pix[-2],pix[-1]
        ang=math.atan2(b[1]-a[1],b[0]-a[0]); head=18
        pL=(b[0]-head*math.cos(ang-0.5),b[1]-head*math.sin(ang-0.5))
        pR=(b[0]-head*math.cos(ang+0.5),b[1]-head*math.sin(ang+0.5))
        d.polygon([b,pL,pR],fill=color)
    def num(n,x,y,fill=BLUE,r=12):
        c=WP(x,y)
        d.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r],fill=fill,outline=TEXT,width=2)
        text(c,str(n),f_num,NUM_FG,"mm")
        return c
    def loot(x,y,tier):
        c=WP(x,y)
        if tier=='L':  # circle
            rr=11
            d.ellipse([c[0]-rr,c[1]-rr,c[0]+rr,c[1]+rr],fill=LOOT_L,outline=TEXT,width=2)
        elif tier=='M':  # square
            s=10
            d.rectangle([c[0]-s,c[1]-s,c[0]+s,c[1]+s],fill=LOOT_M,outline=TEXT,width=2)
        else:  # diamond large
            s=12
            d.polygon([(c[0],c[1]-s),(c[0]+s,c[1]),(c[0],c[1]+s),(c[0]-s,c[1])],fill=LOOT_H,outline=TEXT)

    d.rectangle([0,0,W,TITLE_H],fill=PANEL)
    text((PAD+4,10),"K2_SCN01 v3e 搜打撤街区布局",f_title,TEXT)
    text((PAD+4,48),"非规整街道 · 地图仅编号 · 名称见图例",f_sub,MUTED)
    d.rectangle([0,TITLE_H,W,SCENE_BOT],fill=(14,16,22))

    # streets
    poly([(-5,-3.5),(27,-3.5),(35,7),(39,21),(31,35.5),(9,35.5),(-3.5,27),(-5,9)], STREET)
    poly([(2,2),(18,1),(22,8),(20,20),(6,22),(1,12)], SIDE)
    poly([(22,10),(34,12),(35,24),(26,28),(22,20)], SIDE)
    poly([(-4.5,8),(-0.8,8),(-0.8,18),(-4.5,18)], STREET)
    poly([(-4,9),(-1.3,9),(-1.3,17),(-4,17)], SIDE)
    poly([(10,30),(32,30),(34,34),(12,35)], STREET)
    rect(28,28,36,34,STREET)
    for i in range(3):
        line(29+i*2.2,29,30.5+i*2.2,32.5,(200,200,205),2)

    # police
    poly([(4,18),(14,17),(16,22),(15,28),(8,29),(3,25),(2,20)], WALL)
    poly([(4.3,18.5),(13.5,17.6),(15.4,22),(14.5,27.3),(8.3,28.3),(3.5,24.5),(2.6,20.3)], P_FL)
    line(8,18.2,8,24,WALL,3); line(8,24,14.8,24,WALL,3); line(11,17.8,11,24,WALL,3)
    line(8,21,4,21,WALL,3); line(3.2,24.5,8,24.5,WALL,3); line(11,24,11,28,WALL,3)
    rect(7.6,19.5,8.4,20.5,DOOR); rect(9.5,23.6,10.5,24.4,DOOR); rect(10.6,25.5,11.4,26.5,DOOR)
    rect(5,18.8,7,19.6,(55,58,65)); rect(11.5,18.5,13.5,19.3,(55,58,65))
    rect(11.5,20,13.5,20.8,(55,58,65)); rect(4.5,21.5,6.5,22.5,(55,58,65))
    rect(8.5,25,10.5,26,(55,58,65)); rect(12,25,14,27.5,(55,58,65))
    poly([(14,14),(20,14),(21,18),(15,19)], YARD)
    rect(15.5,14.2,17,15.5,(70,72,78))
    line(14,14,20,14,WALL,4); line(20,14,21,18,WALL,4)
    rect(17.2,13.7,18.8,14.3,DOOR)

    # warehouse
    poly([(24,8),(36,6),(38,16),(26,18)], WALL)
    poly([(24.5,8.5),(35.3,6.7),(37.2,15.3),(26.4,17.2)], W_FL)
    for i in range(4):
        x0=26+i*2.2; rect(x0,9.5,x0+0.7,15.5,(50,55,60))
    line(32,7.5,32,16.5,WALL,3); line(32,12,37,11.2,WALL,3)
    rect(33,8.5,36,11,(55,58,65)); rect(33,12.5,36.5,15.5,(55,58,65))
    rect(31.6,10,32.4,11,DOOR); rect(31.6,13.5,32.4,14.5,DOOR)
    rect(25,12,25.8,13.2,DOOR)
    rect(27,10,28,11,(90,80,50)); rect(29,13,30,14,(90,80,50))

    # clinic
    poly([(0,4),(9,3),(10,10),(1,11)], WALL)
    poly([(0.5,4.5),(8.5,3.6),(9.3,9.4),(1.5,10.4)], C_FL)
    line(4.5,3.8,5,10.2,WALL,3); line(5,7,9.5,6.5,WALL,3)
    rect(1.5,5,3.5,6.5,(55,58,65)); rect(6,4.5,8,5.5,(55,58,65)); rect(6.5,7.5,8.5,9,(55,58,65))
    rect(4.7,5.5,5.3,6.5,DOOR); rect(6.5,6.3,7.5,7.0,DOOR); rect(4.2,3.5,5.5,4.0,DOOR)

    # v2.3 house
    rect(12,0,22,7,V_FL,(50,52,60),2); rect(12,7,22,14,V_FL,(50,52,60),2)
    rect(12,3.5,15.2,6.5,(64,58,62),(50,52,60),2)
    for seg in [((12,0),(22,0)),((12,14),(22,14)),((12,0),(12,14)),((22,0),(22,14)),((12,7),(22,7))]:
        line(seg[0][0],seg[0][1],seg[1][0],seg[1][1],WALL,3)
    rect(15.5,-0.15,18.5,0.15,DOOR); rect(21.85,2,22.15,4,WIN)
    rect(19,1.5,21,2.3,(55,58,65)); rect(19,3.5,21,4.3,(55,58,65))
    rect(13.5,8.5,16,9.5,(55,58,65)); rect(13,11,14.5,13,(55,58,65))

    rect(-3.8,12,-2.2,13.8,(90,85,70))
    rect(34,18,39,20.5,(100,90,55))
    for p in [(7,32),(18,34),(26,35),(0,15),(-3,22),(23,4),(38,25)]:
        c=WP(*p); d.ellipse([c[0]-6,c[1]-6,c[0]+6,c[1]+6],fill=(45,110,70))

    # loot — larger, distinct shapes; positions clear of paths
    loot(2.2, 5.5, 'L')
    loot(7.5, 8.5, 'M')
    loot(5.5, 19.0, 'M')
    loot(12.8, 19.2, 'M')
    loot(9.2, 27.2, 'H')   # police monitor — north of rooms, away from orange
    loot(13.2, 27.0, 'M')
    loot(28.0, 11.0, 'H')
    loot(34.8, 9.2, 'H')
    loot(34.2, 14.2, 'M')
    loot(16.2, 2.2, 'M')
    loot(14.2, 9.2, 'M')
    loot(18.5, 11.5, 'L')
    loot(-3.0, 14.5, 'L')

    # player routes
    arrow([(8,-2.5),(5,2),(4.8,3.7),(8,8),(11.5,5),(15.5,0.15),(8,4),(-2,10),(-3.2,15.0)], SAFE, 9)
    arrow([(10,-2.5),(16,8),(17.8,14.0),(13.5,17.8),(9.5,19.5),(15,23),(24,14),(25.3,12.6),(32,17),(36.5,19.2)], HOT, 9)

    # enemies — D ends at ⑫ hot extract
    arrow([(6,-1.5),(15.5,0.0)], EA, 8)
    arrow([(22,12),(21.2,14.5),(18.0,14.15)], EB, 8)
    arrow([(38.5,10),(36.5,8),(35.2,7.3)], EC, 8)
    arrow([(22,35),(30,28),(36.5,22),(37.0,19.6)], ED, 8)  # north → ⑫

    # extract / spawn
    for x,y,col in [(-3.2,15.2,SAFE),(37.0,19.5,HOT)]:
        c=WP(x,y); d.rectangle([c[0]-9,c[1]-9,c[0]+9,c[1]+9],fill=col,outline=TEXT,width=2)
    c=WP(9,-2.8)
    d.ellipse([c[0]-11,c[1]-11,c[0]+11,c[1]+11],fill=(100,220,255),outline=TEXT,width=2)

    a,b=WP(28,1.5),WP(33,1.5)
    d.line([a,b],fill=TEXT,width=4)

    # NUMBERS — carefully spaced, away from arrows
    markers=[
        (1, -2.5, 13.0),     # 西巷 — left of alley loot
        (2, 17.5, 16.5),     # 停车场 — east of yard
        (3, 31, 32),         # 北街停车
        (4, 6.5, 22.5),      # 警局中心偏左
        (5, 30.5, 12.5),     # 仓库中心
        (6, 3.5, 7.2),       # 诊所中心偏左上
        (7, 17.0, 7.0),      # v2.3 主屋正中
        (8, 15.8, 15.0),     # 门卫亭 — slightly NW of gate
        (9, 38.0, 21.0),     # 废车 — NE of extract, clear of ⑫
        (10, 9.0, -2.8),     # 进场
        (11, -3.2, 15.2),    # 安全撤离
        (12, 37.0, 19.5),    # 高危撤离
        (13, 9.2, 27.8),     # 高货警局 — north of diamond
        (14, 28.5, 9.5),     # 高货仓库 — north of shelves
        (15, 12.5, 20.5),    # 中货示意 — police office north edge
        (16, 1.5, 5.2),      # 低货诊所 — SW of clinic furniture
        (17, 17.0, -0.55),   # E1 — south of door, clear of ⑦
        (18, 24.6, 12.8),    # 仓库西门 — west of door
        (19, 18.0, 13.85),   # 院子门
        (20, 4.8, 3.35),     # 诊所街门 — north of door
    ]
    centers=[]
    for n,x,y in markers:
        fill=BLUE
        if n==10: fill=(100,220,255)
        if n==11: fill=SAFE
        if n==12: fill=HOT
        if n in (13,14): fill=LOOT_H
        if n==15: fill=LOOT_M
        if n==16: fill=LOOT_L
        if n in (17,18,19,20): fill=DOOR
        centers.append((n,num(n,x,y,fill=fill)))

    # min distance check between number centers
    close=[]
    for i in range(len(centers)):
        for j in range(i+1,len(centers)):
            ni,ci=centers[i]; nj,cj=centers[j]
            dist=math.hypot(ci[0]-cj[0],ci[1]-cj[1])
            if dist<26:
                close.append((ni,nj,round(dist,1)))

    # ===== LEGEND =====
    d.rectangle([0,LEG_TOP,W,H_L],fill=PANEL)
    d.line([(0,LEG_TOP),(W,LEG_TOP)],fill=PANEL_BD,width=3)
    text((PAD+4,LEG_TOP+8),"编号图例 · 物资●低 ■中 ◆高",f_h,TEXT)

    legend=[
        (1,"西小巷死胡同","街道"),(2,"警局前停车场","街道"),(3,"北街停车斜线","街道"),
        (4,"警局多房间","内景栋"),(5,"仓库货架区","内景栋"),(6,"诊所小隔间","内景栋"),
        (7,"v2.3主屋","冻结"),(8,"门卫亭+院子门","新增"),(9,"废面包车","新增"),
        (10,"玩家进场点","动线"),(11,"安全撤离点","低收益"),(12,"高危撤离点","高收益"),
        (13,"高档物资(警局)","◆红"),(14,"高档物资(仓库)","◆红"),
        (15,"中档物资点","■黄"),(16,"低档物资点","●绿"),
        (17,"主屋E1正门","进屋"),(18,"仓库西门","进屋"),
        (19,"院子大门","进屋"),(20,"诊所街门","进屋"),
    ]
    cols=2; col_w=(W-PAD*2)//cols; ROW_H=32; sy=LEG_TOP+44; badge=24
    bbs=[]
    for i,(n,name,st) in enumerate(legend):
        col=i%cols; row=i//cols
        x=PAD+4+col*col_w; y=sy+row*ROW_H
        d.ellipse([x,y+4,x+badge,y+4+badge],fill=BLUE,outline=TEXT,width=2)
        text((x+badge/2,y+4+badge/2),str(n),f_num,NUM_FG,"mm")
        s=f"{name} · {st}"
        text((x+badge+6,y+5),s,f_leg,TEXT)
        bbs.append(d.textbbox((x+badge+6,y+5),s,font=f_leg))

    rows=(len(legend)+1)//cols
    yy=sy+rows*ROW_H+8
    text((PAD+4,yy),"路线 / 来怪",f_h,TEXT); yy+=34
    routes=[
        (SAFE,"蓝线 安全：进场→诊所→主屋→⑪西巷撤离"),
        (HOT,"橙线 高危：进场→警局→仓库→⑫东撤离"),
        (EA,"A橙怪 T0–4 南压⑰E1"),
        (EB,"B黄怪 T4–8 经⑲院子门进警局"),
        (EC,"C粉怪 T8–12 仓库东侧压⑱"),
        (ED,"D紫怪 T10–15 北街压⑫东撤离点"),
    ]
    pbbs=[]
    for col,lab in routes:
        d.rectangle([PAD+4,yy+2,PAD+24,yy+24],fill=col)
        text((PAD+32,yy),lab,f_leg,col)
        pbbs.append(d.textbbox((PAD+32,yy),lab,font=f_leg))
        yy+=34

    box=yy+10
    # ensure full 已定 box fits
    box_h=44+4*38+16
    if box+box_h > H_L-PAD:
        # shouldn't happen with H_L=2500
        pass
    d.rectangle([PAD,box,W-PAD,box+box_h],fill=(24,40,32),outline=OK,width=4)
    text((PAD+12,box+12),"已定 / 不变项",f_h,OK)
    dec=[
        "① v2.3主屋比例/墙1.2×0.5/灰阶墙0.78·0.66地0.38·0.30冻结",
        "② 镜头正交俯角55°方位-20°；建议target(16,14,0.5) ortho≈52",
        "③ 布局非规整；内景各栋不同；动线见 FLOW_v3e",
        "④ 来怪多向A/B/C/D；鸟居摊位灯笼不做；全灰无贴图",
    ]
    y=box+48
    dbbs=[]
    for s in dec:
        text((PAD+12,y),s,f_leg,TEXT)
        dbbs.append(d.textbbox((PAD+12,y),s,font=f_leg))
        y+=36

    # fill remaining below box with panel (already panel)
    def ov(a,b,p=2):
        return not (a[2]+p<=b[0] or b[2]+p<=a[0] or a[3]+p<=b[1] or b[3]+p<=a[1])
    fails=[]
    for arr in (bbs,pbbs,dbbs):
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                if ov(arr[i],arr[j]): fails.append((i,j))

    need_h=int(box+box_h+PAD+16)
    if need_h > img.size[1]:
        raise RuntimeError(f'已定框被切: need {need_h} > H {img.size[1]}; box={box} box_h={box_h}')
    img=img.crop((0,0,W,need_h))
    map_frac=(SCENE_BOT-TITLE_H)/img.size[1]
    if map_frac < 0.70:
        raise RuntimeError(f'map_frac {map_frac:.3f} < 0.70')
    # verify 已定 bottom pixels not empty/cut: sample green border
    img.save(OUT_L)
    print('LAYOUT',img.size,'map_frac',round(map_frac,3),'close_nums',close,'fails',len(fails),
          'box_bottom',box+box_h)
    return hashlib.sha256(OUT_L.read_bytes()).hexdigest(), close, fails, map_frac

def make_flow():
    H=1600
    f_title=F(40); f_h=F(36); f_leg=F(36); f_sub=F(28)
    img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
    PAD=20
    def text(xy,s,font,fill=TEXT,anchor="lt"):
        d.text(xy,s,font=font,fill=fill,anchor=anchor)

    d.rectangle([0,0,W,80],fill=PANEL)
    text((PAD,14),"K2_SCN01 v3e 搜打撤动线",f_title,TEXT)
    text((PAD,52),"安全线 vs 高危线 · 来怪节奏",f_sub,MUTED)

    # compact stage cards
    stages=[
        (100, SAFE, "① 进场", "⑩ 南街进场点"),
        (250, LOOT_M, "② 搜刮", "低●诊所  中■主屋·警局  高◆仓库·监控"),
        (400, EA, "③ 交火", "A→E1  B→院子门  C→仓库  D→⑫撤离"),
        (550, HOT, "④ 撤离", "⑪西巷安全低收益 ｜ ⑫东废车高危高收益"),
    ]
    for y,col,title,body in stages:
        d.rounded_rectangle([PAD,y,W-PAD,y+120],radius=12,fill=(32,36,48),outline=col,width=3)
        text((PAD+16,y+16),title,f_h,col)
        text((PAD+16,y+64),body,f_leg,TEXT)

    # two routes side by side — compact
    d.rounded_rectangle([PAD,700,W//2-10,1080],radius=12,fill=(28,45,55),outline=SAFE,width=3)
    text((PAD+14,716),"安全线（蓝）",f_h,SAFE)
    for i,s in enumerate(["⑩进场","诊所⑳ 低/中","主屋⑰ 中","⑪西巷撤离","风险低 · 收益低"]):
        text((PAD+14,770+i*52),f"→ {s}",f_leg,TEXT)

    d.rounded_rectangle([W//2+10,700,W-PAD,1080],radius=12,fill=(55,35,30),outline=HOT,width=3)
    text((W//2+24,716),"高危线（橙）",f_h,HOT)
    for i,s in enumerate(["⑩进场","警局⑲ 中/高","仓库⑱ 高","⑫东撤离","风险高 · 收益高"]):
        text((W//2+24,770+i*52),f"→ {s}",f_leg,TEXT)

    d.rounded_rectangle([PAD,1100,W-PAD,1380],radius=12,fill=(36,32,48),outline=ED,width=3)
    text((PAD+14,1116),"来怪节奏",f_h,ED)
    for i,(c,s) in enumerate([
        (EA,"A T0–4 南压E1，逼决策"),
        (EB,"B T4–8 院子门进警局，打断搜刮"),
        (EC,"C T8–12 仓库侧压，惩罚恋战"),
        (ED,"D T10–15 北压⑫东撤离，逼签走"),
    ]):
        d.rectangle([PAD+16,1170+i*48,PAD+40,1194+i*48],fill=c)
        text((PAD+52,1168+i*48),s,f_leg,TEXT)

    d.rounded_rectangle([PAD,1400,W-PAD,H-PAD],radius=12,fill=(24,40,32),outline=OK,width=3)
    text((PAD+14,1416),"已定：玩法搜打撤；镜头55°/-20°；target(16,14,0.5) ortho≈52；主屋灰阶冻结；全灰无贴图",f_sub,TEXT)

    img.save(OUT_F)
    print('FLOW',img.size)
    return hashlib.sha256(OUT_F.read_bytes()).hexdigest()

sha_l, close, fails, map_frac = make_layout()
sha_f = make_flow()
print('SHA_L',sha_l)
print('SHA_F',sha_f)
print('close',close)
print('fails',fails,'map_frac',map_frac)
