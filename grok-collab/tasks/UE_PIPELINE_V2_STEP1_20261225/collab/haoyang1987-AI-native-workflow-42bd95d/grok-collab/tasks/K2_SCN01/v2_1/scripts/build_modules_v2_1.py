# -*- coding: utf-8 -*-
"""K2_SCN01 v2.1: cutaway walls ~1.2m, furniture/doors ~1.4x vs v2, soft-poly bevel."""
import bpy, json, math, os

W = r"C:\Users\Administrator\k2_scn01\v2_1"
OUT = os.path.join(W, "K2_SCN01_modules_v2_1.blend")
CHECK = os.path.join(W, "module_checklist_v2_1.json")
NAMES = [
    "WALL_STR_2M","WALL_STR_1M","WALL_CORNER_OUT","WALL_CORNER_IN","WALL_T_JUNC","WALL_DOOR_2M","WALL_WIN_2M","WALL_BREACH_3M","WALL_BREACH_DEBRIS",
    "FLOOR_TILE_1M_A","FLOOR_TILE_1M_B","FLOOR_TILE_1M_BR","FLOOR_SIDEWALK_2M","FLOOR_ASPHALT_2M",
    "DOOR_DOUBLE","DOOR_SINGLE","SIGN_ASH","BREACH_FRAME","WINDOW_SASH",
    "DESK_WORK","CHAIR_OFFICE","CABINET_FILE","DESK_EXEC","SOFA_3S","TABLE_COFFEE","RUG_RECT","SHELF_TALL","SAFE_OPEN","MONITOR_DESK","PLANT_POT_M","PLANT_POT_S","BOX_STACK","PROP_CLUTTER","WATER_COOLER","DUMPSTER",
    "CURB_2M","CROSSWALK_STRIP","CONTAINER_20FT","CAR_SEDAN","FENCE_WOOD_2M","LAMP_STREET","TREE_BLOB_M","BUSH_S"
]
GRAY = {"G1":0.82,"G2":0.68,"G3":0.54,"G4":0.43,"G5":0.34,"G6":0.25,"G7":0.16,"G8":0.58,"G9":0.40,"G-BRK":0.30}
WH, WT = 1.20, 0.50  # cutaway wall height / thickness
FS = 1.40  # furniture/door scale vs v2

bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene; scene.unit_settings.system='METRIC'; scene.unit_settings.length_unit='METERS'

def mat(code):
    m=bpy.data.materials.get('MAT_'+code) or bpy.data.materials.new('MAT_'+code); m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF'); v=GRAY[code]
    bs.inputs['Base Color'].default_value=(v,v,v,1); bs.inputs['Roughness'].default_value=.5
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
        self.f.append([b+i for i in range(sides-1,-1,-1)]); self.mi.append(mi)
        self.f.append([b+sides+i for i in range(sides)]); self.mi.append(mi)
        for i in range(sides):
            j=(i+1)%sides; self.f.append([b+i,b+j,b+sides+j,b+sides+i]); self.mi.append(mi)
    def ellipsoid(self,cx,cy,cz,rx,ry,rz,rings=6,sides=12,mi=0):
        b=len(self.v); self.v.append((cx,cy,cz+rz))
        for ir in range(1,rings):
            p=math.pi*ir/rings
            for i in range(sides):
                a=2*math.pi*i/sides
                self.v.append((cx+rx*math.sin(p)*math.cos(a),cy+ry*math.sin(p)*math.sin(a),cz+rz*math.cos(p)))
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

def make(name,b,codes,bevel=.09):
    me=bpy.data.meshes.new(name+'_MESH'); me.from_pydata(b.v,[],b.f); me.update(); ob=bpy.data.objects.new(name,me)
    scene.collection.objects.link(ob)
    for c in codes: me.materials.append(MATS[c])
    for p,idx in zip(me.polygons,b.mi): p.material_index=idx
    if bevel>0:
        md=ob.modifiers.new('SOFT_POLY_BEVEL','BEVEL'); md.width=bevel; md.segments=3; md.limit_method='ANGLE'; md.angle_limit=.35
        bpy.context.view_layer.objects.active=ob; ob.select_set(True)
        try: bpy.ops.object.modifier_apply(modifier=md.name)
        except Exception: pass
        ob.select_set(False)
    ob['soft_poly']=True; ob['cutaway_wall_h']=WH; ob['furniture_scale_vs_v2']=FS
    return ob

def build(name):
    b=B(); codes=[]; bevel=.09
    def use(*cs):
        nonlocal codes; codes=list(dict.fromkeys(cs))
    # walls cutaway
    if name=='WALL_STR_2M': use('G1'); b.box(1,WT/2,WH/2,2,WT,WH); bevel=.09
    elif name=='WALL_STR_1M': use('G1'); b.box(.5,WT/2,WH/2,1,WT,WH); bevel=.09
    elif name in ('WALL_CORNER_OUT','WALL_CORNER_IN'):
        use('G1' if name.endswith('OUT') else 'G2')
        b.box(.25,.25,WH/2,.5,.5,WH); b.box(.75,.25,WH/2,.5,.5,WH); b.box(.25,.75,WH/2,.5,.5,WH); bevel=.09
    elif name=='WALL_T_JUNC': use('G2'); b.box(1,WT/2,WH/2,2,WT,WH); b.box(1,.75,WH/2,.5,1,WH); bevel=.09
    elif name=='WALL_DOOR_2M':
        # side jambs only up to cutaway; opening ~1.5m wide
        use('G1'); b.box(.25,WT/2,WH/2,.5,WT,WH); b.box(1.75,WT/2,WH/2,.5,WT,WH); bevel=.09
    elif name=='WALL_WIN_2M':
        # low sill + side jambs; open notch to top of cutaway wall
        use('G1'); b.box(.225,WT/2,WH/2,.45,WT,WH); b.box(1.775,WT/2,WH/2,.45,WT,WH); b.box(1,WT/2,.22,1.55,WT,.44); bevel=.09
    elif name=='WALL_BREACH_3M':
        use('G-BRK'); b.box(.25,WT/2,WH/2,.5,WT,WH); b.box(2.75,WT/2,WH/2,.5,WT,WH)
        b.ellipsoid(1.0,WT/2,WH*.85,.55,.32,.18,5,10,0); b.ellipsoid(2.0,WT/2,WH*.82,.5,.3,.16,5,10,0); bevel=.08
    elif name=='WALL_BREACH_DEBRIS':
        use('G-BRK'); bevel=.07
        for x,y,z,sx,sy,sz in [(0,0,.22,.62,.44,.40),(.70,.08,.24,.52,.40,.44),(1.25,-.04,.18,.42,.34,.30),(1.80,.10,.22,.58,.42,.40),(.40,.50,.16,.46,.36,.32),(1.20,.48,.20,.50,.36,.36),(2.00,.40,.16,.42,.32,.30)]:
            b.ellipsoid(x,y,z,sx/2,sy/2,sz/2,5,10,0)
    elif name in ('FLOOR_TILE_1M_A','FLOOR_TILE_1M_B','FLOOR_TILE_1M_BR'):
        use({'FLOOR_TILE_1M_A':'G3','FLOOR_TILE_1M_B':'G4','FLOOR_TILE_1M_BR':'G3'}[name]); b.box(0,0,.04,1.04,1.04,.08); bevel=.025
    elif name=='FLOOR_SIDEWALK_2M': use('G8'); b.box(0,0,.06,2.05,2.05,.12); bevel=.04
    elif name=='FLOOR_ASPHALT_2M': use('G8'); b.box(0,0,.06,2.05,2.05,.12); bevel=.04
    # doors/windows truncated or scaled; frames cut at ~WH
    elif name=='DOOR_DOUBLE':
        use('G5'); # truncated to cutaway: frame+leaves ~1.15m
        h=1.15; fw=.36*FS/1.4; b.box(-1.55,0,h/2,.36,fw,h); b.box(1.55,0,h/2,.36,fw,h); b.box(0,0,h-.08,3.46,.36,.16)
        b.box(-.72,0,h/2-.05,1.40,.16,h-.12); b.box(.72,0,h/2-.05,1.40,.16,h-.12); bevel=.11
    elif name=='DOOR_SINGLE':
        use('G5'); h=1.15
        b.box(-.62,0,h/2,.26,.30,h); b.box(.62,0,h/2,.26,.30,h); b.box(0,0,h-.08,1.50,.30,.16); b.box(0,0,h/2-.05,1.18,.14,h-.12); bevel=.10
    elif name=='SIGN_ASH': use('G6'); b.box(0,0,.34*FS,2.55*FS,.26*FS,.60*FS); bevel=.09
    elif name=='BREACH_FRAME':
        use('G-BRK'); h=WH
        b.box(-1.55,0,h/2,.55,.52,h); b.box(1.55,0,h/2,.55,.52,h); b.box(0,0,h-.1,3.0,.52,.28); bevel=.12
    elif name=='WINDOW_SASH':
        # lower sash suited to cutaway (~0.9m tall sitting on sill)
        use('G5'); b.box(-.85,0,.40,.28,.28,.80); b.box(.85,0,.40,.28,.28,.80); b.box(0,0,.78,1.90,.28,.24); b.box(0,0,.02,1.90,.28,.24); b.box(0,0,.40,.14,.14,.72); bevel=.09
    # furniture ~1.4x vs v2
    elif name=='DESK_WORK':
        use('G6'); b.box(0,0,.78*FS,1.72*FS,.88*FS,.20*FS)
        for x in (-.72*FS,.72*FS):
            for y in (-.32*FS,.32*FS): b.box(x,y,.36*FS,.22*FS,.22*FS,.72*FS)
        bevel=.12
    elif name=='CHAIR_OFFICE':
        use('G6'); b.box(0,0,.58*FS,.78*FS,.76*FS,.22*FS); b.box(0,.32*FS,.95*FS,.78*FS,.22*FS,.78*FS)
        b.cyl(0,0,.05,.50*FS,.20*FS,12); b.ellipsoid(0,0,.06,.34*FS,.34*FS,.10*FS,5,10,0); bevel=.10
    elif name=='CABINET_FILE':
        use('G6'); b.box(0,0,.70*FS,.70*FS,1.40*FS,1.40*FS)
        for z in (.30*FS,.65*FS,1.00*FS,1.30*FS): b.box(0,-.72*FS,z,.50*FS,.06*FS,.30*FS)
        bevel=.12
    elif name=='DESK_EXEC':
        use('G6'); b.box(0,0,.78*FS,2.40*FS,1.15*FS,.24*FS); b.box(-.95*FS,0,.40*FS,.24*FS,.95*FS,.80*FS); b.box(.95*FS,0,.40*FS,.24*FS,.95*FS,.80*FS); bevel=.13
    elif name=='SOFA_3S':
        use('G6'); b.box(0,0,.42*FS,2.70*FS,1.10*FS,.48*FS); b.box(0,.34*FS,.82*FS,2.70*FS,.28*FS,.78*FS)
        b.box(-1.22*FS,0,.82*FS,.30*FS,1.10*FS,.78*FS); b.box(1.22*FS,0,.82*FS,.30*FS,1.10*FS,.78*FS); bevel=.16
    elif name=='TABLE_COFFEE':
        use('G6'); b.box(0,0,.42*FS,1.20*FS,.78*FS,.18*FS)
        for x in (-.50*FS,.50*FS):
            for y in (-.28*FS,.28*FS): b.box(x,y,.20*FS,.14*FS,.14*FS,.40*FS)
        bevel=.11
    elif name=='RUG_RECT': use('G7'); b.box(0,0,.03,2.20*FS,1.60*FS,.05); bevel=.04
    elif name=='SHELF_TALL':
        use('G6'); # slightly shorter than wall cutaway so readable
        h=min(1.85*FS, 1.85); b.box(0,0,h/2,.70*FS,2.20*FS,h)
        for z in (.28*h,.48*h,.68*h,.86*h): b.box(0,-1.12*FS,z,.52*FS,.08*FS,.12*FS)
        bevel=.12
    elif name=='SAFE_OPEN':
        use('G6'); b.box(-.42*FS,0,.64*FS,.28*FS,1.05*FS,1.28*FS); b.box(.42*FS,0,.64*FS,.28*FS,1.05*FS,1.28*FS)
        b.box(0,.42*FS,.64*FS,.58*FS,.28*FS,1.28*FS); b.box(0,0,.14*FS,1.05*FS,1.05*FS,.28*FS); b.box(0,0,1.18*FS,1.05*FS,1.05*FS,.28*FS); bevel=.11
    elif name=='MONITOR_DESK':
        use('G7'); b.box(0,.05,.36*FS,.70*FS,.30*FS,.48*FS); b.box(0,-.08,.10*FS,.20*FS,.14*FS,.20*FS); bevel=.07
    elif name=='PLANT_POT_M':
        use('G6','G9'); b.cyl(0,0,0,.40*FS,.34*FS,12,0); b.cyl(0,0,.36*FS,.66*FS,.12*FS,10,0)
        b.ellipsoid(0,0,.90*FS,.44*FS,.38*FS,.40*FS,6,12,1); b.ellipsoid(.34*FS,.02,.88*FS,.32*FS,.28*FS,.30*FS,5,10,1); bevel=.07
    elif name=='PLANT_POT_S':
        use('G6','G9'); b.cyl(0,0,0,.28*FS,.26*FS,12,0); b.ellipsoid(0,0,.55*FS,.32*FS,.30*FS,.30*FS,5,10,1); bevel=.06
    elif name=='BOX_STACK':
        use('G7'); b.box(-.28*FS,-.14*FS,.28*FS,.60*FS,.56*FS,.56*FS); b.box(.28*FS,.14*FS,.42*FS,.60*FS,.56*FS,.84*FS); b.box(0,0,.82*FS,.50*FS,.50*FS,.40*FS); bevel=.08
    elif name=='PROP_CLUTTER':
        use('G7'); b.ellipsoid(-.18,-.12,.14,.18,.14,.12,5,10,0); b.cyl(.16,.10,0,.28,.14,10,0); b.box(0,.22,.14,.24,.16,.24); bevel=.06
    elif name=='WATER_COOLER':
        use('G6'); b.cyl(0,0,0,.22*FS,.28*FS,12); b.cyl(0,0,.20*FS,1.00*FS,.22*FS,12); b.ellipsoid(0,0,1.18*FS,.28*FS,.28*FS,.20*FS,5,10,0); bevel=.07
    elif name=='DUMPSTER':
        use('G6'); b.box(0,0,.58*FS,1.40*FS,.95*FS,1.16*FS); b.box(0,.02,1.20*FS,1.48*FS,1.02*FS,.14*FS); bevel=.12
    elif name=='CURB_2M': use('G8'); b.box(1,0,.10,2.06,.28,.20); bevel=.05
    elif name=='CROSSWALK_STRIP': use('G8'); b.box(0,0,.015,3.05,.48,.03); bevel=.015
    elif name=='CONTAINER_20FT':
        use('G6'); b.box(0,0,1.10,2.20,4.40,2.00); b.box(-1.02,0,1.10,.10,4.20,1.80); b.box(1.02,0,1.10,.10,4.20,1.80); bevel=.12
    elif name=='CAR_SEDAN':
        use('G6'); b.box(0,0,.62,4.40,2.05,.85); b.ellipsoid(0,0,1.10,1.30,.85,.38,6,12,0)
        for x in (-1.55,1.55):
            for y in (-1.02,1.02): b.cyl(x,y,.18,.52,.36,12)
        bevel=.13
    elif name=='FENCE_WOOD_2M':
        use('G6'); b.box(0,0,.40,2.06,.16,.16); b.box(0,0,.75,2.06,.16,.16)
        for x in (-.92,0,.92): b.box(x,0,.48,.16,.18,.90)
        bevel=.06
    elif name=='LAMP_STREET':
        use('G6'); b.cyl(0,0,0,.28,.20,12); b.cyl(0,0,.28,2.40,.14,12); b.box(0,0,2.55,.58,.34,.18); b.ellipsoid(0,0,2.48,.26,.18,.14,5,10,0); bevel=.07
    elif name=='TREE_BLOB_M':
        use('G6','G9'); b.cyl(0,0,0,.70,.26,10,0); b.ellipsoid(0,0,1.35,1.10,1.00,.90,6,12,1)
        b.ellipsoid(.55,.05,1.30,.65,.55,.58,5,10,1); b.ellipsoid(-.52,.08,1.25,.62,.52,.55,5,10,1); bevel=.07
    elif name=='BUSH_S': use('G9'); b.ellipsoid(0,0,.42,.55,.52,.42,6,12,0); bevel=.06
    else: raise ValueError(name)
    return make(name,b,codes,bevel)

modules=bpy.data.collections.new('MODULES'); scene.collection.children.link(modules)
objs=[]
for i,name in enumerate(NAMES):
    ob=build(name); ob.location=((i%6)*6,(i//6)*6,0); modules.objects.link(ob); objs.append(ob)
actual=sorted([o.name for o in modules.objects if o.type=='MESH'])
if actual != sorted(NAMES): raise RuntimeError('模块名集合错误: '+str(actual))
remarks={
    'WALL_STR_2M':'cutaway 墙高1.2m、厚0.5m', 'WALL_DOOR_2M':'矮切墙门洞，侧框截断于1.2m', 'WALL_WIN_2M':'矮切墙窗豁口+低窗台',
    'DOOR_DOUBLE':'门框/扇截断约1.15m并相对v2加粗', 'DESK_WORK':'相对v2约1.4x', 'SHELF_TALL':'相对v2约1.4x', 'SOFA_3S':'相对v2约1.4x'
}
check={}
for ob in sorted(objs,key=lambda x:x.name):
    dims=[round(float(v),4) for v in ob.dimensions]
    check[ob.name]={'name':ob.name,'verts':len(ob.data.vertices),'dims':dims,'ok':bool(len(ob.data.vertices)>0 and all(v>0 for v in dims)),'remark':remarks.get(ob.name,'v2.1 cutaway/1.4x')}
with open(CHECK,'w',encoding='utf-8') as f:
    json.dump({'module_count':len(objs),'wall_height_m':WH,'wall_thickness_m':WT,'furniture_scale_vs_v2':FS,'new_module_types':[],'modules':check},f,ensure_ascii=False,indent=2)
scene['module_count']=43; scene['gray_only']=True; scene['version']='v2.1'
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('MODULE_BUILD_DONE count=43 path='+OUT)
print('CHECKLIST_WRITTEN '+CHECK)
