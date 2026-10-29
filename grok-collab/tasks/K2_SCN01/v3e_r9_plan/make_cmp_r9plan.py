from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\k2_scn01\v3e_r9_plan")
R8 = Path(r"C:\Users\Administrator\k2_scn01\v3e_build\K2_SCN01_street_grey_panorama_v3e.png")
REF = ROOT / "ref" / "ref5_suburban_street_greybox.png"
OUT = ROOT / "CMP_r8_vs_r9plan.png"
CROP_DIR = ROOT / "ref5_crops"
CROP_DIR.mkdir(exist_ok=True)
W, H = 3600, 2280
BG, WHITE, MUTED, GREEN = (18,21,28), (240,244,248), (175,185,195), (95,224,154)
ROUTE = {"safe":(39,185,255),"high":(255,99,72),"A":(46,230,198),"B":(255,212,59),"C":(255,76,163),"D":(141,107,255)}
ANN = {1:(255,142,100),2:(246,177,122),3:(168,194,86),4:(183,227,92),5:(236,236,236),6:(199,168,255),7:(188,198,208)}
FONT_PATH = r"C:\Windows\Fonts\msyh.ttc"
if not Path(FONT_PATH).exists(): FONT_PATH = r"C:\Windows\Fonts\simhei.ttf"

def F(size, bold=False):
    try: return ImageFont.truetype(FONT_PATH, size, index=1 if bold else 0)
    except Exception: return ImageFont.truetype(FONT_PATH, size)

def fit(im, box):
    x,y,w,h=box; s=min(w/im.width,h/im.height); nw,nh=int(im.width*s),int(im.height*s)
    return im.resize((nw,nh),Image.Resampling.LANCZOS),(x+(w-nw)//2,y+(h-nh)//2)

def T(d,xy,s,size=30,fill=WHITE,bold=False,anchor=None): d.text(xy,s,font=F(size,bold),fill=fill,anchor=anchor)
def R(d,box,r,fill,outline=None,width=2): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def L(d,xy,s,size=34,fill=WHITE,bold=True,anchor="lm",pad=8,bg=(16,22,30,215),outline=None):
    ft=F(size,bold); box=d.textbbox(xy,s,font=ft,anchor=anchor)
    box=(box[0]-pad,box[1]-pad,box[2]+pad,box[3]+pad)
    d.rounded_rectangle(box,radius=8,fill=bg,outline=outline,width=2 if outline else 1)
    d.text(xy,s,font=ft,fill=fill,anchor=anchor)
    return box

def tag(d,xy,n,label,col,r=28,show_label=True):
    x,y=xy; d.ellipse((x-r,y-r,x+r,y+r),fill=(22,25,31),outline=col,width=6); T(d,(x,y-2),str(n),36,col,True,"mm")
    if show_label:
        if x > W-520: T(d,(x-r-12,y),label,28,WHITE,True,"rm")
        else: T(d,(x+r+12,y),label,28,WHITE,True,"lm")

def arrow(d,pts,col,width=8,dash=0,head=24):
    import math
    if dash:
        for a,b in zip(pts[:-1],pts[1:]):
            x1,y1=a; x2,y2=b; L=math.hypot(x2-x1,y2-y1)
            if not L: continue
            ux,uy=(x2-x1)/L,(y2-y1)/L; t=0
            while t<L:
                t2=min(t+dash,L); d.line((x1+ux*t,y1+uy*t,x1+ux*t2,y1+uy*t2),fill=col,width=width); t+=dash*1.8
    else: d.line(pts,fill=col,width=width,joint="curve")
    x1,y1=pts[-2]; x2,y2=pts[-1]; a=math.atan2(y2-y1,x2-x1)
    p1=(x2-head*math.cos(a-.45),y2-head*math.sin(a-.45)); p2=(x2-head*math.cos(a+.45),y2-head*math.sin(a+.45))
    d.polygon([(x2,y2),p1,p2],fill=col)

def crop_ref(name,box,size=(320,190)):
    im=Image.open(REF).convert("RGB"); cr=im.crop(box)
    # Fill each tile by cropping to the target aspect ratio; never pad with black.
    out=ImageOps.fit(cr,size,method=Image.Resampling.LANCZOS,centering=(0.5,0.5))
    p=CROP_DIR/f"ref5_crop_{name}.png"; out.save(p); return out

def main():
    c=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(c,"RGBA")
    T(d,(50,34),"K2_SCN01 v3e r9 第一步｜规划对照图（只规划，不改模型）",48,WHITE,True)
    T(d,(W-50,48),"r8 基线只读 · v3e 动线/内景冻结",28,GREEN,True,"ra"); d.line((40,108,W-40,108),fill=(70,80,95),width=3)
    r8=Image.open(R8).convert("RGB"); lb=(45,145,1645,1220); rb=(1700,145,1645,1220)
    left,lp=fit(r8,lb); c.paste(left,lp); d.rectangle((lb[0],lb[1],lb[0]+lb[2],lb[1]+lb[3]),outline=(70,80,95),width=3); T(d,(lb[0]+18,lb[1]+18),"r8 现状（冻结基线）",44,WHITE,True); T(d,(lb[0]+18,lb[1]+68),"原图：K2_SCN01_street_grey_panorama_v3e.png · 1600×1290",34,MUTED)
    dim=ImageEnhance.Brightness(ImageEnhance.Color(r8).enhance(.72)).enhance(.82); right,rp=fit(dim,rb); c.paste(right,rp); d.rectangle((rb[0],rb[1],rb[0]+rb[2],rb[1]+rb[3]),outline=(70,80,95),width=3); T(d,(rb[0]+18,rb[1]+18),"r9 拟并入（叠加规划层）",44,WHITE,True); T(d,(rb[0]+rb[2]-18,rb[1]+68),"同一 r8 全景·同缩放居中·彩色框示拟放置",34,MUTED,False,"ra")
    ix,iy=rp; sx,sy=right.width/1600,right.height/1290
    def P(x,y): return (ix+int(x*sx),iy+int(y*sy))
    # 四栋内景冻结框
    for (x1,y1,x2,y2),lab in [((300,290,700,720),"警局｜内景不动"),((760,250,1210,590),"仓库｜内景不动"),((260,650,620,940),"诊所｜内景不动"),((610,780,1010,1160),"主屋｜内景不动")]:
        a,b=P(x1,y1),P(x2,y2); d.rounded_rectangle((a[0],a[1],b[0],b[1]),radius=16,fill=None,outline=GREEN,width=5); L(d,(a[0]+14,a[1]+18),lab,36,GREEN,True,"lm",pad=7,outline=GREEN)
    # v3e 路线/波次骨架，颜色沿用 FLOW_v3e
    arrow(d,[P(545,1120),P(720,900),P(775,720),P(470,540),P(220,470)],ROUTE["safe"])
    arrow(d,[P(545,1120),P(720,900),P(650,560),P(980,440),P(1370,560)],ROUTE["high"])
    arrow(d,[P(735,1120),P(780,1000)],ROUTE["A"],7,22,22); arrow(d,[P(790,730),P(650,540)],ROUTE["B"],7,22,22); arrow(d,[P(1040,520),P(1350,620)],ROUTE["C"],7,22,22); arrow(d,[P(1010,180),P(850,300),P(650,430)],ROUTE["D"],7,22,22)
    for xy,lab,col,labxy,anchor in [(P(220,470),"⑪西巷撤离",ROUTE["safe"],P(250,420),"lm"),(P(1370,560),"⑫东侧撤离",ROUTE["high"],P(1360,500),"rm"),(P(545,1120),"⑩南街进场",(220,240,245),P(590,1160),"lm")]:
        d.ellipse((xy[0]-18,xy[1]-18,xy[0]+18,xy[1]+18),fill=BG,outline=col,width=6); L(d,labxy,lab,36,col,True,anchor,pad=7,outline=col)
    for xy,lab,col,labxy,anchor in [(P(1010,180),"D T10–15 北压⑫",ROUTE["D"],P(1035,125),"lm"),(P(790,730),"B T4–8 院子门→警局",ROUTE["B"],P(850,690),"lm"),(P(1040,520),"C T8–12 仓库侧压",ROUTE["C"],P(1110,470),"lm"),(P(735,1120),"A T0–4 南压E1",ROUTE["A"],P(780,1170),"lm")]: L(d,labxy,lab,34,col,True,anchor,pad=7,outline=col)
    # 新增元素编号与简化图标
    items=[(1,"民房×2",P(1320,210),[(P(1260,160),P(1375,285)),(P(1400,235),P(1520,360))]),(2,"咖啡馆伞×2",P(820,125),[(P(930,165),P(1000,240)),(P(1030,155),P(1100,230))]),(3,"围栏公园×1",P(1010,860),[(P(1080,640),P(1360,820))]),(4,"车辆×5",P(1340,960),[(P(1270,880),P(1380,930)),(P(1110,1030),P(1220,1080))]),(5,"路灯×8",P(200,800),[]),(6,"人物占位×6–8",P(1240,1080),[]),(7,"灰棕白盒",P(1320,1110),[])]
    for n,lab,pos,rects in items:
        col=ANN[n]; tag(d,pos,n,lab,col,show_label=False)
        if n==1:
            for a,b in rects:
                d.rectangle((a[0],a[1],b[0],b[1]),fill=(146,92,76),outline=col,width=5); d.polygon([(a[0],a[1]+15),((a[0]+b[0])//2,a[1]-20),(b[0],a[1]+15)],fill=(205,111,75),outline=col)
        elif n==2:
            for a,b in rects:
                cx,cy=(a[0]+b[0])//2,(a[1]+b[1])//2; d.ellipse((a[0],a[1],b[0],b[1]),fill=(214,151,80),outline=col,width=4); d.line((cx,cy,cx,cy+42),fill=col,width=4)
        elif n==3:
            for a,b in rects:
                d.rectangle((a[0],a[1],b[0],b[1]),outline=col,width=5); d.line((a[0],a[1],b[0],a[1]),fill=col,width=4)
                for tx in range(a[0]+30,b[0]-20,55): d.ellipse((tx,a[1]+20,tx+25,a[1]+45),fill=(72,120,70),outline=col)
                d.rectangle(((a[0]+b[0])//2-32,(a[1]+b[1])//2-10,(a[0]+b[0])//2+32,(a[1]+b[1])//2+10),fill=(210,190,140),outline=col)
        elif n==4:
            for a,b in rects: d.rounded_rectangle((a[0],a[1],b[0],b[1]),radius=8,fill=(90,112,120),outline=col,width=4)
        elif n==5:
            x,y=pos; d.line((x,y+34,x,y-34),fill=col,width=6); d.line((x,y-34,x+24,y-52),fill=col,width=6); d.ellipse((x+18,y-60,x+34,y-44),fill=col)
            for dx,dy in [(80,55),(-90,18),(145,-55)]:
                xx,yy=P(250+dx,760+dy); d.line((xx,yy+24,xx,yy-24),fill=col,width=4); d.ellipse((xx-5,yy-34,xx+8,yy-21),fill=col)
        elif n==6:
            x,y=pos; d.ellipse((x-11,y-44,x+11,y-22),fill=col); d.line((x,y-22,x,y+22),fill=col,width=6); d.line((x,y-5,x-20,y+10),fill=col,width=5); d.line((x,y-5,x+20,y+10),fill=col,width=5); d.line((x,y+22,x-15,y+44),fill=col,width=5); d.line((x,y+22,x+15,y+44),fill=col,width=5)
        elif n==7:
            d.rounded_rectangle((pos[0]-28,pos[1]+25,pos[0]+220,pos[1]+108),radius=10,fill=(124,95,75),outline=col,width=3)
            for off,cc in [(0,(190,145,104)),(62,(155,155,155)),(126,(85,95,105))]: d.rectangle((pos[0]-14+off,pos[1]+38,pos[0]+40+off,pos[1]+92),fill=cc)
    # 元素标签全部使用栏内空白处的深色底衬；②/③用引线避开伞和长椅。
    p2=P(820,125); q2=P(1015,195); d.line((p2[0],p2[1],q2[0],q2[1]),fill=ANN[2],width=5); d.ellipse((q2[0]-8,q2[1]-8,q2[0]+8,q2[1]+8),fill=ANN[2]); L(d,P(700,45),"② 咖啡馆伞×2",36,WHITE,True,"lm",pad=8,outline=ANN[2])
    p3=P(1010,860); q3=P(1220,730); d.line((p3[0],p3[1],q3[0],q3[1]),fill=ANN[3],width=5); d.ellipse((q3[0]-8,q3[1]-8,q3[0]+8,q3[1]+8),fill=ANN[3]); L(d,(p3[0]-70,p3[1]+42),"③ 围栏公园×1",36,WHITE,True,"ra",pad=8,outline=ANN[3])
    # ①/④/⑤/⑥/⑦ 标签外移到各自图标旁的空白处。
    for n,lab,xy,anchor in [(1,"① 民房×2",P(1260,420),"lm"),(4,"④ 车辆×5",P(1130,900),"lm"),(5,"⑤ 路灯×8",P(250,735),"lm"),(6,"⑥ 人物占位×6–8",P(900,1000),"lm"),(7,"⑦ 灰棕白盒",P(1160,1160),"lm")]:
        L(d,xy,lab,36,WHITE,True,anchor,pad=8,outline=ANN[n])
    # 底部 ref5 裁切、比例表、色板和冻结项
    d.line((40,1410,W-40,1410),fill=(70,80,95),width=3); T(d,(55,1430),"ref5 局部裁切（只作形态/比例参考；不直接拷贴图）",32,WHITE,True)
    specs=[("house",(1800,0,2450,300),"① 民房"),("umbrellas",(1080,60,1510,300),"② 咖啡馆伞"),("park",(470,100,1330,650),"③ 围栏公园"),("vehicles",(550,900,1400,1405),"④ 车辆"),("lamps",(200,250,650,700),"⑤ 路灯+人物"),("characters",(1950,350,2450,900),"⑥ HELP小兵+路灯/围栏")]
    for i,(nm,box,lab) in enumerate(specs):
        cr=crop_ref(nm,box); col=i//3; row=i%3; x=55+col*350; y=1490+row*225; c.paste(cr,(x,y)); d.rectangle((x,y,x+320,y+190),outline=(110,120,135),width=2); T(d,(x+8,y+198),lab,28,ANN[i+1],True)
    tx,ty,tw=760,1490,1150; R(d,(tx,ty,tx+tw,2030),18,(27,31,40),(70,80,95),3); T(d,(tx+24,ty+20),"人物与建筑尺度对照（m）",31,WHITE,True); T(d,(tx+24,ty+66),"基准：r8 现有人物占位/门洞体系；以下是 r9 规划值",22,MUTED)
    rows=[("人物身高","ref5 普通≈0.7–0.9×门高","r9 1.7–1.8（门洞0.85–0.90×）"),("门洞高","ref5≈2.2–2.4","r9 2.3（不改既有门洞）"),("路灯高","ref5≈1.8–2.2×人物","r9 4.0–4.5"),("围栏高","ref5≈1.1×人物","r9 1.2"),("车辆长","ref5≈4–6×人物","r9 4.2–5.5"),("民房檐口","ref5≈2.5×人物","r9 3.0；屋脊4.5")]
    yy=ty+120
    for a,b,cc in rows:
        d.line((tx+20,yy+36,tx+tw-20,yy+36),fill=(65,72,84),width=2); T(d,(tx+24,yy),a,24,WHITE,True); T(d,(tx+215,yy),b,22,MUTED); T(d,(tx+670,yy),cc,22,(220,235,180),True); yy+=58
    T(d,(tx+24,yy+10),"ref5 角色偏大：r9 不照搬夸张人物，按 r8 人物/门洞基准回标。",22,(255,193,120),True)
    px,py,pw=1960,1490,1595; R(d,(px,py,px+pw,2030),18,(27,31,40),(70,80,95),3); T(d,(px+24,py+20),"灰棕白盒色板与冻结项",31,WHITE,True)
    sw=[("墙/高亮灰",(199,199,199),"#C7C7C7 / 明度78%"),("人行道",(148,148,148),"#949494 / 58%"),("马路",(133,133,133),"#858585 / 52%"),("灰棕院子",(71,52,42),"#47342A / 28%"),("橙瓦占位",(184,108,74),"#B86C4A / 45%"),("深灰车/道具",(64,64,64),"#404040 / 25%")]
    yy=py+90
    for lab,col,desc in sw:
        d.rectangle((px+28,yy,px+82,yy+34),fill=col); T(d,(px+98,yy+17),lab,22,WHITE,True,"lm"); T(d,(px+350,yy+17),desc,22,MUTED,"lm"); yy+=48
    T(d,(px+24,yy+12),"冻结：街道路线/进出点/ A-B-C-D 波次；警局、仓库、诊所、主屋内景不动。",23,GREEN,True)
    T(d,(px+24,yy+56),"新增：民房、咖啡馆伞、围栏公园、车辆、路灯、人物占位、灰棕白盒配色。",23,WHITE,True)
    T(d,(px+24,yy+100),"替换：无；现有 r8 模块全部保留，新增只落在街边/空地/院子/路缘。",23,(255,193,120),True)
    T(d,(50,2174),"新增：民房×2、咖啡伞×2、围栏公园×1、车辆×5、路灯×8、人物占位×6–8、灰棕白盒配色；替换：无。",29,WHITE,True)
    T(d,(50,2220),"说明：本图只决定“放什么、放哪、多大、如何与冻结动线相容”；细节微调留到最后一环。",22,MUTED,True); T(d,(W-50,2220),"源：r8 全景 + ref5 + LAYOUT/FLOW v3e",22,MUTED,True,"ra")
    c.save(OUT); print(OUT)

if __name__ == "__main__": main()
