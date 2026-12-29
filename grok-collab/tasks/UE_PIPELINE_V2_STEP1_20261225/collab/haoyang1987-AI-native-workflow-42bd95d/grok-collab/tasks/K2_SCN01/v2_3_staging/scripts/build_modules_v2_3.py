# -*- coding: utf-8 -*-
"""K2_SCN01 v2.3: cutaway walls 1.2/0.5; doors/windows keep v2.1; furniture ~1.15x vs v2; darker floors."""
import bpy, json, math, os

W = r"C:\Users\Administrator\k2_scn01\v2_3"
OUT = os.path.join(W, "K2_SCN01_modules_v2_3.blend")
CHECK = os.path.join(W, "module_checklist_v2_3.json")
NAMES = [
    "WALL_STR_2M","WALL_STR_1M","WALL_CORNER_OUT","WALL_CORNER_IN","WALL_T_JUNC","WALL_DOOR_2M","WALL_WIN_2M","WALL_BREACH_3M","WALL_BREACH_DEBRIS",
    "FLOOR_TILE_1M_A","FLOOR_TILE_1M_B","FLOOR_TILE_1M_BR","FLOOR_SIDEWALK_2M","FLOOR_ASPHALT_2M",
    "DOOR_DOUBLE","DOOR_SINGLE","SIGN_ASH","BREACH_FRAME","WINDOW_SASH",
    "DESK_WORK","CHAIR_OFFICE","CABINET_FILE","DESK_EXEC","SOFA_3S","TABLE_COFFEE","RUG_RECT","SHELF_TALL","SAFE_OPEN","MONITOR_DESK","PLANT_POT_M","PLANT_POT_S","BOX_STACK","PROP_CLUTTER","WATER_COOLER","DUMPSTER",
    "CURB_2M","CROSSWALK_STRIP","CONTAINER_20FT","CAR_SEDAN","FENCE_WOOD_2M","LAMP_STREET","TREE_BLOB_M","BUSH_S"
]
# floors darker than walls for room readability
GRAY = {"G1":0.78,"G2":0.66,"G3":0.38,"G4":0.30,"G5":0.34,"G6":0.25,"G7":0.16,"G8":0.52,"G9":0.40,"G-BRK":0.30}
WH, WT = 1.20, 0.50
FS = 1.15  # furniture vs v2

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
    return ob

def build(name):
    b=B(); codes=[]; bevel=.09
    def use(*cs):
        nonlocal codes; codes=list(dict.fromkeys(cs))
    if name=='WALL_STR_2M': use('G1'); b.box(1,WT/2,WH/2,2,WT,WH); bevel=.09
    elif name=='WALL_STR_1M': use('G1'); b.box(.5,WT/2,WH/2,1,WT,WH); bevel=.09
    elif name in ('WALL_CORNER_OUT','WALL_CORNER_IN'):
        use('G1' if name.endswith('OUT') else 'G2')
        b.box(.25,.25,WH/2,.5,.5,WH); b.box(.75,.25,WH/2,.5,.5,WH); b.box(.25,.75,WH/2,.5,.5,WH); bevel=.09
    elif name=='WALL_T_JUNC': use('G2'); b.box(1,WT/2,WH/2,2,WT,WH); b.box(1,.75,WH/2,.5,1,WH); bevel=.09
    elif name=='WALL_DOOR_2M':
        use('G1'); b.box(.25,WT/2,WH/2,.5,WT,WH); b.box(1.75,WT/2,WH/2,.5,WT,WH); bevel=.09
    elif name=='WALL_WIN_2M':
        use('G1'); b.box(.225,WT/2,WH/2,.45,WT,WH); b.box(1.775,WT/2,WH/2,.45,WT,WH); b.box(1,WT/2,.22,1.55,WT,.44); bevel=.09
    elif name=='WALL_BREACH_3M':
        use('G-BRK'); b.box(.25,WT/2,WH/2,.5,WT,WH); b.box(2.75,WT/2,WH/2,.5,WT,WH)
        b.ellipsoid(1.0,WT/2,WH*.85,.55,.32,.18,5,10,0); b.ellipsoid(2.0,WT/2,WH*.82,.5,.3,.16,5,10,0); bevel=.08
    elif name=='WALL_BREACH_DEBRIS':
        use('G-BRK'); bevel=.07
        for x,y,z,sx,sy,sz in [(0,0,.22,.62,.44,.40),(.70,.08,.24,.52,.40,.44),(1.25,-.04,.18,.42,.34,.30),(1.80,.10,.22,.58,.42,.40),(.40,.50,.16,.46,.36,.32),(1.20,.48,.20,.50,.36,.36),(2.00,.40,.16,.42,.32,.30)]:
            b.ellipsoid(x,y,z,sx/2,sy/2,sz/2,5,10,0)
    elif name in ('FLOOR_TILE_1M_A','FLOOR_TILE_1M_B','FLOOR_TILE_1M_BR'):
        use({'FLOOR_TILE_1M_A':'G3','FLOOR_TILE_1M_B':'G4','FLOOR_TILE_1M_BR':'G3'}[name]); b.box(0,0,.04,1.04,1.04,.08); bevel=.02
    elif name=='FLOOR_SIDEWALK_2M': use('G8'); b.box(0,0,.06,2.05,2.05,.12); bevel=.04
    elif name=='FLOOR_ASPHALT_2M': use('G8'); b.box(0,0,.06,2.05,2.05,.12); bevel=.04
    # doors/windows keep v2.1 cutaway sizes
    elif name=='DOOR_DOUBLE':
        use('G5'); h=1.15
        b.box(-1.55,0,h/2,.36,.36,h); b.box(1.55,0,h/2,.36,.36,h); b.box(0,0,h-.08,3.46,.36,.16)
        b.box(-.72,0,h/2-.05,1.40,.16,h-.12); b.box(.72,0,h/2-.05,1.40,.16,h-.12); bevel=.11
    elif name=='DOOR_SINGLE':
        use('G5'); h=1.15
        b.box(-.62,0,h/2,.26,.30,h); b.box(.62,0,h/2,.26,.30,h); b.box(0,0,h-.08,1.50,.30,.16); b.box(0,0,h/2-.05,1.18,.14,h-.12); bevel=.10
    elif name=='SIGN_ASH': use('G6'); b.box(0,0,.30,2.55,.22,.55); bevel=.08
    elif name=='BREACH_FRAME':
        use('G-BRK'); h=WH
        b.box(-1.55,0,h/2,.55,.52,h); b.box(1.55,0,h/2,.55,.52,h); b.box(0,0,h-.1,3.0,.52,.28); bevel=.12
    elif name=='WINDOW_SASH':
        use('G5'); b.box(-.85,0,.40,.28,.28,.80); b.box(.85,0,.40,.28,.28,.80); b.box(0,0,.78,1.90,.28,.24); b.box(0,0,.02,1.90,.28,.24); b.box(0,0,.40,.14,.14,.72); bevel=.09
    # furniture ~1.15x vs v2 base dims (v2 used roughly the numbers below without FS)
    elif name=='DESK_WORK':
        use('G6'); b.box(0,0,.76*FS,1.72*FS,.88*FS,.18*FS)
        for x in (-.72*FS,.72*FS):
            for y in (-.32*FS,.32*FS): b.box(x,y,.36*FS,.18*FS,.18*FS,.72*FS)
        bevel=.10
    elif name=='CHAIR_OFFICE':
        use('G6'); b.box(0,0,.58*FS,.70*FS,.68*FS,.18*FS); b.box(0,.28*FS,.92*FS,.70*FS,.18*FS,.68*FS)
        b.cyl(0,0,.05,.48*FS,.16*FS,12); b.ellipsoid(0,0,.05,.28*FS,.28*FS,.08*FS,5,10,0); bevel=.08
    elif name=='CABINET_FILE':
        use('G6'); b.box(0,0,.70*FS,.62*FS,1.28*FS,1.40*FS)
        for z in (.28*FS,.62*FS,.96*FS,1.30*FS): b.box(0,-.66*FS,z,.44*FS,.05*FS,.28*FS)
        bevel=.10
    elif name=='DESK_EXEC':
        use('G6'); b.box(0,0,.78*FS,2.32*FS,1.08*FS,.20*FS); b.box(-.94*FS,0,.39*FS,.20*FS,.88*FS,.78*FS); b.box(.94*FS,0,.39*FS,.20*FS,.88*FS,.78*FS); bevel=.11
    elif name=='SOFA_3S':
        use('G6'); b.box(0,0,.42*FS,2.52*FS,1.00*FS,.42*FS); b.box(0,.31*FS,.78*FS,2.52*FS,.22*FS,.70*FS)
        b.box(-1.15*FS,0,.78*FS,.24*FS,1.00*FS,.70*FS); b.box(1.15*FS,0,.78*FS,.24*FS,1.00*FS,.70*FS); bevel=.14
    elif name=='TABLE_COFFEE':
        use('G6'); b.box(0,0,.42*FS,1.08*FS,.68*FS,.16*FS)
        for x in (-.46*FS,.46*FS):
            for y in (-.24*FS,.24*FS): b.box(x,y,.20*FS,.12*FS,.12*FS,.40*FS)
        bevel=.09
    elif name=='RUG_RECT': use('G7'); b.box(0,0,.03,2.05*FS,1.46*FS,.05); bevel=.03
    elif name=='SHELF_TALL':
        use('G6'); h=min(1.85*FS, 1.15); b.box(0,0,h/2,.62*FS,2.08*FS,h)
        for z in (.28*h,.48*h,.68*h,.86*h): b.box(0,-1.06*FS,z,.48*FS,.06*FS,.10*FS)
        bevel=.10
    elif name=='SAFE_OPEN':
        use('G6'); b.box(-.38*FS,0,.64*FS,.24*FS,.96*FS,1.28*FS); b.box(.38*FS,0,.64*FS,.24*FS,.96*FS,1.28*FS)
        b.box(0,.38*FS,.64*FS,.52*FS,.24*FS,1.28*FS); b.box(0,0,.12*FS,.96*FS,.96*FS,.24*FS); b.box(0,0,1.16*FS,.96*FS,.96*FS,.24*FS); bevel=.09
    elif name=='MONITOR_DESK':
        use('G7'); b.box(0,.04,.34*FS,.56*FS,.24*FS,.40*FS); b.box(0,-.06,.08*FS,.16*FS,.12*FS,.16*FS); bevel=.06
    elif name=='PLANT_POT_M':
        use('G6','G9'); b.cyl(0,0,0,.38*FS,.29*FS,12,0); b.cyl(0,0,.34*FS,.62*FS,.10*FS,10,0)
        b.ellipsoid(0,0,.86*FS,.38*FS,.32*FS,.34*FS,6,12,1); bevel=.06
    elif name=='PLANT_POT_S':
        use('G6','G9'); b.cyl(0,0,0,.24*FS,.23*FS,12,0); b.ellipsoid(0,0,.50*FS,.28*FS,.25*FS,.26*FS,5,10,1); bevel=.05
    elif name=='BOX_STACK':
        use('G7'); b.box(-.24*FS,-.12*FS,.24*FS,.52*FS,.50*FS,.48*FS); b.box(.24*FS,.12*FS,.36*FS,.52*FS,.50*FS,.72*FS); bevel=.07
    elif name=='PROP_CLUTTER':
        use('G7'); b.ellipsoid(-.14,-.10,.12,.15,.12,.10,5,10,0); b.cyl(.14,.08,0,.24,.12,10,0); b.box(0,.18,.12,.20,.14,.20); bevel=.05
    elif name=='WATER_COOLER':
        use('G6'); b.cyl(0,0,0,.18*FS,.24*FS,12); b.cyl(0,0,.18*FS,.94*FS,.19*FS,12); b.ellipsoid(0,0,1.10*FS,.24*FS,.24*FS,.18*FS,5,10,0); bevel=.06
    elif name=='DUMPSTER':
        use('G6'); b.box(0,0,.54*FS,1.28*FS,.86*FS,1.08*FS); b.box(0,.02,1.12*FS,1.34*FS,.92*FS,.12*FS); bevel=.10
    elif name=='CURB_2M': use('G8'); b.box(1,0,.10,2.06,.24,.20); bevel=.05
    elif name=='CROSSWALK_STRIP': use('G8'); b.box(0,0,.015,3.05,.44,.03); bevel=.015
    elif name=='CONTAINER_20FT':
        use('G6'); b.box(0,0,1.10,2.12,4.40,2.00); bevel=.12
    elif name=='CAR_SEDAN':
        use('G6'); b.box(0,0,.58,4.28,1.92,.78); b.ellipsoid(0,0,1.04,1.20,.78,.34,6,12,0)
        for x in (-1.48,1.48):
            for y in (-.96,.96): b.cyl(x,y,.16,.48,.34,12)
        bevel=.12
    elif name=='FENCE_WOOD_2M':
        use('G6'); b.box(0,0,.52,2.06,.16,.16); b.box(0,0,.90,2.06,.16,.16)
        for x in (-.92,0,.92): b.box(x,0,.54,.16,.18,1.08)
        bevel=.06
    elif name=='LAMP_STREET':
        use('G6'); b.cyl(0,0,0,.28,.18,12); b.cyl(0,0,.28,3.0,.11,12); b.box(0,0,3.15,.52,.30,.16); bevel=.06
    elif name=='TREE_BLOB_M':
        use('G6','G9'); b.cyl(0,0,0,.90,.22,10,0); b.ellipsoid(0,0,1.62,1.02,.92,.86,6,12,1); bevel=.06
    elif name=='BUSH_S': use('G9'); b.ellipsoid(0,0,.38,.48,.46,.38,6,12,0); bevel=.05
    else: raise ValueError(name)
    return make(name,b,codes,bevel)

modules=bpy.data.collections.new('MODULES'); scene.collection.children.link(modules)
objs=[]
for i,name in enumerate(NAMES):
    ob=build(name); ob.location=((i%6)*6,(i//6)*6,0); modules.objects.link(ob); objs.append(ob)
actual=sorted([o.name for o in modules.objects if o.type=='MESH'])
if actual != sorted(NAMES): raise RuntimeError('模块名集合错误')
check={}
for ob in sorted(objs,key=lambda x:x.name):
    dims=[round(float(v),4) for v in ob.dimensions]
    check[ob.name]={'name':ob.name,'verts':len(ob.data.vertices),'dims':dims,'ok':True}
with open(CHECK,'w',encoding='utf-8') as f:
    json.dump({'module_count':43,'wall_height_m':WH,'wall_thickness_m':WT,'furniture_scale_vs_v2':FS,'floor_gray':{'G3':GRAY['G3'],'G4':GRAY['G4']},'wall_gray':{'G1':GRAY['G1'],'G2':GRAY['G2']},'new_module_types':[],'modules':check},f,ensure_ascii=False,indent=2)
scene['version']='v2.3'; scene['gray_only']=True
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('MODULE_BUILD_DONE count=43 path='+OUT)
