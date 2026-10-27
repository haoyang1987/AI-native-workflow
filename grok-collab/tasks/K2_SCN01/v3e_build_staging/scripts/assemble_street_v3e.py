# -*- coding: utf-8 -*-
"""K2_SCN01 v3e r3: readable street layers + fill framing + Blender-projected CMP keypoints."""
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
 "CAR_VAN_ABANDON","CAR_WRECK","FLOOR_YARD_2M","LOOT_CRATE_L","LOOT_CRATE_M","LOOT_CRATE_H","TRASH_BIN_S","CURB_STEP_2M"
]

def look_at(ob,target): ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
def simple_mat(name,v):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(v,v,v,1); bs.inputs['Roughness'].default_value=.55; return m

bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene; scene.unit_settings.system='METRIC'
try: scene.render.engine='BLENDER_EEVEE'
except Exception:
    try: scene.render.engine='BLENDER_EEVEE_NEXT'
    except Exception: pass
scene.render.resolution_x=1920; scene.render.resolution_y=1080; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'; scene.render.image_settings.color_mode='RGB'
scene.world=bpy.data.worlds.new('WORLD_GREY'); scene.world.use_nodes=True
bg=scene.world.node_tree.nodes['Background']; bg.inputs['Color'].default_value=(.04,.04,.045,1); bg.inputs['Strength'].default_value=.45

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
        ob['is_loot']=True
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

def inside_poly(pts,x,y):
    n=len(pts); c=False
    for i in range(n):
        x1,y1=pts[i]; x2,y2=pts[(i+1)%n]
        if ((y1>y)!=(y2>y)) and (x < (x2-x1)*(y-y1)/(y2-y1+1e-12)+x1):
            c=not c
    return c

def fill_poly(pts, kind='AS', z=0.0, step=None):
    name={'A':'FLOOR_TILE_1M_A','B':'FLOOR_TILE_1M_B','BR':'FLOOR_TILE_1M_BR',
          'SW':'FLOOR_SIDEWALK_2M','AS':'FLOOR_ASPHALT_2M','YD':'FLOOR_YARD_2M'}[kind]
    st=2.0 if kind in ('SW','AS','YD') else 1.0
    if step is not None: st=step
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    x0,x1=min(xs),max(xs); y0,y1=min(ys),max(ys)
    x=x0
    while x<=x1+1e-6:
        y=y0
        while y<=y1+1e-6:
            cx,cy=x+st*0.5,y+st*0.5
            if inside_poly(pts,cx,cy):
                inst(name,(cx,cy,z))
            y+=st
        x+=st

def curb_ring(pts, z=0.0):
    """Place CURB_STEP along polygon edges."""
    for i in range(len(pts)-1):
        x0,y0=pts[i]; x1,y1=pts[i+1]
        dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy)
        if L<0.2: continue
        ang=math.atan2(dy,dx)
        n=max(1,int(math.ceil(L/2.0)))
        for k in range(n):
            t=(k+0.5)*(L/n)
            inst('CURB_STEP_2M',(x0+math.cos(ang)*t, y0+math.sin(ang)*t, z), ang)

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

def gray_mat(name, v):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(v,v,v,1)
    bs.inputs['Roughness'].default_value=.55
    return m

def _bmesh_slab(name, pts_xy, z_top, thickness, gray, coll):
    """Continuous polygonal slab (no tile seams). pts_xy closed or open ring (not repeating first)."""
    import bmesh
    if len(pts_xy) < 3: return None
    # drop duplicate close
    pts=list(pts_xy)
    if math.hypot(pts[0][0]-pts[-1][0], pts[0][1]-pts[-1][1]) < 1e-6:
        pts=pts[:-1]
    mesh=bpy.data.meshes.new(name); ob=bpy.data.objects.new(name, mesh); coll.objects.link(ob)
    bm=bmesh.new(); z0=z_top-thickness
    vb=[bm.verts.new((p[0],p[1],z0)) for p in pts]
    vt=[bm.verts.new((p[0],p[1],z_top)) for p in pts]
    bm.verts.ensure_lookup_table(); n=len(pts)
    try:
        bm.faces.new(vt)
        bm.faces.new(list(reversed(vb)))
    except Exception:
        pass
    for i in range(n):
        j=(i+1)%n
        try: bm.faces.new([vb[i], vb[j], vt[j], vt[i]])
        except Exception: pass
    bm.normal_update(); bm.to_mesh(mesh); bm.free()
    mesh.materials.append(gray_mat('MAT_'+name, gray))
    # light bevel on edges for smoother silhouette
    try:
        mod=ob.modifiers.new('BEV','BEVEL')
        mod.width=0.04; mod.segments=2; mod.limit_method='ANGLE'; mod.angle_limit=math.radians(30)
    except Exception:
        pass
    return ob

def corridor_ring(pts, half_w):
    """Offset polyline to a closed ribbon polygon (miter-ish)."""
    n=len(pts)
    if n < 2: return []
    left=[]; right=[]
    for i in range(n):
        if i==0:
            dx,dy=pts[1][0]-pts[0][0], pts[1][1]-pts[0][1]
        elif i==n-1:
            dx,dy=pts[i][0]-pts[i-1][0], pts[i][1]-pts[i-1][1]
        else:
            dx1,dy1=pts[i][0]-pts[i-1][0], pts[i][1]-pts[i-1][1]
            dx2,dy2=pts[i+1][0]-pts[i][0], pts[i+1][1]-pts[i][1]
            L1=math.hypot(dx1,dy1) or 1; L2=math.hypot(dx2,dy2) or 1
            dx,dy=dx1/L1+dx2/L2, dy1/L1+dy2/L2
        L=math.hypot(dx,dy) or 1
        px,py=-dy/L, dx/L
        left.append((pts[i][0]+px*half_w, pts[i][1]+py*half_w))
        right.append((pts[i][0]-px*half_w, pts[i][1]-py*half_w))
    return left + list(reversed(right))

def make_corridor_slab(name, pts, half_w, z_top, thickness, gray):
    ring=corridor_ring(pts, half_w)
    return _bmesh_slab(name, ring, z_top, thickness, gray, asm)

def make_wall_ring(name, pts, z0, height, thick, gray, closed=True):
    """Continuous perimeter wall / curb ribbon along polygon edges.
    closed=False for open curb polylines (do NOT connect end→start — that draws stray diagonals)."""
    import bmesh
    pts=list(pts)
    if closed and math.hypot(pts[0][0]-pts[-1][0], pts[0][1]-pts[-1][1]) > 1e-6:
        pts=pts+[pts[0]]
    mesh=bpy.data.meshes.new(name); ob=bpy.data.objects.new(name, mesh); asm.objects.link(ob)
    bm=bmesh.new()
    # build as chain of quads offset inward/outward by thick/2
    segs=[]
    for i in range(len(pts)-1):
        x0,y0=pts[i]; x1,y1=pts[i+1]
        dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy)
        if L<0.05: continue
        ux,uy=dx/L,dy/L; px,py=-uy,ux
        # outward + inward
        a=(x0+px*thick*.5, y0+py*thick*.5, z0)
        b=(x1+px*thick*.5, y1+py*thick*.5, z0)
        c=(x1-px*thick*.5, y1-py*thick*.5, z0)
        d=(x0-px*thick*.5, y0-py*thick*.5, z0)
        a2=(a[0],a[1],z0+height); b2=(b[0],b[1],z0+height); c2=(c[0],c[1],z0+height); d2=(d[0],d[1],z0+height)
        va,vb,vc,vd=bm.verts.new(a),bm.verts.new(b),bm.verts.new(c),bm.verts.new(d)
        va2,vb2,vc2,vd2=bm.verts.new(a2),bm.verts.new(b2),bm.verts.new(c2),bm.verts.new(d2)
        for face in ([va,vb,vb2,va2],[vb,vc,vc2,vb2],[vc,vd,vd2,vc2],[vd,va,va2,vd2],[va2,vb2,vc2,vd2],[va,vd,vc,vb]):
            try: bm.faces.new(face)
            except Exception: pass
    bm.normal_update(); bm.to_mesh(mesh); bm.free()
    mesh.materials.append(gray_mat('MAT_'+name, gray))
    try:
        mod=ob.modifiers.new('BEV','BEVEL'); mod.width=0.03; mod.segments=2
    except Exception:
        pass
    return ob

def lane_dash(x,y,z,ang, length=0.9, width=0.12):
    """Short lane dash as local mesh — never long module strips that poke out."""
    import bmesh
    name='LANE_DASH_%03d'%len([o for o in bpy.data.objects if o.name.startswith('LANE_DASH')])
    mesh=bpy.data.meshes.new(name); ob=bpy.data.objects.new(name, mesh); asm.objects.link(ob)
    bm=bmesh.new()
    hx,hy=length*.5, width*.5; z0,z1=z, z+0.02
    # local rect then rotate
    corners=[(-hx,-hy),(hx,-hy),(hx,hy),(-hx,hy)]
    ca,sa=math.cos(ang),math.sin(ang)
    xy=[(x+cx*ca-cy*sa, y+cx*sa+cy*ca) for cx,cy in corners]
    vb=[bm.verts.new((p[0],p[1],z0)) for p in xy]
    vt=[bm.verts.new((p[0],p[1],z1)) for p in xy]
    bm.faces.new(vt); bm.faces.new(list(reversed(vb)))
    for i in range(4):
        j=(i+1)%4
        bm.faces.new([vb[i],vb[j],vt[j],vt[i]])
    bm.to_mesh(mesh); bm.free()
    mesh.materials.append(gray_mat('MAT_LANE', 0.70))
    return ob

# ========== GROUND BASE: continuous sidewalk pad (no 2m tiles) ==========
SW_Z=0.15
SITE_PAD=[(-4.8,-3.2),(27.5,-3.2),(37,7),(40,22),(32,35.5),(8,35.5),(-4.2,27),(-4.8,8)]
_bmesh_slab('SITE_SIDEWALK', SITE_PAD, SW_Z, 0.08, 0.38, asm)

# ========== CARRIAGEWAYS: continuous corridor slabs ==========
AS_Z=0.20; AS_T=0.06; AS_G=0.16
SOUTH_RD=[(8.5,-3.5),(8.5,2.0),(10.0,6.0),(12.0,10.0),(14.0,14.0)]
BEND_E=[(14.0,14.0),(18.0,15.5),(24.0,16.5),(30.0,15.0),(34.0,12.0),(36.5,16.0),(35.0,22.0)]
NORTH_RD=[(34.0,24.0),(30.0,30.0),(22.0,33.5),(12.0,33.5),(6.0,31.0),(2.0,26.0)]
LINK_W=[(2.0,26.0),(-1.0,22.0),(-2.5,18.0)]
WEST_RD=[(-2.5,18.0),(-2.5,14.0),(-2.5,10.0),(-2.5,8.2)]
MID_S=[(4.0,4.5),(8.5,3.5),(12.0,3.0),(16.0,4.0)]
SOUTH_MOUTH=[(5.5,-3.6),(12.0,-3.6),(12.0,-0.8),(5.5,-0.8)]

make_corridor_slab('ROAD_SOUTH', SOUTH_RD, 3.2, AS_Z, AS_T, AS_G)
make_corridor_slab('ROAD_BEND_E', BEND_E, 2.8, AS_Z, AS_T, AS_G)
make_corridor_slab('ROAD_NORTH', NORTH_RD, 3.0, AS_Z, AS_T, AS_G)
make_corridor_slab('ROAD_LINK_W', LINK_W, 2.4, AS_Z, AS_T, AS_G)
make_corridor_slab('ROAD_WEST', WEST_RD, 2.2, AS_Z, AS_T, AS_G)
make_corridor_slab('ROAD_MID_S', MID_S, 2.2, AS_Z, AS_T, AS_G)
_bmesh_slab('ROAD_MOUTH', SOUTH_MOUTH, AS_Z, AS_T, AS_G, asm)

# Soft curb ribbons along roads (continuous, not CURB_STEP tiles)
for nm, pts, hw in [('CURB_SOUTH',SOUTH_RD,3.35),('CURB_BEND',BEND_E,2.95),('CURB_NORTH',NORTH_RD,3.15),
                    ('CURB_LINK',LINK_W,2.55),('CURB_WEST',WEST_RD,2.35),('CURB_MID',MID_S,2.35)]:
    # thin wall-like curb on both sides via two offset polylines as rings? use wall along offset lines
    ring=corridor_ring(pts, hw)
    # only outer edge of ring as wall path — simpler: wall along left and right of corridor
    n=len(pts)
    left=[]; right=[]
    for i in range(n):
        if i==0: dx,dy=pts[1][0]-pts[0][0], pts[1][1]-pts[0][1]
        elif i==n-1: dx,dy=pts[i][0]-pts[i-1][0], pts[i][1]-pts[i-1][1]
        else:
            dx1,dy1=pts[i][0]-pts[i-1][0], pts[i][1]-pts[i-1][1]
            dx2,dy2=pts[i+1][0]-pts[i][0], pts[i+1][1]-pts[i][1]
            L1=math.hypot(dx1,dy1) or 1; L2=math.hypot(dx2,dy2) or 1
            dx,dy=dx1/L1+dx2/L2, dy1/L1+dy2/L2
        L=math.hypot(dx,dy) or 1; px,py=-dy/L, dx/L
        left.append((pts[i][0]+px*hw, pts[i][1]+py*hw))
        right.append((pts[i][0]-px*hw, pts[i][1]-py*hw))
    make_wall_ring(nm+'_L', left, 0.15, 0.14, 0.18, 0.45, closed=False)
    make_wall_ring(nm+'_R', right, 0.15, 0.14, 0.18, 0.45, closed=False)

# ========== YARDS (continuous slabs) ==========
YARD_P=[(14.5,15.5),(19.5,15.5),(20.5,19.0),(15.0,19.5)]
_bmesh_slab('YARD_POLICE', YARD_P, 0.18, 0.06, 0.32, asm)
_bmesh_slab('YARD_NORTH', [(18.0,29.5),(32.0,29.5),(32.0,33.0),(18.0,33.0)], 0.18, 0.06, 0.32, asm)
_bmesh_slab('YARD_WH', [(36.0,10.0),(40.5,10.0),(40.5,20.0),(36.0,20.0)], 0.18, 0.06, 0.32, asm)
# short parking dashes INSIDE yards only
for i in range(3):
    lane_dash(15.6+i*1.5, 16.0, 0.20, 0.0, length=1.2, width=0.10)
for i in range(5):
    lane_dash(19.0+i*2.0, 30.6, 0.20, math.radians(55), length=1.3, width=0.10)

# Lane dashes strictly on road centerlines (short)
for x in (7.0, 9.0, 11.0):
    lane_dash(x, -1.8, 0.22, 0.0, length=0.8)
for t,(x,y) in enumerate([(8.5,0.5),(10.0,5.0),(12.5,9.5),(14.5,13.0)]):
    lane_dash(x,y,0.22, math.radians(15+t*12), length=0.85)
for y in (11.0, 13.5, 16.0):
    lane_dash(-2.5, y, 0.22, math.pi/2, length=0.8)
for (x,y,a) in [(28.0,15.5,5),(31.0,14.0,25),(34.0,13.5,40)]:
    lane_dash(x,y,0.22, math.radians(a), length=0.85)
# crosswalk short dashes at south mouth — stay on asphalt
for i in range(4):
    lane_dash(7.2+i*0.7, -1.0, 0.22, math.pi/2, length=0.55, width=0.18)

# Outer edge: ONE continuous perimeter wall (not tile curb steps)
make_wall_ring('SITE_PERIMETER_WALL', SITE_PAD, 0.0, 1.05, 0.28, 0.66)

# ========== ⑦ v2.3 MAIN HOUSE (12,0)-(22,14) ==========
OX,OY=12.0,0.0
FZ=0.02
for x in range(10):
    for y in range(7): inst('FLOOR_TILE_1M_A',(OX+x+.5,OY+y+.5,FZ))
    for y in range(7,14): inst('FLOOR_TILE_1M_B',(OX+x+.5,OY+y+.5,FZ))
for x in range(3):
    for y in range(3,6): inst('FLOOR_TILE_1M_BR',(OX+x+.5,OY+y+.5,FZ+.012))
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

# ========== ④ POLICE (north) ==========
POL=[(4,18),(14,17),(16,22),(15,28),(8,29),(3,25),(2,20)]
fill_poly(POL+[POL[0]],'A',FZ,1.0)
wall_poly(POL+[POL[0]])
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

# ========== ⑤ WAREHOUSE (east) ==========
WH=[(24,8),(36,6),(38,16),(26,18)]
fill_poly(WH+[WH[0]],'B',FZ,1.0)
wall_poly(WH+[WH[0]])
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

# ========== ⑥ CLINIC (west-south) ==========
CL=[(0,4),(9,3),(10,10),(1,11)]
fill_poly(CL+[CL[0]],'BR',FZ,1.0)
wall_poly(CL+[CL[0]])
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

# landmarks ⑩⑪⑫
inst('LAMP_STREET',(6.5,-2.2,0),0); inst('LAMP_STREET',(10.5,-2.2,0),0)
inst('BUSH_S',(5.0,-1.6,0),0); inst('BUSH_S',(12.0,-1.5,0),0)
inst('CONTAINER_20FT',(-3.0,13.2,0),math.pi/2)
inst('TRASH_BIN_S',(-2.0,15.5,0),0)
inst('LOOT_CRATE_L',(-3.0,14.5,0),0,loot=True)
inst('BARRIER_BOLLARD',(-1.5,10.5,0),0); inst('BARRIER_BOLLARD',(-1.5,16.5,0),0)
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

# NO giant ground plane — street polys are the floor; world bg only

def area(name,loc,energy,size,look=(18,16,.4)):
    data=bpy.data.lights.new(name,'AREA'); data.energy=energy; data.shape='DISK'; data.size=size
    ob=bpy.data.objects.new(name,data); env.objects.link(ob); ob.location=loc; look_at(ob,look); return ob
area('KEY_LIGHT',(12,-2,24),3800,11); area('FILL_LIGHT',(-4,20,18),2100,13); area('RIM_LIGHT',(32,30,20),2300,10)


# Cull thin/long leftovers and anything clearly outside the site pad
_KILL_PREFIX=('ROAD_LANE_MARK','PARKING_STALL_MARK','CURB_STEP','CROSSWALK_STRIP')
def _out_of_site(x,y, margin=1.2):
    # inflate SITE_PAD test
    xs=[p[0] for p in SITE_PAD]; ys=[p[1] for p in SITE_PAD]
    return x<min(xs)-margin or x>max(xs)+margin or y<min(ys)-margin or y>max(ys)+margin

for ob in list(bpy.data.objects):
    nm=ob.name
    if any(nm.startswith(p) for p in _KILL_PREFIX):
        bpy.data.objects.remove(ob, do_unlink=True); continue
    # long thin leftovers poking out (skip buildings/furniture/loot/cameras/lights)
    if nm.startswith(('WALL_','FLOOR_','DESK','CHAIR','CABINET','SHELF','SOFA','TABLE','RUG','SAFE','MONITOR','PLANT','BOX_','PROP_','WATER','DUMPSTER','DOOR_','SIGN_','BREACH','WINDOW','LOOT_','TREE_','BUSH_','LAMP_','CAR_','CONTAINER','TRASH','GATE_','GUARD_','CAM_','KEY_','FILL_','RIM_','SITE_','ROAD_','YARD_','CURB_','LANE_','BARRIER')):
        continue
    try:
        x,y=float(ob.location.x), float(ob.location.y)
    except Exception:
        continue
    if _out_of_site(x,y):
        bpy.data.objects.remove(ob, do_unlink=True)

# Move west-alley container fully inside pad
for ob in bpy.data.objects:
    if ob.name.startswith('CONTAINER_20FT'):
        ob.location.x=max(ob.location.x, -3.6)

# Camera 55/-20; fill frame using LAYOUT world extents (bound_box can be wrong pre-update)
bpy.context.view_layer.update()
DEPRESS=55.0; AZ=-20.0
# LAYOUT street+buildings roughly x[-4.5,39.5] y[-3.5,35]
minx,maxx,miny,maxy=-4.5,39.5,-3.5,35.0
span_x=maxx-minx; span_y=maxy-miny
TARGET=Vector((17.2, 14.2, 0.5))
# Fill frame: r1 ortho=82 too empty; aim ~58-62 so block dominates with >=40px margin
# At 55° dep, vertical footprint ≈ span_y * cos-ish; empirical fit:
ORTHO=84.0
H_DIST=54.0
az=math.radians(AZ); dep=math.radians(DEPRESS)
CAM_LOC=TARGET+Vector((H_DIST*math.cos(az), H_DIST*math.sin(az), H_DIST*math.tan(dep)))
camd=bpy.data.cameras.new('CAM_V3E'); cam=bpy.data.objects.new('CAM_V3E',camd); env.objects.link(cam)
cam.location=CAM_LOC; camd.type='ORTHO'; camd.ortho_scale=ORTHO; camd.clip_end=900
look_at(cam,TARGET); scene.camera=cam
scene.render.filepath=PNG
scene['version']='v3e_r3'
# ensure asphalt reads darker than sidewalk under EEVEE
for m in bpy.data.materials:
    if m.name in ('MAT_G8',) and m.use_nodes:
        bs=m.node_tree.nodes.get('Principled BSDF')
        if bs: bs.inputs['Base Color'].default_value=(0.16,0.16,0.16,1)
scene['camera_azimuth']=AZ; scene['camera_depression']=DEPRESS; scene['ortho_scale']=ORTHO

# Keypoints world (LAYOUT)
KEYPOINTS={
  '10_spawn':(8.5,-2.5,0.2),
  '11_safe_extract':(-3.2,15.2,0.2),
  '12_hot_extract':(37.0,19.5,0.5),
  '7_main_house':(17.0,7.0,0.5),
  '4_police':(9.0,23.0,0.5),
  '5_warehouse':(31.0,12.0,0.5),
  '6_clinic':(5.0,7.0,0.5),
  'layout_north':(18.0,34.0,0.2),  # north tip for CMP arrow
}

# Project with Blender world_to_camera_view (correct)
from bpy_extras.object_utils import world_to_camera_view
deps=bpy.context.evaluated_depsgraph_get()
Wpx,Hpx=1920,1080
kp_px={}
for k,pos in KEYPOINTS.items():
    ndc=world_to_camera_view(scene, cam, Vector(pos))
    # ndc.x/y in 0..1 if in frame; z depth
    px=ndc.x*Wpx; py=(1.0-ndc.y)*Hpx
    kp_px[k]={'world':list(pos),'px':[round(px,1),round(py,1)],'ndc':[round(ndc.x,4),round(ndc.y,4),round(ndc.z,4)],
              'on_frame': bool(0<=ndc.x<=1 and 0<=ndc.y<=1 and ndc.z>0)}

inv={}; loot_inv={}
for ob in asm.objects:
    base=ob.name.split('_INST_')[0]
    if ob.get('is_furniture'): inv[base]=inv.get(base,0)+1
    if ob.get('is_loot'): loot_inv[base]=loot_inv.get(base,0)+1

meta={
  'version':'v3e_r2',
  'instances':len(asm.objects),
  'furniture_inventory':inv,
  'loot_inventory':loot_inv,
  'keypoints_world':{k:list(v) for k,v in KEYPOINTS.items()},
  'keypoints_px':kp_px,
  'camera_note':'az=-20 rotates view ~20° vs layout N-up; CMP draws layout-north arrow',
  'layout_north_in_image_deg_approx': AZ,  # layout +Y (north) appears rotated by camera azimuth in screen
  'buildings':{
    'main_house_v2_3':{'origin':[OX,OY],'size':[10,14],'frozen':True},
    'police':{'poly':POL},
    'warehouse':{'poly':WH},
    'clinic':{'poly':CL},
  },
  'street_layers':{'asphalt_G8':0.16, 'road_mesh':'continuous_poly','sidewalk_G8b':0.38,'sidewalk_z':SW_Z,'curb_h':0.15,'yard':0.32,'lane':0.70},
  'content_aabb':{'min':[minx,miny],'max':[maxx,maxy],'span':[span_x,span_y]},
  'camera':{'location':[round(float(v),4) for v in cam.location],'target':[round(float(v),4) for v in TARGET],'type':'ORTHO','ortho_scale':ORTHO,'depression_deg':DEPRESS,'azimuth_deg':AZ,'H_DIST':round(H_DIST,2)},
}
with open(META,'w',encoding='utf-8') as f: json.dump(meta,f,ensure_ascii=False,indent=2)

os.makedirs(W,exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('ASSEMBLY_RENDER_DONE', json.dumps({'instances':len(asm.objects),'loot':loot_inv,'cam':meta['camera'],'kp':{k:v['px'] for k,v in kp_px.items()}},ensure_ascii=False))
