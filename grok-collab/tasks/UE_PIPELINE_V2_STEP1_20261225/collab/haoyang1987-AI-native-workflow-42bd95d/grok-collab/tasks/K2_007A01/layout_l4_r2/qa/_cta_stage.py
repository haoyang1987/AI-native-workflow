# 运行位置为父会话已经核验的 Blender 工作副本。
import math
from mathutils import Vector

ct_off = Vector((300, 300, 0))


def ct_world(x, y, z):
    return tuple(ct_off + Vector((x, y, z)))


ctacam = make("K2_L4_宣传棚透视机位", bpy.data.cameras.new("宣传棚透视"), poster)
ctacam.data.type = "PERSP"
ctacam.data.sensor_fit = "HORIZONTAL"
ctacam.data.sensor_width = 36.0
ctacam.data.lens = 54.0
ctacam.data.clip_start = .05
ctacam.data.clip_end = 140
ctacam.location = ct_world(2.55, -4.20, 1.86)
cta_target = ct_world(.02, 0, 1.40)
ctacam.rotation_euler = (Vector(cta_target)-ctacam.location).to_track_quat("-Z","Y").to_euler()
cut_marker = s.timeline_markers.new("宣传棚切镜", frame=fr(1454/30))
cut_marker.camera = ctacam
bikeroot = make("K2_L4_摩托与车手", None, poster)
for seconds, pos, pitch in [
        (1454/30,(-.56,.60,.34),-11), (1466/30,(-.36,.42,.66),-17),
        (49.23,(-.21,.18,.22),-8), (49.47,(-.12,.08,0),3),
        (49.7,(-.07,.04,0),0), (50.6,(0,0,0),0), (50.8,(0,0,0),0)]:
    loc(bikeroot,seconds,ct_world(*pos))
    rot(bikeroot,seconds,(0,radians(pitch),0))


def ct_egg(n,p,sc,mat,parent=bikeroot):
    return prim(n,"egg",p,sc,mat,poster,parent)


def ct_box(n,p,sz,mat,parent=bikeroot):
    return box(n,p,sz,mat,poster,parent)


def ct_rod(n,a,b,r,mat,parent=bikeroot):
    return rod(n,a,b,r,mat,poster,parent)


def ct_poly(n,verts,faces,mat,parent=bikeroot,smooth=False):
    mesh=bpy.data.meshes.new(n)
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    mesh.materials.append(mat)
    if smooth:
        for face in mesh.polygons:
            face.use_smooth=True
    return make(n,mesh,poster,parent)


def ct_ring(n,ctr,major,rx,ry,mat,nseg=40):
    verts,faces=[],[]
    x,y,z=ctr
    section=10
    for i in range(nseg):
        a=2*pi*i/nseg
        for j in range(section):
            b=2*pi*j/section
            rad=major+rx*cos(b)
            verts.append((x+rad*cos(a),y+ry*sin(b),z+rad*sin(a)))
            ia=i*section+j
            ib=((i+1)%nseg)*section+j
            faces.append((ia,i*section+(j+1)%section,((i+1)%nseg)*section+(j+1)%section,ib))
    return ct_poly(n,verts,faces,mat,smooth=True)


def ct_fender(n,x,z,r,a0,a1,mat):
    verts,faces=[],[]
    for i in range(22):
        a=radians(a0+(a1-a0)*i/21)
        for y,rr in [(-.17,r-.035),(-.145,r+.018),(0,r+.038),(.145,r+.018),(.17,r-.035)]:
            verts.append((x+rr*cos(a),y,z+rr*sin(a)))
        if i:
            for j in range(4):
                k=i*5+j
                faces.append((k-5,k-4,k+1,k))
    return ct_poly(n,verts,faces,mat,smooth=True)


for tag,wx,wz,rr in [("后",-.83,.49,.49),("前",.91,.52,.52)]:
    ct_ring(tag+"轮胎",(wx,0,wz),rr-.091,.091,.145,rubber,56)
    for side in [-1,1]:
        yy=.073*side
        ct_ring(tag+"轮圈",(wx,yy,wz),rr-.145,.019,.016,metal,36)
        for i in range(8):
            a=2*pi*i/8+.11*side
            ct_rod(tag+"辐条",(wx+.065*cos(a+.74*side),side*.10,wz+.065*sin(a+.74*side)),
                   (wx+(rr-.146)*cos(a),yy,wz+(rr-.146)*sin(a)),.012,lightgray)
    ct_rod(tag+"轴毂",(wx,-.14,wz),(wx,.14,wz),.098,metal)
    ct_ring(tag+"制动盘",(wx,-.105,wz),.145,.038,.008,metal,28)
ct_fender("前挡泥板",.91,.52,.53,42,153,slate)
ct_fender("后挡泥板",-.83,.49,.50,53,165,slate)
for side in [-1,1]:
    yy=.145*side
    for a,b in [((-.83,yy,.49),(-.1,yy,.50)),((-.83,yy,.49),(-.37,yy,1.01)),
                ((-.37,yy,1.01),(.34,yy,1.17)),((.34,yy,1.17),(.04,yy,.44)),
                ((.04,yy,.44),(-.58,yy,.49)),((-.58,yy,.49),(-.37,yy,1.01))]:
        ct_rod("车架",a,b,.038,slate)
    ct_rod("前叉下段",(.91,yy,.52),(.64,yy,1.06),.041,lightgray)
    ct_rod("前叉上段",(.695,yy,.91),(.47,yy,1.32),.050,metal)
    ct_rod("后减震器",(-.70,yy,.53),(-.46,yy,.98),.048,metal)
ct_egg("油箱",(.065,0,1.135),(.37,.218,.205),slate)
ct_egg("油箱顶盖",(.16,0,1.315),(.065,.075,.019),metal)
ct_egg("双层坐垫",(-.46,0,1.028),(.352,.175,.088),rubber)
ct_egg("尾座",(-.72,0,1.05),(.19,.147,.080),rubber)
ct_egg("变速箱",(-.22,0,.66),(.25,.19,.19),metal)
ct_egg("发动机",(.07,0,.77),(.21,.175,.185),rubber)
for z in (.69,.746,.802,.858,.914):
    ct_box("缸体散热片",(.068,0,z),(.335,.36,.019),metal)
ct_rod("排气前段",(.19,-.14,.77),(.25,-.245,.43),.038,metal)
ct_rod("排气弯管",(.25,-.245,.43),(-.30,-.244,.38),.039,metal)
ct_rod("排气消音器",(-.30,-.244,.38),(-.98,-.237,.51),.081,slate)
ct_rod("排气口",(-.955,-.237,.506),(-.99,-.237,.512),.052,rubber)
ct_rod("大灯外壳",(.53,0,1.28),(.70,0,1.28),.135,slate)
ct_rod("大灯灯面",(.698,0,1.28),(.712,0,1.28),.112,ivory)
ct_box("尾灯",(-.99,0,.98),(.082,.18,.056),lightgray)
for side in (-1,1):
    h=side
    ct_rod("车把横管",(.46,0,1.33),(.41,.29*h,1.39),.023,metal)
    ct_rod("把手",(.41,.29*h,1.39),(.35,.402*h,1.38),.032,rubber)
    ct_rod("反光镜支柱",(.444,.25*h,1.395),(.54,.34*h,1.57),.011,metal)
    ct_egg("反光镜",(.546,.345*h,1.59),(.064,.032,.046),slate)
    ct_rod("脚踏",(-.18,.17*h,.55),(-.18,.31*h,.55),.031,metal)


def ct_limb(n,a,b,rx,ry,mat):
    a,b=Vector(a),Vector(b)
    o=ct_egg(n,tuple((a+b)/2),(rx,ry,(a-b).length*.56),mat)
    o.rotation_euler=(b-a).to_track_quat("Z","Y").to_euler()
    return o


ct_egg("车手腰胯",(-.415,0,1.19),(.20,.203,.145),rubber)
ct_limb("骑行夹克",(-.41,0,1.19),(-.18,0,1.78),.187,.24,slate)
ct_limb("夹克前襟",(-.265,-.14,1.30),(-.065,-.14,1.69),.023,.018,metal)
ct_limb("车手领口",(-.169,0,1.716),(-.126,0,1.857),.101,.117,rubber)
ct_egg("车手头盔",(-.096,0,1.99),(.178,.159,.197),ivory)
ct_egg("头盔面罩",(.012,0,1.985),(.102,.149,.095),rubber)
ct_egg("头盔下颌",(.013,0,1.89),(.093,.127,.052),lightgray)
for side in (-1,1):
    sh=(-.16,.195*side,1.704)
    el=(.015,.326*side,1.459)
    hand=(.374,.355*side,1.393)
    hip=(-.405,.138*side,1.186)
    knee=(.005,.242*side,.894)
    ankle=(-.235,.261*side,.616)
    ct_limb("车手上臂",sh,el,.087,.092,slate)
    ct_limb("车手前臂",el,hand,.062,.064,slate)
    ct_egg("车手手套",hand,(.066,.052,.051),rubber)
    ct_limb("车手大腿",hip,knee,.115,.100,rubber)
    ct_limb("车手小腿",knee,ankle,.082,.078,rubber)
    ct_egg("骑行靴",(-.162,.262*side,.588),(.135,.075,.071),rubber)


ct_set = make("K2_L4_宣传棚环境",None,poster)
ct_set.location=ct_off
ct_box("宣传棚地基",(0,0,-.19),(105,115,.33),lightgray,ct_set)
# 路面在远处向左弯折，使机位的远景消失点保持清楚。
road=[(3.5,-9,4.7),(0,0,3.35),(-3.2,6.5,3.1),(-9.8,15,2.7),
      (-17.8,26,2.65),(-26,42,2.4)]
tangent=Vector((-.47,.883,0)); transverse=Vector((.883,.47,0))
verts=[]; faces=[]
for i,(x,y,half) in enumerate(road):
    mid=Vector((x,y,-.008))
    for sign in (-1,1):
        verts.append(tuple(mid+sign*half*transverse))
    if i:
        faces.append((2*i-2,2*i-1,2*i+1,2*i))
ct_poly("宣传棚弯道",verts,faces,slate,ct_set)
for i,(x,y,half) in enumerate(road[1:]):
    if i:
        p=Vector((x,y,.00)); prev=Vector((*road[i][:2],.00))
        for side in (-1,1):
            a=prev+side*(road[i][2]-.19)*transverse
            b=p+side*(half-.19)*transverse
            ct_rod("远景路缘线",a,b,.037,lightgray,ct_set)


def ct_pine(x,y,h,tx):
    verts,faces=[],[]
    for tier,(bottom,top,rad) in enumerate([(.18,.79,.225),(.41,.95,.170),(.65,1,.102)]):
        k=len(verts)
        for j in range(9):
            a=2*pi*j/9+tx
            vary=1+.085*sin(7*j+tx)
            verts.append((x+h*rad*vary*cos(a),y+h*rad*vary*sin(a),bottom*h))
        verts.append((x,y,top*h))
        faces += [(k+j,k+(j+1)%9,k+9) for j in range(9)]
    ct_poly("宣传棚远景针叶树",verts,faces,slate,ct_set)
    ct_rod("树干",(x,y,0),(x,y,h*.46),h*.036,rubber,ct_set)


for side in (-1,1):
    for i in range(8):
        dist=8+i*3.3
        p=dist*tangent+side*(4.4+1.3*sin(i*2.12+.3*side))*transverse
        ct_pine(p.x,p.y,2.7+.82*(sin(i*2.7+side)+1),i*.83)
polepoints=[]
for i in range(4):
    p=(8+i*8.5)*tangent-4.4*transverse
    h=4.15
    cp=Vector((p.x,p.y,h))
    ct_rod("宣传棚电线杆",(p.x,p.y,0),cp,.052,rubber,ct_set)
    ct_rod("电线杆横担",cp-.51*transverse,cp+.51*transverse,.035,rubber,ct_set)
    polepoints.append(cp+.41*transverse)
for a,b in zip(polepoints,polepoints[1:]):
    line("远景电线",[a,(a+b)/2-Vector((0,0,.4)),b],.014,rubber,poster,ct_set)


def ct_area(n,xyz,power,size):
    dat=bpy.data.lights.new(n,"AREA")
    dat.energy=power
    dat.shape="DISK"
    dat.size=size
    obj=make(n,dat,poster)
    obj.location=ct_world(*xyz)
    obj.rotation_euler=(Vector(cta_target)-obj.location).to_track_quat("-Z","Y").to_euler()
ct_area("宣传棚主光",(1.3,-2.65,5.0),270,4.0)
ct_area("宣传棚轮廓光",(-2.1,2.15,3.6),300,2.9)

# 固定横向传感器，画幅纵横比取自实际渲染；所有版面尺寸均以真实投影平面表示。
ct_depth=1.55
ct_pw=ct_depth*ctacam.data.sensor_width/ctacam.data.lens
ct_ph=ct_pw*(s.render.resolution_y*s.render.pixel_aspect_y)/(s.render.resolution_x*s.render.pixel_aspect_x)
ct_fontpath=Path(r"C:\Windows\Fonts\msyhbd.ttc")
if not ct_fontpath.is_file():
    ct_fontpath=Path(r"C:\Windows\Fonts\msyh.ttc")
ct_fontdata=bpy.data.fonts.load(str(ct_fontpath),check_existing=True)
if hasattr(ct_fontdata,"pack") and not ct_fontdata.packed_file:
    ct_fontdata.pack()


def ct_ui_group(n,u,v,d):
    root=make(n,None,poster,ctacam)
    root.location=((u-.5)*ct_pw,(v-.5)*ct_ph,-d)
    return root


def ct_glyphs(n,chars,width,height,ma,parent,offset=(0,0,0)):
    curve=bpy.data.curves.new(n,"FONT")
    curve.body=chars
    curve.font=ct_fontdata
    curve.align_x="CENTER"
    curve.align_y="CENTER"
    curve.extrude=.0001
    curve.materials.append(ma)
    obj=make(n,curve,poster,parent)
    s.view_layers[0].update()
    deps=bpy.context.evaluated_depsgraph_get()
    ev=obj.evaluated_get(deps)
    corners=[Vector(p) for p in ev.bound_box]
    lo=Vector((min(p.x for p in corners),min(p.y for p in corners)))
    hi=Vector((max(p.x for p in corners),max(p.y for p in corners)))
    k=min(width/max(.001,hi.x-lo.x),height/max(.001,hi.y-lo.y))
    obj.scale=(k,k,k)
    center=(lo+hi)/2
    obj.location=(offset[0]-center.x*k,offset[1]-center.y*k,offset[2])
    # 直接内嵌字形网格，工作副本的标牌在没有系统字体的机器上也可读。
    glyphmesh=bpy.data.meshes.new_from_object(ev,depsgraph=deps)
    baked=make(n+"字形",glyphmesh,poster,parent)
    baked.location=obj.location
    baked.scale=obj.scale
    bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.curves.remove(curve)
    return baked


def ct_plate(n,width,height,r,material,parent):
    verts=[]
    for xy,angle in [((width/2-r,height/2-r),0),((-width/2+r,height/2-r),90),
                     ((-width/2+r,-height/2+r),180),((width/2-r,-height/2+r),270)]:
        for i in range(6):
            a=radians(angle+90*i/5)
            verts.append((xy[0]+r*cos(a),xy[1]+r*sin(a),0))
    return ct_poly(n,verts,[tuple(range(len(verts)))],material,parent)


ct_logoroot=ct_ui_group("K2_L4_双行游戏标志锚点",.50,.873,ct_depth)
cta_logo=[ct_logoroot.name]
ct_plate("双行标志底板",.36*ct_pw,.147*ct_ph,.012*ct_pw,rubber,ct_logoroot)
for st,y in [("游戏",.032),("标志",-.032)]:
    glyph=ct_glyphs("双行标志"+st,st,.29*ct_pw,.048*ct_ph,chalk,ct_logoroot,(0,y*ct_ph,.002))
    cta_logo.append(glyph.name)
# 版位从首个可见帧开始显现，两个标志行在完整可辨时刻达到全尺寸。
for sec,k in [(26,0),(1490/30,0),(49.7,.06),(1507/30,.87),(1510/30,1),(50.8,1)]:
    scale(ct_logoroot,sec,(k,k,k))
cta_badges=[]
for index,(u,title) in enumerate([(.329,"商店一"),(.671,"商店二")]):
    parent=ct_ui_group("K2_L4_"+title+"徽标锚点",u,.083,ct_depth)
    cta_badges.append(parent.name)
    ct_plate(title+"徽标底板",.295*ct_pw,.062*ct_ph,.011*ct_pw,rubber,parent)
    ct_glyphs(title+"牌面",title,.185*ct_pw,.028*ct_ph,chalk,parent,(.020*ct_pw,0,.002))
    if index==0:
        ct_poly("商店一图标",[(-.116*ct_pw,-.012*ct_ph,.002),(-.116*ct_pw,.012*ct_ph,.002),(-.094*ct_pw,0,.002)],[(0,1,2)],ivory,parent)
    else:
        ct_box("商店二图标",(-.105*ct_pw,0,.002),(.020*ct_pw,.018*ct_ph,.002),ivory,parent)
    for sec,k in [(26,0),(1511/30,0),(50.4,.08),(1516/30,1),(50.8,1)]:
        scale(parent,sec,(k,k,k))

if not ct_fontdata.users:
    bpy.data.fonts.remove(ct_fontdata)
print("宣传棚建成",ctacam.name,bikeroot.name,cta_logo,cta_badges)
