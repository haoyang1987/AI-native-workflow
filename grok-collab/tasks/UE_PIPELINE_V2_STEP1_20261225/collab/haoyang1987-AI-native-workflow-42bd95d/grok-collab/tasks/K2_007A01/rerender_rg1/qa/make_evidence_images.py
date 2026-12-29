"""依据本轮 Blender 导出的几何和实渲帧生成证据图；不推断验收结论。"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont, ImageOps

W = pathlib.Path(r"C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1")
FONT = pathlib.Path(r"C:\Windows\Fonts\msyh.ttc")
FFMPEG = pathlib.Path(r"C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe")
FFPROBE = pathlib.Path(r"C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe")
OUT = W / "out"
QA = W / "qa"
SHOTS = [(f"S0{i+1}", i * 4.0, (i + 1) * 4.0, i * 4.0 + 2.0) for i in range(4)]
FONTS = {}
ARTIFACTS = []


def font(size):
    if size not in FONTS:
        FONTS[size] = ImageFont.truetype(str(FONT), size)
    return FONTS[size]


def digest(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def save(im, p, description, **extra):
    p = pathlib.Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    im.save(p)
    ARTIFACTS.append({"path": str(p), "sha256": digest(p), "description": description,
                      "dimensions": list(im.size), **extra})


def label(draw, xy, value, size=22, fill=30, anchor=None):
    draw.text(xy, str(value), font=font(size), fill=fill, anchor=anchor)


def center(people):
    if not people:
        return None
    return [sum(p["location"][i] for p in people) / len(people) for i in range(3)]


def dashed(draw, xy0, xy1, fill=90, width=2, dash=9, gap=6):
    dx, dy = xy1[0] - xy0[0], xy1[1] - xy0[1]
    length = math.hypot(dx, dy)
    if length == 0:
        return
    for offset in range(0, int(length) + 1, dash + gap):
        stop = min(length, offset + dash)
        draw.line((xy0[0]+dx*offset/length, xy0[1]+dy*offset/length,
                   xy0[0]+dx*stop/length, xy0[1]+dy*stop/length), fill=fill, width=width)


def arrow(draw, a, b, fill=40, width=3):
    draw.line((*a, *b), fill=fill, width=width)
    theta = math.atan2(b[1]-a[1], b[0]-a[0])
    wing = 10
    points = [b, (b[0]-wing*math.cos(theta-.45), b[1]-wing*math.sin(theta-.45)),
              (b[0]-wing*math.cos(theta+.45), b[1]-wing*math.sin(theta+.45))]
    draw.polygon(points, fill=fill)


def dashed_path(draw, points, fill=75, width=2, dash=8, gap=6):
    """跨越密集采样点连续计量虚线，避免每小段重新起笔变成实线。"""
    phase = 0.0
    period = dash + gap
    for a, b in zip(points, points[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy)
        if length <= 1e-9:
            continue
        used = 0.0
        while used < length - 1e-9:
            ink = phase < dash
            boundary = dash if ink else period
            step = min(length - used, boundary - phase)
            if ink and step > 1e-9:
                draw.line((a[0]+dx*used/length, a[1]+dy*used/length,
                           a[0]+dx*(used+step)/length, a[1]+dy*(used+step)/length),
                          fill=fill, width=width)
            used += step
            phase = (phase + step) % period


def nearest(frames, t):
    row = min(frames, key=lambda x: abs(float(x["time_s"]) - t))
    if abs(float(row["time_s"]) - t) > 0.034:
        raise ValueError(f"缺少 {t:.3f} 秒几何数据，最近时刻为 {row['time_s']}")
    return row


def panel(im, box, bounds, geometry, snapshot, trajectory, title, show_labels=True):
    """世界坐标 X 向右、Y 向上；等比例正投影，未伸缩路宽。"""
    draw = ImageDraw.Draw(im)
    bx0, by0, bx1, by1 = box
    label(draw, (bx0, by0), title, 22)
    rect = (bx0+48, by0+38, bx1-18, by1-33)
    xmin, xmax, ymin, ymax = bounds
    sx = (rect[2]-rect[0])/(xmax-xmin)
    sy = (rect[3]-rect[1])/(ymax-ymin)
    scale = min(sx, sy)
    pw, ph = scale*(xmax-xmin), scale*(ymax-ymin)
    ox = (rect[0]+rect[2]-pw)/2
    oy = (rect[1]+rect[3]-ph)/2

    def point(pos):
        return ox+(pos[0]-xmin)*scale, oy+(ymax-pos[1])*scale

    def world_rect(a, b):
        aa, bb = point(a), point(b)
        return (min(aa[0],bb[0]), min(aa[1],bb[1]), max(aa[0],bb[0]), max(aa[1],bb[1]))

    layer = Image.new("L", im.size, 255)
    ld = ImageDraw.Draw(layer)
    road = geometry["road_bounds"]
    rlo, rhi = road
    # 道路沿 X 延伸；Y 的两侧边界取实测道路范围。
    ld.rectangle(world_rect((xmin, rlo[1]), (xmax, rhi[1])), fill=235)
    for y in (rlo[1], rhi[1]):
        ld.line((*point((xmin,y)), *point((xmax,y))), fill=100, width=2)
    for ob in geometry.get("static_obstacles", []):
        a, b = ob["bounds"]
        if b[0] < xmin or a[0] > xmax or b[1] < ymin or a[1] > ymax:
            continue
        category = ob.get("category", "")
        fill = 158 if "door" in category.lower() or "门" in category else 192
        ld.rectangle(world_rect(a,b), fill=fill, outline=100, width=1)
    for h in snapshot.get("horde", []):
        p = h["location"]
        if xmin <= p[0] <= xmax and ymin <= p[1] <= ymax:
            x,y = point(p)
            radius = max(1.3, float(h.get("radius",.23))*scale)
            ld.ellipse((x-radius,y-radius,x+radius,y+radius), fill=140, outline=88)
    for a in snapshot.get("anchors", []):
        if not a.get("bounds"):
            continue
        aa,bb = a["bounds"]
        if bb[0] < xmin or aa[0] > xmax or bb[1] < ymin or aa[1] > ymax:
            continue
        x0,y0,x1,y1 = world_rect(aa,bb)
        for u,v in [((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))]:
            dashed(ld,u,v,55,2,5,4)
    squad_points, camera_points = [], []
    for f in trajectory:
        c = center(f.get("squad", []))
        if c:
            squad_points.append(point(c))
        cam = f.get("camera")
        if cam and cam.get("location"):
            camera_points.append(point(cam["location"]))
    if len(squad_points) > 1:
        ld.line(squad_points, fill=15, width=5, joint="curve")
    dashed_path(ld,camera_points)
    for member in snapshot.get("squad", []):
        x,y = point(member["location"])
        r = max(3, float(member.get("radius",.28))*scale)
        ld.ellipse((x-r,y-r,x+r,y+r), fill=25, outline=255, width=1)
    if squad_points:
        a,b = squad_points[0],squad_points[-1]
        ld.ellipse((a[0]-7,a[1]-7,a[0]+7,a[1]+7), fill=255, outline=0, width=3)
        ld.rectangle((b[0]-6,b[1]-6,b[0]+6,b[1]+6), fill=15, outline=255, width=1)
        if show_labels:
            label(ld,(a[0]+10,a[1]-22),"起点",19,10)
            label(ld,(b[0]+10,b[1]+4),"终点",19,10)
    # 裁剪只限制显示范围，不改几何。
    clip = (int(ox),int(oy),int(ox+pw)+1,int(oy+ph)+1)
    im.paste(layer.crop(clip),clip[:2])
    draw = ImageDraw.Draw(im)
    draw.rectangle((ox,oy,ox+pw,oy+ph),outline=150,width=1)
    step = 5 if xmax-xmin <= 40 else 10
    for x in range(math.ceil(xmin/step)*step, math.floor(xmax/step)*step+1, step):
        px,py = point((x,ymin))
        draw.line((px,py,px,py+5),fill=70,width=1)
        label(draw,(px,py+8),f"{x}",16,70,"mt")
    for y in range(math.ceil(ymin/5)*5, math.floor(ymax/5)*5+1,5):
        px,py = point((xmin,y))
        label(draw,(px-8,py),f"{y}",16,70,"rm")
    label(draw,(bx1-20,by1-9),"世界坐标／米",16,80,"ra")
    return {"world_bounds":list(bounds),"snapshot_time_s":snapshot["time_s"],
            "path_samples":len(trajectory),"uniform_scale_px_per_m":scale}


def make_topdowns(geometry):
    frames = geometry["frames"]
    paths = geometry.get("path",geometry.get("squad_path",frames))
    paths = sorted(paths,key=lambda x:x["time_s"])
    road = geometry["road_bounds"]
    ylo,yhi = road[0][1]-1.4,road[1][1]+1.4
    total = [p for f in frames for p in f.get("horde",[])]
    hmin = min(p["location"][0] for p in total)
    hmax = max(f["camera"]["location"][0] for f in frames)
    full_bounds = (hmin-1.0,hmax+2.0,ylo,yhi)
    for shot,start,end,t in SHOTS:
        snap = nearest(frames,t)
        path = [f for f in paths if start-1e-6 <= f["time_s"] <= end+1e-6]
        if len(path)<2:
            raise ValueError(f"{shot} 轨迹少于两个样本")
        cc = [center(f.get("squad",[])) for f in path]
        cc = [p for p in cc if p]
        camx = [f["camera"]["location"][0] for f in path if f.get("camera")]
        bounds = (min(p[0] for p in cc)-17,max(camx)+2,ylo,yhi)
        im = Image.new("L",(1480,1030),255)
        d = ImageDraw.Draw(im)
        label(d,(35,25),f"{shot} 俯视动线｜{start:.0f}–{end:.0f} 秒",31)
        label(d,(35,75),f"尸潮与占位锚点取 {t:.3f} 秒；小队和相机路径取本分镜实际导出样本",21,70)
        p1=panel(im,(25,120,1455,680),bounds,geometry,snap,path,"近端：小队动线、障碍与尸潮前沿")
        p2=panel(im,(25,695,1455,940),full_bounds,geometry,snap,path,"全纵深：尸潮横向覆盖与来向",False)
        label(d,(35,967),"黑实线：小队中心　灰虚线：相机　圆圈：起点　方块：终点　灰点：尸潮",20,40)
        label(d,(35,997),"灰框：路缘与护栏实体外包围框　虚框：门或武器非实体占位锚点　上下实线：道路边界",20,40)
        save(im,OUT/f"K2_007A01_rg1_top_{shot}.png",f"{shot} 实际几何俯视动线",panels=[p1,p2])
    im=Image.new("L",(1480,1040),255)
    d=ImageDraw.Draw(im)
    label(d,(35,25),"RG1 俯视总览｜0–16 秒连续道路跟拍",31)
    label(d,(35,75),"四个时刻显示尸潮范围；全部路径来自工作副本导出。未渲染 16 秒后的内容。",21,70)
    for idx,(shot,start,end,t) in enumerate(SHOTS):
        top=120+idx*205
        snap=nearest(frames,t)
        panel(im,(25,top,1455,top+197),full_bounds,geometry,snap,paths,
              f"{shot}｜{t:.0f} 秒｜尸潮 {len(snap.get('horde',[]))} 个导出实例；小队 {len(snap.get('squad',[]))} 人",False)
    label(d,(35,962),"黑实线：0–16 秒小队中心路径　灰虚线：相机路径　灰点：尸潮　灰框：路缘与护栏",20,40)
    label(d,(35,995),"圆圈：0 秒起点　方块：16 秒终点　上下实线：道路边界　门／武器仅为占位锚点",20,40)
    save(im,OUT/"K2_007A01_rg1_top_overview.png","0–16 秒实际几何俯视总览")


def rendered_frame(frame):
    p=OUT/"frames"/f"{frame:04d}.png"
    if not p.is_file():
        raise FileNotFoundError(f"缺少本轮实渲帧：{p}")
    im=Image.open(p).convert("RGB")
    if im.size!=(720,900):
        raise ValueError(f"实渲帧尺寸不是 720×900：{p} {im.size}")
    return p,im


def make_comparisons():
    ref=W/"ref/1614_20260917-150825.mp4"
    rf=QA/"reference_frames"
    rf.mkdir(exist_ok=True)
    for shot,start,end,t in SHOTS:
        reference=rf/f"{shot}_{t:06.3f}s.png"
        cmd=[str(FFMPEG),"-v","error","-y","-i",str(ref),"-ss",f"{t:.6f}",
             "-frames:v","1",str(reference)]
        subprocess.run(cmd,check=True,timeout=30)
        render,grey=rendered_frame(round(t*30)+1)
        source=Image.open(reference).convert("RGB")
        reference_size=list(source.size)
        source=ImageOps.contain(source,(720,900),Image.Resampling.LANCZOS)
        im=Image.new("RGB",(1488,1015),(245,245,245))
        d=ImageDraw.Draw(im)
        label(d,(24,17),f"{shot} 同时刻镜头对照｜{t:.3f} 秒",30,(25,25,25))
        label(d,(24,63),"参考片",23,(35,35,35))
        label(d,(768,63),"RG1 灰模实渲",23,(35,35,35))
        im.paste(source,(24+(720-source.width)//2,100+(900-source.height)//2))
        im.paste(grey,(768,100))
        save(im,OUT/"compare"/f"K2_007A01_rg1_{shot}_sidebyside.png",f"{shot} 同时刻参考与灰模并排",
             time_s=t,render_frame=round(t*30)+1,render_source=str(render),render_sha256=digest(render),
             reference_source=str(reference),reference_sha256=digest(reference),reference_native_dimensions=reference_size,
             reference_resize="等比缩放；必要时留边，未裁剪")


def make_contacts():
    numbers=[1,20,21,61,121,181,241,301,361,410,411,480]
    width,height=320,400
    im=Image.new("RGB",(4*(width+20)+20,3*(height+50)+88),(245,245,245))
    d=ImageDraw.Draw(im)
    label(d,(20,17),"RG1 关键帧联系表｜实渲帧与人数事件前后",28,(25,25,25))
    items=[]
    for i,n in enumerate(numbers):
        p,frame=rendered_frame(n)
        x,y=20+(i%4)*(width+20),72+(i//4)*(height+50)
        im.paste(frame.resize((width,height),Image.Resampling.LANCZOS),(x,y+34))
        label(d,(x,y),f"{(n-1)/30:.3f} 秒／第 {n} 帧",20,(35,35,35))
        items.append({"frame":n,"time_s":(n-1)/30,"source":str(p),"sha256":digest(p)})
    save(im,QA/"contact_sheet.png","关键帧与人数事件前后联系表",frames=items)
    im=Image.new("RGB",(1492,525),(245,245,245))
    d=ImageDraw.Draw(im)
    label(d,(20,12),"RG1 小屏检查图｜每格 360×450 像素",25,(25,25,25))
    for i,(shot,_,_,t) in enumerate(SHOTS):
        _,frame=rendered_frame(round(t*30)+1)
        x=14+i*370
        label(d,(x,48),f"{shot}／{t:.0f} 秒",20,(35,35,35))
        im.paste(frame.resize((360,450),Image.Resampling.LANCZOS),(x,75))
    save(im,QA/"small_screen.png","四分镜小屏检查图；每格 360×450 像素")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only",choices=["all","top","compare","contact"],default="all")
    args=parser.parse_args()
    geometry_path=QA/"scene_geometry.json"
    if args.only in ("all","top"):
        geometry=json.loads(geometry_path.read_text(encoding="utf-8-sig"))
        make_topdowns(geometry)
    if args.only in ("all","compare"):
        make_comparisons()
    if args.only in ("all","contact"):
        make_contacts()
    manifest_path=QA/"image_evidence_manifest.json"
    old=[]
    if manifest_path.exists():
        old=json.loads(manifest_path.read_text(encoding="utf-8")).get("artifacts",[])
    replaced={a["path"] for a in ARTIFACTS}
    manifest={"stage":"RG1","description":"依据本轮几何与实渲帧制作；不代替碰撞验证或实时回放",
              "geometry_source":str(geometry_path),"geometry_sha256":digest(geometry_path) if geometry_path.exists() else None,
              "artifacts":[a for a in old if a["path"] not in replaced]+ARTIFACTS}
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"created":len(ARTIFACTS),"manifest":str(manifest_path),"paths":[a["path"] for a in ARTIFACTS]},ensure_ascii=False))


if __name__=="__main__":
    main()
