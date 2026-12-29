from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"C:\Users\Administrator\k2_scn01\v3e_r9_plan")
OUT = ROOT / "CMP_r8_vs_r9plan.png"
R8 = Path(r"C:\Users\Administrator\k2_scn01\v3e_build\K2_SCN01_street_grey_panorama_v3e.png")
PREVIEW = ROOT / "logs" / "CMP_r9plan_1800w.png"
PREVIEW1600 = ROOT / "logs" / "CMP_r9plan_1600w.png"
CROP_DIR = ROOT / "ref5_crops"
W, H = 3600, 2280
RB = (1700, 145, 1645, 1220)
FONT = r"C:\Windows\Fonts\msyh.ttc"

def font(n):
    try:
        return ImageFont.truetype(FONT, n, index=1)
    except Exception:
        return ImageFont.truetype(FONT, n)

def fit_size(im, box):
    x, y, w, h = box
    s = min(w / im.width, h / im.height)
    nw, nh = int(im.width * s), int(im.height * s)
    return (nw, nh), (x + (w - nw) // 2, y + (h - nh) // 2)

def inside(box, bounds=(0, 0, W, H)):
    x1, y1, x2, y2 = box
    a, b, c, d = bounds
    return a <= x1 <= x2 <= c and b <= y1 <= y2 <= d

def overlap(a, b):
    return max(a[0], b[0]) < min(a[2], b[2]) and max(a[1], b[1]) < min(a[3], b[3])

def text_box(draw, xy, value, size, anchor=None):
    box = draw.textbbox(xy, value, font=font(size), anchor=anchor)
    return tuple(int(v) for v in box)

def main():
    im = Image.open(OUT).convert("RGB")
    src = Image.open(R8).convert("RGB")
    assert im.size == (W, H), im.size
    assert src.size == (1600, 1290), src.size
    (lw, lh), lp = fit_size(src, (45, 145, 1645, 1220))
    (rw, rh), rp = fit_size(src, RB)
    assert (lw, lh) == (rw, rh), ((lw, lh), (rw, rh))
    right_bbox = (rp[0], rp[1], rp[0] + rw, rp[1] + rh)
    assert inside(right_bbox, (RB[0], RB[1], RB[0] + RB[2], RB[1] + RB[3])), right_bbox

    sx, sy = rw / 1600, rh / 1290
    def P(x, y): return (rp[0] + int(x * sx), rp[1] + int(y * sy))
    annotations = []
    right_bounds=(RB[0],RB[1],RB[0]+RB[2],RB[1]+RB[3])
    draw=ImageDraw.Draw(im)
    interiors = [(300,290,700,720),(760,250,1210,590),(260,650,620,940),(610,780,1010,1160)]
    interior_boxes = []
    for x1,y1,x2,y2 in interiors:
        a, b = P(x1,y1), P(x2,y2)
        box = (a[0],a[1],b[0],b[1]); interior_boxes.append(box); annotations.append(("interior", box))

    route_sets = [
        [(545,1120),(720,900),(775,720),(470,540),(220,470)],
        [(545,1120),(720,900),(650,560),(980,440),(1370,560)],
        [(735,1120),(780,1000)],[(790,730),(650,540)],[(1040,520),(1350,620)],[(1010,180),(850,300),(650,430)]
    ]
    for pts in route_sets:
        xs, ys = zip(*(P(*q) for q in pts)); annotations.append(("route", (min(xs)-30,min(ys)-30,max(xs)+30,max(ys)+30)))

    planned = [
        ("house", (1320,210), [(1260,160,1375,285),(1400,235,1520,360)]),
        ("umbrella", (820,125), [(930,165,1000,240),(1030,155,1100,230)]),
        ("park", (1010,860), [(1080,640,1360,820)]),
        ("vehicle", (1340,960), [(1270,880,1380,930),(1110,1030,1220,1080)]),
        ("lamp", (200,800), []),
        ("character", (1240,1080), []),
        ("palette", (1320,1110), []),
    ]
    objects=[]
    for name, tag, rects in planned:
        tx,ty=P(*tag)
        tag_box=(tx-36,ty-36,tx+36,ty+36); annotations.append((name+" tag", tag_box))
        for x1,y1,x2,y2 in rects:
            a,b=P(x1,y1),P(x2,y2); box=(a[0]-8,a[1]-28,b[0]+8,b[1]+8); objects.append((name,box)); annotations.append((name,box))
    # Lamp/people/palette strokes are bounded around their anchors.
    for name, (x,y) in [("lamp",(200,800)),("character",(1240,1080)),("palette",(1320,1110))]:
        px,py=P(x,y); annotations.append((name+" strokes",(px-70,py-80,px+260,py+130)))

    # Text/leader bboxes in the right panel, including moved ②/③ labels.
    labels=[
        ((RB[0]+18,RB[1]+18),"r9 拟并入（叠加规划层）",44,None),
        ((RB[0]+RB[2]-18,RB[1]+68),"同一 r8 全景·同缩放居中·彩色框示拟放置",34,"ra"),
        (P(1035,125),"D T10–15 北压⑫",34,None),(P(850,690),"B T4–8 院子门→警局",34,None),(P(1110,470),"C T8–12 仓库侧压",34,None),(P(780,1170),"A T0–4 南压E1",34,None),
        (P(700,45),"② 咖啡馆伞×2",36,None),((P(1010,860)[0]-70,P(1010,860)[1]+42),"③ 围栏公园×1",36,"ra"),
        (P(1260,420),"① 民房×2",36,None),(P(1130,900),"④ 车辆×5",36,None),(P(250,735),"⑤ 路灯×8",36,None),(P(900,1000),"⑥ 人物占位×6–8",36,None),(P(1160,1160),"⑦ 灰棕白盒",36,None),
    ]
    for xy,val,size,anchor in labels: annotations.append(("text",text_box(draw,xy,val,size,anchor)))
    # 编号圆内的文字也纳入字号和不相交检查。
    for n,tag in [(1,(1320,210)),(2,(820,125)),(3,(1010,860)),(4,(1340,960)),(5,(200,800)),(6,(1240,1080)),(7,(1320,1110))]:
        tx,ty=P(*tag); annotations.append((f"tag{n} number",text_box(draw,(tx,ty-2),str(n),36,"mm")))

    # Every annotation geometry must stay on the canvas; planned objects must remain outside frozen interiors.
    bad=[(name,box) for name,box in annotations if not inside(box) or not inside(box,right_bounds)]
    assert not bad, bad
    text_boxes=[box for name,box in annotations if name=="text" or "text" in name or "number" in name]
    text_overlaps=[]
    for i,a in enumerate(text_boxes):
        for j,b in enumerate(text_boxes[i+1:],i+1):
            if overlap(a,b): text_overlaps.append((i,j,a,b))
    assert not text_overlaps, text_overlaps
    text_sizes=[44,34,34,34,34,34,36,36,36,36,36,36,36]+[36]*7
    assert min(text_sizes) >= 34, text_sizes
    bad_obj=[(name,box) for name,box in objects if any(overlap(box, ib) for ib in interior_boxes)]
    assert not bad_obj, bad_obj

    crop_stats=[]
    for crop in sorted(CROP_DIR.glob("*.png")):
        ci=Image.open(crop).convert("RGB")
        assert ci.size==(320,190), (crop.name,ci.size)
        black=sum(1 for px in ci.getdata() if max(px)<12)/float(ci.width*ci.height)
        assert black < 0.05, (crop.name,black)
        crop_stats.append((crop.name,round(black,5)))

    PREVIEW.parent.mkdir(exist_ok=True)
    im.resize((1800,1140), Image.Resampling.LANCZOS).save(PREVIEW)
    im.resize((1600,1013), Image.Resampling.LANCZOS).save(PREVIEW1600)
    print({"image": im.size, "left_size": (lw,lh), "right_bbox": right_bbox, "annotations_in_right_panel": len(annotations), "planned_objects_outside_interiors": len(objects), "crop_black_ratio": crop_stats, "preview": str(PREVIEW1600)})

if __name__ == "__main__":
    main()
