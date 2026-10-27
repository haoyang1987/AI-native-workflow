#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K2_SCN01 v3e r2 — 按内容包围盒裁地图，图例紧贴，总高≤2400"""
from PIL import Image, ImageDraw, ImageFont
import math, os, subprocess, hashlib, numpy as np
from pathlib import Path

ROOT = Path("/workspace/tasks/K2_SCN01/v3e_street_plan")
OUT_L = ROOT / "LAYOUT_street_v3e.png"
OUT_F = ROOT / "FLOW_v3e.png"
W = 1080

BG=(20,22,28); STREET=(40,44,52); SIDE=(140,136,122); YARD=(58,60,68)
WALL=(155,158,165); TEXT=(245,247,250); MUTED=(170,178,190)
PANEL=(28,32,42); PANEL_BD=(85,95,115); OK=(90,220,140)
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

def content_bbox(im, thr=28, pad=20):
    arr=np.asarray(im.convert('RGB'))
    mask=arr.mean(2)>thr
    ys,xs=np.where(mask)
    if len(xs)==0:
        return (0,0,im.width,im.height)
    x0=max(0,int(xs.min())-pad); y0=max(0,int(ys.min())-pad)
    x1=min(im.width,int(xs.max())+1+pad); y1=min(im.height,int(ys.max())+1+pad)
    return (x0,y0,x1,y1)

def draw_map_only():
    """Draw world on oversized canvas, return cropped map at full width."""
    f_num=F(18)
    # world bounds tight to content
    WX0,WY0,WX1,WY1=-4.5,-3.0,39.5,35.0
    # render at width W with scale from width; height = content aspect
    PAD=0
    S=(W)/(WX1-WX0)
    Mh=int(math.ceil((WY1-WY0)*S))+4
    img=Image.new("RGB",(W,Mh),BG); d=ImageDraw.Draw(img)
    ox,oy=0,2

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
        if tier=='L':
            rr=14; d.ellipse([c[0]-rr,c[1]-rr,c[0]+rr,c[1]+rr],fill=LOOT_L,outline=TEXT,width=2)
        elif tier=='M':
            s=13; d.rectangle([c[0]-s,c[1]-s,c[0]+s,c[1]+s],fill=LOOT_M,outline=TEXT,width=2)
        else:
            s=15; d.polygon([(c[0],c[1]-s),(c[0]+s,c[1]),(c[0],c[1]+s),(c[0]-s,c[1])],fill=LOOT_H,outline=TEXT)

    # streets
    poly([(-4.2,-2.8),(27,-2.8),(35,7),(39,21),(31,34.5),(9,34.5),(-3.2,27),(-4.2,9)], STREET)
    poly([(2,2),(18,1),(22,8),(20,20),(6,22),(1,12)], SIDE)
    poly([(22,10),(34,12),(35,24),(26,28),(22,20)], SIDE)
    poly([(-4.2,8),(-0.8,8),(-0.8,18),(-4.2,18)], STREET)
    poly([(-3.7,9),(-1.3,9),(-1.3,17),(-3.7,17)], SIDE)
    poly([(10,30),(32,30),(34,34),(12,34.5)], STREET)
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
    rect(31.6,10,32.4,11,DOOR); rect(31.6,13.5,32.4,14.5,DOOR); rect(25,12,25.8,13.2,DOOR)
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
    for p in [(7,32),(18,34),(26,34.2),(0,15),(-3,22),(23,4),(38,25)]:
        c=WP(*p); d.ellipse([c[0]-6,c[1]-6,c[0]+6,c[1]+6],fill=(45,110,70))

    loot(2.2,5.5,'L'); loot(7.5,8.5,'M'); loot(5.5,19.0,'M'); loot(12.8,19.2,'M')
    loot(9.2,27.2,'H'); loot(13.2,27.0,'M'); loot(28.0,11.0,'H'); loot(34.8,9.2,'H')
    loot(34.2,14.2,'M'); loot(16.2,2.2,'M'); loot(14.2,9.2,'M'); loot(18.5,11.5,'L'); loot(-3.0,14.5,'L')

    arrow([(8,-2.2),(5,2),(4.8,3.7),(8,8),(11.5,5),(15.5,0.15),(8,4),(-2,10),(-3.2,15.0)], SAFE, 9)
    arrow([(10,-2.2),(16,8),(17.8,14.0),(13.5,17.8),(9.5,19.5),(15,23),(24,14),(25.3,12.6),(32,17),(36.5,19.2)], HOT, 9)
    arrow([(6,-1.2),(15.5,0.0)], EA, 8)
    arrow([(22,12),(21.2,14.5),(18.0,14.15)], EB, 8)
    arrow([(38.5,10),(36.5,8),(35.2,7.3)], EC, 8)
    arrow([(24,34.2),(32,27),(36.2,21.5),(37.0,19.5)], ED, 9)

    for x,y,col in [(-3.2,15.2,SAFE),(37.0,19.5,HOT)]:
        c=WP(x,y); d.rectangle([c[0]-9,c[1]-9,c[0]+9,c[1]+9],fill=col,outline=TEXT,width=2)
    c=WP(8.5,-2.5)
    d.ellipse([c[0]-11,c[1]-11,c[0]+11,c[1]+11],fill=(100,220,255),outline=TEXT,width=2)
    a,b=WP(28,1.5),WP(33,1.5)
    d.line([a,b],fill=TEXT,width=4)

    markers=[
        (1,-2.8,12.5),(2,18.5,17.2),(3,31.5,32.5),(4,6.0,23.0),(5,31.0,13.0),
        (6,2.8,7.5),(7,17.0,8.5),(8,15.2,15.5),(9,38.5,22.0),(10,8.5,-2.5),
        (11,-3.2,15.2),(12,37.0,19.5),(13,8.5,28.2),(14,27.5,8.8),(15,13.0,21.2),
        (16,1.2,5.0),(17,17.0,-0.9),(18,24.2,13.2),(19,18.5,13.5),(20,5.2,3.2),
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

    close=[]
    for i in range(len(centers)):
        for j in range(i+1,len(centers)):
            dist=math.hypot(centers[i][1][0]-centers[j][1][0], centers[i][1][1]-centers[j][1][1])
            if dist<26: close.append((centers[i][0],centers[j][0],round(dist,1)))

    # crop to content + 20px
    bb=content_bbox(img, thr=26, pad=20)
    cropped=img.crop(bb)
    # scale to exact width W if needed (should already be ~W)
    if cropped.width != W:
        nh=int(round(cropped.height * W / cropped.width))
        cropped=cropped.resize((W,nh), Image.Resampling.LANCZOS)
    return cropped, close

def draw_legend_panel(width):
    """Single-column legend + routes + 已定, font 30px, return image."""
    f_title=F(34); f_h=F(30); f_leg=F(30); f_num=F(18)
    # estimate height then draw
    legend=[
        (1,"西小巷","街"),(2,"警局车场","街"),(3,"北街停车","街"),
        (4,"警局","内景"),(5,"仓库","内景"),(6,"诊所","内景"),
        (7,"v2.3主屋","冻"),(8,"门卫亭","新"),(9,"废面包车","新"),
        (10,"玩家进场","线"),(11,"安全撤离","低"),(12,"高危撤离","高"),
        (13,"高货警局","◆"),(14,"高货仓库","◆"),(15,"中档物资","■"),(16,"低档物资","●"),
        (17,"主屋E1","门"),(18,"仓库西门","门"),(19,"院子大门","门"),(20,"诊所街门","门"),
    ]
    routes=[
        (SAFE,"蓝线安全：诊所→主屋→⑪西巷"),
        (HOT,"橙线高危：警局→仓库→⑫东"),
        (EA,"A橙怪 T0–4 南压⑰E1"),
        (EB,"B黄怪 T4–8 经⑲进警局"),
        (EC,"C粉怪 T8–12 仓库侧压⑱"),
        (ED,"D紫怪 T10–15 北压⑫"),
    ]
    dec=[
        "① v2.3主屋墙1.2×0.5/灰阶墙0.78·0.66地0.38·0.30冻结",
        "② 镜头55°/-20°；建议target(16,14,0.5) ortho≈52",
        "③ 布局非规整；内景各异；动线见FLOW_v3e",
        "④ 来怪A/B/C/D；鸟居摊位灯笼不做；全灰无贴图",
    ]
    PAD=10; ROW=34; badge=20
    # 3-col for compactness to push map_frac >=55%
    cols=3; col_w=(width-PAD*2)//cols
    rows=(len(legend)+cols-1)//cols
    h = 4+28 + 30 + rows*ROW + 4+28 + len(routes)*34 + 4 + 34 + len(dec)*34 + 6
    img=Image.new("RGB",(width,h),PANEL); d=ImageDraw.Draw(img)
    def text(xy,s,font,fill=TEXT,anchor="lt"):
        d.text(xy,s,font=font,fill=fill,anchor=anchor)

    y=6
    text((PAD,y),"编号图例 · ●低 ■中 ◆高",f_h,TEXT); y+=32
    bbs=[]
    for i,(n,name,st) in enumerate(legend):
        col=i%cols; row=i//cols
        x=PAD+col*col_w; yy=y+row*ROW
        d.ellipse([x,yy+4,x+badge,yy+4+badge],fill=BLUE,outline=TEXT,width=2)
        text((x+badge/2,yy+4+badge/2),str(n),f_num,NUM_FG,"mm")
        s=f"{name} · {st}"
        text((x+badge+6,yy+5),s,f_leg,TEXT)
        bbs.append(d.textbbox((x+badge+6,yy+5),s,font=f_leg))
    y += rows*ROW + 6
    text((PAD,y),"路线 / 来怪",f_h,TEXT); y+=32
    pbbs=[]
    for col,lab in routes:
        d.rectangle([PAD,y+2,PAD+20,y+22],fill=col)
        text((PAD+28,y),lab,f_leg,col)
        pbbs.append(d.textbbox((PAD+28,y),lab,font=f_leg))
        y+=34
    y+=6
    box_top=y
    box_h=34+len(dec)*34+8
    d.rectangle([PAD,box_top,width-PAD,box_top+box_h],fill=(24,40,32),outline=OK,width=4)
    text((PAD+10,box_top+4),"已定 / 不变项",f_h,OK)
    yy=box_top+36
    dbbs=[]
    for s in dec:
        text((PAD+10,yy),s,f_leg,TEXT)
        dbbs.append(d.textbbox((PAD+10,yy),s,font=f_leg))
        yy+=34

    def ov(a,b,p=0):
        return not (a[2]+p<=b[0] or b[2]+p<=a[0] or a[3]+p<=b[1] or b[3]+p<=a[1])
    fails=[]
    for arr in (bbs,pbbs,dbbs):
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                if ov(arr[i],arr[j]): fails.append((i,j))
    # trim to content
    bb=content_bbox(img, thr=20, pad=8)
    return img.crop((0,0,width,min(img.height, bb[3]+4))), fails

def make_layout():
    f_title=F(34); f_sub=F(20)
    TITLE_H=42
    mmap, close = draw_map_only()
    legend, fails = draw_legend_panel(W)
    # stack: title | map | legend (no black gap)
    total_h = TITLE_H + mmap.height + legend.height
    # if >2400, scale map down slightly to fit
    if total_h > 2400:
        max_map = 2400 - TITLE_H - legend.height
        if max_map < 400:
            raise RuntimeError(f'cannot fit: legend too tall {legend.height}')
        scale = max_map / mmap.height
        mmap = mmap.resize((W, max_map), Image.Resampling.LANCZOS)
        total_h = TITLE_H + mmap.height + legend.height
        print('map scaled to fit 2400, scale', round(scale,3))

    out=Image.new("RGB",(W,total_h),BG)
    d=ImageDraw.Draw(out)
    d.rectangle([0,0,W,TITLE_H],fill=PANEL)
    d.text((12,6),"K2_SCN01 v3e 搜打撤街区 · 仅编号见图例",font=f_title,fill=TEXT)
    out.paste(mmap,(0,TITLE_H))
    out.paste(legend,(0,TITLE_H+mmap.height))
    out.save(OUT_L)

    map_h = mmap.height
    map_frac = map_h / total_h
    # also map band without title for "地图区（不含图例）"
    map_only_frac = map_h / total_h  # user: 地图区（不含图例）高度占比 — typically of full canvas
    # User asked: 地图区（不含图例）的高度占比 — I'll report map_h / total_h AND map_h/(map_h+legend) clarifying
    print('LAYOUT',out.size,'map_h',map_h,'legend_h',legend.height,'title',TITLE_H)
    print('map_frac_of_full',round(map_frac,4),'map_of_map+legend',round(map_h/(map_h+legend.height),4))
    print('close',close,'fails',fails)
    # black gap check in final
    arr=np.asarray(out.convert('RGB'))
    row=(arr.mean(2)>28).any(1)
    gaps=[]; in_gap=False; start=0
    for y in range(out.height):
        if (not row[y]) and not in_gap: in_gap=True; start=y
        elif row[y] and in_gap: gaps.append((start,y-1,y-start)); in_gap=False
    big=[g for g in gaps if g[2]>40]
    print('black_gaps>40',big)
    return hashlib.sha256(OUT_L.read_bytes()).hexdigest(), map_frac, map_h, total_h, close, fails, big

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
    return hashlib.sha256(OUT_F.read_bytes()).hexdigest()

sha_l, map_frac, map_h, total_h, close, fails, gaps = make_layout()
sha_f = make_flow()
print('SHA_L',sha_l)
print('SHA_F',sha_f)
print('MEASURED map_h',map_h,'total',total_h,'map_frac',round(map_frac*100,2),'%')
