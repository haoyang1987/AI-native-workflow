# -*- coding: utf-8 -*-
"""K2_SCN01 v2.1 assemble: same layout, denser furniture, camera closer to ref1."""
import bpy, math, os
from mathutils import Vector

W=r"C:\Users\Administrator\k2_scn01\v2_1"
LIB=os.path.join(W,'K2_SCN01_modules_v2_1.blend')
OUT=os.path.join(W,'K2_SCN01_assembled_v2_1.blend')
PNG=os.path.join(W,'K2_SCN01_ash_studio_grey_panorama_v2_1.png')
NAMES=["WALL_STR_2M","WALL_STR_1M","WALL_CORNER_OUT","WALL_CORNER_IN","WALL_T_JUNC","WALL_DOOR_2M","WALL_WIN_2M","WALL_BREACH_3M","WALL_BREACH_DEBRIS","FLOOR_TILE_1M_A","FLOOR_TILE_1M_B","FLOOR_TILE_1M_BR","FLOOR_SIDEWALK_2M","FLOOR_ASPHALT_2M","DOOR_DOUBLE","DOOR_SINGLE","SIGN_ASH","BREACH_FRAME","WINDOW_SASH","DESK_WORK","CHAIR_OFFICE","CABINET_FILE","DESK_EXEC","SOFA_3S","TABLE_COFFEE","RUG_RECT","SHELF_TALL","SAFE_OPEN","MONITOR_DESK","PLANT_POT_M","PLANT_POT_S","BOX_STACK","PROP_CLUTTER","WATER_COOLER","DUMPSTER","CURB_2M","CROSSWALK_STRIP","CONTAINER_20FT","CAR_SEDAN","FENCE_WOOD_2M","LAMP_STREET","TREE_BLOB_M","BUSH_S"]

def look_at(ob,target): ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
def simple_mat(name,v):
    m=bpy.data.materials.new(name); m.use_nodes=True; bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(v,v,v,1); bs.inputs['Roughness'].default_value=.5; return m

bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene; scene.unit_settings.system='METRIC'; scene.unit_settings.length_unit='METERS'
try: scene.render.engine='BLENDER_EEVEE'
except Exception:
    try: scene.render.engine='BLENDER_EEVEE_NEXT'
    except Exception: scene.render.engine='CYCLES'
scene.render.resolution_x=1920; scene.render.resolution_y=1080; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'; scene.render.image_settings.color_mode='RGB'; scene.render.film_transparent=False
scene.world=bpy.data.worlds.new('WORLD_GREY'); scene.world.use_nodes=True
bg=scene.world.node_tree.nodes['Background']; bg.inputs['Color'].default_value=(.045,.045,.05,1); bg.inputs['Strength'].default_value=.55

with bpy.data.libraries.load(LIB,link=False) as (src,dst): dst.objects=[n for n in src.objects if n in NAMES]
src_by_name={o.name:o for o in dst.objects if o}
missing=sorted(set(NAMES)-set(src_by_name))
if missing: raise RuntimeError('模块库缺失: '+str(missing))
asm=bpy.data.collections.new('ASH_STUDIO_ASSEMBLY'); scene.collection.children.link(asm)
env=bpy.data.collections.new('ENVIRONMENT'); scene.collection.children.link(env)

def inst(name,loc,rot=0.0,scale=(1,1,1),tag=None):
    srcob=src_by_name[name]; ob=srcob.copy(); ob.data=srcob.data.copy(); prefix=tag or name
    idx=len([x for x in asm.objects if x.name.startswith(prefix+'_INST_')]); ob.name=prefix+'_INST_%03d'%idx
    ob.location=loc; ob.rotation_euler[2]=rot; ob.scale=scale; asm.objects.link(ob); return ob

# floors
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

# mid wall + B1
inst('WALL_STR_2M',(0,7,0),0); inst('WALL_STR_1M',(2,7,0),0); inst('WALL_BREACH_3M',(3,7,0),0); inst('WALL_STR_2M',(6,7,0),0); inst('WALL_STR_2M',(8,7,0),0)
inst('BREACH_FRAME',(4.5,6.80,.02),0); inst('WALL_BREACH_DEBRIS',(4.2,6.54,.02),0)

# R1a
for y in (3.5,6.5): inst('WALL_STR_2M',(0,y,0),0); inst('WALL_STR_1M',(2,y,0),0)
inst('WALL_STR_2M',(3.2,3.5,0),math.pi/2); inst('WALL_STR_2M',(3.2,5.5,0),math.pi/2); inst('DOOR_SINGLE',(3.16,5.0,.02),math.pi/2)
inst('DESK_WORK',(1.5,4.5,0),0); inst('CHAIR_OFFICE',(1.5,3.6,0),0); inst('CHAIR_OFFICE',(1.5,5.4,0),math.pi); inst('MONITOR_DESK',(1.5,4.5,.95),0)

# E1 / windows / sign on cutaway top
inst('DOOR_DOUBLE',(5,-.12,.02),0); inst('SIGN_ASH',(5,-.28,1.35),0)
inst('WINDOW_SASH',(3,-.18,.35),0); inst('WINDOW_SASH',(9,-.18,.35),0); inst('WINDOW_SASH',(10.18,2,.35),-math.pi/2); inst('WINDOW_SASH',(10.18,10,.35),-math.pi/2)
inst('PLANT_POT_S',(3.4,-.85,0)); inst('PLANT_POT_S',(6.7,-.85,0))

# R1 denser office + reception (front desk = DESK_EXEC near E1)
inst('DESK_EXEC',(5.0,1.35,0),0, tag='RECEPTION_DESK')  # 前台：复用 DESK_EXEC，非新模块类型
inst('MONITOR_DESK',(5.0,1.35,1.05),0); inst('CHAIR_OFFICE',(5.0,.45,0),0)
for p in [(7.4,2.2,0),(7.4,4.0,0),(5.6,3.5,0),(8.6,3.2,0)]: inst('DESK_WORK',p,0)
for p in [(7.4,1.3,0),(7.4,4.9,0),(5.6,4.4,0),(8.6,2.3,0)]: inst('CHAIR_OFFICE',p,math.pi if p[1]<3.5 else 0)
for p in [(7.4,2.2,1.05),(7.4,4.0,1.05),(5.6,3.5,1.05),(8.6,3.2,1.05)]: inst('MONITOR_DESK',p,0)
inst('CABINET_FILE',(.9,1.1,0)); inst('CABINET_FILE',(.9,2.6,0)); inst('CABINET_FILE',(.9,5.8,0))
inst('BOX_STACK',(2.0,6.2,0)); inst('WATER_COOLER',(3.6,1.0,0)); inst('PROP_CLUTTER',(8.5,5.8,0)); inst('PROP_CLUTTER',(6.2,6.2,0))
inst('PLANT_POT_M',(9.0,1.0,0))

# R2 denser lounge/office
inst('SOFA_3S',(2.8,10.5,0)); inst('SOFA_3S',(5.5,12.2,0), -math.pi/2)
inst('TABLE_COFFEE',(2.8,9.3,0)); inst('RUG_RECT',(3.0,10.0,.05))
inst('DESK_EXEC',(7.4,10.2,0)); inst('CHAIR_OFFICE',(7.4,9.1,0),0); inst('MONITOR_DESK',(7.4,10.2,1.05),0)
inst('SHELF_TALL',(.95,8.2,0)); inst('SHELF_TALL',(.95,10.5,0)); inst('SHELF_TALL',(.95,12.5,0))
inst('SHELF_TALL',(9.1,8.3,0),math.pi); inst('CABINET_FILE',(9.1,11.5,0),math.pi)
inst('SAFE_OPEN',(8.6,12.6,0)); inst('PLANT_POT_M',(8.9,8.5,0)); inst('PLANT_POT_M',(3.8,12.8,0))
inst('BOX_STACK',(9.0,9.4,0)); inst('PROP_CLUTTER',(5.2,12.5,0)); inst('PROP_CLUTTER',(6.5,8.4,0))
inst('DESK_WORK',(5.0,8.5,0)); inst('CHAIR_OFFICE',(5.0,7.7,0),0); inst('MONITOR_DESK',(5.0,8.5,1.05),0)

# street (kept but camera will crop most of it)
for x in (11,13):
    for y in range(0,14,2): inst('FLOOR_ASPHALT_2M',(x,y,0))
for y in range(0,14,2): inst('FLOOR_SIDEWALK_2M',(11,y,0)); inst('CURB_2M',(12,y,.1),math.pi/2)
for y in (.5,1.3,2.1): inst('CROSSWALK_STRIP',(12.8,y,.1))
inst('CONTAINER_20FT',(14.5,9.5,0)); inst('CAR_SEDAN',(13.8,3.5,0)); inst('DUMPSTER',(14.8,7.2,0))
inst('LAMP_STREET',(12.5,5,0))
for y in range(0,14,2): inst('FENCE_WOOD_2M',(-1.3,y,0),math.pi/2)
for p in [(-2.5,1,0),(-2.5,8,0),(2,15.2,0),(8,15.2,0)]: inst('TREE_BLOB_M',p)
for p in [(-.8,-.8,0),(2,-.8,0),(9.2,-.8,0)]: inst('BUSH_S',p)

gmat=simple_mat('MAT_GROUND',.10)
bpy.ops.mesh.primitive_plane_add(size=40,location=(5,7,-.14)); ground=bpy.context.object; ground.name='GROUND_BASE'; ground.data.materials.append(gmat); env.objects.link(ground); bpy.context.collection.objects.unlink(ground)

def area(name,loc,energy,size):
    data=bpy.data.lights.new(name,'AREA'); data.energy=energy; data.shape='DISK'; data.size=size
    ob=bpy.data.objects.new(name,data); env.objects.link(ob); ob.location=loc; look_at(ob,(5,7,0.4)); return ob
area('KEY_LIGHT',(6,-4,14),2200,7); area('FILL_LIGHT',(-4,6,10),1200,9); area('RIM_LIGHT',(12,12,12),1400,6)

# camera: closer, steeper, rooms dominate (ref1-like)
camd=bpy.data.cameras.new('CAM_ASH_PANORAMA'); cam=bpy.data.objects.new('CAM_ASH_PANORAMA',camd); env.objects.link(cam)
cam.location=(13.5,-3.2,12.8); camd.lens=40; camd.clip_end=200
look_at(cam,(5.0,7.2,0.45)); scene.camera=cam
scene['camera_location']=list(cam.location); scene['camera_lens']=40; scene['camera_target']=[5.0,7.2,0.45]
scene['version']='v2.1'; scene['wall_cutaway_h']=1.2; scene['furniture_scale_vs_v2']=1.4
scene['gray_only']=True; scene['layout_locked']=True
scene['module_instance_count']=len([o for o in asm.objects if o.type=='MESH'])
scene.render.filepath=PNG
bpy.ops.wm.save_as_mainfile(filepath=OUT)
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('ASSEMBLY_RENDER_DONE instances=%d png=%s blend=%s cam=%s'%(scene['module_instance_count'],PNG,OUT,list(cam.location)))
