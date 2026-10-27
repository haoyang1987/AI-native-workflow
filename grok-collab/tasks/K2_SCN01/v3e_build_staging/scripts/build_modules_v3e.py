# -*- coding: utf-8 -*-
"""K2_SCN01 v3e r1: append v2.3 + new street/loot (L/M/H shape+gray distinct)."""
import bpy, json, math, os

W = r"C:\Users\Administrator\k2_scn01\v3e_build"
V23 = r"C:\Users\Administrator\k2_scn01\v2_3\K2_SCN01_modules_v2_3.blend"
OUT = os.path.join(W, "K2_SCN01_modules_v3e.blend")
CHECK = os.path.join(W, "module_checklist_v3e.json")

V23_NAMES = [
    "WALL_STR_2M","WALL_STR_1M","WALL_CORNER_OUT","WALL_CORNER_IN","WALL_T_JUNC","WALL_DOOR_2M","WALL_WIN_2M","WALL_BREACH_3M","WALL_BREACH_DEBRIS",
    "FLOOR_TILE_1M_A","FLOOR_TILE_1M_B","FLOOR_TILE_1M_BR","FLOOR_SIDEWALK_2M","FLOOR_ASPHALT_2M",
    "DOOR_DOUBLE","DOOR_SINGLE","SIGN_ASH","BREACH_FRAME","WINDOW_SASH",
    "DESK_WORK","CHAIR_OFFICE","CABINET_FILE","DESK_EXEC","SOFA_3S","TABLE_COFFEE","RUG_RECT","SHELF_TALL","SAFE_OPEN","MONITOR_DESK","PLANT_POT_M","PLANT_POT_S","BOX_STACK","PROP_CLUTTER","WATER_COOLER","DUMPSTER",
    "CURB_2M","CROSSWALK_STRIP","CONTAINER_20FT","CAR_SEDAN","FENCE_WOOD_2M","LAMP_STREET","TREE_BLOB_M","BUSH_S"
]
NEW_NAMES = [
    "ROAD_LANE_MARK","PARKING_STALL_MARK","BARRIER_BOLLARD","GUARD_BOOTH","GATE_YARD_3M",
    "CAR_VAN_ABANDON","CAR_WRECK","FLOOR_YARD_2M","LOOT_CRATE_L","LOOT_CRATE_M","LOOT_CRATE_H","TRASH_BIN_S","CURB_STEP_2M"
]
# L light round / M mid cube / H dark tall diamond — grayscale only
GRAY = {"G1":0.78,"G2":0.66,"G3":0.38,"G4":0.30,"G5":0.34,"G6":0.25,"G7":0.16,"G7L":0.42,"G7H":0.08,"G8":0.22,"G8b":0.38,"G8L":0.70,"G9":0.40,"G-YARD":0.32,"G-BRK":0.30,"G-CURB":0.45}

bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene; scene.unit_settings.system='METRIC'; scene.unit_settings.length_unit='METERS'

def mat(code):
    name='MAT_'+code
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF'); v=GRAY[code]
    bs.inputs['Base Color'].default_value=(v,v,v,1); bs.inputs['Roughness'].default_value=.5
    return m
MATS={k:mat(k) for k in GRAY}

with bpy.data.libraries.load(V23, link=False) as (src, dst):
    dst.objects = [n for n in src.objects if n in V23_NAMES]
missing = sorted(set(V23_NAMES) - {o.name for o in dst.objects if o})
if missing:
    raise RuntimeError('v2.3 missing: '+str(missing))
for o in list(dst.objects):
    if o and o.name not in scene.collection.objects:
        try: scene.collection.objects.link(o)
        except Exception: pass

# r2: force street material values on reused v2.3 asphalt/sidewalk
def recolor(mat_name, v):
    m=bpy.data.materials.get(mat_name)
    if not m: return
    m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    if bs: bs.inputs['Base Color'].default_value=(v,v,v,1)
# v2.3 asphalt/sidewalk often use MAT_G8 / custom — also set on objects' first mat slots after ensure
for oname, code in [('FLOOR_ASPHALT_2M','G8'),('FLOOR_SIDEWALK_2M','G8b'),('FLOOR_YARD_2M','G-YARD')]:
    ob=bpy.data.objects.get(oname)
    if not ob: continue
    m=MATS[code]
    if ob.data.materials:
        ob.data.materials[0]=m
    else:
        ob.data.materials.append(m)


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
    def cone(self,cx,cy,z0,z1,r,sides=8,mi=0):
        b=len(self.v); tip=len(self.v)
        self.v.append((cx,cy,z1))
        base=len(self.v)
        for i in range(sides):
            a=2*math.pi*i/sides; self.v.append((cx+r*math.cos(a),cy+r*math.sin(a),z0))
        self.f.append([base+i for i in range(sides-1,-1,-1)]); self.mi.append(mi)
        for i in range(sides):
            j=(i+1)%sides; self.f.append([tip, base+j, base+i]); self.mi.append(mi)
    def diamond(self,cx,cy,cz,sx,sy,sz,mi=0):
        # octahedron-like: tall diamond silhouette
        b=len(self.v)
        self.v += [(cx,cy,cz+sz/2),(cx+sx/2,cy,cz),(cx,cy+sy/2,cz),(cx-sx/2,cy,cz),(cx,cy-sy/2,cz),(cx,cy,cz-sz/2)]
        for tri in ((0,1,2),(0,2,3),(0,3,4),(0,4,1),(5,2,1),(5,3,2),(5,4,3),(5,1,4)):
            self.f.append([b+i for i in tri]); self.mi.append(mi)

def make(name,b,codes,bevel=.08):
    me=bpy.data.meshes.new(name+'_MESH'); me.from_pydata(b.v,[],b.f); me.update(); ob=bpy.data.objects.new(name,me)
    scene.collection.objects.link(ob)
    for c in codes: me.materials.append(MATS[c])
    for p,idx in zip(me.polygons,b.mi): p.material_index=idx
    if bevel>0:
        md=ob.modifiers.new('SOFT_POLY_BEVEL','BEVEL'); md.width=bevel; md.segments=2; md.limit_method='ANGLE'; md.angle_limit=.35
        bpy.context.view_layer.objects.active=ob; ob.select_set(True)
        try: bpy.ops.object.modifier_apply(modifier=md.name)
        except Exception: pass
        ob.select_set(False)
    return ob

def build_new(name):
    b=B(); codes=[]; bevel=.08
    def use(*cs):
        nonlocal codes; codes=list(dict.fromkeys(cs))
    if name=='ROAD_LANE_MARK':
        use('G8L'); b.box(1,0,0.01,2.0,0.18,0.02); bevel=.02
    elif name=='PARKING_STALL_MARK':
        use('G8L'); b.box(1.1,0,0.01,2.2,0.12,0.02); bevel=.02
    elif name=='BARRIER_BOLLARD':
        use('G6'); b.cyl(0,0,0,0.8,0.12,12,0); bevel=.05
    elif name=='GUARD_BOOTH':
        use('G1','G6'); b.box(0.9,0.9,1.1,1.8,1.8,2.2,0); b.box(0.9,0.9,0.05,1.6,1.6,0.1,1); bevel=.1
    elif name=='GATE_YARD_3M':
        use('G1','G6'); b.box(0.15,0.2,0.75,0.3,0.4,1.5,0); b.box(2.85,0.2,0.75,0.3,0.4,1.5,0); b.box(1.5,0.2,1.35,2.4,0.15,0.3,1); bevel=.08
    elif name=='CAR_VAN_ABANDON':
        use('G6'); b.box(2.5,1.0,0.7,5.0,2.0,1.4,0); b.box(1.5,1.0,1.6,2.2,1.8,0.9,0)
        b.cyl(1.0,0.15,0.0,0.45,0.35,10,0); b.cyl(1.0,1.85,0.0,0.45,0.35,10,0); b.cyl(4.0,0.15,0.0,0.45,0.35,10,0); b.cyl(4.0,1.85,0.0,0.45,0.35,10,0); bevel=.12
    elif name=='CAR_WRECK':
        use('G6','G7'); b.box(2.2,0.95,0.55,4.4,1.9,1.1,0); b.box(1.6,0.95,1.2,1.8,1.6,0.5,1); bevel=.14
    elif name=='FLOOR_YARD_2M':
        use('G-YARD'); b.box(1,1,0.04,2,2,0.08); bevel=.03
    elif name=='LOOT_CRATE_L':
        # small round drum — light gray, short
        use('G7L'); b.cyl(0,0,0,0.35,0.28,10,0); bevel=.05
    elif name=='LOOT_CRATE_M':
        # medium cube — mid gray
        use('G7'); b.box(0,0,0.35,0.7,0.7,0.7); bevel=.07
    elif name=='LOOT_CRATE_H':
        # large tall diamond — darkest
        use('G7H'); b.diamond(0,0,0.55,1.0,1.0,1.1); bevel=.06
    elif name=='TRASH_BIN_S':
        use('G6'); b.box(0.25,0.25,0.35,0.5,0.5,0.7); bevel=.08
    elif name=='CURB_STEP_2M':
        use('G-CURB'); b.box(1.0,0.1,0.075,2.0,0.2,0.15); bevel=.04
    else:
        raise ValueError(name)
    return make(name,b,codes,bevel)

checklist={}
for n in NEW_NAMES:
    if bpy.data.objects.get(n):
        bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)
    ob=build_new(n)
    checklist[n]={'verts':len(ob.data.vertices),'dims':[round(d,3) for d in ob.dimensions],'ok':True,'source':'new'}
for n in V23_NAMES:
    ob=bpy.data.objects.get(n)
    if not ob: checklist[n]={'ok':False,'missing':True}; continue
    checklist[n]={'verts':len(ob.data.vertices),'dims':[round(d,3) for d in ob.dimensions],'ok':True,'source':'v2.3'}

col=bpy.data.collections.get('MODULES') or bpy.data.collections.new('MODULES')
if col.name not in [c.name for c in scene.collection.children]:
    scene.collection.children.link(col)
for n in V23_NAMES+NEW_NAMES:
    ob=bpy.data.objects.get(n)
    if not ob: continue
    if ob.name not in col.objects:
        try: col.objects.link(ob)
        except Exception: pass


# r2: replace asphalt/sidewalk meshes with explicit gray so street reads
for kill in ('FLOOR_ASPHALT_2M','FLOOR_SIDEWALK_2M'):
    ob=bpy.data.objects.get(kill)
    if ob:
        bpy.data.objects.remove(ob, do_unlink=True)
# asphalt dark plate
b=B(); b.box(1,1,0.03,2,2,0.06); make('FLOOR_ASPHALT_2M',b,['G8'],.03)
b=B(); b.box(1,1,0.04,2,2,0.08); make('FLOOR_SIDEWALK_2M',b,['G8b'],.03)
checklist['FLOOR_ASPHALT_2M']={'ok':True,'source':'r2_rebuild','gray':GRAY['G8']}
checklist['FLOOR_SIDEWALK_2M']={'ok':True,'source':'r2_rebuild','gray':GRAY['G8b']}

os.makedirs(W, exist_ok=True)
with open(CHECK,'w',encoding='utf-8') as f:
    json.dump({'v23':len(V23_NAMES),'new':len(NEW_NAMES),'total':len(V23_NAMES)+len(NEW_NAMES),'items':checklist,
               'loot_shapes':{'L':'cyl light G7L','M':'cube G7','H':'diamond dark G7H'}},f,ensure_ascii=False,indent=2)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('MODULES_V3E_DONE', OUT, 'count', len(V23_NAMES)+len(NEW_NAMES))
