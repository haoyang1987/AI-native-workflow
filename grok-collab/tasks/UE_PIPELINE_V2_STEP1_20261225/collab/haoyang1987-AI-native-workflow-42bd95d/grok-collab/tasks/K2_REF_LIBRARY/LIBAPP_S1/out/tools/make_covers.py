"""Render the original editorial plates for LIBAPP_S1. Requires Pillow and NumPy.
No source images or network access are used. Coordinates use a 720 x 400 artboard.
"""
from pathlib import Path
import math
import random

import numpy as np
from PIL import Image, ImageColor, ImageDraw

W, H = 720, 400
TAU = math.tau
OUT = Path(__file__).resolve().parents[1] / "app" / "covers"


def rgb(c):
    return ImageColor.getrgb(c) if isinstance(c, str) else tuple(map(int, c))


def mix(a, b, t):
    return tuple(round(x + (y-x)*t) for x, y in zip(rgb(a), rgb(b)))


class Plate:
    def __init__(self, seed, sky, horizon, focus, scale=1.3):
        self.s = scale
        self.r = random.Random(seed)
        self.seed = seed
        ww, hh = round(W*scale), round(H*scale)
        y, x = np.mgrid[:hh, :ww] / scale
        v = np.clip(y/(H*.85), 0, 1)
        glow = np.exp(-((x-focus[0])/240)**2 - ((y-focus[1])/135)**2) * .46
        amt = 1 - (1-v)*(1-glow)
        a, b = np.array(rgb(sky)), np.array(rgb(horizon))
        data = a + (b-a)*amt[..., None]
        self.im = Image.fromarray(data.astype(np.uint8))
        self.d = ImageDraw.Draw(self.im)

    def p(self, pts):
        return [(round(x*self.s),round(y*self.s)) for x,y in pts]

    def poly(self, pts, c):
        self.d.polygon(self.p(pts),fill=rgb(c))

    def line(self, pts, c, w=1):
        self.d.line(self.p(pts),fill=rgb(c),width=max(1,round(w*self.s)),joint="curve")

    def rect(self,x,y,xx,yy,c):
        if x<=xx and y<=yy:
            self.d.rectangle(self.p([(x,y),(xx,yy)]),fill=rgb(c))

    def oval(self,x,y,rx,ry,c):
        self.d.ellipse(self.p([(x-rx,y-ry),(x+rx,y+ry)]),fill=rgb(c))

    def arc(self,x,y,rx,ry,start,end,c,w=1):
        self.d.arc(self.p([(x-rx,y-ry),(x+rx,y+ry)]),start,end,fill=rgb(c),width=max(1,round(self.s*w)))

    def sky_marks(self, tone, stars, cloud_ys=()):
        for y0 in cloud_ys:
            for j in range(self.r.randint(7,16)):
                x=self.r.uniform(-60,W)
                y=y0+self.r.gauss(0,4)
                a=self.r.uniform(8,85)
                self.poly([(x,y),(x+a*.3,y-1),(x+a*.85,y-.7),(x+a,y),(x+a*.52,y+.9)],tone)
        for _ in range(stars):
            x,y=self.r.uniform(0,W),self.r.uniform(3,H*.52)
            self.rect(x,y,x+self.r.choice([.5,.5,1.2]),y+1,tone)

    def hills(self,ybase,amp,color,step=35, highlight=None, slope=0):
        ps=[]
        for x in range(-step, W+2*step,step):
            y=ybase+self.r.uniform(-amp,amp)+math.sin(x/125)*amp*.75+slope*(x-W/2)/W
            ps.append((x+self.r.uniform(-step*.2,step*.2),y))
        self.poly([*ps,(W+step,H),(-step,H)],color)
        if highlight:
            for i in range(1,len(ps)-1):
                x,y=ps[i]; q=ps[i+1]
                if q[1]>y:
                    self.poly([(x,y),q,(x+self.r.uniform(3,13),y+self.r.uniform(9,32)),(x+self.r.uniform(-4,3),y+5)],highlight)
        return ps

    def rock(self,x,y,w,h,base,lit,shadow):
        pp=[(x-w*.52,y),(x-w*.31,y-h*.46),(x-w*.18,y-h*.89),(x+w*.1,y-h),
            (x+w*.16,y-h*.72),(x+w*.34,y-h*.65),(x+w*.56,y)]
        self.poly(pp,base)
        self.poly([pp[0],pp[1],pp[2],pp[3],(x-w*.07,y-h*.65),(x-w*.06,y-h*.43)],lit)
        self.poly([pp[3],pp[4],pp[5],pp[6],(x+w*.12,y-h*.16)],shadow)
        for k in range(3):
            a=x+self.r.uniform(-w*.17,w*.1); b=y-self.r.uniform(.15,.49)*h
            self.line([(a,b),(a-2,b+3),(a-4,b+6)],mix(base,lit,.43),.6)

    def pine(self,x,y,h,base,lit=None,snow=None):
        self.line([(x,y),(x,y-h)],base,max(.65,h*.018))
        for k in range(5):
            f=k/5
            top=y-h+h*f*.76
            dy=h*(.29+f*.24)
            dx=h*(.055+f*.17)
            self.poly([(x,top),(x-dx*.4,top+dy*.52),(x-dx,top+dy),(x,top+dy*.91),(x+dx,top+dy*1.02),(x+dx*.45,top+dy*.55)],base)
            if lit and h>17:
                self.poly([(x,top),(x-dx,top+dy),(x-dx*.16,top+dy*.78),(x+1,top+dy*.54)],lit)
            if snow and h>25:
                self.line([(x,top+dy*.18),(x-dx*.34,top+dy*.65),(x-dx*.62,top+dy*.79)],snow,max(1,h*.016))

    def buildings(self,y,base,lit,lamp,lo=5,hi=35):
        x=-8
        while x<W:
            w=self.r.uniform(6,25); h=self.r.uniform(lo,hi)
            self.poly([(x,y),(x,y-h+1),(x+w*.36,y-h-2),(x+w,y-h+2),(x+w,y)],base)
            self.rect(x+w*.7,y-h+3,x+w,y,lit)
            if self.r.random()<.3:
                self.line([(x+w*.4,y-h-1),(x+w*.4,y-h-7)],base,.8)
            for yy in np.arange(y-h+5,y-2,5):
                for xx in np.arange(x+1,x+w*.68,4):
                    if self.r.random()<.33: self.rect(xx,yy,xx+1,yy+1,lamp)
            x+=w+self.r.uniform(-2,3)

    def finish(self,slug):
        data=np.asarray(self.im).astype(np.float32)
        hh,ww,_=data.shape
        y,x=np.mgrid[:hh,:ww]
        rng=np.random.default_rng(self.seed)
        # Offset print grain and a subtle edge falloff give the plates a shared finish.
        grain=rng.normal(0,3.65,(hh,ww))
        raster=((y%5)==0)*0.8
        dots=((x%6==0)&(y%6==0))*2.
        rel=((x-ww*.52)/ww)**2+((y-hh*.51)/hh)**2
        data=np.clip(data*(1-.19*rel[...,None])+(grain-raster-dots)[...,None],0,255)
        path=OUT/f"{slug}.webp"
        Image.fromarray(data.astype(np.uint8)).save(path,quality=88,method=6)


def mech(c, ox, oy, sc):
    """A heavy, asymmetric survey walker seen from the front in three-quarter view."""
    def p(pts):return [(ox+x*sc,oy+y*sc) for x,y in pts]
    def f(pts,col):c.poly(p(pts),col)
    def l(pts,col,w=1):c.line(p(pts),col,w*sc)
    def o(x,y,rx,ry,col):c.oval(ox+x*sc,oy+y*sc,rx*sc,ry*sc,col)
    dark, ink, iron, red, rust, rim = '#302835','#242232','#655056','#b76b5d','#855351','#ffb07a'
    # Rear leg, heel and deeply shadowed foot, visible beyond the cabin.
    f([(20,66),(46,65),(65,89),(55,112),(43,112),(39,95),(24,87)],dark)
    f([(57,104),(65,109),(59,139),(73,155),(68,165),(44,158),(38,142)],ink)
    f([(61,113),(65,115),(58,139),(68,151),(65,151),(52,140)],iron)
    f([(44,150),(60,151),(74,155),(82,163),(80,168),(38,164),(35,160)],dark)
    # Primary arm behind the hull with an articulated sensor boom.
    f([(-65,14),(-46,23),(-53,59),(-70,73),(-79,62),(-70,40)],ink)
    f([(-88,47),(-67,50),(-66,72),(-89,86),(-102,77),(-101,64)],dark)
    f([(-99,63),(-89,54),(-76,55),(-75,62),(-93,71)],red)
    f([(-97,74),(-87,82),(-118,96),(-140,95),(-140,89)],ink)
    l([(-137,89),(-119,89),(-97,76)],rust,2)
    # Cab, engine and upper armor plates, using distinct sun-facing planes.
    f([(-59,-10),(-43,-30),(-16,-36),(12,-29),(19,-16),(41,-13),(49,17),(35,44),(5,53),(-32,37),(-57,21)],dark)
    f([(-59,-10),(-43,-30),(-15,-36),(9,-29),(-18,-25),(-36,-21),(-44,-5)],rim)
    f([(-56,-8),(-40,-26),(-13,-30),(-18,-20),(-41,-10),(-44,4)],red)
    f([(-33,-15),(-15,-24),(3,-22),(10,-10),(3,1),(-24,4),(-39,-1)],ink)
    f([(-31,-13),(-15,-20),(1,-18),(4,-14),(-11,-11),(-30,-7)],'#a4b0a3')
    l([(-30,-9),(-16,-13),(-10,-13)],'#f8ce99',2)
    f([(8,-23),(25,-22),(34,-7),(37,12),(14,20),(4,9),(12,-4)],rust)
    f([(-43,7),(-26,4),(-14,12),(12,10),(17,21),(1,35),(-22,26),(-47,17)],'#6b5758')
    f([(-47,17),(-23,25),(-16,32),(-29,29),(-49,21)],rust)
    f([(-28,9),(-17,9),(-10,15),(-26,15)],rim)
    for i in range(5):
        l([(13+i*3,-17),(18+i*3,-7)],dark,1.2)
    for yy in (14,18,22):
        l([(-12,yy),(1,yy-1)],ink,1.4)
    # Raised engine module and slotted radiator.
    f([(21,-29),(36,-37),(53,-31),(61,-18),(61,8),(48,22),(30,16),(27,-7)],ink)
    f([(22,-29),(35,-36),(51,-31),(39,-23)],red)
    f([(37,-21),(51,-28),(59,-17),(47,-9),(36,-11)],iron)
    for i in range(4):l([(49+i*2,-24+i*1.7),(40+i*2,-18+i*1.7)],dark,1.3)
    l([(34,-37),(34,-56),(36,-58)],dark,2)
    l([(-44,-25),(-46,-52)],dark,1.3)
    o(-46,-53,1.7,1.7,rim)
    # Close shoulder and armored hand right of the chassis.
    f([(37,4),(58,-4),(77,5),(77,27),(63,39),(45,33),(40,24)],dark)
    f([(39,5),(57,-2),(73,5),(60,12),(46,12)],rim)
    f([(46,13),(60,13),(61,32),(47,28)],red)
    f([(64,14),(76,9),(74,26),(63,33)],iron)
    f([(56,31),(70,29),(76,50),(69,66),(56,65),(50,53)],ink)
    f([(58,45),(74,39),(83,48),(83,68),(69,78),(55,71),(53,57)],dark)
    f([(56,53),(72,46),(79,49),(75,57),(58,64)],rust)
    for yy in (61,65,69):l([(67,yy),(78,yy-6)],iron,1.5)
    # Waist, articulated hips, forward leg and piston.
    f([(-24,31),(-6,38),(20,30),(33,36),(28,60),(8,74),(-18,64),(-29,50)],ink)
    f([(-24,34),(-6,42),(14,38),(9,49),(-13,55),(-25,49)],iron)
    f([(-13,57),(8,50),(24,58),(27,72),(12,82),(-13,75),(-22,64)],dark)
    f([(-16,58),(4,53),(15,58),(2,64),(-13,63)],red)
    f([(-26,56),(-7,57),(5,67),(-2,80),(-22,98),(-38,100),(-47,87),(-37,73)],dark)
    f([(-37,71),(-25,60),(-12,60),(-7,65),(-19,68),(-34,85),(-43,88)],red)
    f([(-37,85),(-26,75),(-11,72),(-7,76),(-26,93),(-38,96)],iron)
    o(-38,95,10,10,ink); o(-38,95,6.4,6.4,'#80625f'); o(-38,95,3.2,3.2,dark)
    f([(-45,98),(-31,98),(-26,111),(-29,128),(-40,149),(-54,151),(-60,143),(-52,130)],ink)
    f([(-46,102),(-36,101),(-34,108),(-41,113),(-48,137),(-55,140),(-57,133)],iron)
    l([(-29,107),(-35,128),(-43,139)],red,3)
    f([(-57,138),(-43,140),(-41,152),(-50,164),(-91,167),(-99,164),(-94,158),(-66,152)],dark)
    f([(-93,157),(-66,151),(-58,142),(-45,143),(-52,153),(-68,158)],rust)
    l([(-98,164),(-77,163),(-69,160)],iron,1.5)
    for x,y in [(-43,-4),(-23,20),(15,24),(50,20),(69,13),(-22,70),(-54,147),(-6,58)]:
        o(x,y,1.35,1.35,rim)


def hero():
    c=Plate(13,'#774967','#ff9669',(508,156),1.65)
    c.sky_marks('#e9a182',110,(54,97,140,177))
    # A warm planet with an engraved twilight terminator.
    c.oval(480,138,91,91,'#ffc27c')
    c.oval(480,138,85,85,'#ffd18a')
    for i in range(27):
        yy=134+i*2.7
        chord=math.sqrt(max(0,85**2-(yy-138)**2))
        c.line([(480-chord,yy),(480+chord,yy)],mix('#ffd18a','#ffae77',i/26),1)
    c.arc(480,138,97,97,191,275,'#efac8b',.9)
    for i in range(3):
        x=88+i*25;y=73+i*2
        c.line([(x,y),(x+34,y-13)],'#eab196',.8)
    c.hills(207,13,'#c87974',24, '#e18b78',-12)
    c.hills(229,19,'#aa6771',37, '#d28177',32)
    c.hills(258,21,'#855973',36, '#af6e76',-31)
    c.hills(274,14,'#805c74',22, '#a56c7a',-12)
    c.buildings(285,'#6e566d','#89606e','#f9aa77',4,20)
    # Dust river stretching from the city into the left side of the valley.
    c.poly([(90,285),(273,279),(406,283),(317,289),(265,294),(113,302),(10,319),(0,316)],'#b97b7c')
    for i in range(110):
        x=c.r.uniform(0,420);y=c.r.uniform(280,308)
        c.line([(x,y),(x+c.r.uniform(2,12),y)],c.r.choice(['#b2797b','#bd7e78','#8c6174']),.8)
    c.hills(313,18,'#644a62',24,'#946275',-10)
    # Near mesa, catches the last sun along its skyline.
    c.poly([(0,393),(128,359),(230,345),(332,338),(392,317),(483,304),(554,302),(604,298),(720,319),(720,400),(0,400)],'#443a51')
    c.poly([(268,340),(392,315),(482,302),(554,300),(602,297),(678,309),(592,306),(564,307),(514,307),(480,310),(412,323),(392,326)],'#ba7774')
    for i in range(15):
        x=c.r.uniform(310,710);y=328+abs(x-540)*.11+c.r.uniform(0,24)
        c.rock(x,y,c.r.uniform(5,26),c.r.uniform(3,12),'#574657','#966773','#3d364c')
    # Two distant survey beacons make the scale legible at thumbnail size.
    for x,y,s in [(335,288,.45),(380,268,.30),(52,301,.53)]:
        c.line([(x,y),(x,y-32*s)],'#534c60',1.4)
        c.line([(x-6*s,y-16*s),(x+6*s,y-18*s)],'#705670',1.5)
        c.oval(x,y-32*s,1,1,'#ffd39b')
    mech(c,497,163,.86)
    # Foreground outcrop, etched strata and desert vegetation.
    c.poly([(0,330),(27,325),(66,338),(98,342),(145,363),(191,367),(225,379),(266,382),(283,400),(0,400)],'#353244')
    c.poly([(0,330),(23,325),(66,338),(82,340),(99,344),(60,341),(23,333)],'#926173')
    c.poly([(521,400),(552,373),(584,370),(609,352),(644,344),(680,328),(720,322),(720,400)],'#373345')
    for i in range(40):
        x=c.r.choice([c.r.uniform(0,195),c.r.uniform(567,720)]);y=378+c.r.uniform(-12,23)
        c.line([(x,y),(x+c.r.uniform(6,28),y-3)],'#584559',.7)
    for x,y,h in [(688,339,25),(699,336,14),(50,340,12),(15,332,22)]:
        c.line([(x,y),(x-4,y-h)],'#353143',1.8)
        c.line([(x-3,y-7),(x-8,y-10),(x-9,y-17)],'#353143',1.5)
    c.finish("into-the-breach")


def crystal(c,x,y,w,h,direction,base,light,shade):
    dx=direction*h
    c.poly([(x-w/2,y),(x-w*.48+dx,y-h*.72),(x+dx,y-h),
            (x+w*.52+dx,y-h*.68),(x+w*.43,y)],base)
    c.poly([(x-w/2,y),(x-w*.48+dx,y-h*.72),(x+dx,y-h),(x-w*.07+dx*.85,y-h*.63),(x-w*.09,y)],light)
    c.poly([(x+dx,y-h),(x+w*.52+dx,y-h*.68),(x+w*.43,y),(x+w*.11,y),(x+w*.15+dx*.83,y-h*.68)],shade)


def dome():
    c=Plate(23,'#0d3044','#77c9a4',(410,96))
    c.sky_marks('#8ab8a5',85,(68,103))
    c.oval(532,63,30,30,'#b8d4ad'); c.oval(545,54,24,24,'#6f9592')
    c.hills(161,15,'#67948c',34,'#91afa0');c.hills(175,14,'#457a7e',21,'#6a9d94')
    for x in range(-10,730,8):
        h=c.r.uniform(5,35);c.pine(x,186,h,'#37676b')
    c.poly([(0,184),(80,186),(186,177),(295,183),(429,176),(539,184),(668,179),(720,184),(720,400),(0,400)],'#254850')
    for k,col in enumerate(['#467272','#355a61','#3d6264','#304e57','#3d5c60','#29434c','#3a5356','#27444a']):
        y=190+k*29
        points=[(x,y+7*math.sin(x/40+k)+8*math.sin(x/130-k)+c.r.uniform(-2,2)) for x in range(-15,750,15)]
        c.poly([*points,*[(x,yy+c.r.uniform(2,7)) for x,yy in reversed(points)]],col)
    for i in range(300):
        x=c.r.uniform(0,W);y=c.r.uniform(195,H)
        c.line([(x,y),(x+c.r.uniform(2,6),y-1)],c.r.choice(['#45636a','#36575b','#22444a']),.8)
    # Subsurface section, with galleries and a lit service shaft.
    tunnels=[[(390,178),(390,238),(380,257),(380,321),(406,343)],
        [(384,239),(372,246),(317,247),(302,260),(270,260)],
        [(382,277),(430,277),(444,264),(484,264),(499,249),(538,249)],
        [(380,319),(355,320),(341,334),(295,334),(284,326),(250,326)],
        [(404,343),(443,343),(459,355),(515,355)]]
    for path in tunnels:
        c.line(path,'#5d8079',17);c.line(path,'#182f39',13);c.line([(x,y+4) for x,y in path],'#45635f',1.2)
    for y in range(183,318,5):
        c.line([(378,y),(383,y)],'#a3a47d',1)
    for x,y in [(270,258),(447,263),(514,247),(318,246),(300,332),(442,341)]:
        c.oval(x,y,2.4,2.4,'#d4bf85');c.oval(x,y,.9,.9,'#ffe4a8')
    for j in range(4):
        x,y,h=([(220,273,30),(545,253,26),(239,334,14),(532,367,25)])[j]
        for i in range(4):
            crystal(c,x+i*5,y+c.r.uniform(-1,3),c.r.uniform(4,7),h*c.r.uniform(.5,1),c.r.uniform(-.42,.42),'#4d9c97','#96d5ae','#357c83')
    # Glasshouse on an excavated world.
    cx,cy,rr=389,181,78
    c.d.pieslice(c.p([(cx-rr,cy-rr),(cx+rr,cy+rr)]),180,360,fill=rgb('#6eac9e'))
    c.d.pieslice(c.p([(cx-rr+5,cy-rr+5),(cx+rr-5,cy+rr-5)]),180,360,fill=rgb('#4f827f'))
    for j in range(4):
        c.arc(cx,cy,rr-j*17,rr-3,183,357,'#a7d1af',1)
    for j in (15,33,51):
        half=(rr**2-j**2)**.5
        c.line([(cx-half,cy-j),(cx+half,cy-j)],'#88b2a1',.9)
    c.arc(cx,cy,rr,rr,180,360,'#d7dfae',2.5)
    c.line([(cx-52,cy-52),(cx-33,cy-67)],'#dbe5bb',1.5)
    c.rect(cx-26,cy-16,cx+32,cy-6,'#293f4b')
    c.poly([(cx-32,cy-14),(cx-19,cy-26),(cx+23,cy-26),(cx+35,cy-14)],'#d5b07e')
    for i in range(9):c.rect(cx-20+i*5,cy-12,cx-18+i*5,cy-8,'#d5c391')
    c.rect(cx-85,cy-5,cx+85,cy+2,'#263f49')
    for j in range(13):c.rect(cx-73+j*12,cy-4,cx-68+j*12,cy-2,'#b8c7a4')
    c.line([(cx-8,cy-26),(cx-8,cy-51)],'#25434d',2);c.oval(cx-8,cy-51,2.2,2.2,'#ffd59a')
    for x in [20,35,46,82,652,664,689,704]:
        c.pine(x,190,c.r.uniform(20,60),'#2b5057','#426964')
    c.finish('dome-keeper')


def ruin_block(c,x,y,w,h,rows,cols,tone,edge,glow,damage):
    floor=h/rows; bay=w/cols
    for row in range(rows):
        yy=y-h+row*floor
        for col in range(cols):
            if row<damage[col]:
                continue
            xx=x+col*bay
            c.rect(xx,yy,xx+bay,yy+floor,tone)
            c.rect(xx-1,yy-1,xx+bay+1,yy+2,edge)
            c.rect(xx+bay*.18,yy+floor*.19,xx+bay*.81,yy+floor*.8,'#29363e')
            c.rect(xx+bay*.2,yy+floor*.2,xx+bay*.68,yy+floor*.28,'#6b7979')
            if c.r.random()<.25:
                c.poly([(xx+bay*.21,yy+floor*.74),(xx+bay*.48,yy+floor*.53),(xx+bay*.75,yy+floor*.46),(xx+bay*.75,yy+floor*.75)],glow)
            c.line([(xx+bay*.48,yy+floor*.2),(xx+bay*.48,yy+floor*.81)],edge,1.7)
            for j in range(4):
                xs=xx+c.r.uniform(0,bay);ys=yy+c.r.uniform(1,floor*.2)
                c.line([(xs,ys),(xs+3,ys-.6)],'#778382',.75)
    # Broken top edge exposing brick, ragged concrete and rebar.
    for i,v in enumerate(damage):
        xx=x+i*bay; yy=y-h+v*floor
        c.poly([(xx,yy),(xx+bay*.13,yy-5),(xx+bay*.28,yy-3),(xx+bay*.39,yy-12),(xx+bay*.47,yy-4),(xx+bay*.7,yy-3),(xx+bay*.82,yy-6),(xx+bay,yy),(xx+bay,yy+3),(xx,yy+3)],edge)
        if i%2==0:
            c.line([(xx+bay*.4,yy-6),(xx+bay*.46,yy-14),(xx+bay*.57,yy-17)],tone,1.2)


def ruins():
    c=Plate(29,'#485969','#c4b6a0',(355,188))
    c.sky_marks('#a5a39b',15,(58,97,134))
    # Wind-driven smoke bands dim the low sunrise behind the street.
    for j in range(14):
        x=338+j*4+c.r.uniform(-3,6);y=141+j*2.6
        c.oval(x,y,25+j,3.8,'#bcafa0')
    for i in range(95):
        y=c.r.uniform(45,198);x=508-(174-y)*.7+c.r.gauss(0,13+(170-y)*.16)
        c.oval(x,y,c.r.uniform(9,24),c.r.uniform(3,9),mix('#89928f','#a1a298',c.r.uniform(.08,.8)))
    c.buildings(253,'#758383','#8f9890','#beb099',22,90)
    c.buildings(275,'#657378','#7e8783','#c9a67e',15,79)
    ruin_block(c,-24,302,216,221,6,6,'#505d64','#667174','#b2785f',[0,0,1,1,2,3])
    ruin_block(c,513,317,208,228,6,5,'#44525d','#5f696c','#ce845f',[3,2,1,0,0])
    # Foreground cut-away apartment, intact rooms alternate with dark ruined interiors.
    c.poly([(0,111),(42,104),(92,119),(111,126),(106,151),(121,155),(119,180),(138,180),(131,213),(165,226),(150,283),(171,313),(133,373),(0,400)],'#26323c')
    for row in range(4):
        x=17; y=139+row*45; w=70+row*10
        c.poly([(x,y),(x+w,y+9),(x+w-5,y+42),(x,y+35)],'#44515a')
        c.poly([(x,y),(x+w,y+9),(x+w-4,y+14),(x+8,y+8),(x+8,y+35),(x,y+35)],'#1e2d38')
        for i in range(3):
            xx=x+15+i*19
            c.poly([(xx,y+11),(xx+12,y+13),(xx+11,y+27),(xx,y+25)],'#283640')
        if row==2:
            c.poly([(x+7,y+31),(x+25,y+20),(x+36,y+22),(x+56,y+34),(x+49,y+37)],'#b16a55')
            c.oval(46,y+26,3,4,'#ef9361')
        c.line([(x-5,y+37),(x+w-5,y+46)],'#8b8a80',1.5)
    c.poly([(0,365),(118,310),(193,312),(246,295),(323,291),(367,280),(464,282),(720,337),(720,400),(0,400)],'#4a5558')
    c.poly([(141,400),(291,323),(357,306),(420,293),(466,292),(390,322),(344,345),(281,400)],'#777b76')
    for i in range(85):
        x=c.r.uniform(0,W); y=c.r.uniform(319,400)
        c.line([(x,y),(x+5+c.r.uniform(0,8),y-1.5)],c.r.choice(['#68716f','#3b4950','#797d75']),1)
    for i in range(85):
        x=c.r.choice([c.r.uniform(-15,200),c.r.uniform(529,750)]);y=325+abs(x-350)*.05+c.r.gauss(0,10)
        c.rock(x,y,c.r.uniform(4,30),c.r.uniform(3,14),'#414b50','#737972','#313e46')
    # A leaning street light and one figure, visible in the warm pool of light.
    c.line([(407,301),(414,204),(419,195),(435,196)],'#36434a',3)
    c.poly([(428,198),(431,193),(438,194),(443,200)],'#38454b')
    c.line([(429,199),(441,200)],'#f4aa72',2)
    c.oval(388,285,2.4,2.7,'#273641')
    c.poly([(386,287),(390,286),(393,296),(390,296),(389,306),(387,306),(387,297),(383,303),(382,302),(386,294)],'#263640')
    for a in range(9):
        x=305+c.r.uniform(-30,50);y=92+c.r.uniform(-22,18)
        c.line([(x-4,y-1),(x,y+1),(x+3,y-2)],'#525e65',.9)
    c.finish('this-war-of-mine')


def iso(c,x,y,w,d,h,top,left,right):
    """An isometric box with a 2:1 roof projection; origin marks its near corner."""
    q=[(x,y-h),(x-w,y-w*.46-h),(x-w+d,y-(w+d)*.46-h),(x+d,y-d*.46-h)]
    c.poly([q[0],q[1],(x-w,y-w*.46),(x,y)],left)
    c.poly([q[0],q[3],(x+d,y-d*.46),(x,y)],right)
    c.poly(q,top)
    return q


def rescue():
    c=Plate(31,'#9d6570','#f7b477',(315,110))
    c.oval(257,114,69,69,'#f4bf8b')
    c.sky_marks('#ddb091',27,(48,99,141))
    c.buildings(202,'#a98580','#c49786','#e1b38d',16,81)
    c.buildings(224,'#9a7774','#af8478','#e7b48b',28,99)
    c.poly([(0,234),(720,213),(720,400),(0,400)],'#9b7974')
    for row in range(-2,7):
        for col in range(-2,9):
            x=col*95-row*59;y=178+col*11+row*31
            if y>220:
                iso(c,x,y,46,45,c.r.randint(8,40),'#bc9685','#9d7973','#816b6c')
    # Four-bay emergency station with garage doors and a stepped roof.
    xx,yy,w,d=394,339,156,138
    iso(c,xx,yy+4,w+13,d+12,8,'#ceaa8f','#776769','#786466')
    iso(c,xx,yy,w,d,72,'#f0b783','#b47a66','#a5655e')
    iso(c,xx,yy-69,w+3,d+3,6,'#f5cc92','#e6a778','#b47261')
    for i in range(4):
        t=11+i*35
        ps=[(xx-t,yy-t*.46-6),(xx-t-25,yy-(t+25)*.46-6),(xx-t-25,yy-(t+25)*.46-49),(xx-t,yy-t*.46-49)]
        c.poly(ps,'#603f4d')
        for j in range(2,7):
            c.line([(xx-t-2,yy-t*.46-j*6),(xx-t-23,yy-(t+23)*.46-j*6)],'#936c69',1)
        c.line([ps[2],ps[3]],'#f4aa71',2.6)
    for i in range(5):
        tx=i*25+9; top=yy-tx*.46-50
        c.poly([(xx+tx,top),(xx+tx+16,top-7.4),(xx+tx+16,top+7),(xx+tx,top+14)],'#635565')
        c.line([(xx+tx+2,top+2),(xx+tx+14,top-3.5)],'#c3a997',1.3)
    iso(c,398,254,81,71,12,'#c76350','#974e4e','#804b4f')
    # Roof helipad cross and beacons.
    c.poly([(366,202),(376,198),(387,203),(396,199),(406,203),(397,208),(407,212),(398,216),(387,212),(377,216),(367,212),(377,207)],'#f7d4a3')
    for x,y in [(247,179),(387,238),(521,175)]:
        c.oval(x,y,2.8,2.8,'#fcd398')
    for i in range(2):
        x=455+i*47;y=341-i*19
        iso(c,x,y,25,13,11,'#f5a166','#b6544a','#82464a')
        iso(c,x-1,y-10,12,11,5,'#f6be83','#a86761','#745662')
        c.oval(x-1,y+1,2.8,3.5,'#514854');c.oval(x-18,y-6,2.6,3.1,'#514854')
    # A rescue helicopter with upturned tail, glass bubble and long rotor.
    x,y=330,105
    c.poly([(x-47,y-4),(x-61,y-18),(x-67,y-18),(x-63,y),(x-24,y+8),(x-23,y+2)],'#704b58')
    c.poly([(x-31,y-5),(x-19,y-13),(x+8,y-14),(x+23,y-8),(x+32,y+1),(x+29,y+8),(x+19,y+12),(x-17,y+13),(x-32,y+6)],'#864e50')
    c.poly([(x-29,y-6),(x-18,y-12),(x+7,y-13),(x+14,y-9),(x-3,y-7),(x-10,y+2),(x-30,y+3)],'#e68d63')
    c.poly([(x+2,y-8),(x+14,y-8),(x+24,y-3),(x+28,y+2),(x+14,y+3),(x+6,y)],'#5d6570')
    c.line([(x-19,y+13),(x-15,y+18),(x+18,y+18),(x+24,y+16)],'#694b55',1.6)
    c.line([(x-4,y-12),(x-4,y-19)],'#594657',2)
    c.line([(x-62,y-21),(x+55,y-17)],'#694e5c',1.9)
    c.oval(x-66,y-14,8,8,'#936c70');c.line([(x-70,y-18),(x-61,y-10)],'#f0b48c',1)
    c.finish('rescue-hq')


def tower(c,x,y,w,h,main,lit,shade,cap,banner=None):
    # Faceted masonry and raised merlons around a hexagonal battlement.
    c.poly([(x-w*.43,y),(x-w*.35,y-h),(x+w*.32,y-h),(x+w*.43,y)],main)
    c.poly([(x-w*.43,y),(x-w*.35,y-h),(x-w*.07,y-h+3),(x-w*.05,y)],lit)
    c.poly([(x+w*.14,y),(x+w*.11,y-h),(x+w*.32,y-h),(x+w*.43,y)],shade)
    for i in range(55):
        yy=c.r.uniform(y-h+5,y);xx=x+c.r.uniform(-w*.32,w*.29)
        c.line([(xx,yy),(xx+c.r.uniform(2,6),yy+.45)],mix(main,shade,.53),.8)
    for j in (.34,.69):
        cy=y-j*h
        c.poly([(x-w*.39,cy-1),(x-w*.09,cy+2),(x+w*.36,cy-1),(x+w*.37,cy+2),(x-w*.09,cy+5),(x-w*.4,cy+2)],cap)
    for j in (.25,.59):
        cy=y-h*j
        c.poly([(x-3,cy),(x-3,cy-8),(x,cy-11),(x+2,cy-9),(x+2,cy)],shade)
    q=y-h
    c.poly([(x-w*.47,q-8),(x-w*.27,q-14),(x+w*.24,q-14),(x+w*.47,q-8),(x+w*.40,q+1),(x-w*.06,q+6),(x-w*.42,q)],cap)
    c.poly([(x-w*.47,q-8),(x-w*.28,q-14),(x+w*.24,q-14),(x+w*.47,q-8),(x+w*.08,q-5),(x-w*.11,q-4)],lit)
    for i in range(5):
        xx=x-w*.41+i*w*.16;yy=q-6+(2-abs(2-i))
        c.rect(xx,yy-8,xx+w*.09,yy+1,main)
        c.line([(xx,yy-8),(xx+w*.09,yy-8)],lit,1.6)
    if banner:
        c.line([(x+2,q-13),(x+2,q-44)],cap,1.7)
        c.poly([(x+3,q-44),(x+14,q-46),(x+22,q-43),(x+29,q-43),(x+24,q-39),(x+30,q-37),(x+20,q-36),(x+11,q-38),(x+3,q-37)],banner)
        c.poly([(x-w*.28,q+8),(x-w*.15,q+10),(x-w*.15,q+32),(x-w*.22,q+36),(x-w*.28,q+29)],banner)


def kingdom():
    c=Plate(41,'#2f6064','#c2c09a',(414,129))
    c.oval(398,115,62,62,'#dad49c');c.sky_marks('#b4b994',63,(56,83,126))
    c.hills(190,27,'#80a192',44,'#a2b497');c.hills(213,26,'#588b7e',32,'#749b84')
    for x in range(-8,737,6):
        c.pine(x,236+math.sin(x/73)*8,c.r.uniform(15,54),'#47786f')
    c.hills(261,20,'#48766a',32,'#6f8e70')
    # Long stone aqueduct on the wooded ridge.
    c.poly([(185,249),(294,227),(488,232),(540,216),(543,223),(487,241),(293,236),(185,256)],'#8b997d')
    for x in range(226,530,15):
        y=243-12*math.sin((x-215)/288*math.pi)
        c.poly([(x,y),(x+6,y-1),(x+5,y+29),(x-1,y+31)],'#829077')
    c.hills(290,22,'#3f665c',29,'#698574')
    # Cliff structure leading up to the central fort.
    c.rock(410,299,216,84,'#667d6c','#9b9e7c','#475f57')
    for x,y,w,h in [(437,210,30,56),(461,213,28,39)]:
        tower(c,x,y,w,h,'#7c8d7c','#bbc09a','#546c65','#768977')
    c.poly([(356,229),(362,198),(412,197),(423,225)],'#758775')
    for xx in range(360,417,8):c.rect(xx,193,xx+4,200,'#a3ab89')
    tower(c,392,233,61,107,'#8f9a7e','#ceca99','#5a7166','#788572','#cf7856')
    tower(c,358,237,34,57,'#829078','#bbb78e','#53675e','#768674','#cd785c')
    c.poly([(381,231),(383,215),(389,207),(395,208),(398,214),(398,232)],'#50645b')
    # Serpentine ascending trail.
    c.poly([(409,234),(383,248),(342,257),(338,264),(368,272),(368,280),(337,287),(269,306),(252,312),(262,320),(295,321),(300,325),(250,337),(213,353),(223,357),(302,334),(322,325),(310,318),(281,313),(350,291),(380,281),(380,273),(348,261),(388,251),(415,234)],'#b3a27b')
    for i in range(75):
        x=c.r.uniform(-5,W+5);y=301+18*math.sin(x/63)+c.r.uniform(0,70)
        if 315<x<415 and y<310:continue
        c.pine(x,y,c.r.uniform(10,48),'#355b52','#537664')
    for i in range(35):
        x=c.r.choice([c.r.uniform(-20,180),c.r.uniform(580,745)])
        c.pine(x,410+c.r.uniform(-5,35),c.r.uniform(60,165),'#2b504b','#416659')
    c.finish('kingdom-rush')


def stack(c,x,y,w,h,wall,light,shade,smoke):
    # Cylindrical stacks taper upwards; smoke follows the same steady crosswind.
    for j in range(20):
        t=j/19
        xx=x-7*t-55*t*t+c.r.uniform(-1,1)*(2+t*10);yy=y-h-t*75
        cloud=mix(smoke,'#a29683',t*.55)
        c.oval(xx,yy,w*.25+14*t,w*.21+5*t,cloud)
        if j%2==0:
            c.oval(xx-5-t*6,yy-1,3+8*t,2+5*t,mix(cloud,'#aa9b85',.4))
    c.poly([(x-w*.5,y),(x-w*.28,y-h),(x+w*.27,y-h),(x+w*.49,y)],wall)
    c.poly([(x-w*.5,y),(x-w*.28,y-h),(x-w*.06,y-h),(x-w*.11,y)],light)
    c.poly([(x+w*.12,y),(x+w*.09,y-h),(x+w*.27,y-h),(x+w*.49,y)],shade)
    for k in (.16,.32,.50,.72,.91,.99):
        z=w*(.48-k*.2)
        c.rect(x-z-1,y-k*h-1,x+z+1,y-k*h+1,shade)


def billions():
    c=Plate(49,'#5c6462','#d4b287',(360,131))
    c.oval(392,125,60,60,'#e5bd87');c.sky_marks('#b49c83',18,(58,100,131))
    c.hills(211,14,'#9d9580',38,'#baab8a'); c.buildings(238,'#898575','#a2977c','#c8aa86',12,77)
    for x,y,w,h in [(167,242,14,84),(319,222,11,75),(469,240,17,105),(527,235,11,51)]:
        stack(c,x,y,w,h,'#7f7b6a','#a0987a','#626861','#9b957f')
    c.poly([(0,248),(82,223),(115,231),(156,212),(210,226),(271,213),(317,226),(385,210),(442,224),(510,211),(541,227),(631,212),(720,228),(720,289),(0,289)],'#737467')
    for i in range(12):
        x=70+i*49;y=255+c.r.uniform(-7,6)
        iso(c,x,y,c.r.uniform(22,48),c.r.uniform(19,33),c.r.uniform(16,39),'#a99a79','#7e7c69','#696e62')
    for x,y,w,h in [(290,224,18,102),(320,221,14,87),(440,217,27,130)]:
        stack(c,x,y,w,h,'#7f7967','#c19e72','#545b55','#9a8e7b')
    # Fortified gatehouse, tower crowns and rows of wall buttresses.
    c.poly([(20,297),(356,236),(720,286),(720,324),(355,276),(20,341)],'#65685d')
    c.poly([(20,295),(356,231),(720,280),(720,287),(356,241),(20,307)],'#b09b77')
    for x in range(16,733,22):
        y=234+abs(x-355)*.156
        c.poly([(x,y),(x+8,y-1),(x+13,y+42),(x+2,y+45)],'#5c635b')
        c.rect(x+1,y-4,x+7,y+1,'#968c73')
        if c.r.random()<.7:c.rect(x+10,y+8,x+12,y+10,'#dcaf78')
    for x in [273,432]:
        tower(c,x,277,49,67,'#7d7d68','#ad9a76','#525e56','#6a7061')
        c.oval(x-1,199,14,8,'#778173')
        c.poly([(x-14,200),(x-10,194),(x-4,187),(x,181),(x+4,191),(x+10,194),(x+15,200)],'#857e68')
        c.line([(x,186),(x,175)],'#52594f',1.5)
    c.poly([(293,268),(293,233),(305,221),(331,217),(346,227),(384,227),(399,217),(414,226),(414,270)],'#656b5e')
    c.poly([(328,274),(330,250),(340,240),(357,236),(374,240),(383,252),(384,278)],'#414e49')
    for i in range(7):
        x=336+i*6;c.line([(x,244-4*math.sin((i+1)/9*math.pi)),(x,271)],'#79806b',1.4)
    for x in [319,391]:c.oval(x,243,3,3,'#e9b76f')
    c.poly([(0,336),(107,318),(228,307),(299,289),(352,278),(376,279),(410,301),(720,351),(720,400),(0,400)],'#777865')
    c.poly([(34,400),(224,328),(335,284),(356,276),(372,278),(312,311),(279,336),(380,400)],'#a18f71')
    for i in range(270):
        x=c.r.uniform(-10,730);y=c.r.uniform(322,400)
        if 165<x<296 and y<370:continue
        s=c.r.uniform(1,2.6)*(y/400)
        c.oval(x,y-s*2.4,s*.75,s*.8,'#4e5b52')
        c.poly([(x-s*.68,y-s*1.8),(x+s*.6,y-s*1.7),(x+s,y+s*.6),(x-s*1.1,y+s*1.1)],'#525e54')
    c.finish('they-are-billions')


def rift():
    c=Plate(63,'#29204e','#ac76ae',(380,173))
    c.sky_marks('#b19bb2',165,(34,88,137))
    c.oval(140,83,26,26,'#c5a3ae');c.arc(140,83,42,9,177,352,'#d2b1ba',1.2)
    c.hills(216,25,'#897597',34,'#a48baf');c.hills(243,31,'#65577b',32,'#8e76a0')
    for j in range(12):
        x=j*66+c.r.uniform(-20,20)
        crystal(c,x,267,c.r.uniform(9,21),c.r.uniform(32,86),c.r.uniform(-.45,.35),'#73658c','#9283ad','#5e567b')
    c.hills(281,22,'#62516f',28,'#917194');c.hills(312,24,'#493e5c',24,'#70607d')
    # The rift is an elliptical metal arch in a strong three-quarter silhouette.
    cx,cy=393,183
    def ring(a,rx,ry):
        x=rx*math.cos(a);y=ry*math.sin(a)
        return cx+x+.22*y,cy+y
    def band(ra,rb,col,a0=0,a1=TAU):
        points=[a0+(a1-a0)*i/90 for i in range(91)]
        c.poly([*[ring(a,*ra) for a in points],*[ring(a,*rb) for a in reversed(points)]],col)
    for i in range(8):
        scale=1-i/9
        pp=[ring(a,67*scale,94*scale) for a in np.linspace(0,TAU,120)]
        c.poly(pp,mix('#7c68a3','#d1a7cc',i/9))
    for j in range(24):
        a=c.r.uniform(0,TAU);r=c.r.uniform(0,.83)
        x,y=ring(a,64*r,89*r)
        c.line([(x,y),(x+2,y-4)],'#d8c2dc',1)
    for j in range(5):
        band((49-j*7,73-j*9),(48-j*7,72-j*9),mix('#a49bc9','#d9c3d8',j/4),j*1.1,j*1.1+3.7)
    band((87,109),(63,88),'#454359')
    for i in range(21):
        a=TAU*i/21; b=a+TAU/21-.026
        band((87,109),(66,90),['#827a96','#7e758e','#a693ab','#665d7c','#736a84'][i%5],a,b)
        band((83,106),(79,101),'#b29cb9' if i%4==0 else '#92879f',a+.028,b-.02)
    band((68,92),(64,88),'#b6f1dc');band((75,99),(74,98),'#9ae0ce',1.6,4.4)
    for i in range(7):
        a=TAU*(i+.5)/7;x,y=ring(a,76,100)
        c.oval(x,y,2.8,3.6,'#c0f1d6')
    c.poly([(287,311),(341,269),(383,263),(407,270),(464,267),(510,302),(479,313),(363,301)],'#51465f')
    for i in range(45):
        x=c.r.choice([c.r.uniform(30,267),c.r.uniform(505,710)])
        y=c.r.uniform(298,402);h=c.r.uniform(5,36)*(y/355)
        crystal(c,x,y,h*.29,h,c.r.uniform(-.42,.43),'#756b93','#ae93b6','#494765')
    c.finish('riftbreaker')


def snow():
    c=Plate(71,'#537e99','#cfdbd1',(393,111))
    c.oval(490,111,48,48,'#e4e5c9')
    c.sky_marks('#bac9c1',45,(54,91,129))
    c.hills(182,31,'#91aabd',56,'#c6d0cb')
    for x,y,w,h in [(60,218,194,78),(173,229,182,75),(313,222,259,104),(514,219,168,67),(624,228,180,99)]:
        c.rock(x,y,w,h,'#91a8b4','#d6dcd1','#7996a5')
    c.hills(230,14,'#9db2b9',23,'#c3cdc7')
    for i in range(165):
        x=c.r.uniform(-9,731);y=248+5*math.sin(x/30)+c.r.uniform(-11,20);h=c.r.uniform(14,57)
        c.pine(x,y,h,'#688b99','#92aaa9','#c7d5ca')
    c.hills(263,9,'#c5d1ca',39,'#dae1d4')
    c.poly([(0,298),(115,285),(255,292),(326,280),(558,265),(720,279),(720,312),(513,306),(381,311),(281,314),(154,335),(0,345)],'#86a7b3')
    for i in range(170):
        x=c.r.uniform(0,720);y=c.r.uniform(288,336)
        c.line([(x,y),(x+c.r.uniform(3,31),y-.7)],c.r.choice(['#bfcec8','#a4bec2','#94afb7']),1)
    # Six-wheel expedition truck, front facing to the right.
    x,y,s=386,260,1.22
    def points(pts):return [(x+xx*s,y+yy*s) for xx,yy in pts]
    def f(pts,col):c.poly(points(pts),col)
    def l(pts,col,w=1):c.line(points(pts),col,w*s)
    def o(xx,yy,rx,ry,col):c.oval(x+xx*s,y+yy*s,rx*s,ry*s,col)
    c.oval(x-14*s,y+26*s,101*s,6*s,'#849fa7')
    for xx in [-72,-42,54]:
        o(xx+11,16,12,14,'#455a64')
    f([(-87,-12),(47,-16),(77,-9),(83,2),(82,12),(67,14),(-86,14),(-94,9)],'#455461')
    f([(-94,-33),(-24,-35),(-11,-29),(-11,-3),(-88,1),(-94,-4)],'#997166')
    f([(-94,-34),(-79,-39),(-18,-39),(-9,-34),(-21,-32),(-87,-31)],'#dfc7ab')
    f([(-92,-30),(-24,-32),(-23,-8),(-92,-5)],'#ad7968')
    for i in range(6):
        xx=-89+i*12;l([(xx,-29),(xx+1,-7)],'#8b625e',1.5)
    f([(-24,-32),(-9,-35),(-7,-8),(-22,-6)],'#826363')
    f([(-9,-27),(-1,-44),(21,-49),(41,-45),(49,-25),(70,-22),(77,-13),(75,2),(60,4),(42,-1),(-7,2)],'#b86650')
    f([(-2,-44),(18,-50),(38,-48),(45,-44),(20,-43)],'#e9b188')
    f([(1,-40),(17,-42),(18,-26),(-2,-24)],'#658a9a')
    f([(22,-42),(39,-42),(45,-27),(23,-27)],'#415f73')
    l([(2,-39),(12,-40),(3,-32)],'#b6c7c0',1.7)
    f([(-1,-22),(17,-24),(17,-3),(-6,-2)],'#ca7859')
    l([(13,-20),(8,-20)],'#755953',1.8)
    f([(24,-24),(46,-27),(69,-22),(54,-17),(27,-17)],'#e29970')
    f([(54,-16),(71,-21),(78,-13),(77,0),(54,3)],'#85625a')
    for j in range(4):l([(57,-10+j*3),(73,-13+j*3)],'#49565c',1.3)
    o(54,-10,2.9,2,'#f7dd9d');o(74,-13,1.7,1.7,'#ffdf91')
    l([(79,-37),(77,-42),(76,-27)],'#55656b',1.2)
    l([(-4,-34),(-9,-38),(-11,-36)],'#44545c',1.7)
    for xx in [-74,-44,45]:
        o(xx,14,13,14,'#34434e');o(xx,14,9.8,10.8,'#56616a');o(xx,14,6.5,7.1,'#899296');o(xx,14,2.7,3,'#59636c')
        for j in range(12):
            a=j*TAU/12
            l([(xx+10.2*math.cos(a),14+11.4*math.sin(a)),(xx+12.2*math.cos(a+.07),14+13.1*math.sin(a+.07))],'#7d888a',.9)
    f([(-91,-1),(-83,-4),(-52,-4),(-38,-5),(-29,1),(-27,4),(-37,1),(-48,2),(-63,0),(-87,2)],'#c9b79e')
    f([(29,2),(36,-5),(51,-6),(61,0),(62,5),(56,2),(50,-2),(40,-1),(33,5)],'#d48965')
    # Large pines frame the snowbank and distant truck.
    for x,y,h in [(13,318,151),(58,314,101),(118,307,72),(157,297,43),(620,292,65),(658,305,85),(712,324,135)]:
        c.pine(x,y,h,'#426373','#71929a','#c2d0c7')
    c.poly([(0,326),(40,313),(86,314),(109,308),(140,312),(169,320),(182,329),(222,335),(186,339),(0,348)],'#a2b8b9')
    for i in range(100):
        x=c.r.uniform(0,W); yy=c.r.uniform(350,404)
        c.line([(x,yy),(x+c.r.uniform(4,15),yy-1)],'#aebfbd',1)
    c.finish('snowrunner')


def factory():
    c=Plate(73,'#4c7174','#b9b7a1',(365,108))
    c.sky_marks('#b0baaa',26,(61,113))
    c.hills(162,15,'#8da39b',31,'#a7b3a1')
    c.buildings(191,'#81958e','#93a295','#bead85',10,44)
    c.poly([(0,183),(720,183),(720,400),(0,400)],'#94a092')
    def pt(a,b,z=0):
        return (359+(a-b)*1.06,266+(a+b)*.49-z)
    def belt(route):
        coords=[pt(a,b,1) for a,b in route]
        c.line([(x,y+5) for x,y in coords],'#647b76',15)
        c.line(coords,'#cfb28c',15);c.line(coords,'#506c69',11)
        for (a,b),(aa,bb) in zip(route,route[1:]):
            length=math.hypot(aa-a,bb-b)
            for j in range(0,int(length),9):
                t=j/length
                x,y=pt(a+(aa-a)*t,b+(bb-b)*t,1)
                step=1 if aa!=a else -1
                c.line([(x+4*step,y-2),(x-4*step,y+2)],'#8d9e90',1.2)
    def gridline(a,b):
        if b[1]<183:
            return
        if a[1]<183:
            fraction=(183-a[1])/(b[1]-a[1])
            a=(a[0]+fraction*(b[0]-a[0]),183)
        c.line([a,b],'#a7b0a0',.8)
    for i in range(-500,530,30):
        gridline(pt(i,-330),pt(i,360))
        gridline(pt(-380,i),pt(370,i))
    for r in [[(-320,5),(-78,5),(-78,67),(130,67),(130,196)],
              [(-217,-92),(-37,-92),(-37,-160),(114,-160),(114,-52),(318,-52)],
              [(-134,184),(20,184),(20,118),(254,118)],[(92,-76),(92,10),(282,10)]]:
        belt(r)
    buildings=[(-133,-30,70,41,32),(-17,-97,72,53,45),(73,-108,47,50,70),
               (132,-65,40,32,26),(69,0,73,39,40),(-40,66,48,40,41),(-53,146,72,47,31),(131,115,63,43,41)]
    for idx,(a,b,w,d,h) in enumerate(sorted(buildings,key=lambda q:q[0]+q[1])):
        x,y=pt(a,b)
        iso(c,x,y,w,d,h,'#b6ba9b','#729185','#586f6e')
        for j in range(int(w/9)):
            k=4+j*9
            c.line([(x-k,y-k*.46-h+4),(x-k,y-k*.46-2)],'#627e74',.9)
        for j in range(int(d/10)):
            k=3+j*10;yy=y-k*.46
            c.poly([(x+k,yy-h+7),(x+k+6,yy-h+4),(x+k+6,yy-h+11),(x+k,yy-h+14)],'#d7bd8f')
        if idx%3==0:
            iso(c,x-2,y-h-2,w*.45,d*.52,8,'#d3c49d','#9d9b7e','#7b8778')
        else:
            for j in range(3):
                xx=x-w*.32+j*9;yy=y-h-w*.39
                c.oval(xx,yy,5,3,'#758e7d')
                c.line([(xx-3,yy+1),(xx+3,yy-2)],'#b8c2a2',1)
    for a,b in [(-155,5),(-117,5),(-78,20),(24,67),(105,-160),(150,-52),(-98,184),(205,118),(250,10)]:
        x,y=pt(a,b);iso(c,x,y,8,7,5,'#e3b17f','#b98564','#9e7059')
    # Rail gantry and a suspended load.
    for a,b in [(160,30),(160,100)]:
        x,y=pt(a,b)
        iso(c,x,y,6,6,48,'#dcb485','#b78665','#90755e')
    ax,ay=pt(160,30,48);bx,by=pt(160,100,48)
    c.line([(ax,ay),(bx,by)],'#d1a477',6)
    c.line([(ax,ay-6),(bx,by-6)],'#cfa475',2)
    for j in range(7):
        t=j/7;xx=ax+(bx-ax)*t;yy=ay+(by-ay)*t
        c.line([(xx,yy),(xx-8,yy-2)],'#9b795f',1)
    x,y=pt(160,68,44);c.line([(x,y),(x,y+19)],'#4b6564',1.2)
    iso(c,x,y+24,8,8,6,'#dfb987','#b88a67','#9f795d')
    c.finish('factory')


def puzzle():
    c=Plate(79,'#7a7294','#e4b49c',(404,158))
    c.sky_marks('#d5b8ad',65,(61,110,158))
    c.hills(218,13,'#b39aad',26,'#c8a9b5');c.hills(237,14,'#a291aa',33,'#b6a1b2')
    # Detached floating tiles repeat the puzzle's geometry in the distance.
    for xx,yy,size in [(516,139,20),(540,116,10),(178,191,12),(209,153,7),(498,102,5)]:
        iso(c,xx,yy,size,size,size*.8,'#e1c2ae','#bb9fa7','#ad92a2')
    # A floating tile puzzle, with three flights of steps and colored gemstones.
    cw=26
    def pos(i,j):return (357+(i-j)*cw,217+(i+j-6)*cw*.46)
    blocks=[]
    for i in range(9):
        for j in range(7):
            if i==0 and j>=5 or j==0 and i>=7 or i==8 and j>=5 or i==4 and j==2:continue
            h=8
            if i<4 and j<4:h=17+j*5
            if (i,j) in [(2,2),(2,3),(3,2)]:h=45
            if i>5 and j>1:h=16+8*(i-6)
            blocks.append((i,j,h))
    shadow='#8a7d98'
    c.oval(365,315,153,16,'#a18ba0')
    colors=[('#d6bba3','#ad8f91','#958699'),('#cbb2b3','#ac8f9d','#97849a'),('#d9b399','#b68b83','#a37c86'),('#bac4b6','#9eaaa5','#88959a')]
    for i,j,h in sorted(blocks,key=lambda a:a[0]+a[1]):
        x,y=pos(i,j)
        clr=colors[(i*2+j+(2 if j>3 else 0))%4]
        iso(c,x,y+24,cw+1,cw+1,h+24,*clr)
        # Light incised perimeter of the top tile.
        c.line([(x-cw+2,y-h-cw*.46),(x,y-h-1),(x+cw-2,y-h-cw*.46)],mix(clr[0],'#eee0c6',.43),1)
        if (i,j) in [(0,2),(5,4),(3,4),(7,3),(5,0),(2,2)]:
            xx=x; yy=y-h-11
            for off,s in [(-7,.63),(3,1),(9,.48)]:
                if (i+j)%2:
                    cs=('#9b9cbd','#ddd1d7','#7c7f9e')
                else:
                    cs=('#76b9a7','#b2d4b3','#5e948c')
                crystal(c,xx+off,yy,11*s,23*s,off/22,*cs)
        if (i,j) in [(1,5),(4,5),(6,2),(7,1),(1,0)]:
            iso(c,x,y-h-8,12,12,10,'#e9ab85','#c88274','#a66f76')
            iso(c,x,y-h-18,7,7,3,'#edc799','#d79677','#b17f7a')
    for i in range(24):
        x=c.r.choice([c.r.uniform(24,150),c.r.uniform(573,700)]); y=c.r.uniform(165,304)
        if i%4==0:
            iso(c,x,y,3,3,4,'#c5b9c4','#b3a5b7',shadow)
        else:
            c.oval(x,y,c.r.uniform(1,2),1,'#e2c9b6')
    c.finish('puzzle')


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for painting in [hero,dome,ruins,rescue,kingdom,billions,rift,snow,factory,puzzle]:
        painting()
