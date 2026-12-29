from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, hashlib, os, math

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'out')
SHOT = os.path.join(ROOT, 'ref_shots')
os.makedirs(OUT, exist_ok=True)
FONT = r'C:\Windows\Fonts\msyh.ttc'

def f(size):
    return ImageFont.truetype(FONT, size)

F_TITLE = f(26); F_SUB = f(18); F_LABEL = f(16); F_SMALL = f(12); F_TINY = f(10)
WHITE=(255,255,255); BLACK=(20,25,30); RED=(235,40,55); GREEN=(45,205,90); BLUE=(30,130,235); YELLOW=(248,190,38); CYAN=(56,220,220); GRAY=(120,130,140); ORANGE=(255,150,45)

def dark_base(name, size=(720,1280)):
    im=Image.open(os.path.join(SHOT,name)).convert('RGBA').resize(size, Image.Resampling.LANCZOS)
    shade=Image.new('RGBA', im.size, (0,0,0,77))
    im=Image.alpha_composite(im, shade)
    return im

def text_box(d, xy, text, fill=(24,31,42,225), outline=None, font=F_LABEL, pad=6, anchor=None):
    x,y=xy; bb=d.textbbox((x,y), text, font=font, stroke_width=1, anchor=anchor)
    if anchor:
        # bbox already anchor-relative; convert to a box around anchor point
        l,t,r,b=bb
        box=(x+l-pad,y+t-pad,x+r+pad,y+b+pad)
    else:
        box=(bb[0]-pad,bb[1]-pad,bb[2]+pad,bb[3]+pad)
    d.rounded_rectangle(box, radius=7, fill=fill, outline=outline, width=2 if outline else 1)
    d.text((x,y), text, font=font, fill=WHITE, anchor=anchor, stroke_width=1, stroke_fill=(0,0,0,180))
    return box

def arrow(d, a, b, color, width=4, dash=False):
    if dash:
        dx=b[0]-a[0]; dy=b[1]-a[1]; L=max(1,math.hypot(dx,dy)); ux,uy=dx/L,dy/L
        step=14
        for t in range(0,int(L),step*2):
            p1=(a[0]+ux*t,a[1]+uy*t); p2=(a[0]+ux*min(t+step,L),a[1]+uy*min(t+step,L)); d.line([p1,p2], fill=color, width=width)
    else:
        d.line([a,b], fill=color, width=width)
    ang=math.atan2(b[1]-a[1],b[0]-a[0]); al=12
    p=(b[0],b[1]); p1=(b[0]-al*math.cos(ang-math.pi/6),b[1]-al*math.sin(ang-math.pi/6)); p2=(b[0]-al*math.cos(ang+math.pi/6),b[1]-al*math.sin(ang+math.pi/6))
    d.polygon([p,p1,p2], fill=color)

def marker(d, p, label, world, color, pos=None, r=8):
    x,y=p; d.ellipse((x-r,y-r,x+r,y+r), fill=color, outline=WHITE, width=2)
    if pos is None: pos=(x+10,y-10)
    s=f'{label} ({world[0]:.1f},{world[1]:.1f})'
    text_box(d,pos,s,fill=(20,28,38,220),outline=color,font=F_SMALL,pad=4)

def far(x,z): return (325-(z-0.7)*20.0, 825+(x-32.0)*14.14)
def near(x,z): return (372-(z-0.7)*35.6, 685+(x-33.9)*25.2)

def title(d, text):
    d.rectangle((0,0,720,60), fill=(9,18,32,235))
    d.text((18,8), text, font=F_TITLE, fill=WHITE, stroke_width=2, stroke_fill=(0,0,0,220))
    d.text((18,38), '示意图｜需浩洋批｜坐标均为 v0.2 假设/现状叠加', font=F_SMALL, fill=(190,220,245))

def legend(d, y=1204):
    d.rectangle((0,y,720,1280), fill=(10,18,28,230))
    items=[(GREEN,'绿=新增地贴/收入'),(RED,'红=劫匪/损失'),(BLUE,'蓝=货车/货箱'),(YELLOW,'黄=护卫'),(GRAY,'灰=事实现状')]
    x=14
    for c,t in items:
        d.rounded_rectangle((x,y+14,x+18,y+32),radius=4,fill=c)
        d.text((x+24,y+10),t,font=F_SMALL,fill=WHITE)
        x+=140

def draw_pad(d,p,label,selected=True):
    x,y=p; col=GREEN if selected else GRAY
    d.rounded_rectangle((x-42,y-25,x+42,y+25),radius=10,fill=(25,35,42,210),outline=col,width=4)
    d.text((x,y-8),label,font=F_SMALL,fill=WHITE,anchor='mm')

def draw_truck(d,p,boxes=4, income='$120', redincome=False, scale=1.0):
    x,y=p; w=78*scale; h=45*scale
    d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),radius=7,fill=(18,93,165),outline=WHITE,width=max(1,int(2*scale)))
    d.rectangle((x-w*.42,y-h*.18,x+w*.42,y+h*.16),fill=(42,150,215))
    cols=2; rows=math.ceil(boxes/cols); bs=14*scale
    for i in range(boxes):
        cx=x-w*.22+(i%cols)*bs; cy=y-h*.52-(i//cols)*bs
        d.rectangle((cx-bs/2,cy-bs/2,cx+bs/2,cy+bs/2),fill=(178,125,65),outline=(255,230,160),width=max(1,int(scale)))
    col=RED if redincome else WHITE
    d.rounded_rectangle((x-52*scale,y-h/2-38*scale,x+52*scale,y-h/2-12*scale),radius=6,fill=(40,35,35,210),outline=col,width=2)
    d.text((x,y-h/2-25*scale),f'收入 {income}',font=f(max(9,int(13*scale))),fill=col,anchor='mm')

def draw_bandit(d,p,with_box=False,down=False,scale=1.0):
    x,y=p; r=12*scale; col=(210,40,40)
    d.ellipse((x-r,y-r,x+r,y+r),fill=col,outline=(255,180,180),width=max(1,int(2*scale)))
    d.line((x,y+r,x,y+r+26*scale),fill=col,width=max(2,int(6*scale)))
    d.line((x,y+r+8*scale,x-12*scale,y+r+20*scale),fill=col,width=max(1,int(4*scale)))
    d.line((x,y+r+8*scale,x+12*scale,y+r+20*scale),fill=col,width=max(1,int(4*scale)))
    if with_box: d.rectangle((x+12*scale,y-8*scale,x+30*scale,y+10*scale),fill=(178,125,65),outline=WHITE,width=1)
    if down: d.line((x-18*scale,y-18*scale,x+18*scale,y+18*scale),fill=WHITE,width=max(2,int(4*scale)))

def draw_hero(d,p,scale=1.0):
    x,y=p; r=13*scale; d.ellipse((x-r,y-r,x+r,y+r),fill=(210,220,225),outline=(30,100,160),width=max(1,int(2*scale))); d.rectangle((x-10*scale,y+r-2*scale,x+10*scale,y+r+25*scale),fill=(30,100,160)); d.line((x-10*scale,y+r+6*scale,x-22*scale,y+r+20*scale),fill=(30,100,160),width=max(2,int(4*scale))); d.line((x+10*scale,y+r+6*scale,x+22*scale,y+r+20*scale),fill=(30,100,160),width=max(2,int(4*scale)))

def add_point(rec,name,world,method,screen,source):
    rec[name]={'world':{'x':world[0],'z':world[1]},'screen':{'x':round(screen[0],2),'y':round(screen[1],2)},'method':method,'source':source}

manifest={'version':'INC_B_P01_v0.2_layout','canvas':[720,1280],'font':FONT,'projection_notes':'截图为540x960，统一放大到720x1280；所有标注采用任务给定 near/far 线性映射，非 THREE project。示意摆位截图，不代表实现验收。','images':{}}

# Global
im=dark_base('R1_ring_1.35.png'); d=ImageDraw.Draw(im)
title(d,'INC_B_P01 v0.2 全局布局')
global_rec={'base_source':'ref_shots/R1_ring_1.35.png','base_method':'linear upscale 540x960 → 720x1280','projection':'far: sx=325-(z-0.7)*20; sy=825+(x-32)*14.14','points':{}}
# road
road=[far(29.2,-6.3),far(40,0.7),far(50,0.7),far(58.2,5.1)]
d.line(road,fill=(120,120,130),width=16); arrow(d,road[1],road[2],BLUE,5)
d.text((230,1100),'商路 road_lu1  x29.2→58.2',font=F_SMALL,fill=(225,235,245))
# range rings
center=far(20.4,-1.35); d.ellipse((center[0]-185,center[1]-185,center[0]+185,center[1]+185),outline=(100,230,230),width=6); d.ellipse((center[0]-245,center[1]-245,center[0]+245,center[1]+245),outline=(50,245,180),width=5)
d.text((center[0]+188,center[1]-20),'范围 1.0',font=F_SMALL,fill=CYAN); d.text((center[0]+248,center[1]+4),'范围 1.35',font=F_SMALL,fill=GREEN)
marker(d,far(12,-0.4),'英雄出生',(12,-0.4),BLUE,(365,515)); marker(d,far(15.7,-0.4),'legTable',(15.7,-0.4),GRAY,(360,570)); marker(d,far(16.8,4.5),'cutter',(16.8,4.5),GRAY,(180,585)); marker(d,far(19.6,7.3),'rawBoard',(19.6,7.3),GRAY,(75,635)); marker(d,far(27.5,11.2),'grill',(27.5,11.2),GRAY,(24,748)); marker(d,far(26.5,7.2),'roastBoard',(26.5,7.2),GRAY,(118,705)); marker(d,far(26.5,0.7),'counter',(26.5,0.7),GRAY,(332,715)); marker(d,far(23.5,0.6),'g2卖货站位',(23.5,0.6),GRAY,(340,675)); marker(d,far(26.5,-4.6),'g1钱堆',(26.5,-4.6),GREEN,(430,715))
for nm,w,pos in [('u_guard',(21.5,-4.2),(420,630)),('u_fleet',(21.5,-8.2),(520,630))]:
    p=far(*w); d.rounded_rectangle((p[0]-35,p[1]-18,p[0]+35,p[1]+18),radius=7,outline=GREEN,width=4,fill=(30,80,55,160)); d.text((p[0],p[1]),f'{nm} $100',font=F_SMALL,fill=WHITE,anchor='mm'); add_point(global_rec['points'],nm,w,'linear',p,'far')
marker(d,far(32,0.7),'delivery',(32,0.7),BLUE,(338,800)); p=far(40,0.7); d.ellipse((p[0]-25,p[1]-25,p[0]+25,p[1]+25),outline=RED,width=6); d.line((p[0]-18,p[1]-18,p[0]+18,p[1]+18),fill=RED,width=5); d.line((p[0]-18,p[1]+18,p[0]+18,p[1]-18),fill=RED,width=5); text_box(d,(p[0]+30,p[1]-30),'AMB 截车点 (40.0,0.7)',fill=(80,20,28,225),outline=RED,font=F_SMALL)
# bandit births and escape
for i,x in enumerate([39.0,39.8,40.6,41.4]):
    pb=far(x,-9.6); d.ellipse((pb[0]-7,pb[1]-7,pb[0]+7,pb[1]+7),fill=RED); arrow(d,pb,(p[0]-25,p[1]+(i-1.5)*8),RED,3); add_point(global_rec['points'],f'bandit_spawn_{i+1}',(x,-9.6),'linear',pb,'far')
esc1=far(35,-9.6); esc2=far(56,-9.6); arrow(d,esc1,esc2,RED,3,True); d.text((548,1000),'逃跑线 z=-9.6',font=F_SMALL,fill=RED)
pg=far(40,-1.8); d.ellipse((pg[0]-10,pg[1]-10,pg[0]+10,pg[1]+10),fill=YELLOW,outline=WHITE,width=2); text_box(d,(390,900),'护卫跟车位 (40.0,-1.8)',fill=(80,65,10,220),outline=YELLOW,font=F_SMALL)
# cash arc and milestone
cash=far(58,0.7); g1=far(26.5,-4.6); arrow(d,cash,g1,GREEN,4,True); d.text((380,1160),'钞票飞回 g1_cash',font=F_SMALL,fill=GREEN)
ms1=far(50,-6.3); ms2=far(50,-16); arrow(d,ms1,ms2,CYAN,4,True); d.text((475,1115),'新商路分叉 (50.0,-6.3)→(50.0,-16.0)',font=F_SMALL,fill=CYAN)
# HUD
d.rounded_rectangle((536,139,701,206),radius=12,fill=(22,32,42,220),outline=WHITE,width=2); d.text((618,172),'📦 1/4',font=F_LABEL,fill=WHITE,anchor='mm'); text_box(d,(520,215),'HUD订单牌（右上）',fill=(25,35,45,220),outline=GRAY,font=F_SMALL)
text_box(d,(278,760),'车头收入 $X（随车）',fill=(25,35,45,220),outline=BLUE,font=F_SMALL)
# add all points
for name,w in [('hero_spawn',(12,-0.4)),('legTable',(15.7,-0.4)),('cutter',(16.8,4.5)),('rawBoard',(19.6,7.3)),('grill',(27.5,11.2)),('roastBoard',(26.5,7.2)),('counter',(26.5,0.7)),('g2_sell',(23.5,0.6)),('g1_cash',(26.5,-4.6)),('delivery',(32,0.7)),('AMB',(40,0.7)),('guard_follow',(40,-1.8)),('road_end_cash_fly',(58,0.7)),('milestone_start',(50,-6.3)),('milestone_end',(50,-16.0)),('shop_center',(20.4,-1.35))]:
    if name not in global_rec['points']: add_point(global_rec['points'],name,w,'linear',far(*w),'far')
global_rec['notes']=['远景线性映射；R1实际环中心与线性中心有约62px偏差，按任务规则保留线性坐标。','所有全局关键点均在屏内；里程碑末端 x≈659 靠右。']
manifest['images']['INC_B_P01_v0.2_layout_global.png']=global_rec
legend(d); im.convert('RGB').save(os.path.join(OUT,'INC_B_P01_v0.2_layout_global.png'))

def panel_base(name):
    return dark_base(name,(360,640))
def panel_world(screen): return (screen[0]/2, screen[1]/2)
def pnear(x,z,off):
    q=near(x,z); return (off[0]+q[0]/2,off[1]+q[1]/2)

def raid_panel(idx, name, heading, time_text):
    off=((idx%2)*360,(idx//2)*640); im=panel_base(name); d=ImageDraw.Draw(im)
    d.rectangle((0,0,360,44),fill=(10,18,30,210)); d.text((10,7),heading,font=F_SUB,fill=WHITE)
    d.rounded_rectangle((236,52,350,82),radius=8,fill=(10,18,30,220),outline=YELLOW,width=2); d.text((293,67),time_text,font=F_TINY,fill=WHITE,anchor='mm')
    truck=pnear(40,0.7,off); draw_truck(d,(truck[0]-off[0],truck[1]-off[1]),boxes=[4,2,1,2][idx],income=['$120','$90','$60','$90'][idx],redincome=idx in [0,2],scale=.75)
    if idx==0:
        x,y=truck[0]-off[0],truck[1]-off[1]; d.line((x-26,y-28,x+26,y+28),fill=RED,width=7); d.line((x-26,y+28,x+26,y-28),fill=RED,width=7)
        for j in range(4): draw_bandit(d,(350-j*28,320+j*8),scale=.42)
        for j in range(4): arrow(d,(350-j*28,320+j*8),(x+35,y+j*5),RED,2)
    elif idx==1:
        x,y=truck[0]-off[0],truck[1]-off[1]
        for j in range(2):
            b=(x+35+j*26,y-40-j*28); d.rectangle((b[0]-8,b[1]-8,b[0]+8,b[1]+8),fill=(178,125,65),outline=WHITE,width=1); arrow(d,(x+10+j*8,y-20),(b[0],b[1]+8),ORANGE,2)
        draw_bandit(d,(325,260),with_box=True,scale=.45); draw_bandit(d,(350,290),with_box=True,scale=.45); text_box(d,(210,150),'−$30',fill=(100,20,25,225),outline=RED,font=F_LABEL)
    elif idx==2:
        for j in range(2): draw_bandit(d,(300+j*35,360+j*15),with_box=True,scale=.5)
        d.line((342,360,342,520),fill=RED,width=3); d.text((285,500),'越过=丢失',font=F_TINY,fill=RED)
        text_box(d,(130,190),'收入 $60',fill=(100,20,25,225),outline=RED,font=F_LABEL)
    else:
        draw_hero(d,(105,330),scale=.6); draw_bandit(d,(245,330),with_box=True,down=True,scale=.5); b=(180,270); d.rectangle((b[0]-9,b[1]-9,b[0]+9,b[1]+9),fill=(178,125,65),outline=WHITE,width=1); arrow(d,(245,310),b,GREEN,3); text_box(d,(75,215),'+$30',fill=(20,100,45,225),outline=GREEN,font=F_LABEL); d.line((342,250,342,500),fill=RED,width=3); d.text((264,485),'另一个越线丢失',font=F_TINY,fill=RED)
    for key,w in [('truck_AMB',(40,0.7)),('bandit_spawn',(40,-9.6)),('escape_line',(40,-9.6)),('guard_follow',(40,-1.8))]:
        add_point(raid_rec['points'],f'p{idx+1}_{key}',w,'linear',pnear(*w,off),'near')
    return im

raid_rec={'base_source_files':['ref_shots/T3_brake_stop.png','ref_shots/T2_caught.png','ref_shots/X1_truck_red_x_hud_red.png','ref_shots/D1_defense_mid.png'],'base_method':'near linear mapping; each 540x960 screenshot resized to 360x640 per格','projection':'near: sx=372-(z-0.7)*35.6; sy=685+(x-33.9)*25.2; panel screen=(sx/2+offset_x, sy/2+offset_y)','points':{},'notes':['劫匪出生与逃跑线在近景映射中出屏右侧；示意用边缘红箭头表示。','u_fleet 在近景接近/贴出右边缘，需产品确认地贴是否避开围栏与离场线。']}
cells=[('拦车','Td+1.6s 急停','T3_brake_stop.png'),('搬货','Td+2.0~3.5s 逐箱','T2_caught.png'),('堆变矮/收入变红','Td+3.5~5s','X1_truck_red_x_hud_red.png'),('抢回','Td+5~7s','D1_defense_mid.png')]
panels=[raid_panel(i,name,head,t) for i,(head,t,name) in enumerate(cells)]
raid=Image.new('RGBA',(720,1280))
for i,pm in enumerate(panels): raid.alpha_composite(pm,((i%2)*360,(i//2)*640))
rd=ImageDraw.Draw(raid); title(rd,'INC_B_P01 v0.2 截车抢货节拍'); legend(rd,1180); raid.convert('RGB').save(os.path.join(OUT,'INC_B_P01_v0.2_beat_raid.png'))
manifest['images']['INC_B_P01_v0.2_beat_raid.png']=raid_rec

# Loop panels
loop_rec={'base_source_files':['ref_shots/H1_depart_hud_normal.png','ref_shots/T1_truck_running.png','ref_shots/D1_defense_mid.png','ref_shots/R1_ring_1.35.png'],'base_method':'近景/远景截图按格缩放到360x640；标注使用 near/far 线性映射','projection':'near同上；d格范围环/里程碑使用far映射后按格缩放','points':{},'notes':['u_fleet 近景坐标 x≈344/360，贴右边缘；roadEnd/cashFly y≈646，落在格底边外。']}
loop_cells=[('收钱','Td+9~10s 钱飞回','H1_depart_hud_normal.png'),('投币二选一','Td+11~15s 首次决策','T1_truck_running.png'),('第二单变强','Td+18~21s 截车点','D1_defense_mid.png'),('里程碑→CTA','Td+24~27s','R1_ring_1.35.png')]
lp=[]
for i,(head,t,name) in enumerate(loop_cells):
    off=((i%2)*360,(i//2)*640); pm=panel_base(name); pd=ImageDraw.Draw(pm); pd.rectangle((0,0,360,44),fill=(10,18,30,210)); pd.text((10,7),head,font=F_SUB,fill=WHITE); pd.rounded_rectangle((214,52,350,82),radius=8,fill=(10,18,30,220),outline=YELLOW,width=2); pd.text((282,67),t,font=F_TINY,fill=WHITE,anchor='mm')
    if i==0:
        start=(330,555); end=(280,245); arrow(pd,start,end,GREEN,3,True); arrow(pd,(310,535),(260,220),GREEN,3,True); pd.text((232,200),'$120→$150',font=F_LABEL,fill=GREEN); d2=ImageDraw.Draw(pm); d2.ellipse((252,235,308,291),fill=(35,115,60),outline=GREEN,width=3); d2.text((280,263),'$',font=F_TITLE,fill=WHITE,anchor='mm'); text_box(pd,(205,315),'g1_cash 收入上涨',fill=(20,80,45,225),outline=GREEN,font=F_SMALL)
    elif i==1:
        draw_hero(pd,(160,440),scale=.55); draw_pad(pd,(120,190),'雇护卫 $100',True); draw_pad(pd,(285,190),'升车队 $100',False); arrow(pd,(160,420),(120,215),GREEN,3); pd.text((140,270),'二选一，投币进度满',font=F_SMALL,fill=GREEN)
    elif i==2:
        pd.line((180,100,180,590),fill=WHITE,width=2)
        draw_truck(pd,(90,385),boxes=4,income='$120',scale=.55); draw_bandit(pd,(125,350),scale=.35); pd.rectangle((95,300,145,360),fill=YELLOW,outline=WHITE,width=2); pd.text((14,125),'雇护卫',font=F_LABEL,fill=YELLOW); text_box(pd,(18,460),'收入 $120 ✓ 0 损失',fill=(25,80,45,225),outline=GREEN,font=F_SMALL)
        draw_truck(pd,(270,385),boxes=5,income='$150',scale=.55); pd.text((205,125),'升车队',font=F_LABEL,fill=BLUE); text_box(pd,(205,460),'5 箱｜收入 $150',fill=(25,55,95,225),outline=BLUE,font=F_SMALL)
    else:
        c=(180,300); pd.ellipse((c[0]-95,c[1]-95,c[0]+95,c[1]+95),outline=CYAN,width=4); pd.ellipse((c[0]-125,c[1]-125,c[0]+125,c[1]+125),outline=GREEN,width=4); pd.line((260,120,260,260),fill=CYAN,width=4); pd.line((260,260,330,260),fill=CYAN,width=4); pd.text((205,140),'新商路亮起',font=F_LABEL,fill=CYAN); pd.text((207,325),'范围 1.0 → 1.35',font=F_SMALL,fill=GREEN); pd.rounded_rectangle((25,90,135,128),radius=8,fill=(40,190,75),outline=WHITE,width=2); pd.text((80,109),'PLAY NOW',font=F_SMALL,fill=WHITE,anchor='mm'); text_box(pd,(165,420),'里程碑完成→CTA',fill=(20,70,80,225),outline=CYAN,font=F_SMALL)
    for key,w,method in [('u_guard',(21.5,-4.2),'near'),('u_fleet',(21.5,-8.2),'near'),('g1_cash',(26.5,-4.6),'near'),('AMB',(40,0.7),'near')]:
        scr=pnear(*w,off) if method=='near' else (off[0]+far(*w)[0]/2,off[1]+far(*w)[1]/2); add_point(loop_rec['points'],f'p{i+1}_{key}',w,'linear',scr,method)
    lp.append(pm)
loop=Image.new('RGBA',(720,1280))
for i,pm in enumerate(lp): loop.alpha_composite(pm,((i%2)*360,(i//2)*640))
ld=ImageDraw.Draw(loop); title(ld,'INC_B_P01 v0.2 闭环节拍'); legend(ld,1180); loop.convert('RGB').save(os.path.join(OUT,'INC_B_P01_v0.2_beat_loop.png'))
manifest['images']['INC_B_P01_v0.2_beat_loop.png']=loop_rec

for fn in ['INC_B_P01_v0.2_layout_global.png','INC_B_P01_v0.2_beat_raid.png','INC_B_P01_v0.2_beat_loop.png']:
    p=os.path.join(OUT,fn); manifest['images'][fn]['sha256']=hashlib.sha256(open(p,'rb').read()).hexdigest()
manifest['sha256']={fn:v['sha256'] for fn,v in manifest['images'].items()}
with open(os.path.join(OUT,'layout_manifest.json'),'w',encoding='utf-8') as h: json.dump(manifest,h,ensure_ascii=False,indent=2)

report='''# INC_B_P01 v0.2 规则补全布局示意图\n\n本轮只出图，不改包、不交新包。使用 `ref_shots/R1_ring_1.35.png` 作为全局远景底图，使用 `T3/T2/X1/D1` 作为抢货节拍近景底图，使用 `H1/T1/D1/R1` 作为闭环节拍底图；全部原始截图 540×960，放大或缩放到 720×1280（四格每格 360×640）。图片叠加 30% 黑色遮罩后绘制示意标注，中文字体为 `C:\Windows\Fonts\msyh.ttc`。\n\n投影全部按任务给定线性映射计算，并在 `layout_manifest.json` 逐点记录 world→screen、方法和底图来源。没有运行真实包摆位截图，故 manifest 将其标为 `linear`，不把示意图当作 THREE `project` 验收证据。\n\n## 需要产品注意\n\n- 近景映射下劫匪出生点与逃跑线 `z=-9.6` 的 x≈739（720画布）在屏外，图中用右边缘红箭头/虚线表示。\n- `u_fleet (21.5,-8.2)` 近景 x≈689（720画布，四格中约 344/360）贴右边缘；需要确认地贴不会压到围栏段（x≈29.3）或顾客离场路径。\n- 近景 `roadEnd/cashFly (58.0,0.7)` 的 y≈1292 超出底部，现金飞回用方向箭头表示；全局远景可见。\n- 全局线性映射的 shop center 与 R1 实际环中心约有 62px 视觉偏差；本轮按任务给定线性规则保留，待产品批示意布局。\n- 全局里程碑分叉末端 x≈659，靠近右侧但仍在屏内。\n\n## 输出 SHA256\n\n'''
for fn in ['INC_B_P01_v0.2_layout_global.png','INC_B_P01_v0.2_beat_raid.png','INC_B_P01_v0.2_beat_loop.png']:
    report += f'- `out/{fn}`：`{manifest["images"][fn]["sha256"]}`\n'
report += '\n原始 `ref/INC_B_P01_v0.1.3.html` SHA256 核对值：`044CCF9B3C38DF32815F6895BCDF99E8D090F3182591D7D3F5D86FBA3129CA2D`。\n'
with open(os.path.join(OUT,'REPORT_v0_2_layout.md'),'w',encoding='utf-8') as h: h.write(report)
print(json.dumps(manifest['sha256'],ensure_ascii=False,indent=2))
