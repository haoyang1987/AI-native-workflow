# -*- coding: utf-8 -*-
"""按 v1 固定网格拼装 K2_SCN01 ASH Studio，并渲染 1920x1080 灰阶全景。"""
import bpy, math, os
from mathutils import Vector

W=r"C:\Users\Administrator\k2_scn01\v2"
LIB=os.path.join(W,'K2_SCN01_modules_v2.blend')
OUT=os.path.join(W,'K2_SCN01_ash_studio_assembled_v2.blend')
PNG=os.path.join(W,'K2_SCN01_ash_studio_grey_panorama_v2.png')
NAMES=["WALL_STR_2M","WALL_STR_1M","WALL_CORNER_OUT","WALL_CORNER_IN","WALL_T_JUNC","WALL_DOOR_2M","WALL_WIN_2M","WALL_BREACH_3M","WALL_BREACH_DEBRIS","FLOOR_TILE_1M_A","FLOOR_TILE_1M_B","FLOOR_TILE_1M_BR","FLOOR_SIDEWALK_2M","FLOOR_ASPHALT_2M","DOOR_DOUBLE","DOOR_SINGLE","SIGN_ASH","BREACH_FRAME","WINDOW_SASH","DESK_WORK","CHAIR_OFFICE","CABINET_FILE","DESK_EXEC","SOFA_3S","TABLE_COFFEE","RUG_RECT","SHELF_TALL","SAFE_OPEN","MONITOR_DESK","PLANT_POT_M","PLANT_POT_S","BOX_STACK","PROP_CLUTTER","WATER_COOLER","DUMPSTER","CURB_2M","CROSSWALK_STRIP","CONTAINER_20FT","CAR_SEDAN","FENCE_WOOD_2M","LAMP_STREET","TREE_BLOB_M","BUSH_S"]

def look_at(ob,target): ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
def simple_mat(name,v):
    m=bpy.data.materials.new(name); m.use_nodes=True; bs=m.node_tree.nodes.get('Principled BSDF'); bs.inputs['Base Color'].default_value=(v,v,v,1); bs.inputs['Roughness'].default_value=.5; return m

bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene; scene.unit_settings.system='METRIC'; scene.unit_settings.length_unit='METERS'
try: scene.render.engine='BLENDER_EEVEE_NEXT'
except Exception: scene.render.engine='BLENDER_EEVEE'
scene.render.resolution_x=1920; scene.render.resolution_y=1080; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'; scene.render.image_settings.color_mode='RGB'; scene.render.film_transparent=False
scene.render.image_settings.color_depth='8'
scene.world=bpy.data.worlds.new('WORLD_GREY'); scene.world.use_nodes=True
scene.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.025,.025,.03,1); scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.28

with bpy.data.libraries.load(LIB,link=False) as (src,dst): dst.objects=[n for n in src.objects if n in NAMES]
src_by_name={o.name:o for o in dst.objects if o}
missing=sorted(set(NAMES)-set(src_by_name))
if missing: raise RuntimeError('模块库缺失: '+str(missing))
asm=bpy.data.collections.new('ASH_STUDIO_ASSEMBLY'); scene.collection.children.link(asm)
env=bpy.data.collections.new('ENVIRONMENT'); scene.collection.children.link(env)
def inst(name,loc,rot=0.0,scale=(1,1,1),tag=None):
    srcob=src_by_name[name]; ob=srcob.copy(); ob.data=srcob.data.copy(); prefix=tag or name
    idx=len([x for x in asm.objects if x.name.startswith(prefix+'_INST_')]); ob.name=prefix+'_INST_%03d'%idx; ob.location=loc; ob.rotation_euler[2]=rot; ob.scale=scale; asm.objects.link(ob); return ob

# 地板：保持 v1 10x14 建筑网格，R1/R2/R1a 分区不动
for x in range(10):
    for y in range(7): inst('FLOOR_TILE_1M_A',(x+.5,y+.5,0))
    for y in range(7,14): inst('FLOOR_TILE_1M_B',(x+.5,y+.5,0))
for x in range(3):
    for y in range(3,6): inst('FLOOR_TILE_1M_BR',(x+.5,y+.5,.012))

# 外壳四边：厚墙中心和 v1 一致，保留 10x14 footprint 与切顶视角
for x,name in [(0,'WALL_STR_2M'),(2,'WALL_WIN_2M'),(4,'WALL_DOOR_2M'),(6,'WALL_DOOR_2M'),(8,'WALL_WIN_2M')]: inst(name,(x,0,0),0)
for x in range(0,10,2): inst('WALL_STR_2M',(x,14,0),math.pi)
for y in range(0,14,2): inst('WALL_STR_2M',(0,y,0),math.pi/2)
for y,name in [(0,'WALL_STR_2M'),(2,'WALL_WIN_2M'),(4,'WALL_STR_2M'),(6,'WALL_STR_2M'),(8,'WALL_STR_2M'),(10,'WALL_WIN_2M'),(12,'WALL_STR_2M')]: inst(name,(10,y,0),-math.pi/2)

# 中隔墙与 B1 破墙口
inst('WALL_STR_2M',(0,7,0),0); inst('WALL_STR_1M',(2,7,0),0); inst('WALL_BREACH_3M',(3,7,0),0); inst('WALL_STR_2M',(6,7,0),0); inst('WALL_STR_2M',(8,7,0),0)
inst('BREACH_FRAME',(4.5,6.80,.02),0); inst('WALL_BREACH_DEBRIS',(4.2,6.54,.02),0)

# R1a 隔间与 E2
for y in (3.5,6.5): inst('WALL_STR_2M',(0,y,0),0); inst('WALL_STR_1M',(2,y,0),0)
inst('WALL_STR_2M',(3.2,3.5,0),math.pi/2); inst('WALL_STR_2M',(3.2,5.5,0),math.pi/2); inst('DOOR_SINGLE',(3.16,5.0,.02),math.pi/2)

# E1/W1-W4
inst('DOOR_DOUBLE',(5,-.12,.02),0); inst('SIGN_ASH',(5,-.30,2.48),0)
inst('WINDOW_SASH',(3,-.18,.9),0); inst('WINDOW_SASH',(9,-.18,.9),0); inst('WINDOW_SASH',(10.18,2,.9),-math.pi/2); inst('WINDOW_SASH',(10.18,10,.9),-math.pi/2)
inst('PLANT_POT_S',(3.5,-.8,0)); inst('PLANT_POT_S',(6.8,-.8,0))

# R1 办公工位
for p in [(5.2,2.0,0),(7.3,2.0,0),(5.2,4.3,0)]: inst('DESK_WORK',p,0)
for p in [(5.2,1.0,0),(7.3,1.0,0),(5.2,5.2,0)]: inst('CHAIR_OFFICE',p,math.pi)
inst('CABINET_FILE',(1.0,1.2,0)); inst('CABINET_FILE',(1.0,2.7,0)); inst('BOX_STACK',(1.0,6.0,0)); inst('WATER_COOLER',(3.8,1.1,0)); inst('PROP_CLUTTER',(8.0,5.6,0))
for p in [(5.2,2.0,.75),(7.3,2.0,.75),(5.2,4.3,.75)]: inst('MONITOR_DESK',p,0)

# R2 会客/后厅办公
inst('SOFA_3S',(3.0,10.6,0)); inst('TABLE_COFFEE',(3.0,9.45,0)); inst('RUG_RECT',(3.0,10.1,.05)); inst('DESK_EXEC',(7.0,10.5,0)); inst('SHELF_TALL',(1.0,8.2,0)); inst('SHELF_TALL',(1.0,11.0,0)); inst('SAFE_OPEN',(8.7,12.5,0)); inst('MONITOR_DESK',(7.0,10.5,.75)); inst('PLANT_POT_M',(8.8,8.4,0)); inst('PROP_CLUTTER',(5.0,12.3,0)); inst('BOX_STACK',(9.0,8.6,0))

# 右侧街道、货柜、轿车、路灯、斑马线
for x in (11,13,15,17):
    for y in range(0,16,2): inst('FLOOR_ASPHALT_2M',(x,y,0))
for y in range(-2,16,2): inst('FLOOR_SIDEWALK_2M',(11,y,0)); inst('CURB_2M',(12,y,.1),math.pi/2)
for y in (.5,1.3,2.1,2.9,3.7): inst('CROSSWALK_STRIP',(13.5,y,.1))
inst('CONTAINER_20FT',(16,10,0)); inst('CAR_SEDAN',(15,4,0)); inst('DUMPSTER',(17,8,0)); inst('LAMP_STREET',(12.8,5,0)); inst('LAMP_STREET',(17.5,13,0))

# 左侧栅栏和周圈树/灌木
for y in range(0,14,2): inst('FENCE_WOOD_2M',(-1.5,y,0),math.pi/2)
for p in [(-3,-1,0),(-3,5,0),(-3,12,0),(4,17,0),(10,17,0),(19,16,0)]: inst('TREE_BLOB_M',p)
for p in [(-1,-1,0),(2,-1,0),(10,-1,0),(10,15,0)]: inst('BUSH_S',p)

gmat=simple_mat('MAT_GROUND',.08); bpy.ops.mesh.primitive_plane_add(size=60,location=(6,7,-.14)); ground=bpy.context.object; ground.name='GROUND_BASE'; ground.data.materials.append(gmat); env.objects.link(ground); bpy.context.collection.objects.unlink(ground)
def area(name,loc,energy,size):
    data=bpy.data.lights.new(name,'AREA'); data.energy=energy; data.shape='DISK'; data.size=size; ob=bpy.data.objects.new(name,data); env.objects.link(ob); ob.location=loc; look_at(ob,(6,7,0)); return ob
area('KEY_LIGHT',(8,-8,20),1800,8); area('FILL_LIGHT',(-8,4,12),1000,10); area('RIM_LIGHT',(16,18,16),1400,7)
camd=bpy.data.cameras.new('CAM_ASH_PANORAMA'); cam=bpy.data.objects.new('CAM_ASH_PANORAMA',camd); env.objects.link(cam); cam.location=(24,-24,22); camd.lens=48; look_at(cam,(6,7,0)); scene.camera=cam
scene.render.filepath=PNG; scene['scene_name']='ASH Studio soft-poly v2'; scene['module_library']=LIB; scene['roof_removed']=True; scene['gray_only']=True; scene['layout_locked_to_v1']=True; scene['module_instance_count']=len([o for o in asm.objects if o.type=='MESH'])
bpy.ops.wm.save_as_mainfile(filepath=OUT); bpy.ops.render.render(write_still=True); bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('拼装渲染完成：实例=%d，PNG=%s，blend=%s'%(scene['module_instance_count'],PNG,OUT))
