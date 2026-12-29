# -*- coding: utf-8 -*-
"""K2_SCN01 v1 灰模块库生成脚本。仅生成无贴图全灰阶几何。"""
import bpy, csv, json, math, os

W = r"C:\Users\Administrator\k2_scn01\v1"
INPUT = r"C:\Users\Administrator\k2_scn01\input\modules_ash_studio_v0.csv"
OUT = os.path.join(W, "K2_SCN01_modules_v1.blend")
CHECK = os.path.join(W, "module_checklist_v1.json")
GRAY = {"G1":0.85,"G2":0.70,"G3":0.55,"G4":0.45,"G5":0.35,"G6":0.25,"G7":0.15,"G8":0.60,"G9":0.40,"G-BRK":0.30}

# 先清空默认场景，再创建材质，避免 factory reset 删除材质引用。
bpy.ops.wm.read_factory_settings(use_empty=True)

def make_mat(code):
    mat = bpy.data.materials.get("MAT_"+code) or bpy.data.materials.new("MAT_"+code)
    mat.use_nodes=True
    nt=mat.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out=nt.nodes.new("ShaderNodeOutputMaterial"); bs=nt.nodes.new("ShaderNodeBsdfPrincipled")
    v=GRAY[code]; bs.inputs["Base Color"].default_value=(v,v,v,1.0); bs.inputs["Roughness"].default_value=0.5
    nt.links.new(bs.outputs["BSDF"],out.inputs["Surface"])
    return mat
MATS={k:make_mat(k) for k in GRAY}

class Builder:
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
        for i in range(sides): j=(i+1)%sides; self.f.append([b+i,b+j,b+sides+j,b+sides+i]); self.mi.append(mi)
    def sphere(self,cx,cy,cz,r,rings=6,sides=12,mi=0):
        b=len(self.v); self.v.append((cx,cy,cz+r))
        for ir in range(1,rings):
            p=math.pi*ir/rings
            for i in range(sides):
                a=2*math.pi*i/sides; self.v.append((cx+r*math.sin(p)*math.cos(a),cy+r*math.sin(p)*math.sin(a),cz+r*math.cos(p)))
        south=len(self.v); self.v.append((cx,cy,cz-r))
        for i in range(sides): j=(i+1)%sides; self.f.append([b,b+1+j,b+1+i]); self.mi.append(mi)
        for ir in range(rings-2):
            a0=b+1+ir*sides; a1=a0+sides
            for i in range(sides): j=(i+1)%sides; self.f.append([a0+i,a0+j,a1+j,a1+i]); self.mi.append(mi)
        a0=b+1+(rings-2)*sides
        for i in range(sides): j=(i+1)%sides; self.f.append([a0+i,a0+j,south]); self.mi.append(mi)

def obj_from_builder(name,b,codes):
    me=bpy.data.meshes.new(name+"_MESH"); me.from_pydata(b.v,[],b.f); me.update(); ob=bpy.data.objects.new(name,me)
    for c in codes: me.materials.append(MATS[c])
    for p,idx in zip(me.polygons,b.mi): p.material_index=idx
    return ob

def build(name):
    b=Builder(); codes=[]
    def use(*cs):
        nonlocal codes; codes=list(dict.fromkeys(cs))
    if name=="WALL_STR_2M": use("G1"); b.box(1,.15,1.2,2,.3,2.4)
    elif name=="WALL_STR_1M": use("G1"); b.box(.5,.15,1.2,1,.3,2.4)
    elif name=="WALL_CORNER_OUT": use("G1"); b.box(.15,.15,1.2,.3,.3,2.4); b.box(.45,.15,1.2,.3,.3,2.4); b.box(.15,.45,1.2,.3,.3,2.4)
    elif name=="WALL_CORNER_IN": use("G2"); b.box(.15,.15,1.2,.3,.3,2.4); b.box(.45,.15,1.2,.3,.3,2.4); b.box(.15,.45,1.2,.3,.3,2.4)
    elif name=="WALL_T_JUNC": use("G2"); b.box(1,.15,1.2,2,.3,2.4); b.box(1,.65,1.2,.3,1,2.4)
    elif name=="WALL_DOOR_2M": use("G1"); b.box(.4,.15,1.2,.8,.3,2.4); b.box(1.6,.15,1.2,.8,.3,2.4); b.box(1,.15,2.25,1.2,.3,.3)
    elif name=="WALL_WIN_2M": use("G1"); b.box(.3,.15,1.2,.6,.3,2.4); b.box(1.7,.15,1.2,.6,.3,2.4); b.box(1,.15,.45,1.4,.3,.9); b.box(1,.15,2.25,1.4,.3,.3)
    elif name=="WALL_BREACH_3M": use("G-BRK"); b.box(.15,.15,1.2,.3,.3,2.4); b.box(2.85,.15,1.2,.3,.3,2.4); b.box(1.5,.15,2.2,2.7,.3,.4)
    elif name=="WALL_BREACH_DEBRIS": use("G-BRK")
    elif name=="FLOOR_TILE_1M_A": use("G3"); b.box(0,0,.025,1,1,.05)
    elif name=="FLOOR_TILE_1M_B": use("G4"); b.box(0,0,.025,1,1,.05)
    elif name=="FLOOR_TILE_1M_BR": use("G3"); b.box(0,0,.025,1,1,.05)
    elif name=="FLOOR_SIDEWALK_2M": use("G8"); b.box(0,0,.04,2,2,.08)
    elif name=="FLOOR_ASPHALT_2M": use("G8"); b.box(0,0,.04,2,2,.08)
    elif name=="DOOR_DOUBLE": use("G5"); b.box(-1.375,0,1.15,.25,.25,2.3); b.box(1.375,0,1.15,.25,.25,2.3); b.box(0,0,2.175,3,.25,.25); b.box(-.675,0,1.05,1.35,.08,2.1); b.box(.675,0,1.05,1.35,.08,2.1)
    elif name=="DOOR_SINGLE": use("G5"); b.box(-.5,0,1.1,.1,.2,2.2); b.box(.5,0,1.1,.1,.2,2.2); b.box(0,0,2.15,1.2,.2,.1); b.box(0,0,1.025,1,.06,2.05)
    elif name=="SIGN_ASH": use("G6"); b.box(0,0,.25,2.4,.15,.5)
    elif name=="BREACH_FRAME": use("G-BRK"); b.box(-1.4,0,1.1,.4,.4,2.2); b.box(1.4,0,1.1,.4,.4,2.2); b.box(0,0,2,2.4,.4,.4)
    elif name=="WINDOW_SASH": use("G5"); b.box(-.625,0,.6,.15,.15,1.2); b.box(.625,0,.6,.15,.15,1.2); b.box(0,0,1.125,1.4,.15,.15); b.box(0,0,.075,1.4,.15,.15); b.box(0,0,.6,.08,.08,1)
    elif name=="DESK_WORK": use("G6"); b.box(0,0,.7,1.6,.8,.12); [b.box(x,y,.35,.1,.1,.7) for x in (-.7,.7) for y in (-.3,.3)]
    elif name=="CHAIR_OFFICE": use("G6"); b.box(0,0,.55,.6,.6,.12); b.box(0,.25,.85,.6,.12,.6); b.cyl(0,0,.05,.48,.12,12)
    elif name=="CABINET_FILE": use("G6"); b.box(0,0,.65,.5,1.2,1.3); [b.box(0,-.61,z,.38,.03,.24) for z in (.25,.58,.91,1.24)]
    elif name=="DESK_EXEC": use("G6"); b.box(0,0,.7,2.2,1,.15); b.box(-.9,0,.35,.12,.8,.7); b.box(.9,0,.35,.12,.8,.7)
    elif name=="SOFA_3S": use("G6"); b.box(0,0,.4,2.4,.9,.35); b.box(0,.3,.72,2.4,.18,.65); b.box(-1.1,0,.72,.2,.9,.65); b.box(1.1,0,.72,.2,.9,.65)
    elif name=="TABLE_COFFEE": use("G6"); b.box(0,0,.38,1,.6,.12); [b.box(x,y,.19,.08,.08,.38) for x in (-.42,.42) for y in (-.22,.22)]
    elif name=="RUG_RECT": use("G7"); b.box(0,0,.015,2,1.4,.03)
    elif name=="SHELF_TALL": use("G6"); b.box(0,0,.9,.5,2,1.8); [b.box(0,-1.01,z,.42,.04,.08) for z in (.3,.65,1,1.35,1.7)]
    elif name=="SAFE_OPEN": use("G6"); b.box(-.35,0,.6,.2,.9,1.2); b.box(.35,0,.6,.2,.9,1.2); b.box(0,.35,.6,.5,.2,1.2); b.box(0,0,.1,.9,.9,.2); b.box(0,0,1.1,.9,.9,.2)
    elif name=="MONITOR_DESK": use("G7"); b.box(0,.02,.3,.5,.2,.35); b.box(0,-.05,.07,.12,.08,.12)
    elif name=="PLANT_POT_M": use("G6","G9"); b.cyl(0,0,0,.35,.25,12,0); b.cyl(0,0,.32,.7,.08,10,0); b.sphere(0,0,.78,.32,5,10,1)
    elif name=="PLANT_POT_S": use("G6","G9"); b.cyl(0,0,0,.2,.2,12,0); b.sphere(0,0,.42,.22,5,10,1)
    elif name=="BOX_STACK": use("G7"); b.box(-.2,-.1,.2,.45,.45,.4); b.box(.2,.1,.28,.45,.45,.56); b.box(0,0,.56,.35,.35,.3)
    elif name=="PROP_CLUTTER": use("G7"); b.box(-.12,-.1,.08,.22,.18,.16); b.cyl(.12,.08,0,.18,.1,10); b.box(0,.15,.08,.16,.12,.16)
    elif name=="WATER_COOLER": use("G6"); b.cyl(0,0,0,.15,.2,12); b.cyl(0,0,.15,.95,.16,12); b.cyl(0,0,.95,1.2,.18,12)
    elif name=="DUMPSTER": use("G6"); b.box(0,0,.5,1.2,.8,1); b.box(0,.02,1.03,1.25,.85,.08)
    elif name=="CURB_2M": use("G8"); b.box(1,0,.075,2,.2,.15)
    elif name=="CROSSWALK_STRIP": use("G8"); b.box(0,0,.01,3,.4,.02)
    elif name=="CONTAINER_20FT": use("G6"); b.box(0,0,1.1,2,4.5,2.2); b.box(-.9,0,1.1,.05,4.4,2); b.box(.9,0,1.1,.05,4.4,2)
    elif name=="CAR_SEDAN": use("G6"); b.box(0,0,.55,4.2,1.8,.7); b.box(0,0,1,2.2,1.5,.45); [b.cyl(x,y,.15,.45,.32,12) for x in (-1.45,1.45) for y in (-.92,.92)]
    elif name=="FENCE_WOOD_2M": use("G6"); b.box(0,0,.5,2,.1,.1); b.box(0,0,.85,2,.1,.1); [b.box(x,0,.5,.12,.12,1) for x in (-.9,0,.9)]
    elif name=="LAMP_STREET": use("G6"); b.cyl(0,0,0,.25,.15,12); b.cyl(0,0,.25,3.45,.07,12); b.box(0,0,3.5,.45,.25,.12)
    elif name=="TREE_BLOB_M": use("G6","G9"); b.cyl(0,0,0,1,.16,10,0); b.sphere(0,0,1.65,.9,6,12,1); b.sphere(.45,.05,1.55,.5,5,10,1); b.sphere(-.4,.05,1.5,.5,5,10,1)
    elif name=="BUSH_S": use("G9"); b.sphere(0,0,.35,.4,5,10,0)
    else: raise ValueError(name)
    if name=="WALL_BREACH_DEBRIS":
        use("G-BRK")
        for x,y,z,sx,sy,sz in [(0,0,.12,.42,.30,.24),(.55,.05,.14,.35,.25,.28),(1,-.03,.1,.3,.22,.2),(1.45,.08,.13,.4,.26,.26),(.35,.4,.1,.3,.22,.2),(1.1,.38,.12,.32,.24,.24),(1.75,.35,.1,.28,.2,.2)]: b.box(x,y,z,sx,sy,sz)
    return b,codes

scene=bpy.context.scene; scene.unit_settings.system='METRIC'; scene.unit_settings.length_unit='METERS'
modules=bpy.data.collections.new('MODULES'); scene.collection.children.link(modules)
marker=bpy.data.objects.new('MODULE_LIBRARY_MARKER',None); marker.empty_display_type='PLAIN_AXES'; marker.empty_display_size=.5; modules.objects.link(marker)
with open(INPUT,'r',encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
names=[r['模块名'] for r in rows]
if len(names)!=43 or len(set(names))!=43: raise RuntimeError('CSV 模块名不是 43 个唯一值')
objs=[]
for i,name in enumerate(names):
    b,codes=build(name); ob=obj_from_builder(name,b,codes); ob.location=((i%6)*5,(i//6)*5,0); modules.objects.link(ob); objs.append(ob)
actual=sorted([o.name for o in modules.objects if o.type=='MESH'])
if actual!=sorted(names): raise RuntimeError('模块名集合不一致: '+str(sorted(set(names)-set(actual)))+' / '+str(sorted(set(actual)-set(names))))
check={}
for ob in sorted(objs,key=lambda x:x.name):
    dims=[round(float(x),4) for x in ob.dimensions]; check[ob.name]={'verts':len(ob.data.vertices),'dims':dims,'ok':bool(len(ob.data.vertices)>0 and all(x>0 for x in dims))}
with open(CHECK,'w',encoding='utf-8') as f: json.dump(check,f,ensure_ascii=False,indent=2)
scene['module_count']=43; scene['gray_only']=True; scene['source_csv']=INPUT
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('MODULE_BUILD_DONE count=43 path='+OUT); print('CHECKLIST_WRITTEN '+CHECK)
