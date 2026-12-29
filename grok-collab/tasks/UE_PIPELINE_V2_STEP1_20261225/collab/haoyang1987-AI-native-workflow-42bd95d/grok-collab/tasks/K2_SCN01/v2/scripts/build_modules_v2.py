# -*- coding: utf-8 -*-
"""K2_SCN01 v2 soft-poly 夸张比例模块库。"""
import bpy, json, math, os

W = r"C:\Users\Administrator\k2_scn01\v2"
OUT = os.path.join(W, "K2_SCN01_modules_v2.blend")
CHECK = os.path.join(W, "module_checklist_v2.json")
NAMES = [
    "WALL_STR_2M","WALL_STR_1M","WALL_CORNER_OUT","WALL_CORNER_IN","WALL_T_JUNC","WALL_DOOR_2M","WALL_WIN_2M","WALL_BREACH_3M","WALL_BREACH_DEBRIS",
    "FLOOR_TILE_1M_A","FLOOR_TILE_1M_B","FLOOR_TILE_1M_BR","FLOOR_SIDEWALK_2M","FLOOR_ASPHALT_2M",
    "DOOR_DOUBLE","DOOR_SINGLE","SIGN_ASH","BREACH_FRAME","WINDOW_SASH",
    "DESK_WORK","CHAIR_OFFICE","CABINET_FILE","DESK_EXEC","SOFA_3S","TABLE_COFFEE","RUG_RECT","SHELF_TALL","SAFE_OPEN","MONITOR_DESK","PLANT_POT_M","PLANT_POT_S","BOX_STACK","PROP_CLUTTER","WATER_COOLER","DUMPSTER",
    "CURB_2M","CROSSWALK_STRIP","CONTAINER_20FT","CAR_SEDAN","FENCE_WOOD_2M","LAMP_STREET","TREE_BLOB_M","BUSH_S"
]
GRAY = {"G1":0.82,"G2":0.68,"G3":0.54,"G4":0.43,"G5":0.34,"G6":0.25,"G7":0.16,"G8":0.58,"G9":0.40,"G-BRK":0.30}
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene; scene.unit_settings.system='METRIC'; scene.unit_settings.length_unit='METERS'

def mat(code):
    m=bpy.data.materials.get('MAT_'+code) or bpy.data.materials.new('MAT_'+code); m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF'); v=GRAY[code]; bs.inputs['Base Color'].default_value=(v,v,v,1); bs.inputs['Roughness'].default_value=.5
    return m
MATS={k:mat(k) for k in GRAY}

class B:
    def __init__(self): self.v=[]; self.f=[]; self.mi=[]
    def box(self,cx,cy,cz,sx,sy,sz,mi=0):
        x0,x1=cx-sx/2,cx+sx/2; y0,y1=cy-sy/2,cy+sy/2; z0,z1=cz-sz/2,cz+sz/2; b=len(self.v)
        self.v += [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
        self.f += [[b+i for i in q] for q in ((0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(4,0,3,7))]; self.mi += [mi]*6
    def cyl(self,cx,cy,z0,z1,r,sides=12,mi=0):
        b=len(self.v)
        for z in (z0,z1):
            for i in range(sides):
                a=2*math.pi*i/sides; self.v.append((cx+r*math.cos(a),cy+r*math.sin(a),z))
        self.f.append([b+i for i in range(sides-1,-1,-1)]); self.mi.append(mi); self.f.append([b+sides+i for i in range(sides)]); self.mi.append(mi)
        for i in range(sides):
            j=(i+1)%sides; self.f.append([b+i,b+j,b+sides+j,b+sides+i]); self.mi.append(mi)
    def ellipsoid(self,cx,cy,cz,rx,ry,rz,rings=6,sides=12,mi=0):
        b=len(self.v); self.v.append((cx,cy,cz+rz))
        for ir in range(1,rings):
            p=math.pi*ir/rings
            for i in range(sides):
                a=2*math.pi*i/sides; self.v.append((cx+rx*math.sin(p)*math.cos(a),cy+ry*math.sin(p)*math.sin(a),cz+rz*math.cos(p)))
        south=len(self.v); self.v.append((cx,cy,cz-rz))
        for i in range(sides):
            j=(i+1)%sides; self.f.append([b,b+1+j,b+1+i]); self.mi.append(mi)
        for ir in range(rings-2):
            a0=b+1+ir*sides; a1=a0+sides
            for i in range(sides):
                j=(i+1)%sides; self.f.append([a0+i,a0+j,a1+j,a1+i]); self.mi.append(mi)
        a0=b+1+(rings-2)*sides
        for i in range(sides):
            j=(i+1)%sides; self.f.append([a0+i,a0+j,south]); self.mi.append(mi)

def make(name,b,codes,bevel=.08):
    me=bpy.data.meshes.new(name+'_MESH'); me.from_pydata(b.v,[],b.f); me.update(); ob=bpy.data.objects.new(name,me)
    # 先挂到当前场景，确保 Blender 的 modifier apply 有有效 ViewLayer 对象
    scene.collection.objects.link(ob)
    for c in codes: me.materials.append(MATS[c])
    for p,idx in zip(me.polygons,b.mi): p.material_index=idx
    if bevel>0:
        md=ob.modifiers.new('SOFT_POLY_BEVEL','BEVEL'); md.width=bevel; md.segments=3; md.limit_method='ANGLE'; md.angle_limit=.35
        bpy.context.view_layer.objects.active=ob; ob.select_set(True)
        try: bpy.ops.object.modifier_apply(modifier=md.name)
        except Exception: pass
        ob.select_set(False)
    ob['soft_poly']=True; ob['gray_materials']=','.join(codes); ob['bevel_m']=bevel
    return ob

def build(name):
    b=B(); codes=[]; bevel=.08
    def use(*cs):
        nonlocal codes; codes=list(dict.fromkeys(cs))
    if name=='WALL_STR_2M': use('G1'); b.box(1,.25,1.2,2,.5,2.4); bevel=.09
    elif name=='WALL_STR_1M': use('G1'); b.box(.5,.25,1.2,1,.5,2.4); bevel=.09
    elif name in ('WALL_CORNER_OUT','WALL_CORNER_IN'):
        use('G1' if name.endswith('OUT') else 'G2'); b.box(.25,.25,1.2,.5,.5,2.4); b.box(.75,.25,1.2,.5,.5,2.4); b.box(.25,.75,1.2,.5,.5,2.4); bevel=.09
    elif name=='WALL_T_JUNC': use('G2'); b.box(1,.25,1.2,2,.5,2.4); b.box(1,.75,1.2,.5,1,2.4); bevel=.09
    elif name=='WALL_DOOR_2M': use('G1'); b.box(.25,.25,1.1,.5,.5,2.2); b.box(1.75,.25,1.1,.5,.5,2.2); b.box(1,.25,2.3,1.5,.5,.2); bevel=.09
    elif name=='WALL_WIN_2M': use('G1'); b.box(.225,.25,1.2,.45,.5,2.4); b.box(1.775,.25,1.2,.45,.5,2.4); b.box(1,.25,.30,1.55,.5,.60); b.box(1,.25,2.15,1.55,.5,.50); bevel=.09
    elif name=='WALL_BREACH_3M': use('G-BRK'); b.box(.25,.25,1.2,.5,.5,2.4); b.box(2.75,.25,1.2,.5,.5,2.4); b.box(1.5,.25,2.25,2.0,.5,.45); b.ellipsoid(1.0,.25,2.15,.45,.3,.24,5,10,0); b.ellipsoid(2.05,.25,2.08,.4,.28,.22,5,10,0); bevel=.07
    elif name=='WALL_BREACH_DEBRIS':
        use('G-BRK'); bevel=.06
        for x,y,z,sx,sy,sz in [(0,0,.16,.50,.36,.32),(.58,.06,.18,.42,.32,.35),(1.08,-.02,.12,.34,.28,.24),(1.52,.09,.17,.48,.34,.32),(.36,.42,.13,.38,.30,.26),(1.05,.40,.16,.40,.30,.30),(1.72,.34,.12,.34,.26,.24)]: b.ellipsoid(x,y,z,sx/2,sy/2,sz/2,5,10,0)
    elif name in ('FLOOR_TILE_1M_A','FLOOR_TILE_1M_B','FLOOR_TILE_1M_BR'):
        use({'FLOOR_TILE_1M_A':'G3','FLOOR_TILE_1M_B':'G4','FLOOR_TILE_1M_BR':'G3'}[name]); b.box(0,0,.04,1.04,1.04,.08); bevel=.025
    elif name=='FLOOR_SIDEWALK_2M': use('G8'); b.box(0,0,.06,2.05,2.05,.12); bevel=.04
    elif name=='FLOOR_ASPHALT_2M': use('G8'); b.box(0,0,.06,2.05,2.05,.12); bevel=.04
    elif name=='DOOR_DOUBLE': use('G5'); b.box(-1.42,0,1.18,.32,.32,2.36); b.box(1.42,0,1.18,.32,.32,2.36); b.box(0,0,2.36,3.16,.32,.32); b.box(-.68,0,1.08,1.34,.12,2.16); b.box(.68,0,1.08,1.34,.12,2.16); bevel=.10
    elif name=='DOOR_SINGLE': use('G5'); b.box(-.56,0,1.15,.22,.26,2.30); b.box(.56,0,1.15,.22,.26,2.30); b.box(0,0,2.30,1.34,.26,.22); b.box(0,0,1.08,1.08,.12,2.16); bevel=.09
    elif name=='SIGN_ASH': use('G6'); b.box(0,0,.30,2.55,.22,.60); bevel=.08
    elif name=='BREACH_FRAME': use('G-BRK'); b.box(-1.42,0,1.15,.48,.46,2.30); b.box(1.42,0,1.15,.48,.46,2.30); b.box(0,0,2.15,2.75,.46,.46); bevel=.11
    elif name=='WINDOW_SASH': use('G5'); b.box(-.70,0,.62,.22,.22,1.24); b.box(.70,0,.62,.22,.22,1.24); b.box(0,0,1.22,1.58,.22,.22); b.box(0,0,.02,1.58,.22,.22); b.box(0,0,.62,.12,.12,1.05); bevel=.08
    elif name=='DESK_WORK': use('G6'); b.box(0,0,.76,1.72,.88,.18); [b.box(x,y,.36,.18,.18,.72) for x in (-.72,.72) for y in (-.32,.32)]; bevel=.10
    elif name=='CHAIR_OFFICE': use('G6'); b.box(0,0,.58,.70,.68,.18); b.box(0,.28,.92,.70,.18,.68); b.cyl(0,0,.05,.48,.16,12); b.ellipsoid(0,0,.05,.28,.28,.08,5,10,0); bevel=.08
    elif name=='CABINET_FILE': use('G6'); b.box(0,0,.70,.62,1.28,1.40); [b.box(0,-.66,z,.44,.05,.28) for z in (.28,.62,.96,1.30)]; bevel=.10
    elif name=='DESK_EXEC': use('G6'); b.box(0,0,.78,2.32,1.08,.20); b.box(-.94,0,.39,.20,.88,.78); b.box(.94,0,.39,.20,.88,.78); bevel=.11
    elif name=='SOFA_3S': use('G6'); b.box(0,0,.42,2.52,1.00,.42); b.box(0,.31,.78,2.52,.22,.70); b.box(-1.15,0,.78,.24,1.00,.70); b.box(1.15,0,.78,.24,1.00,.70); bevel=.14
    elif name=='TABLE_COFFEE': use('G6'); b.box(0,0,.42,1.08,.68,.16); [b.box(x,y,.20,.12,.12,.40) for x in (-.46,.46) for y in (-.24,.24)]; bevel=.09
    elif name=='RUG_RECT': use('G7'); b.box(0,0,.025,2.05,1.46,.05); bevel=.035
    elif name=='SHELF_TALL': use('G6'); b.box(0,0,.96,.62,2.08,1.92); [b.box(0,-1.06,z,.48,.06,.10) for z in (.32,.70,1.08,1.46,1.82)]; bevel=.10
    elif name=='SAFE_OPEN': use('G6'); b.box(-.38,0,.64,.24,.96,1.28); b.box(.38,0,.64,.24,.96,1.28); b.box(0,.38,.64,.52,.24,1.28); b.box(0,0,.12,.96,.96,.24); b.box(0,0,1.16,.96,.96,.24); bevel=.09
    elif name=='MONITOR_DESK': use('G7'); b.box(0,.04,.34,.56,.24,.40); b.box(0,-.06,.08,.16,.12,.16); bevel=.06
    elif name=='PLANT_POT_M': use('G6','G9'); b.cyl(0,0,0,.38,.29,12,0); b.cyl(0,0,.34,.62,.10,10,0); b.ellipsoid(0,0,.86,.38,.32,.34,6,12,1); b.ellipsoid(.30,.02,.84,.28,.24,.26,5,10,1); bevel=.06
    elif name=='PLANT_POT_S': use('G6','G9'); b.cyl(0,0,0,.24,.23,12,0); b.ellipsoid(0,0,.50,.28,.25,.26,5,10,1); bevel=.05
    elif name=='BOX_STACK': use('G7'); b.box(-.24,-.12,.24,.52,.50,.48); b.box(.24,.12,.36,.52,.50,.72); b.box(0,0,.72,.42,.42,.34); bevel=.07
    elif name=='PROP_CLUTTER': use('G7'); b.ellipsoid(-.14,-.10,.12,.15,.12,.10,5,10,0); b.cyl(.14,.08,0,.24,.12,10,0); b.box(0,.18,.12,.20,.14,.20); bevel=.05
    elif name=='WATER_COOLER': use('G6'); b.cyl(0,0,0,.18,.24,12); b.cyl(0,0,.18,.94,.19,12); b.ellipsoid(0,0,1.10,.24,.24,.18,5,10,0); bevel=.06
    elif name=='DUMPSTER': use('G6'); b.box(0,0,.54,1.28,.86,1.08); b.box(0,.02,1.12,1.34,.92,.12); bevel=.10
    elif name=='CURB_2M': use('G8'); b.box(1,0,.10,2.06,.24,.20); bevel=.05
    elif name=='CROSSWALK_STRIP': use('G8'); b.box(0,0,.015,3.05,.44,.03); bevel=.015
    elif name=='CONTAINER_20FT': use('G6'); b.box(0,0,1.16,2.12,4.62,2.32); b.box(-.98,0,1.16,.08,4.52,2.12); b.box(.98,0,1.16,.08,4.52,2.12); bevel=.12
    elif name=='CAR_SEDAN': use('G6'); b.box(0,0,.58,4.28,1.92,.78); b.ellipsoid(0,0,1.04,1.20,.78,.34,6,12,0); [b.cyl(x,y,.16,.48,.34,12) for x in (-1.48,1.48) for y in (-.96,.96)]; bevel=.12
    elif name=='FENCE_WOOD_2M': use('G6'); b.box(0,0,.52,2.06,.16,.16); b.box(0,0,.90,2.06,.16,.16); [b.box(x,0,.54,.16,.18,1.08) for x in (-.92,0,.92)]; bevel=.06
    elif name=='LAMP_STREET': use('G6'); b.cyl(0,0,0,.28,.18,12); b.cyl(0,0,.28,3.35,.11,12); b.box(0,0,3.48,.52,.30,.16); b.ellipsoid(0,0,3.40,.24,.16,.14,5,10,0); bevel=.06
    elif name=='TREE_BLOB_M': use('G6','G9'); b.cyl(0,0,0,.90,.22,10,0); b.ellipsoid(0,0,1.62,1.02,.92,.86,6,12,1); b.ellipsoid(.52,.06,1.58,.60,.52,.56,5,10,1); b.ellipsoid(-.48,.08,1.52,.58,.50,.52,5,10,1); bevel=.06
    elif name=='BUSH_S': use('G9'); b.ellipsoid(0,0,.38,.48,.46,.38,6,12,0); bevel=.05
    else: raise ValueError(name)
    return make(name,b,codes,bevel)

modules=bpy.data.collections.new('MODULES'); scene.collection.children.link(modules)
objs=[]
for i,name in enumerate(NAMES):
    ob=build(name); ob.location=((i%6)*5,(i//6)*5,0); modules.objects.link(ob); objs.append(ob)
actual=sorted([o.name for o in modules.objects if o.type=='MESH'])
if actual != sorted(NAMES): raise RuntimeError('模块名集合错误: '+str(actual))
remarks={
    'WALL_STR_2M':'墙厚 0.50m，约 v1 1.67x；连续墙体加厚并倒角', 'WALL_STR_1M':'墙厚 0.50m，约 v1 1.67x',
    'WALL_DOOR_2M':'门洞净宽约 1.50m、净高 2.20m，框体加厚', 'WALL_WIN_2M':'窗洞约 1.55x1.35m，窗台/过梁加厚',
    'WALL_BREACH_3M':'破墙洞缘圆钝，碎块改为大体块', 'WALL_BREACH_DEBRIS':'7 个圆润大碎块',
    'DOOR_DOUBLE':'框厚 0.32m、门扇厚 0.12m，较 v1 明显加粗', 'WINDOW_SASH':'窗框厚 0.22m，洞口视觉放大',
    'DESK_WORK':'桌板/桌腿约 1.5x，少细长件', 'CHAIR_OFFICE':'座垫/靠背/底座块面加粗', 'SOFA_3S':'扶手、靠背和坐垫圆角块面',
    'TREE_BLOB_M':'树冠为圆润多球 blob，树干加粗变短', 'BUSH_S':'球状灌木，半径约 1.2x', 'CAR_SEDAN':'车身圆角块面、轮胎加厚', 'LAMP_STREET':'杆径约 1.6x，灯头改为厚块'
}
check={}
for ob in sorted(objs,key=lambda x:x.name):
    dims=[round(float(v),4) for v in ob.dimensions]
    check[ob.name]={'name':ob.name,'verts':len(ob.data.vertices),'dims':dims,'ok':bool(len(ob.data.vertices)>0 and all(v>0 for v in dims)),'remark':remarks.get(ob.name,'soft-poly 圆角/块面强化')}
with open(CHECK,'w',encoding='utf-8') as f: json.dump({'module_count':len(objs),'modules':check},f,ensure_ascii=False,indent=2)
scene['module_count']=43; scene['gray_only']=True; scene['soft_poly_ratio']='墙厚1.5-1.8x；门窗洞口1.15-1.25x；家具腿框1.4-2.0x'
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('模块构建完成：数量=43，路径='+OUT)
print('模块清单已写入：'+CHECK)

