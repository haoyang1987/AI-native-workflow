# -*- coding: utf-8 -*-
"""K2_SCN01 v3e: assemble irregular SHTR street block from modules_v3e; render 55° ortho panorama."""
import bpy, math, json, os
from mathutils import Vector

W=r"C:\Users\Administrator\k2_scn01\v3e_build"
LIB=os.path.join(W,'K2_SCN01_modules_v3e.blend')
OUT=os.path.join(W,'K2_SCN01_assembled_v3e.blend')
PNG=os.path.join(W,'K2_SCN01_street_grey_panorama_v3e.png')
META=os.path.join(W,'layout_metrics_v3e.json')

ALL=[
 "WALL_STR_2M","WALL_STR_1M","WALL_CORNER_OUT","WALL_CORNER_IN","WALL_T_JUNC","WALL_DOOR_2M","WALL_WIN_2M","WALL_BREACH_3M","WALL_BREACH_DEBRIS",
 "FLOOR_TILE_1M_A","FLOOR_TILE_1M_B","FLOOR_TILE_1M_BR","FLOOR_SIDEWALK_2M","FLOOR_ASPHALT_2M",
 "DOOR_DOUBLE","DOOR_SINGLE","SIGN_ASH","BREACH_FRAME","WINDOW_SASH",
 "DESK_WORK","CHAIR_OFFICE","CABINET_FILE","DESK_EXEC","SOFA_3S","TABLE_COFFEE","RUG_RECT","SHELF_TALL","SAFE_OPEN","MONITOR_DESK","PLANT_POT_M","PLANT_POT_S","BOX_STACK","PROP_CLUTTER","WATER_COOLER","DUMPSTER",
 "CURB_2M","CROSSWALK_STRIP","CONTAINER_20FT","CAR_SEDAN","FENCE_WOOD_2M","LAMP_STREET","TREE_BLOB_M","BUSH_S",
 "ROAD_LANE_MARK","PARKING_STALL_MARK","BARRIER_BOLLARD","GUARD_BOOTH","GATE_YARD_3M",
 "CAR_VAN_ABANDON","CAR_WRECK","FLOOR_YARD_2M","LOOT_CRATE_L","LOOT_CRATE_M","LOOT_CRATE_H","TRASH_BIN_S"
]

def look_at(ob,target): ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
def simple_mat(name,v):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(v,v,v,1); bs.inputs['Roughness'].default_value=.5; return m

bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene; scene.unit_settings.system='METRIC'
try: scene.render.engine='BLENDER_EEVEE'
except Exception:
    try: scene.render.engine='BLENDER_EEVEE_NEXT'
    except Exception: pass
scene.render.resolution_x=1920; scene.render.resolution_y=1080; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'; scene.render.image_settings.color_mode='RGB'
scene.world=bpy.data.worlds.new('WORLD_GREY'); scene.world.use_nodes=True
bg=scene.world.node_tree.nodes['Background']; bg.inputs['Color'].default_value=(.05,.05,.055,1); bg.inputs['Strength'].default_value=.55

with bpy.data.libraries.load(LIB,link=False) as (src,dst):
    dst.objects=[n for n in src.objects if n in ALL]
src_by={o.name:o for o in dst.objects if o}
missing=sorted(set(ALL)-set(src_by))
if missing: raise RuntimeError('missing modules '+str(missing))

asm=bpy.data.collections.new('STREET_ASSEMBLY'); scene.collection.children.link(asm)
env=bpy.data.collections.new('ENVIRONMENT'); scene.collection.children.link(env)
furn=bpy.data.collections.new('FURNITURE_MARK'); scene.collection.children.link(furn)
lootc=bpy.data.collections.new('LOOT_MARK'); scene.collection.children.link(lootc)

def inst(name,loc,rot=0.0,scale=(1,1,1),tag=None,furniture=False,loot=False):
    srcob=src_by[name]; ob=srcob.copy(); ob.data=srcob.data.copy()
    prefix=tag or name
    idx=len([x for x in asm.objects if x.name.startswith(prefix+'_INST_')])
    ob.name='%s_INST_%03d'%(prefix,idx)
    ob.location=loc; ob.rotation_euler[2]=rot; ob.scale=scale
    asm.objects.link(ob)
    if furniture:
        ob['is_furniture']=True
        try: furn.objects.link(ob)
        except Exception: pass
    if loot:
        ob['is_loot']=True
        try: lootc.objects.link(ob)
        except Exception: pass
    return ob

def wall_seg(x0,y0,x1,y1,z=0):
    """Place WALL_STR along segment (approx 2m chunks)."""
    dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy)
    if L<0.1: return
    ang=math.atan2(dy,dx)
    n=max(1,int(round(L/2.0)))
    step=L/n
    for i in range(n):
        t=(i+0.5)*step
        inst('WALL_STR_2M',(x0+math.cos(ang)*t, y0+math.sin(ang)*t, z), ang)

def floor_fill(x0,y0,x1,y1,kind='A',z=0.0,step=1.0):
    name={'A':'FLOOR_TILE_1M_A','B':'FLOOR_TILE_1M_B','BR':'FLOOR_TILE_1M_BR',
          'SW':'FLOOR_SIDEWALK_2M','AS':'FLOOR_ASPHALT_2M','YD':'FLOOR_YARD_2M'}[kind]
    st=2.0 if kind in ('SW','AS','YD') else step
    x=x0
    while x < x1-0.01:
        y=y0
        while y < y1-0.01:
            cx=min(x+st/2, x1-0.01); cy=min(y+st/2, y1-0.01)
            # clamp center inside
            cx=max(x0+0.05, min(cx, x1-0.05)); cy=max(y0+0.05, min(cy, y1-0.05))
            inst(name,(cx,cy,z))
            y+=st
        x+=st

# ========== GROUND / STREETS (irregular) ==========
# large asphalt bands (non-rect)
for band in [
    (-4,-3,28,2,'AS'),   # south street
    (-4,8,0,18,'AS'),    # west alley
    (8,30,34,35,'AS'),   # north street
    (28,8,40,22,'AS'),   # east street
    (26,26,38,34,'AS'),  # NE parking approach
]:
    floor_fill(*band)
# sidewalk / yard pads
for band in [
    (1,1,20,8,'SW'),
    (2,16,16,22,'SW'),
    (22,10,34,20,'SW'),
    (-3.5,9,-1.0,17,'SW'),
]:
    floor_fill(*band)
for band in [
    (14,14,21,19,'YD'),  # police yard
    (28,28,36,34,'YD'),  # north parking
]:
    floor_fill(*band)

# lane marks / parking
for i,x in enumerate([4,8,12,16,20]):
    inst('ROAD_LANE_MARK',(x,-1.2,0.02),0)
for i in range(4):
    inst('PARKING_STALL_MARK',(29+i*2.0,30.5,0.02), math.radians(55))
for i in range(3):
    inst('CROSSWALK_STRIP',(10+i*0.7,-0.5,0.05))

# ========== ⑦ v2.3 MAIN HOUSE at origin offset (12,0) — frozen layout ==========
OX,OY=12.0,0.0
for x in range(10):
    for y in range(7): inst('FLOOR_TILE_1M_A',(OX+x+.5,OY+y+.5,0))
    for y in range(7,14): inst('FLOOR_TILE_1M_B',(OX+x+.5,OY+y+.5,0))
for x in range(3):
    for y in range(3,6): inst('FLOOR_TILE_1M_BR',(OX+x+.5,OY+y+.5,.012))
# walls
for x,name in [(0,'WALL_STR_2M'),(2,'WALL_WIN_2M'),(4,'WALL_DOOR_2M'),(6,'WALL_DOOR_2M'),(8,'WALL_WIN_2M')]:
    inst(name,(OX+x,OY+0,0),0)
for x in range(0,10,2): inst('WALL_STR_2M',(OX+x,OY+14,0),math.pi)
for y in range(0,14,2): inst('WALL_STR_2M',(OX+0,OY+y,0),math.pi/2)
for y,name in [(0,'WALL_STR_2M'),(2,'WALL_WIN_2M'),(4,'WALL_STR_2M'),(6,'WALL_STR_2M'),(8,'WALL_STR_2M'),(10,'WALL_WIN_2M'),(12,'WALL_STR_2M')]:
    inst(name,(OX+10,OY+y,0),-math.pi/2)
inst('WALL_STR_2M',(OX+0,OY+7,0),0); inst('WALL_STR_1M',(OX+2,OY+7,0),0)
inst('WALL_BREACH_3M',(OX+3,OY+7,0),0); inst('WALL_STR_2M',(OX+6,OY+7,0),0); inst('WALL_STR_2M',(OX+8,OY+7,0),0)
inst('BREACH_FRAME',(OX+4.5,OY+6.80,.02),0); inst('WALL_BREACH_DEBRIS',(OX+4.2,OY+6.54,.02),0)
for y in (3.5,6.5):
    inst('WALL_STR_2M',(OX+0,OY+y,0),0); inst('WALL_STR_1M',(OX+2,OY+y,0),0)
inst('WALL_STR_2M',(OX+3.2,OY+3.5,0),math.pi/2); inst('WALL_STR_2M',(OX+3.2,OY+5.5,0),math.pi/2)
inst('DOOR_SINGLE',(OX+3.16,OY+5.0,.02),math.pi/2)
inst('DOOR_DOUBLE',(OX+5,OY-.12,.02),0); inst('SIGN_ASH',(OX+5,OY-.28,1.32),0)
inst('WINDOW_SASH',(OX+3,OY-.18,.35),0); inst('WINDOW_SASH',(OX+9,OY-.18,.35),0)
inst('WINDOW_SASH',(OX+10.18,OY+2,.35),-math.pi/2); inst('WINDOW_SASH',(OX+10.18,OY+10,.35),-math.pi/2)
# furniture v2.3 sparse
inst('DESK_EXEC',(OX+5.0,OY+1.25,0),0,furniture=True)
inst('CHAIR_OFFICE',(OX+5.0,OY+.40,0),0,furniture=True); inst('MONITOR_DESK',(OX+5.0,OY+1.25,.9),0,furniture=True)
for yy in (2.2,4.0,5.8):
    inst('DESK_WORK',(OX+9.15,OY+yy,0),-math.pi/2,furniture=True)
    inst('CHAIR_OFFICE',(OX+8.35,OY+yy,0),-math.pi/2,furniture=True)
    inst('MONITOR_DESK',(OX+9.15,OY+yy,.9),-math.pi/2,furniture=True)
inst('CABINET_FILE',(OX+1.0,OY+1.3,0),0,furniture=True); inst('CABINET_FILE',(OX+1.0,OY+2.5,0),0,furniture=True)
inst('WATER_COOLER',(OX+3.5,OY+1.1,0),0,furniture=True)
inst('DESK_WORK',(OX+1.5,OY+3.55,0),0,furniture=True); inst('CHAIR_OFFICE',(OX+0.75,OY+3.55,0),math.pi/2,furniture=True)
inst('CHAIR_OFFICE',(OX+2.25,OY+3.55,0),-math.pi/2,furniture=True); inst('MONITOR_DESK',(OX+1.5,OY+3.55,.9),0,furniture=True)
inst('SOFA_3S',(OX+2.4,OY+12.95,0),math.pi,furniture=True)
inst('TABLE_COFFEE',(OX+4.4,OY+12.95,0),0,furniture=True); inst('RUG_RECT',(OX+3.4,OY+12.85,.04),0,furniture=True)
inst('SHELF_TALL',(OX+0.70,OY+8.5,0),0,furniture=True); inst('SHELF_TALL',(OX+0.70,OY+10.7,0),0,furniture=True)
inst('DESK_EXEC',(OX+9.0,OY+10.5,0),-math.pi/2,furniture=True); inst('CHAIR_OFFICE',(OX+8.2,OY+10.5,0),-math.pi/2,furniture=True)
inst('MONITOR_DESK',(OX+9.0,OY+10.5,.9),-math.pi/2,furniture=True)
inst('SAFE_OPEN',(OX+9.1,OY+12.85,0),0,furniture=True)
# mid loot in house
inst('LOOT_CRATE_M',(OX+4.2,OY+2.2,0),0,loot=True)
inst('LOOT_CRATE_M',(OX+2.2,OY+9.2,0),0,loot=True)
inst('LOOT_CRATE_L',(OX+6.5,OY+11.5,0),0,loot=True)

# ========== ④ POLICE (multi-room, cutaway) approx bbox 2..16 x 17..29 ==========
# footprint irregular-ish rectangle clusters
floor_fill(3,18,15,28,'A')
# outer walls (cutaway, no roof)
wall_seg(3,18,15,17.5); wall_seg(15,17.5,16,22); wall_seg(16,22,15,28); wall_seg(15,28,8,29); wall_seg(8,29,3,25); wall_seg(3,25,2,20); wall_seg(2,20,3,18)
# interior partitions: corridor + rooms
wall_seg(8,18.2,8,24); wall_seg(8,24,14.8,24); wall_seg(11,17.8,11,24)
wall_seg(8,21,4,21); wall_seg(3.2,24.5,8,24.5); wall_seg(11,24,11,28)
# doors
inst('DOOR_SINGLE',(8.0,20.0,0.02),math.pi/2)  # lobby
inst('DOOR_SINGLE',(10.0,24.0,0.02),0)
inst('DOOR_SINGLE',(11.0,26.0,0.02),math.pi/2)
inst('GATE_YARD_3M',(17.2,14.0,0),0)
inst('GUARD_BOOTH',(15.5,14.5,0),0)
# lobby furniture
inst('DESK_EXEC',(6.0,19.2,0),0,furniture=True); inst('CHAIR_OFFICE',(5.2,19.2,0),0,furniture=True)
inst('CHAIR_OFFICE',(6.8,19.2,0),0,furniture=True); inst('RUG_RECT',(6.0,19.5,.04),0,furniture=True)
inst('MONITOR_DESK',(6.0,19.2,.9),0,furniture=True)
# big office
for i,xx in enumerate([11.5,12.8,14.0]):
    inst('DESK_WORK',(xx,19.0,0),0,furniture=True)
    inst('CHAIR_OFFICE',(xx,18.3,0),0,furniture=True)
    inst('MONITOR_DESK',(xx,19.0,.9),0,furniture=True)
inst('CABINET_FILE',(14.2,22.5,0),0,furniture=True)
# interrogation
inst('TABLE_COFFEE',(5.5,22.5,0),0,furniture=True); inst('CHAIR_OFFICE',(4.8,22.5,0),0,furniture=True); inst('CHAIR_OFFICE',(6.2,22.5,0),0,furniture=True)
# monitor room (high loot)
inst('SHELF_TALL',(12.5,25.5,0),0,furniture=True); inst('SHELF_TALL',(13.8,25.5,0),0,furniture=True)
inst('MONITOR_DESK',(12.5,27.0,.9),0,furniture=True); inst('MONITOR_DESK',(13.8,27.0,.9),0,furniture=True)
inst('SAFE_OPEN',(14.2,27.5,0),0,furniture=True)
inst('LOOT_CRATE_H',(9.2,27.2,0),0,loot=True)
inst('LOOT_CRATE_M',(13.2,27.0,0),0,loot=True)
# locker
inst('CABINET_FILE',(4.5,26.0,0),0,furniture=True); inst('CABINET_FILE',(5.5,26.0,0),0,furniture=True)
inst('BOX_STACK',(6.5,26.5,0),0,furniture=True)
inst('LOOT_CRATE_M',(5.5,19.0,0),0,loot=True)
inst('LOOT_CRATE_M',(12.8,19.2,0),0,loot=True)

# ========== ⑤ WAREHOUSE (shelf hall + side rooms) ~24..38 x 6..18 ==========
floor_fill(24.5,7,37,17,'B')
wall_seg(24,8,36,6); wall_seg(36,6,38,16); wall_seg(38,16,26,18); wall_seg(26,18,24,8)
# internal: long shelves + offset door rooms
wall_seg(32,7.5,32,16.5); wall_seg(32,12,37,11.2)
inst('DOOR_SINGLE',(32,10.5,0.02),math.pi/2)
inst('DOOR_SINGLE',(32,14.0,0.02),math.pi/2)
inst('DOOR_SINGLE',(25.4,12.5,0.02),0)  # west entry offset
for i in range(4):
    x=26.5+i*2.2
    inst('SHELF_TALL',(x,10.5,0),0,furniture=True)
    inst('SHELF_TALL',(x,13.5,0),0,furniture=True)
for i in range(4):
    inst('BOX_STACK',(27+i*2.0,11.5,0),0,furniture=True)
inst('PROP_CLUTTER',(28,14.5,0),0,furniture=True); inst('PROP_CLUTTER',(30,9.5,0),0,furniture=True); inst('PROP_CLUTTER',(34,15,0),0,furniture=True)
# side room A high
inst('SHELF_TALL',(34.5,9.0,0),0,furniture=True); inst('SHELF_TALL',(36.0,9.0,0),0,furniture=True)
inst('BOX_STACK',(34.5,10.2,0),0,furniture=True); inst('SAFE_OPEN',(36.2,10.5,0),0,furniture=True)
inst('LOOT_CRATE_H',(28.0,11.0,0),0,loot=True)
inst('LOOT_CRATE_H',(34.8,9.2,0),0,loot=True)
# side room B mid
inst('DESK_WORK',(34.5,13.5,0),0,furniture=True); inst('BOX_STACK',(36.0,13.5,0),0,furniture=True); inst('BOX_STACK',(36.0,14.8,0),0,furniture=True)
inst('LOOT_CRATE_M',(34.2,14.2,0),0,loot=True)

# ========== ⑥ CLINIC three small rooms ~0..10 x 3..11 ==========
floor_fill(0.5,4,9.5,10,'BR')
wall_seg(0,4,9,3); wall_seg(9,3,10,10); wall_seg(10,10,1,11); wall_seg(1,11,0,4)
wall_seg(4.5,3.8,5,10.2); wall_seg(5,7,9.5,6.5)
inst('DOOR_SINGLE',(5.0,6.0,0.02),math.pi/2)
inst('DOOR_SINGLE',(7.0,6.6,0.02),0)
inst('DOOR_SINGLE',(4.8,3.7,0.02),0)  # street door
# waiting
inst('SOFA_3S',(2.2,5.5,0),0,furniture=True); inst('TABLE_COFFEE',(3.2,6.5,0),0,furniture=True); inst('CHAIR_OFFICE',(1.5,6.8,0),0,furniture=True)
inst('LOOT_CRATE_L',(2.2,5.5,0.01),0.3,loot=True)
# consult
inst('DESK_WORK',(7.0,5.0,0),0,furniture=True); inst('CHAIR_OFFICE',(7.0,4.3,0),0,furniture=True); inst('MONITOR_DESK',(7.0,5.0,.9),0,furniture=True)
inst('LOOT_CRATE_M',(7.5,8.5,0),0,loot=True)
# pharmacy
inst('CABINET_FILE',(6.5,8.2,0),0,furniture=True); inst('CABINET_FILE',(7.5,8.2,0),0,furniture=True); inst('SHELF_TALL',(8.5,8.5,0),0,furniture=True)

# ========== street props ==========
inst('CAR_VAN_ABANDON',(34,18.5,0),math.radians(-15))
inst('CAR_WRECK',(36.5,20.0,0),math.radians(40))
inst('CAR_SEDAN',(30,31.5,0),math.radians(50))
inst('DUMPSTER',(22,5,0),0)
inst('TRASH_BIN_S',(3,12,0),0); inst('TRASH_BIN_S',(25,20,0),0)
for p in [(7,32,0),(18,34,0),(26,34.2,0),(0,15,0),(-3,22,0),(23,4,0),(38,25,0),(-2,5,0)]:
    inst('TREE_BLOB_M',p)
for p in [(11,-1.5,0),(15,-1.2,0),(2,2,0),(20,16,0)]:
    inst('BUSH_S',p)
for p in [(5,-2,0),(16,32,0),(35,15,0),(-2,12,0)]:
    inst('LAMP_STREET',p)
for p in [(15,14,0),(19,14,0),(21,16,0),(14,18,0)]:
    inst('BARRIER_BOLLARD',p)
# west alley dead-end clutter
inst('CONTAINER_20FT',(-2.5,13.5,0),math.pi/2)
inst('LOOT_CRATE_L',(-3.0,14.5,0),0,loot=True)

# ground plane
gmat=simple_mat('MAT_GROUND',.12)
bpy.ops.mesh.primitive_plane_add(size=80,location=(16,14,-.18)); ground=bpy.context.object; ground.name='GROUND_BASE'
ground.data.materials.append(gmat); env.objects.link(ground)
try: bpy.context.collection.objects.unlink(ground)
except Exception: pass

def area(name,loc,energy,size,look=(16,14,.4)):
    data=bpy.data.lights.new(name,'AREA'); data.energy=energy; data.shape='DISK'; data.size=size
    ob=bpy.data.objects.new(name,data); env.objects.link(ob); ob.location=loc; look_at(ob,look); return ob
area('KEY_LIGHT',(10,0,22),3200,10); area('FILL_LIGHT',(-2,18,16),1800,12); area('RIM_LIGHT',(30,28,18),2000,9)

# camera: az=-20, depress=55, ortho; suggested target/ortho
TARGET=Vector((16.0,14.0,0.5)); H_DIST=55.0; DEPRESS=55.0; AZ=-20.0
az=math.radians(AZ); dep=math.radians(DEPRESS)
CAM_LOC=TARGET+Vector((H_DIST*math.cos(az), H_DIST*math.sin(az), H_DIST*math.tan(dep)))
ORTHO=52.0
camd=bpy.data.cameras.new('CAM_V3E'); cam=bpy.data.objects.new('CAM_V3E',camd); env.objects.link(cam)
cam.location=CAM_LOC; camd.type='ORTHO'; camd.ortho_scale=ORTHO; camd.clip_end=800
look_at(cam,TARGET); scene.camera=cam
scene.render.filepath=PNG
scene['version']='v3e'; scene['camera_azimuth']=AZ; scene['camera_depression']=DEPRESS; scene['ortho_scale']=ORTHO

# inventory
inv={}; loot_inv={}
for ob in asm.objects:
    base=ob.name.split('_INST_')[0]
    if ob.get('is_furniture'): inv[base]=inv.get(base,0)+1
    if ob.get('is_loot'): loot_inv[base]=loot_inv.get(base,0)+1

meta={
  'version':'v3e',
  'instances':len(asm.objects),
  'furniture_inventory':inv,
  'loot_inventory':loot_inv,
  'buildings':{
    'main_house_v2_3':{'origin':[OX,OY],'size':[10,14],'frozen':True},
    'police':{'approx_bbox':[2,17,16,29],'rooms':['lobby','corridor','office','interrogation','monitor','locker']},
    'warehouse':{'approx_bbox':[24,6,38,18],'rooms':['shelf_hall','side_A','side_B']},
    'clinic':{'approx_bbox':[0,3,10,11],'rooms':['waiting','consult','pharmacy']},
  },
  'camera':{'location':[round(float(v),4) for v in cam.location],'target':[16,14,0.5],'type':'ORTHO','ortho_scale':ORTHO,'depression_deg':DEPRESS,'azimuth_deg':AZ},
  'gray':{'wall_G1':0.78,'wall_G2':0.66,'floor_G3':0.38,'floor_G4':0.30},
  'notes':'enemy paths not modeled (schematic only); no textures; cutaway no roofs',
}
with open(META,'w',encoding='utf-8') as f: json.dump(meta,f,ensure_ascii=False,indent=2)

os.makedirs(W,exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('ASSEMBLY_RENDER_DONE', json.dumps({'instances':len(asm.objects),'loot':loot_inv,'cam':meta['camera']},ensure_ascii=False))
