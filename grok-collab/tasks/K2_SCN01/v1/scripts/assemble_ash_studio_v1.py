# -*- coding: utf-8 -*-
"""K2_SCN01 v1 ASH Studio 两厅灰阶拼装与全景渲染。"""
import bpy, math, os
from mathutils import Vector

W=r"C:\Users\Administrator\k2_scn01\v1"
LIB=os.path.join(W,"K2_SCN01_modules_v1.blend")
OUT=os.path.join(W,"K2_SCN01_ash_studio_assembled_v1.blend")
PNG=os.path.join(W,"K2_SCN01_ash_studio_grey_panorama_v1.png")
NAMES=["WALL_STR_2M","WALL_STR_1M","WALL_CORNER_OUT","WALL_CORNER_IN","WALL_T_JUNC","WALL_DOOR_2M","WALL_WIN_2M","WALL_BREACH_3M","WALL_BREACH_DEBRIS","FLOOR_TILE_1M_A","FLOOR_TILE_1M_B","FLOOR_TILE_1M_BR","FLOOR_SIDEWALK_2M","FLOOR_ASPHALT_2M","DOOR_DOUBLE","DOOR_SINGLE","SIGN_ASH","BREACH_FRAME","WINDOW_SASH","DESK_WORK","CHAIR_OFFICE","CABINET_FILE","DESK_EXEC","SOFA_3S","TABLE_COFFEE","RUG_RECT","SHELF_TALL","SAFE_OPEN","MONITOR_DESK","PLANT_POT_M","PLANT_POT_S","BOX_STACK","PROP_CLUTTER","WATER_COOLER","DUMPSTER","CURB_2M","CROSSWALK_STRIP","CONTAINER_20FT","CAR_SEDAN","FENCE_WOOD_2M","LAMP_STREET","TREE_BLOB_M","BUSH_S"]

def look_at(ob,target):
    direction=Vector(target)-ob.location
    ob.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()

def make_mat(name,value):
    mat=bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes=True
    bs=mat.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(value,value,value,1)
    bs.inputs['Roughness'].default_value=.5
    return mat

bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.unit_settings.system='METRIC'
scene.unit_settings.length_unit='METERS'
try:
    scene.render.engine='BLENDER_EEVEE'
except Exception:
    scene.render.engine='BLENDER_EEVEE_NEXT'
scene.render.resolution_x=1920
scene.render.resolution_y=1080
scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.render.image_settings.color_mode='RGB'
scene.render.film_transparent=False
scene.world=bpy.data.worlds.new('WORLD_GREY')
scene.world.use_nodes=True
scene.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.025,.025,.03,1)
scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.25

# 读取模块库数据，不把库中的散布预览对象直接放进渲染场景。
with bpy.data.libraries.load(LIB,link=False) as (src,dst):
    dst.objects=[n for n in src.objects if n in NAMES]
src_by_name={o.name:o for o in dst.objects if o}
missing=sorted(set(NAMES)-set(src_by_name))
if missing:
    raise RuntimeError('模块库缺失: '+str(missing))
asm=bpy.data.collections.new('ASH_STUDIO_ASSEMBLY')
scene.collection.children.link(asm)
env=bpy.data.collections.new('ENVIRONMENT')
scene.collection.children.link(env)

def inst(name,loc,rot=0.0,scale=(1,1,1),tag=None):
    srcob=src_by_name[name]
    ob=srcob.copy()
    ob.data=srcob.data.copy()
    prefix=tag or name
    idx=len([x for x in asm.objects if x.name.startswith(prefix+'_INST_')])
    ob.name=prefix+'_INST_%03d'%idx
    ob.location=loc
    ob.rotation_euler[2]=rot
    ob.scale=scale
    asm.objects.link(ob)
    return ob

# 1m 网格地板：R1 前厅、R2 后厅、R1a 隔间。
for x in range(10):
    for y in range(7):
        inst('FLOOR_TILE_1M_A',(x+.5,y+.5,0))
    for y in range(7,14):
        inst('FLOOR_TILE_1M_B',(x+.5,y+.5,0))
for x in range(3):
    for y in range(3,6):
        inst('FLOOR_TILE_1M_BR',(x+.5,y+.5,.012))

# 外墙：前立面门窗，后立面连续，左右立面含窗；不建屋顶。
for x,name in [(0,'WALL_STR_2M'),(2,'WALL_WIN_2M'),(4,'WALL_DOOR_2M'),(6,'WALL_DOOR_2M'),(8,'WALL_WIN_2M')]:
    inst(name,(x,0,0),0)
for x in range(0,10,2):
    inst('WALL_STR_2M',(x,14,0),math.pi)
for y in range(0,14,2):
    inst('WALL_STR_2M',(0,y,0),math.pi/2)
for y,name in [(0,'WALL_STR_2M'),(2,'WALL_WIN_2M'),(4,'WALL_STR_2M'),(6,'WALL_STR_2M'),(8,'WALL_STR_2M'),(10,'WALL_WIN_2M'),(12,'WALL_STR_2M')]:
    inst(name,(10,y,0),-math.pi/2)

# R1/R2 分隔墙：中段破墙 B1，左右保留矮墙可见室内。
inst('WALL_STR_2M',(0,7,0),0)
inst('WALL_STR_1M',(2,7,0),0)
inst('WALL_BREACH_3M',(3,7,0),0)
inst('WALL_STR_2M',(6,7,0),0)
inst('WALL_STR_2M',(8,7,0),0)
inst('BREACH_FRAME',(4.5,6.82,.02),0)
inst('WALL_BREACH_DEBRIS',(4.2,6.55,.02),0)

# R1a 隔间约 X=0..3.2、Y=3.5..6.5，并放置 E2 单门。
for y in (3.5,6.5):
    inst('WALL_STR_2M',(0,y,0),0)
    inst('WALL_STR_1M',(2,y,0),0)
inst('WALL_STR_2M',(3.2,3.5,0),math.pi/2)
inst('WALL_STR_2M',(3.2,5.5,0),math.pi/2)
inst('DOOR_SINGLE',(3.18,5.0,.02),math.pi/2)

# E1 门扇、招牌和正门绿植。
inst('DOOR_DOUBLE',(5,-.12,.02),0)
inst('SIGN_ASH',(5,-.3,2.45),0)
inst('WINDOW_SASH',(3,-.18,.9),0)      # W1 前立面
inst('WINDOW_SASH',(9,-.18,.9),0)      # W2 前立面
inst('WINDOW_SASH',(10.18,2,.9),-math.pi/2)  # W3 右立面
inst('WINDOW_SASH',(10.18,10,.9),-math.pi/2) # W4 右立面
inst('PLANT_POT_S',(3.5,-.8,0))
inst('PLANT_POT_S',(6.8,-.8,0))

# R1 办公工位、柜体、纸箱、饮水机和杂物。
for p in [(5.2,2.0,0),(7.3,2.0,0),(5.2,4.3,0)]:
    inst('DESK_WORK',p,0)
for p in [(5.2,1.0,0),(7.3,1.0,0),(5.2,5.2,0)]:
    inst('CHAIR_OFFICE',p,math.pi)
inst('CABINET_FILE',(1.0,1.2,0),0)
inst('CABINET_FILE',(1.0,2.7,0),0)
inst('BOX_STACK',(1.0,6.0,0))
inst('WATER_COOLER',(3.8,1.1,0))
inst('PROP_CLUTTER',(8.0,5.6,0))
inst('MONITOR_DESK',(5.2,2.0,.75))
inst('MONITOR_DESK',(7.3,2.0,.75))
inst('MONITOR_DESK',(5.2,4.3,.75))

# R2 会客/后厅办公区。
inst('SOFA_3S',(3.0,10.6,0),0)
inst('TABLE_COFFEE',(3.0,9.45,0))
inst('RUG_RECT',(3.0,10.1,.05))
inst('DESK_EXEC',(7.0,10.5,0),0)
inst('SHELF_TALL',(1.0,8.2,0),0)
inst('SHELF_TALL',(1.0,11.0,0),0)
inst('SAFE_OPEN',(8.7,12.5,0))
inst('MONITOR_DESK',(7.0,10.5,.75))
inst('PLANT_POT_M',(8.8,8.4,0))
inst('PROP_CLUTTER',(5.0,12.3,0))
inst('BOX_STACK',(9.0,8.6,0))

# 右侧人行道/沥青街道、货柜、轿车、路灯与斑马线。
for x in (11,13,15,17):
    for y in range(0,16,2):
        inst('FLOOR_ASPHALT_2M',(x,y,0))
for y in range(-2,16,2):
    inst('FLOOR_SIDEWALK_2M',(11,y,0))
    inst('CURB_2M',(12,y,.1),math.pi/2)
for y in (0.5,1.3,2.1,2.9,3.7):
    inst('CROSSWALK_STRIP',(13.5,y,.1),0)
inst('CONTAINER_20FT',(16,10,0),0)
inst('CAR_SEDAN',(15,4,0),0)
inst('DUMPSTER',(17,8,0))
inst('LAMP_STREET',(12.8,5,0))
inst('LAMP_STREET',(17.5,13,0))

# 左侧栅栏与周圈树/灌木。
for y in range(0,14,2):
    inst('FENCE_WOOD_2M',(-1.5,y,0),math.pi/2)
for p in [(-3,-1,0),(-3,5,0),(-3,12,0),(4,17,0),(10,17,0),(19,16,0)]:
    inst('TREE_BLOB_M',p,0)
for p in [(-1,-1,0),(2,-1,0),(10,-1,0),(10,15,0)]:
    inst('BUSH_S',p,0)

# 场景底板，保证阴影与整体灰阶读图稳定。
gmat=make_mat('MAT_GROUND',.08)
bpy.ops.mesh.primitive_plane_add(size=60,location=(6,7,-.12))
ground=bpy.context.object
ground.name='GROUND_BASE'
ground.data.materials.append(gmat)
env.objects.link(ground)
bpy.context.collection.objects.unlink(ground)

# 三灯与深灰世界光。
def area(name,loc,energy,size):
    data=bpy.data.lights.new(name,'AREA')
    data.energy=energy
    data.shape='DISK'
    data.size=size
    ob=bpy.data.objects.new(name,data)
    env.objects.link(ob)
    ob.location=loc
    look_at(ob,(5,7,0))
    return ob
area('KEY_LIGHT',(8,-8,20),1800,8)
area('FILL_LIGHT',(-8,4,12),1000,10)
area('RIM_LIGHT',(16,18,16),1400,7)

# 右前上方斜 45° 俯视相机，覆盖两厅与右侧街道。
camd=bpy.data.cameras.new('CAM_ASH_PANORAMA')
cam=bpy.data.objects.new('CAM_ASH_PANORAMA',camd)
env.objects.link(cam)
cam.location=(24,-24,22)
camd.lens=48
look_at(cam,(6,7,0))
scene.camera=cam
scene.render.filepath=PNG
scene['scene_name']='ASH Studio 两厅全景'
scene['module_library']=LIB
scene['roof_removed']=True
scene['gray_only']=True
bpy.ops.wm.save_as_mainfile(filepath=OUT)
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('ASSEMBLY_RENDER_DONE png='+PNG+' blend='+OUT)

