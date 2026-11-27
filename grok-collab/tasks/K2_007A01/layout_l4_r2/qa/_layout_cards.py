from pathlib import Path
import json
import math
import subprocess
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
PAPER, WHITE, INK, MUTE = "#f5f4ef", "#ffffff", "#1b1d1c", "#525651"
SHEET, ROAD, LINE, DOT = "#e4e3db", "#faf9f5", "#a19f95", "#9b9c94"
PLAN = {
    "S07": ("巨怪逼近", "26.000—32.000 秒", "七人从紧凑队形展开，迎向尸潮。", "31 秒时，巨怪已从队伍正前方逼近。"),
    "S08": ("弧带横扫", "32.000—38.000 秒", "弧带扫过横排，随后两人倒地。", "36.067 秒两人脚圈消失，36.267 秒可见倒地。"),
    "S09": ("回血至团灭", "38.000—46.667 秒", "三人先倒地，余下两人撑到末次冲击。", "41 秒后出现旋涡；46.667 秒最后两人均已倒地。"),
    "S10": ("失败后切宣传镜头", "46.667—50.833 秒", "失败面板之后，摩托、标志和商店位依次出现。", "47.533 秒出现失败面板，48.467 秒切宣传镜头。"),
}


@lru_cache(None)
def font(size, bold=False):
    return ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc" if bold and Path(r"C:\Windows\Fonts\msyhbd.ttc").exists() else r"C:\Windows\Fonts\msyh.ttc", size)


def label(d, pos, s, size=24, color=INK, bold=False, anchor="la"):
    d.text(pos, s, font=font(size, bold), fill=color, anchor=anchor)


def arrow(d, points, fill=INK, width=4, tip=11, dashed=False):
    for a, b in zip(points, points[1:]):
        x, y = a
        dx, dy = b[0] - x, b[1] - y
        length = math.hypot(dx, dy)
        if length < .8:
            continue
        if dashed:
            for k in range(0, math.ceil(length), 13):
                p, q = k / length, min(k + 7, length) / length
                d.line((x+p*dx, y+p*dy, x+q*dx, y+q*dy), fill=fill, width=width)
        else:
            d.line((a, b), fill=fill, width=width)
    if len(points) >= 2:
        b = points[-1]
        a = next((p for p in reversed(points[:-1]) if math.dist(p, b) > 1), None)
        if a is None:
            return
        theta = math.atan2(b[1]-a[1], b[0]-a[0])
        d.polygon([b]+[(b[0]-tip*math.cos(theta+t), b[1]-tip*math.sin(theta+t)) for t in (-.48, .48)], fill=fill)


def disc(d, p, r, fill, outline=None, width=1):
    x, y = p
    d.ellipse((x-r, y-r, x+r, y+r), fill=fill, outline=outline, width=width)


def symbol(d, p, kind):
    x, y = p
    if kind == "boss":
        pts = [(x,y-11),(x+11,y),(x,y+11),(x-11,y)]
        d.polygon(pts, fill=INK, outline=WHITE, width=2)
    elif kind == "live":
        disc(d,p,7,WHITE,INK,3)
    elif kind == "down":
        disc(d,p,7,WHITE)
        for sign in [-1,1]:
            d.line((x-5,y-sign*5,x+5,y+sign*5), fill=INK, width=3)
    elif kind == "camera":
        d.rounded_rectangle((x-9,y-6,x+9,y+7),2,fill=INK,outline=WHITE,width=1)
        disc(d,p,3,WHITE)
    else:
        disc(d,p,3,DOT)


def timecode(s):
    return f'{s["time_s"]:.3f} 秒'


def top(s):
    name = s["shot"]
    title, span, beat, _ = PLAN[name]
    im = Image.new("RGB", (1120, 1140), PAPER)
    d = ImageDraw.Draw(im)
    label(d,(50,30),f"{name}   {title}",44,bold=True)
    label(d,(1070,45),span,22,MUTE,anchor="ra")
    d.line((50,107,1070,107), fill=INK, width=2)
    label(d,(50,126),"战场俯视",25,bold=True)
    map_s = "团灭时的战场" if s.get("cta") else timecode(s)
    label(d,(697,130),map_s,21,MUTE,anchor="ra")
    left, y0, right, y1 = 50,183,696,1050
    road_min, road_max = sorted(s["road_y"])
    actors = [u["xy"] for u in s["squad"]] + [s["boss"],s["camera"]]
    xs = [p[0] for p in actors]
    near = max(xs)+1.9
    far = min(xs)-max(4.0,.42*(near-min(xs)))
    scale = min((right-left-40)/(road_max-road_min+2.4), (y1-y0-40)/(near-far))
    xc = (right+left)/2
    yc = (y1+y0)/2
    def pt(p):
        return (xc+(p[1]-(road_min+road_max)/2)*scale,yc+(p[0]-(near+far)/2)*scale)

    # Draw onto a clipped panel so off-map points cannot cover captions.
    panel = Image.new("RGB", im.size, SHEET)
    pd = ImageDraw.Draw(panel)
    xlo, xhi = pt([0,road_min])[0], pt([0,road_max])[0]
    pd.rectangle((xlo,y0,xhi,y1),fill=ROAD)
    for edge in (xlo,xhi):
        pd.line((edge,y0,edge,y1), fill=MUTE,width=3)
    for y in range(y0+2,y1,55):
        pd.line((xc,y,xc,y+21),fill="#d5d3ca",width=3)
    for enemy in s["horde"]:
        p=pt(enemy)
        if y0-3 <= p[1] <= y1+3:
            disc(pd,p,max(1.4,min(3.3,scale*.075)),DOT)
    def track(path, current, dashed):
        points = [pt(p) for p in path]
        if not points or math.dist(points[-1],pt(current)) > 1:
            points.append(pt(current))
        arrow(pd,points,"#5c5f58" if dashed else INK,3,12,dashed)
    track(s["boss_path"],s["boss"],False)
    track(s["camera_path"],s["camera"],True)
    for person in sorted(s["squad"],key=lambda p:p["alive"]):
        symbol(pd,pt(person["xy"]),"live" if person["alive"] else "down")
    symbol(pd,pt(s["boss"]),"boss")
    eye, vec = s["camera"],s["camera_direction"]
    norm = math.hypot(*vec[:2])
    if norm:
        aim = [eye[i]+vec[i]/norm*1.18 for i in (0,1)]
        arrow(pd,[pt(eye),pt(aim)],INK,3,9)
    symbol(pd,pt(eye),"camera")
    # 箭头独立占用上游路缘的一小块底板，尖端朝向队伍。
    sign_x=max(left+8,int(xlo+5))
    upstream=int(min(pt(u["xy"])[1] for u in s["squad"])-110)
    sign_y=max(y0+15,min(y0+125,upstream))
    pd.rounded_rectangle((sign_x,sign_y,sign_x+91,sign_y+71),8,fill=ROAD,outline=LINE)
    label(pd,(sign_x+45,sign_y+8),"来怪方向",16,INK,bold=True,anchor="ma")
    arrow(pd,[(sign_x+45,sign_y+34),(sign_x+45,sign_y+60)],INK,5,12)
    im.paste(panel.crop((left,y0,right,y1)),(left,y0))
    d.rectangle((left,y0,right,y1),outline=LINE,width=1)
    bar_len = 2*scale
    d.line((left,1076,left+bar_len,1076),fill=INK,width=3)
    for xx in (left,left+bar_len):
        d.line((xx,1070,xx,1078),fill=INK,width=2)
    label(d,(left,1083),"2 米",17,MUTE)
    label(d,(right,1075),"上方为道路深处",18,MUTE,anchor="ra")

    lx = 736
    label(d,(lx,178),"站位与动线",29,bold=True)
    alive=sum(bool(u["alive"]) for u in s["squad"])
    label(d,(lx,231),f"站立 {alive} 人    累计倒地 {len(s['squad'])-alive} 人",22)
    for i,(kind,txt) in enumerate([("live","站立队员"),("down","倒地点"),("horde","尸潮个体"),("boss","巨怪"),("camera","机位与朝向")]):
        yy=306+i*51
        symbol(d,(lx+12,yy),kind)
        label(d,(lx+43,yy),txt,21,anchor="lm")
    for i,(txt,dash) in enumerate([("巨怪动线",False),("镜头动线",True)]):
        yy=573+i*51
        arrow(d,[(lx,yy),(lx+37,yy)],INK,3,9,dash)
        label(d,(lx+50,yy),txt,21,anchor="lm")
    if s.get("cta"):
        c=s["cta"]
        d.line((lx,678,1070,678),fill=LINE)
        label(d,(lx,700),"宣传棚俯视",26,bold=True)
        label(d,(lx,742),"48.467 秒切镜",21,MUTE)
        pts=[c["camera"], c["target"], c["bike"], *c["path"]]
        xmin,xmax=min(p[0] for p in pts),max(p[0] for p in pts)
        ymin,ymax=min(p[1] for p in pts),max(p[1] for p in pts)
        sc=min(250/max(.5,xmax-xmin),125/max(.5,ymax-ymin))
        def cg(p):
            return (lx+167+(p[0]-(xmin+xmax)/2)*sc,866-(p[1]-(ymin+ymax)/2)*sc)
        d.rounded_rectangle((lx,789,1070,942),9,fill=SHEET)
        arrow(d,[cg(p) for p in c["path"]],MUTE,3,9,True)
        arrow(d,[cg(c["camera"]),cg(c["target"])],INK,3,10)
        symbol(d,cg(c["camera"]),"camera")
        disc(d,cg(c["bike"]),7,WHITE,INK,3)
        label(d,(lx,960),"镜头朝向摩托与车手",20)
        label(d,(lx,1000),"画面锚点：标志、两个商店位",18,MUTE)
    else:
        d.line((lx,679,1070,679),fill=LINE)
        info={"S07":["巨怪从道路深处逼近。","七人从紧凑队形展开。"],
              "S08":["弧带扫过横排。","36.267 秒可见两人倒地。"],
              "S09":["旋涡围住巨怪。","末次冲击后余下两人倒地。"]}[name]
        for i,line in enumerate(info):
            label(d,(lx,710+i*43),line,22)
    return im


def reference(s):
    stamp = s["frame0"] / 30
    if abs(stamp - s["time_s"]) > 1e-6:
        raise ValueError(f"帧与时间不一致：{s['shot']}")
    args = ["ffmpeg","-hide_banner","-loglevel","error","-nostdin","-ss",f"{stamp:.9f}",
            "-i", str(ROOT/"ref/1614_20260917-150825.mp4"),"-map","0:v:0",
            "-frames:v","1","-an","-sn","-pix_fmt","rgb24","-f","rawvideo","pipe:1"]
    payload = subprocess.run(args,check=True,stdout=subprocess.PIPE).stdout
    if len(payload) != 720*900*3:
        raise ValueError(f"参考帧尺寸有误：{s['shot']}")
    return Image.frombytes("RGB",(720,900),payload)


def compare(s,cam):
    name=s["shot"]
    title,span,_,note=PLAN[name]
    im=Image.new("RGB",(1520,1140),PAPER)
    d=ImageDraw.Draw(im)
    label(d,(32,22),f"{name}   {title}",39,bold=True)
    label(d,(1488,37),timecode(s),24,MUTE,anchor="ra")
    d.line((32,87,1488,87),fill=INK,width=2)
    label(d,(32,99),"参考原片",23,bold=True)
    label(d,(768,99),"布局实机位",23,bold=True)
    im.paste(reference(s),(32,145))
    im.paste(cam,(768,145))
    label(d,(32,1073),note,23)
    return im


def main():
    shots=json.loads((ROOT/"qa/_staging.json").read_text("utf-8-sig"))["shots"]
    assert [(s["shot"],s["frame0"]) for s in shots] == list(zip(PLAN,(930,1050,1290,1518)))
    (OUT/"compare").mkdir(exist_ok=True)
    overview=Image.new("RGB",(1640,852),PAPER)
    d=ImageDraw.Draw(overview)
    label(d,(48,29),"26 秒后的镜头布局",48,bold=True)
    label(d,(1592,49),"布局审阅    /    K2_007A01",24,MUTE,anchor="ra")
    d.line((48,118,1592,118),fill=INK,width=2)
    gloss=[("七人横排展开","巨怪自纵深入场"),("弧带横扫","两人随后倒地"),("旋涡包裹巨怪","余下两人在末次冲击后倒地"),("失败面板转宣传镜头","车手、标志、两个商店位")]
    for i,s in enumerate(shots):
        name=s["shot"]
        with Image.open(OUT/f"{name}_cam.png") as src:
            assert src.size==(720,900)
            cam=src.convert("RGB")
        top(s).save(OUT/f"{name}_top.png")
        compare(s,cam).save(OUT/"compare"/f"{name}_sidebyside.png")
        x=48+i*392
        label(d,(x,143),f"{name}   {PLAN[name][0]}",26,bold=True)
        label(d,(x,191),PLAN[name][1],20,MUTE)
        overview.paste(cam.resize((368,460),Image.Resampling.LANCZOS),(x,233))
        label(d,(x,713),timecode(s),19,MUTE)
        for j,line in enumerate(gloss[i]):
            label(d,(x,753+j*34),line,21,bold=(j==0))
    overview.save(OUT/"K2_007A01_l4_overview.png")


if __name__=="__main__":
    main()
