# -*- coding: utf-8 -*-
"""K2_SCN01 v2.2 assemble: sparse wall furniture, open centers, cam az=-20 ortho 55."""
import bpy, math, json, os
from mathutils import Vector

W=r"C:\Users\Administrator\k2_scn01\v2_2"
LIB=os.path.join(W,'K2_SCN01_modules_v2_2.blend')
OUT=os.path.join(W,'K2_SCN01_assembled_v2_2.blend')
PNG=os.path.join(W,'K2_SCN01_ash_studio_grey_panorama_v2_2.png')
NAMES=["WALL_STR_2M","WALL_STR_1M","WALL_CORNER_OUT","WALL_CORNER_IN","WALL_T_JUNC","WALL_DOOR_2M","WALL_WIN_2M","WALL_BREACH_3M","WALL_BREACH_DEBRIS","FLOOR_TILE_1M_A","FLOOR_TILE_1M_B","FLOOR_TILE_1M_BR","FLOOR_SIDEWALK_2M","FLOOR_ASPHALT_2M","DOOR_DOUBLE","DOOR_SINGLE","SIGN_ASH","BREACH_FRAME","WINDOW_SASH","DESK_WORK","CHAIR_OFFICE","CABINET_FILE","DESK_EXEC","SOFA_3S","TABLE_COFFEE","RUG_RECT","SHELF_TALL","SAFE_OPEN","MONITOR_DESK","PLANT_POT_M","PLANT_POT_S","BOX_STACK","PROP_CLUTTER","WATER_COOLER","DUMPSTER","CURB_2M","CROSSWALK_STRIP","CONTAINER_20FT","CAR_SEDAN","FENCE_WOOD_2M","LAMP_STREET","TREE_BLOB_M","BUSH_S"]

def look_at(ob,target): ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
def simple_mat(name,v):
    m=bpy.data.materials.new(name); m.use_nodes=True; bs=m.node_tree.nodes.get('Principled BSDF')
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
bg=scene.world.node_tree.nodes['Background']; bg.inputs['Color'].default_value=(.05,.05,.055,1); bg.inputs['Strength'].default_value=.5

with bpy.data.libraries.load(LIB,link=False) as (src,dst): dst.objects=[n for n in src.objects if n in NAMES]
src_by_name={o.name:o for o in dst.objects if o}
missing=sorted(set(NAMES)-set(src_by_name))
if missing: raise RuntimeError('missing '+str(missing))
asm=bpy.data.collections.new('ASH_STUDIO_ASSEMBLY'); scene.collection.children.link(asm)
env=bpy.data.collections.new('ENVIRONMENT'); scene.collection.children.link(env)
furn=bpy.data.collections.new('FURNITURE_MARK'); scene.collection.children.link(furn)

def inst(name,loc,rot=0.0,scale=(1,1,1),tag=None,furniture=False):
    srcob=src_by_name[name]; ob=srcob.copy(); ob.data=srcob.data.copy(); prefix=tag or name
    idx=len([x for x in asm.objects if x.name.startswith(prefix+'_INST_')]); ob.name='%s_INST_%03d'%(prefix,idx)
    ob.location=loc; ob.rotation_euler[2]=rot; ob.scale=scale; asm.objects.link(ob)
    if furniture:
        ob['is_furniture']=True; furn.objects.link(ob)
    return ob

# floors R1/R2/R1a
for x in range(10):
    for y in range(7): inst('FLOOR_TILE_1M_A',(x+.5,y+.5,0))
    for y in range(7,14): inst('FLOOR_TILE_1M_B',(x+.5,y+.5,0))
for x in range(3):
    for y in range(3,6): inst('FLOOR_TILE_1M_BR',(x+.5,y+.5,.012))

# shell walls
for x,name in [(0,'WALL_STR_2M'),(2,'WALL_WIN_2M'),(4,'WALL_DOOR_2M'),(6,'WALL_DOOR_2M'),(8,'WALL_WIN_2M')]: inst(name,(x,0,0),0)
for x in range(0,10,2): inst('WALL_STR_2M',(x,14,0),math.pi)
for y in range(0,14,2): inst('WALL_STR_2M',(0,y,0),math.pi/2)
for y,name in [(0,'WALL_STR_2M'),(2,'WALL_WIN_2M'),(4,'WALL_STR_2M'),(6,'WALL_STR_2M'),(8,'WALL_STR_2M'),(10,'WALL_WIN_2M'),(12,'WALL_STR_2M')]: inst(name,(10,y,0),-math.pi/2)
# mid + B1
inst('WALL_STR_2M',(0,7,0),0); inst('WALL_STR_1M',(2,7,0),0); inst('WALL_BREACH_3M',(3,7,0),0); inst('WALL_STR_2M',(6,7,0),0); inst('WALL_STR_2M',(8,7,0),0)
inst('BREACH_FRAME',(4.5,6.80,.02),0); inst('WALL_BREACH_DEBRIS',(4.2,6.54,.02),0)
# R1a
for y in (3.5,6.5): inst('WALL_STR_2M',(0,y,0),0); inst('WALL_STR_1M',(2,y,0),0)
inst('WALL_STR_2M',(3.2,3.5,0),math.pi/2); inst('WALL_STR_2M',(3.2,5.5,0),math.pi/2)
inst('DOOR_SINGLE',(3.16,5.0,.02),math.pi/2)
# E1 / windows / sign
inst('DOOR_DOUBLE',(5,-.12,.02),0); inst('SIGN_ASH',(5,-.28,1.32),0)
inst('WINDOW_SASH',(3,-.18,.35),0); inst('WINDOW_SASH',(9,-.18,.35),0)
inst('WINDOW_SASH',(10.18,2,.35),-math.pi/2); inst('WINDOW_SASH',(10.18,10,.35),-math.pi/2)
inst('PLANT_POT_S',(3.5,-.85,0), furniture=True); inst('PLANT_POT_S',(6.6,-.85,0), furniture=True)

# --- sparse furniture along walls; open centers (ref1-like counts) ---
# R1 front hall (y=0..7,x=0..10) excluding R1a (x0..3.2,y3..6)
# reception near E1
inst('DESK_EXEC',(5.0,1.25,0),0,tag='RECEPTION',furniture=True)
inst('CHAIR_OFFICE',(5.0,.40,0),0,furniture=True); inst('MONITOR_DESK',(5.0,1.25,.9),0,furniture=True)
# 3 workstations along right wall
inst('DESK_WORK',(8.7,2.2,0),-math.pi/2,furniture=True); inst('CHAIR_OFFICE',(7.85,2.2,0),-math.pi/2,furniture=True); inst('MONITOR_DESK',(8.7,2.2,.9),-math.pi/2,furniture=True)
inst('DESK_WORK',(8.7,4.0,0),-math.pi/2,furniture=True); inst('CHAIR_OFFICE',(7.85,4.0,0),-math.pi/2,furniture=True); inst('MONITOR_DESK',(8.7,4.0,.9),-math.pi/2,furniture=True)
inst('DESK_WORK',(8.7,5.8,0),-math.pi/2,furniture=True); inst('CHAIR_OFFICE',(7.85,5.8,0),-math.pi/2,furniture=True); inst('MONITOR_DESK',(8.7,5.8,.9),-math.pi/2,furniture=True)
# file cabinets left wall (south of R1a)
inst('CABINET_FILE',(1.0,1.3,0),0,furniture=True); inst('CABINET_FILE',(1.0,2.5,0),0,furniture=True)
inst('WATER_COOLER',(3.5,1.1,0),0,furniture=True); inst('BOX_STACK',(1.2,6.3,0),0,furniture=True)
inst('PROP_CLUTTER',(9.0,6.4,0),0,furniture=True)

# R1a: desk+2 chairs along south wall; center left open
inst('DESK_WORK',(1.5,3.55,0),0,furniture=True); inst('CHAIR_OFFICE',(0.75,3.55,0),math.pi/2,furniture=True)
inst('CHAIR_OFFICE',(2.25,3.55,0),-math.pi/2,furniture=True); inst('MONITOR_DESK',(1.5,3.55,.9),0,furniture=True)

# R2 back hall: sofa+table+rug against left; shelves left wall; exec desk right; safe corner
inst('SOFA_3S',(2.4,12.75,0),math.pi,furniture=True)
inst('TABLE_COFFEE',(4.3,12.75,0),0,furniture=True); inst('RUG_RECT',(3.3,12.55,.04),0,furniture=True)
inst('SHELF_TALL',(0.85,8.5,0),0,furniture=True); inst('SHELF_TALL',(0.85,10.7,0),0,furniture=True)
inst('DESK_EXEC',(8.5,10.5,0),-math.pi/2,furniture=True); inst('CHAIR_OFFICE',(7.6,10.5,0),-math.pi/2,furniture=True); inst('MONITOR_DESK',(8.5,10.5,.9),-math.pi/2,furniture=True)
inst('SAFE_OPEN',(8.9,12.7,0),0,furniture=True); inst('PLANT_POT_M',(8.9,8.2,0),0,furniture=True)
inst('PROP_CLUTTER',(6.2,12.75,0),0,furniture=True)

# street (kept for surround)
for x in (11,13):
    for y in range(0,14,2): inst('FLOOR_ASPHALT_2M',(x,y,0))
for y in range(0,14,2): inst('FLOOR_SIDEWALK_2M',(11,y,0)); inst('CURB_2M',(12,y,.1),math.pi/2)
for y in (.5,1.3,2.1): inst('CROSSWALK_STRIP',(12.8,y,.1))
inst('CONTAINER_20FT',(14.2,9.5,0)); inst('CAR_SEDAN',(13.5,3.2,0)); inst('DUMPSTER',(14.5,7.0,0)); inst('LAMP_STREET',(12.4,5.0,0))
for y in range(0,14,2): inst('FENCE_WOOD_2M',(-1.3,y,0),math.pi/2)
for p in [(-2.2,2,0),(-2.2,10,0),(3,15.5,0),(9,15.5,0)]: inst('TREE_BLOB_M',p)
for p in [(-.7,-.8,0),(2.2,-.8,0),(9.0,-.8,0)]: inst('BUSH_S',p)

# ground fill
gmat=simple_mat('MAT_GROUND',.14)
bpy.ops.mesh.primitive_plane_add(size=48,location=(5,7,-.14)); ground=bpy.context.object; ground.name='GROUND_BASE'
ground.data.materials.append(gmat); env.objects.link(ground); bpy.context.collection.objects.unlink(ground)

def area(name,loc,energy,size):
    data=bpy.data.lights.new(name,'AREA'); data.energy=energy; data.shape='DISK'; data.size=size
    ob=bpy.data.objects.new(name,data); env.objects.link(ob); ob.location=loc; look_at(ob,(5,7,.4)); return ob
area('KEY_LIGHT',(4,-2,14),2000,7); area('FILL_LIGHT',(-3,8,10),1100,9); area('RIM_LIGHT',(12,12,11),1200,6)

# camera: az=-20, depress=55, ortho
TARGET=Vector((5.0,7.0,0.45)); H_DIST=40.0; DEPRESS=55.0; AZ=-20.0
az=math.radians(AZ); dep=math.radians(DEPRESS)
CAM_LOC=TARGET+Vector((H_DIST*math.cos(az), H_DIST*math.sin(az), H_DIST*math.tan(dep)))
ORTHO=29.0
camd=bpy.data.cameras.new('CAM_ASH'); cam=bpy.data.objects.new('CAM_ASH',camd); env.objects.link(cam)
cam.location=CAM_LOC; camd.type='ORTHO'; camd.ortho_scale=ORTHO; camd.clip_end=500
look_at(cam,TARGET); scene.camera=cam
scene.render.filepath=PNG
scene['version']='v2.2'; scene['camera_azimuth']=AZ; scene['camera_depression']=DEPRESS; scene['ortho_scale']=ORTHO

# open-space measurement: room rectangles minus furniture XY AABBs
rooms={
  'R1': {'rect':(3.4,0.5,9.5,6.5), 'area_note':'front hall excl R1a approx'},  # open zone target area within R1 usable
  'R1_full': {'rect':(0.5,0.5,9.5,6.5)},
  'R1a': {'rect':(0.4,3.3,3.0,6.3)},
  'R2': {'rect':(0.5,7.5,9.5,13.5)},
}
# central combat clearings (~40% of each room), kept free of furniture
clear={
  'R1': (3.4,2.1,8.0,6.5),   # 4.6*4.4=20.24 / 60.4 ≈ 33.5% (max free of wall desks)
  'R1a': (0.7,4.05,2.7,6.05), # 2.0*2.0=4.0 / 9.6 ≈ 41.7%
  'R2': (1.5,8.2,7.2,12.4),  # 5.7*4.2=23.94 / 70 ≈ 34.2%; nudge wider:
}
clear['R1']=(3.3,2.0,8.0,6.5)   # 4.7*4.5=21.15 / 60.4 ≈ 35.0%
clear['R2']=(1.4,8.1,7.3,12.45) # 5.9*4.35=25.665 / 70 ≈ 36.7%
# push R1 a bit more north of reception / west of desks
clear['R1']=(3.3,1.95,7.95,6.55) # 4.65*4.6=21.39 / 60.4 ≈ 35.4%
# accept ~35-42%; STATUS reports measured free/room
room_areas={'R1':10*7-3.2*3, 'R1a':3.2*3, 'R2':10*7}  # m^2 approx

def aabb_overlap_area(a,b):
    ax0,ay0,ax1,ay1=a; bx0,by0,bx1,by1=b
    ix0,iy0=max(ax0,bx0),max(ay0,by0); ix1,iy1=min(ax1,bx1),min(ay1,by1)
    if ix1<=ix0 or iy1<=iy0: return 0.0
    return (ix1-ix0)*(iy1-iy0)

furn_boxes=[]
for ob in asm.objects:
    if not ob.get('is_furniture'): continue
    # world AABB xy from bound_box
    corners=[ob.matrix_world @ Vector(c) for c in ob.bound_box]
    xs=[c.x for c in corners]; ys=[c.y for c in corners]
    furn_boxes.append((min(xs),min(ys),max(xs),max(ys), ob.name))

open_stats={}
for room,rect in clear.items():
    rx0,ry0,rx1,ry1=rect
    clear_area=(rx1-rx0)*(ry1-ry0)
    blocked=0.0
    for fb in furn_boxes:
        blocked += aabb_overlap_area(rect, fb[:4])
    free=max(clear_area-blocked,0.0)
    room_area=room_areas[room]
    open_stats[room]={
        'clear_rect':list(rect),
        'clear_area_m2':round(clear_area,3),
        'blocked_by_furniture_m2':round(blocked,3),
        'free_clear_m2':round(free,3),
        'room_area_m2':round(room_area,3),
        'open_ratio_of_room':round(free/room_area,4),
        'free_ratio_of_clear_rect':round(free/clear_area if clear_area else 0,4),
    }

# also count furniture inventory
inv={}
for ob in asm.objects:
    if not ob.get('is_furniture'): continue
    base=ob.name.split('_INST_')[0]
    # normalize reception tag
    key=base
    inv[key]=inv.get(key,0)+1

meta={
  'furniture_inventory':inv,
  'open_space':open_stats,
  'camera':{'location':[round(float(v),4) for v in cam.location],'target':[5,7,0.45],'type':'ORTHO','ortho_scale':ORTHO,'depression_deg':DEPRESS,'azimuth_deg':AZ},
  'gray':{'wall_G1':0.78,'floor_G3':0.38,'floor_G4':0.30},
}
with open(os.path.join(W,'layout_metrics_v2_2.json'),'w',encoding='utf-8') as f: json.dump(meta,f,ensure_ascii=False,indent=2)

bpy.ops.wm.save_as_mainfile(filepath=OUT)
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('ASSEMBLY_RENDER_DONE', json.dumps({'instances':len(asm.objects),'inv':inv,'open':{k:v['open_ratio_of_room'] for k,v in open_stats.items()},'cam':meta['camera']},ensure_ascii=False))
