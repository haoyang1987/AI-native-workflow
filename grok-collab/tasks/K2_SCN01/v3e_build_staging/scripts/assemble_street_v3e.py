# -*- coding: utf-8 -*-
"""K2_SCN01 v3e r1 assemble: irregular SHTR block matching LAYOUT coords; camera fits all."""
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
    if len(loc)==2: loc=(loc[0],loc[1],0.0)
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
        ob['is_loot']=True; ob['loot_tier']=name[-1]
        try: lootc.objects.link(ob)
        except Exception: pass
    return ob

def wall_poly(pts, z=0):
    for i in range(len(pts)-1):
        x0,y0=pts[i]; x1,y1=pts[i+1]
        dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy)
        if L<0.15: continue
        ang=math.atan2(dy,dx)
        n=max(1,int(math.ceil(L/2.0)))
        for k in range(n):
            t=(k+0.5)*(L/n)
            inst('WALL_STR_2M',(x0+math.cos(ang)*t, y0+math.sin(ang)*t, z), ang)

def fill_poly_approx(pts, kind='AS', z=0.0, step=1.8):
    """Axis AABB fill then keep points inside polygon (ray cast)."""
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    x0,x1=min(xs),max(xs); y0,y1=min(ys),max(ys)
    name={'A':'FLOOR_TILE_1M_A','B':'FLOOR_TILE_1M_B','BR':'FLOOR_TILE_1M_BR',
          'SW':'FLOOR_SIDEWALK_2M','AS':'FLOOR_ASPHALT_2M','YD':'FLOOR_YARD_2M'}[kind]
    st=2.0 if kind in ('SW','AS','YD') else 1.0
    def inside(x,y):
        # winding / ray
        n=len(pts); c=False
        for i in range(n):
            x1_,y1_=pts[i]; x2_,y2_=pts[(i+1)%n]
            if ((y1_>y)!=(y2_>y)) and (x < (x2_-x1_)*(y-y1_)/(y2_-y1_+1e-12)+x1_):
                c=not c
        return c
    x=x0
    while x<=x1+1e-6:
        y=y0
        while y<=y1+1e-6:
            cx,cy=x+st*0.5,y+st*0.5
            if inside(cx,cy):
                inst(name,(cx,cy,z))
            y+=st
        x+=st

def floor_rect(x0,y0,x1,y1,kind='A',z=0.0):
    name={'A':'FLOOR_TILE_1M_A','B':'FLOOR_TILE_1M_B','BR':'FLOOR_TILE_1M_BR',
          'SW':'FLOOR_SIDEWALK_2M','AS':'FLOOR_ASPHALT_2M','YD':'FLOOR_YARD_2M'}[kind]
    st=2.0 if kind in ('SW','AS','YD') else 1.0
    x=x0
    while x < x1-0.01:
        y=y0
        while y < y1-0.01:
            cx=min(x+st/2, x1-0.05); cy=min(y+st/2, y1-0.05)
            cx=max(x0+0.05,cx); cy=max(y0+0.05,cy)
            inst(name,(cx,cy,z))
            y+=st
        x+=st

# ========== STREETS matching LAYOUT irregular polys ==========
# south + wrap street (LAYOUT street poly approx)
STREET_MAIN=[(-4.2,-2.8),(27,-2.8),(35,7),(39,21),(31,34.5),(9,34.5),(-3.2,27),(-4.2,9),(-4.2,-2.8)]
fill_poly_approx(STREET_MAIN,'AS',0.0,1.9)
# west dead-end alley
WEST_ALLEY=[(-4.2,8),(-0.8,8),(-0.8,18),(-4.2,18),(-4.2,8)]
fill_poly_approx(WEST_ALLEY,'AS',0.0,1.6)
WEST_SW=[(-3.7,9),(-1.3,9),(-1.3,17),(-3.7,17),(-3.7,9)]
fill_poly_approx(WEST_SW,'SW',0.02,1.6)
# sidewalks (LAYOUT)
SW1=[(2,2),(18,1),(22,8),(20,20),(6,22),(1,12),(2,2)]
fill_poly_approx(SW1,'SW',0.02,1.8)
SW2=[(22,10),(34,12),(35,24),(26,28),(22,20),(22,10)]
fill_poly_approx(SW2,'SW',0.02,1.8)
# yards
YARD_P=[(14,14),(20,14),(21,18),(15,19),(14,14)]
fill_poly_approx(YARD_P,'YD',0.02,1.6)
floor_rect(28,28,36,34,'YD',0.02)
# north parking approach
floor_rect(10,30,34,34.5,'AS',0.0)
# lane / parking / crosswalk near south entry ⑩
for x in (3,7,11,15,19,23):
    inst('ROAD_LANE_MARK',(x,-1.5,0.03),0)
for i in range(5):
    inst('PARKING_STALL_MARK',(28.5+i*1.8,30.2,0.03), math.radians(55))
for i in range(4):
    inst('CROSSWALK_STRIP',(7.5+i*0.55,-0.8,0.05),0)

# ========== ⑦ v2.3 MAIN HOUSE at (12,0)..(22,14) — frozen ==========
OX,OY=12.0,0.0
for x in range(10):
    for y in range(7): inst('FLOOR_TILE_1M_A',(OX+x+.5,OY+y+.5,0))
    for y in range(7,14): inst('FLOOR_TILE_1M_B',(OX+x+.5,OY+y+.5,0))
for x in range(3):
    for y in range(3,6): inst('FLOOR_TILE_1M_BR',(OX+x+.5,OY+y+.5,.012))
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
inst('DOOR_DOUBLE',(OX+5,OY-.12,.02),0); inst('SIGN_ASH',(OX+5,OY-.28,1.32),0)  # recognizable ASH sign
inst('WINDOW_SASH',(OX+3,OY-.18,.35),0); inst('WINDOW_SASH',(OX+9,OY-.18,.35),0)
inst('WINDOW_SASH',(OX+10.18,OY+2,.35),-math.pi/2); inst('WINDOW_SASH',(OX+10.18,OY+10,.35),-math.pi/2)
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
inst('LOOT_CRATE_M',(OX+4.2,OY+2.2,0),0,loot=True)
inst('LOOT_CRATE_M',(OX+2.2,OY+9.2,0),0,loot=True)
inst('LOOT_CRATE_L',(OX+6.5,OY+11.5,0),0,loot=True)

# ========== ④ POLICE irregular footprint ==========
POL=[(4,18),(14,17),(16,22),(15,28),(8,29),(3,25),(2,20),(4,18)]
fill_poly_approx(POL,'A',0.0,1.0)
wall_poly([(4,18),(14,17),(16,22),(15,28),(8,29),(3,25),(2,20),(4,18)])
# interior partitions (offset, not grid-symmetric)
wall_poly([(8,18.3),(8,24),(14.5,24)])
wall_poly([(11,17.9),(11,24)])
wall_poly([(8,21),(4.2,21)])
wall_poly([(3.4,24.5),(8,24.5)])
wall_poly([(11,24),(11,27.8)])
inst('DOOR_SINGLE',(8.0,20.0,0.02),math.pi/2)
inst('DOOR_SINGLE',(10.0,24.0,0.02),0)
inst('DOOR_SINGLE',(11.0,26.0,0.02),math.pi/2)
inst('GATE_YARD_3M',(17.0,14.0,0),0)
inst('GUARD_BOOTH',(15.3,14.4,0), math.radians(-8))
inst('DESK_EXEC',(6.0,19.2,0),0,furniture=True); inst('CHAIR_OFFICE',(5.2,19.2,0),0,furniture=True)
inst('CHAIR_OFFICE',(6.8,19.2,0),0,furniture=True); inst('RUG_RECT',(6.0,19.5,.04),0,furniture=True)
inst('MONITOR_DESK',(6.0,19.2,.9),0,furniture=True)
for xx in (11.5,12.9,14.2):
    inst('DESK_WORK',(xx,19.1,0), math.radians(-6),furniture=True)
    inst('CHAIR_OFFICE',(xx,18.35,0),0,furniture=True)
    inst('MONITOR_DESK',(xx,19.1,.9),0,furniture=True)
inst('CABINET_FILE',(14.0,22.3,0),0,furniture=True)
inst('TABLE_COFFEE',(5.5,22.6,0),0,furniture=True); inst('CHAIR_OFFICE',(4.8,22.6,0),0,furniture=True); inst('CHAIR_OFFICE',(6.2,22.6,0),0,furniture=True)
inst('SHELF_TALL',(12.4,25.6,0),0,furniture=True); inst('SHELF_TALL',(13.7,25.6,0),0,furniture=True)
inst('MONITOR_DESK',(12.4,27.1,.9),0,furniture=True); inst('MONITOR_DESK',(13.7,27.1,.9),0,furniture=True)
inst('SAFE_OPEN',(14.1,27.4,0),0,furniture=True)
inst('CABINET_FILE',(4.5,26.0,0),0,furniture=True); inst('CABINET_FILE',(5.5,26.0,0),0,furniture=True)
inst('BOX_STACK',(6.5,26.4,0),0,furniture=True)
inst('LOOT_CRATE_H',(9.2,27.2,0),0,loot=True)
inst('LOOT_CRATE_M',(13.0,27.0,0),0,loot=True)
inst('LOOT_CRATE_M',(5.5,19.0,0),0,loot=True)
inst('LOOT_CRATE_M',(12.8,19.2,0),0,loot=True)

# ========== ⑤ WAREHOUSE slanted ==========
WH=[(24,8),(36,6),(38,16),(26,18),(24,8)]
fill_poly_approx(WH,'B',0.0,1.0)
wall_poly([(24,8),(36,6),(38,16),(26,18),(24,8)])
wall_poly([(32,7.6),(32,16.3)])
wall_poly([(32,12),(37,11.1)])
inst('DOOR_SINGLE',(32,10.5,0.02),math.pi/2)
inst('DOOR_SINGLE',(32,14.0,0.02),math.pi/2)
inst('DOOR_SINGLE',(25.3,12.6,0.02), math.radians(-15))
for i in range(4):
    x=26.6+i*2.15
    inst('SHELF_TALL',(x,10.3,0), math.radians(-8),furniture=True)
    inst('SHELF_TALL',(x,13.6,0), math.radians(-8),furniture=True)
for i in range(4):
    inst('BOX_STACK',(27.2+i*2.0,11.6,0),0,furniture=True)
inst('PROP_CLUTTER',(28.2,14.6,0),0,furniture=True); inst('PROP_CLUTTER',(30.5,9.3,0),0,furniture=True); inst('PROP_CLUTTER',(34.2,15.2,0),0,furniture=True)
inst('SHELF_TALL',(34.6,8.9,0),0,furniture=True); inst('SHELF_TALL',(36.1,8.9,0),0,furniture=True)
inst('BOX_STACK',(34.6,10.1,0),0,furniture=True); inst('SAFE_OPEN',(36.2,10.4,0),0,furniture=True)
inst('DESK_WORK',(34.5,13.4,0),0,furniture=True); inst('BOX_STACK',(36.0,13.4,0),0,furniture=True); inst('BOX_STACK',(36.0,14.7,0),0,furniture=True)
inst('LOOT_CRATE_H',(28.0,11.0,0),0,loot=True)
inst('LOOT_CRATE_H',(34.8,9.2,0),0,loot=True)
inst('LOOT_CRATE_M',(34.2,14.2,0),0,loot=True)

# ========== ⑥ CLINIC ==========
CL=[(0,4),(9,3),(10,10),(1,11),(0,4)]
fill_poly_approx(CL,'BR',0.0,1.0)
wall_poly([(0,4),(9,3),(10,10),(1,11),(0,4)])
wall_poly([(4.5,3.9),(5.0,10.1)])
wall_poly([(5.0,7.0),(9.4,6.5)])
inst('DOOR_SINGLE',(5.0,6.0,0.02),math.pi/2)
inst('DOOR_SINGLE',(7.0,6.6,0.02),0)
inst('DOOR_SINGLE',(4.8,3.7,0.02),0)
inst('SOFA_3S',(2.2,5.5,0), math.radians(8),furniture=True)
inst('TABLE_COFFEE',(3.2,6.5,0),0,furniture=True); inst('CHAIR_OFFICE',(1.5,6.8,0),0,furniture=True)
inst('DESK_WORK',(7.0,5.0,0),0,furniture=True); inst('CHAIR_OFFICE',(7.0,4.3,0),0,furniture=True); inst('MONITOR_DESK',(7.0,5.0,.9),0,furniture=True)
inst('CABINET_FILE',(6.5,8.2,0),0,furniture=True); inst('CABINET_FILE',(7.5,8.2,0),0,furniture=True); inst('SHELF_TALL',(8.5,8.5,0),0,furniture=True)
inst('LOOT_CRATE_L',(2.2,5.8,0),0,loot=True)
inst('LOOT_CRATE_M',(7.5,8.5,0),0,loot=True)

# ========== landmarks: ⑩ spawn south, ⑪ west extract, ⑫ east wreck ==========
# south entry mouth props
inst('LAMP_STREET',(6.5,-2.2,0),0); inst('LAMP_STREET',(10.5,-2.2,0),0)
inst('BUSH_S',(5.0,-1.6,0),0); inst('BUSH_S',(12.0,-1.5,0),0)
# west alley dead-end ⑪
inst('CONTAINER_20FT',(-3.0,13.2,0),math.pi/2)
inst('TRASH_BIN_S',(-2.0,15.5,0),0)
inst('LOOT_CRATE_L',(-3.0,14.5,0),0,loot=True)
inst('BARRIER_BOLLARD',(-1.5,10.5,0),0); inst('BARRIER_BOLLARD',(-1.5,16.5,0),0)
# east hot extract ⑫ — van + wreck
inst('CAR_VAN_ABANDON',(34.2,18.8,0), math.radians(-18))
inst('CAR_WRECK',(37.2,19.8,0), math.radians(35))
inst('DUMPSTER',(32.5,17.5,0),0)

inst('CAR_SEDAN',(30.2,31.2,0), math.radians(48))
inst('TRASH_BIN_S',(22.5,5.2,0),0)
for p in [(7,32,0),(18,34,0),(26,34.2,0),(0,15,0),(-3,22,0),(23,4,0),(38,25,0),(-2,5,0),(11,33,0)]:
    inst('TREE_BLOB_M',p)
for p in [(11,-1.5,0),(15,-1.2,0),(2,2,0),(20,16,0),(28,26,0)]:
    inst('BUSH_S',p)
for p in [(16,32,0),(35,15,0),(-2,12,0),(25,8,0)]:
    inst('LAMP_STREET',p)
for p in [(15,14,0),(19,14,0),(21,16,0),(14,18,0)]:
    inst('BARRIER_BOLLARD',p)

# ground
gmat=simple_mat('MAT_GROUND',.11)
bpy.ops.mesh.primitive_plane_add(size=90,location=(17,15,-.2)); ground=bpy.context.object; ground.name='GROUND_BASE'
ground.data.materials.append(gmat); env.objects.link(ground)
try: bpy.context.collection.objects.unlink(ground)
except Exception: pass

def area(name,loc,energy,size,look=(17,15,.4)):
    data=bpy.data.lights.new(name,'AREA'); data.energy=energy; data.shape='DISK'; data.size=size
    ob=bpy.data.objects.new(name,data); env.objects.link(ob); ob.location=loc; look_at(ob,look); return ob
area('KEY_LIGHT',(12,-2,24),3600,11); area('FILL_LIGHT',(-4,20,18),2000,13); area('RIM_LIGHT',(32,30,20),2200,10)

# camera: ONLY target + ortho_scale adjustable; keep 55 / -20
# world content ~ x[-4,39] y[-3,35] → center ~(17.5,16); need margin → ortho larger
TARGET=Vector((17.5,15.5,0.5)); H_DIST=62.0; DEPRESS=55.0; AZ=-20.0
az=math.radians(AZ); dep=math.radians(DEPRESS)
CAM_LOC=TARGET+Vector((H_DIST*math.cos(az), H_DIST*math.sin(az), H_DIST*math.tan(dep)))
ORTHO=68.0  # was 52 — expand so warehouse+east cars fit with margin
camd=bpy.data.cameras.new('CAM_V3E'); cam=bpy.data.objects.new('CAM_V3E',camd); env.objects.link(cam)
cam.location=CAM_LOC; camd.type='ORTHO'; camd.ortho_scale=ORTHO; camd.clip_end=900
look_at(cam,TARGET); scene.camera=cam
scene.render.filepath=PNG
scene['version']='v3e_r1'; scene['camera_azimuth']=AZ; scene['camera_depression']=DEPRESS; scene['ortho_scale']=ORTHO

# key points for CMP (world coords matching LAYOUT numbers)
KEYPOINTS={
  '10_spawn':(8.5,-2.5,0),
  '11_safe_extract':(-3.2,15.2,0),
  '12_hot_extract':(37.0,19.5,0),
  '7_main_house':(17.0,7.0,0),
  '4_police':(9.0,23.0,0),
  '5_warehouse':(31.0,12.0,0),
  '6_clinic':(5.0,7.0,0),
}

inv={}; loot_inv={}
for ob in asm.objects:
    base=ob.name.split('_INST_')[0]
    if ob.get('is_furniture'): inv[base]=inv.get(base,0)+1
    if ob.get('is_loot'): loot_inv[base]=loot_inv.get(base,0)+1

meta={
  'version':'v3e_r1',
  'instances':len(asm.objects),
  'furniture_inventory':inv,
  'loot_inventory':loot_inv,
  'keypoints_world':{k:list(v) for k,v in KEYPOINTS.items()},
  'buildings':{
    'main_house_v2_3':{'origin':[OX,OY],'size':[10,14],'frozen':True,'sign':'SIGN_ASH'},
    'police':{'poly':POL,'rooms':['lobby','corridor','office','interrogation','monitor','locker']},
    'warehouse':{'poly':WH,'rooms':['shelf_hall','side_A','side_B']},
    'clinic':{'poly':CL,'rooms':['waiting','consult','pharmacy']},
  },
  'camera':{'location':[round(float(v),4) for v in cam.location],'target':[17.5,15.5,0.5],'type':'ORTHO','ortho_scale':ORTHO,'depression_deg':DEPRESS,'azimuth_deg':AZ},
  'gray':{'wall_G1':0.78,'wall_G2':0.66,'floor_G3':0.38,'floor_G4':0.30,'loot_L':0.42,'loot_M':0.16,'loot_H':0.08},
  'notes':'enemy paths not modeled; irregular street polys from LAYOUT; cutaway no roofs',
}
with open(META,'w',encoding='utf-8') as f: json.dump(meta,f,ensure_ascii=False,indent=2)

os.makedirs(W,exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('ASSEMBLY_RENDER_DONE', json.dumps({'instances':len(asm.objects),'loot':loot_inv,'cam':meta['camera'],'keypoints':list(KEYPOINTS)},ensure_ascii=False))
