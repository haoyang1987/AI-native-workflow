# -*- coding: utf-8 -*-
"""K2_SCN01 v3e r5: readable street layers + fill framing + Blender-projected CMP keypoints."""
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

def _bmesh_slab_holes(name, outer_pts, holes, z_top, thickness, gray, coll):
    """Site sidewalk with building footprints cut out so interior floors stay visible."""
    ob = _bmesh_slab(name, outer_pts, z_top, thickness, gray, coll)
    if ob is None: return None
    import bmesh
    cutters=[]
    for i,hole in enumerate(holes):
        c=_bmesh_slab(f'{name}_HOLE_{i}', hole, z_top+0.5, thickness+1.2, gray, coll)
        if c is None: continue
        cutters.append(c)
        mod=ob.modifiers.new(f'BOOL{i}','BOOLEAN')
        mod.operation='DIFFERENCE'; mod.object=c
        try: mod.solver='EXACT'
        except Exception: pass
    bpy.context.view_layer.objects.active=ob
    ob.select_set(True)
    for mod in list(ob.modifiers):
        if mod.type=='BOOLEAN':
            try: bpy.ops.object.modifier_apply(modifier=mod.name)
            except Exception as e: print('bool fail', e)
    ob.select_set(False)
    for c in cutters:
        try: bpy.data.objects.remove(c, do_unlink=True)
        except Exception: pass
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

# ========== GROUND BASE: sidewalk 0.52 with building holes (interior floors stay visible) ==========
SW_Z=0.15
SW_G=0.52   # pulled away from interior G3=0.38
YD_G=0.46   # yard distinct from sidewalk and interior
AS_Z=0.18; AS_T=0.06; AS_G=0.16  # road slightly above sidewalk pad (visible); buildings cut out of pad
SITE_PAD=[(-4.8,-3.2),(27.5,-3.2),(24.5,7.70),(37.5,7.70),(38.8,9.5),(40,22),(32,35.5),(8,35.5),(-4.2,27),(-4.8,8)]
# holes ≈ building footprints (expanded); match POL/WH/CL/mainhouse below
HOLE_MAIN=[(11.7,-0.3),(22.3,-0.3),(22.3,14.3),(11.7,14.3)]
HOLE_POL=[(3.5,17.5),(14.5,16.5),(16.5,22),(15.5,28.5),(7.5,29.5),(2.5,25.5),(1.5,20)]
HOLE_WH=[(23.5,7.5),(36.5,5.5),(38.5,16.5),(25.5,18.5)]
HOLE_CL=[(-0.3,3.5),(9.3,2.5),(10.3,10.5),(0.7,11.5)]
_bmesh_slab_holes('SITE_SIDEWALK', SITE_PAD, [HOLE_MAIN, HOLE_POL, HOLE_WH, HOLE_CL], SW_Z, 0.08, SW_G, asm)

# ========== CARRIAGEWAYS: continuous corridor slabs ==========
SOUTH_RD=[(8.5,-3.5),(8.5,2.0),(10.0,6.0),(12.0,10.0),(14.0,14.0)]
# stay NORTH of warehouse south wall (no south spur past WH exterior)
BEND_E=[(14.0,14.0),(18.0,15.5),(24.0,16.5),(30.0,16.5),(34.0,17.0),(36.5,18.0),(35.0,22.0)]
NORTH_RD=[(34.0,24.0),(30.0,30.0),(22.0,33.5),(12.0,33.5),(6.0,31.0),(2.0,26.0)]
LINK_W=[(2.0,26.0),(-1.0,22.0),(-2.5,18.0)]
WEST_RD=[(-2.5,18.0),(-2.5,14.0),(-2.5,10.0),(-2.5,8.2)]
MID_S=[(4.0,4.5),(8.5,3.5),(12.0,3.0),(16.0,4.0)]
SOUTH_MOUTH=[(5.5,-3.6),(12.0,-3.6),(12.0,-0.8),(5.5,-0.8)]

make_corridor_slab('ROAD_SOUTH', SOUTH_RD, 3.2, AS_Z, AS_T, AS_G)
make_corridor_slab('ROAD_BEND_E', BEND_E, 2.2, AS_Z, AS_T, AS_G)
make_corridor_slab('ROAD_NORTH', NORTH_RD, 3.0, AS_Z, AS_T, AS_G)
make_corridor_slab('ROAD_LINK_W', LINK_W, 2.4, AS_Z, AS_T, AS_G)
make_corridor_slab('ROAD_WEST', WEST_RD, 2.2, AS_Z, AS_T, AS_G)
make_corridor_slab('ROAD_MID_S', MID_S, 2.2, AS_Z, AS_T, AS_G)
_bmesh_slab('ROAD_MOUTH', SOUTH_MOUTH, AS_Z, AS_T, AS_G, asm)

# Soft curb ribbons along roads (continuous, not CURB_STEP tiles)
for nm, pts, hw in [('CURB_SOUTH',SOUTH_RD,3.35),('CURB_BEND',BEND_E,2.35),('CURB_NORTH',NORTH_RD,3.15),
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
    make_wall_ring(nm+'_L', left, 0.15, 0.12, 0.16, 0.45, closed=False)
    make_wall_ring(nm+'_R', right, 0.15, 0.12, 0.16, 0.45, closed=False)

# ========== YARDS (continuous slabs) ==========
YARD_P=[(14.5,15.5),(19.5,15.5),(20.5,19.0),(15.0,19.5)]
_bmesh_slab('YARD_POLICE', YARD_P, 0.18, 0.06, YD_G, asm)
_bmesh_slab('YARD_NORTH', [(18.0,29.5),(32.0,29.5),(32.0,33.0),(18.0,33.0)], 0.18, 0.06, YD_G, asm)
_bmesh_slab('YARD_WH', [(36.8,10.5),(40.5,10.5),(40.5,17.5),(36.8,17.5)], 0.18, 0.06, YD_G, asm)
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
for (x,y,a) in [(28.0,16.2,5),(31.0,16.5,15),(34.0,17.2,25)]:
    lane_dash(x,y,0.22, math.radians(a), length=0.85)
# crosswalk short dashes at south mouth — stay on asphalt
for i in range(4):
    lane_dash(7.2+i*0.7, -1.0, 0.22, math.pi/2, length=0.55, width=0.18)

# Outer edge: ONE continuous perimeter wall (not tile curb steps)
make_wall_ring('SITE_PERIMETER_WALL', SITE_PAD, 0.0, 1.2, 0.50, 0.66)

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


# --- r4: densify distinct interiors (police office / warehouse storage / clinic waiting) ---
# Police: more desks+file cabinets clustered
for xx,yy in [(5.5,20.5),(7.0,20.5),(12.0,22.5),(13.5,26.5)]:
    inst('CABINET_FILE',(xx,yy,0),0,furniture=True)
inst('SOFA_3S',(4.8,22.0,0), math.radians(90),furniture=True)
inst('WATER_COOLER',(9.5,18.8,0),0,furniture=True)
# Warehouse: extra shelf rows + box stacks (storage language)
for i in range(3):
    inst('SHELF_TALL',(29.0+i*2.0,15.0,0), math.radians(-8),furniture=True)
    inst('BOX_STACK',(29.2+i*2.0,9.5,0),0,furniture=True)
inst('DUMPSTER',(25.8,9.2,0),0)
# Clinic: waiting + exam — sofa/coffee vs desks
inst('SOFA_3S',(2.8,8.5,0), math.radians(-10),furniture=True)
inst('TABLE_COFFEE',(3.5,9.2,0),0,furniture=True)
inst('RUG_RECT',(3.0,8.8,.04),0,furniture=True)
inst('PLANT_POT_M',(1.6,9.5,0),0,furniture=True)
inst('CHAIR_OFFICE',(6.2,4.5,0),0,furniture=True)
inst('CHAIR_OFFICE',(7.8,4.5,0),0,furniture=True)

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


# --- r4: enforce v2.3 wall gray/size visibility; interior floors already G3/G4 ---
for ob in list(bpy.data.objects):
    if not ob.name.startswith('WALL_'): continue
    # ensure unscaled 1.2h / 0.5t modules
    ob.scale=(1.0,1.0,1.0)
    for s in ob.material_slots:
        m=s.material
        if not m or not m.use_nodes: continue
        bs=m.node_tree.nodes.get('Principled BSDF')
        if not bs: continue
        # keep G1=0.78 primary; darken some to G2=0.66 for room readout
        v=bs.inputs['Base Color'].default_value[0]
        if abs(v-0.78)<0.05 or abs(v-0.66)<0.05:
            pass
        else:
            bs.inputs['Base Color'].default_value=(0.78,0.78,0.78,1)
# alternate interior partition feel: every 3rd wall -> G2
wi=0
for ob in list(bpy.data.objects):
    if not ob.name.startswith('WALL_STR'): continue
    wi+=1
    if wi%3: continue
    for s in ob.material_slots:
        m=s.material
        if m and m.use_nodes:
            bs=m.node_tree.nodes.get('Principled BSDF')
            if bs: bs.inputs['Base Color'].default_value=(0.66,0.66,0.66,1)

# ensure floor tile mats stay frozen 0.38 / 0.30
for ob in bpy.data.objects:
    if ob.name.startswith('FLOOR_TILE_1M_A') or ob.name.startswith('FLOOR_TILE_1M_BR'):
        for s in ob.material_slots:
            m=s.material
            if m and m.use_nodes:
                bs=m.node_tree.nodes.get('Principled BSDF')
                if bs: bs.inputs['Base Color'].default_value=(0.38,0.38,0.38,1)
    if ob.name.startswith('FLOOR_TILE_1M_B'):
        for s in ob.material_slots:
            m=s.material
            if m and m.use_nodes:
                bs=m.node_tree.nodes.get('Principled BSDF')
                if bs: bs.inputs['Base Color'].default_value=(0.30,0.30,0.30,1)


# --- r5: delete faces / objects outside SITE_PERIMETER (SITE_PAD), whole site ---
def _inside_pad(x,y, pts=SITE_PAD, eps=0.05):
    # inflate slightly inward: treat near-boundary as inside; outside = clearly out
    n=len(pts); c=False
    for i in range(n):
        x1,y1=pts[i]; x2,y2=pts[(i+1)%n]
        if ((y1>y)!=(y2>y)) and (x < (x2-x1)*(y-y1)/(y2-y1+1e-12)+x1):
            c=not c
    if c: return True
    # also accept if within eps of any edge (wall thickness)
    for i in range(n):
        x1,y1=pts[i]; x2,y2=pts[(i+1)%n]
        dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy) or 1
        t=max(0,min(1,((x-x1)*dx+(y-y1)*dy)/(L*L)))
        px,py=x1+t*dx,y1+t*dy
        if math.hypot(x-px,y-py) <= 0.35:  # half wall thick + slack
            return True
    return False

import bmesh
removed_faces=0; removed_objs=0
for ob in list(bpy.data.objects):
    if ob.type != 'MESH': continue
    if ob.name.startswith(('CAM_','KEY_','FILL_','RIM_')): continue
    # skip module prototypes in unused collections if any — only clip scene instances
    # world-space face centroids
    try:
        dg=bpy.context.evaluated_depsgraph_get()
        eval_ob=ob.evaluated_get(dg)
        me=eval_ob.to_mesh()
    except Exception:
        me=ob.data
    if me is None or len(me.polygons)==0:
        try: ob.to_mesh_clear()
        except Exception: pass
        continue
    mw=ob.matrix_world
    face_keep=[]
    for poly in me.polygons:
        # centroid in local -> world
        cx=cy=cz=0.0
        for vi in poly.vertices:
            co=mw @ me.vertices[vi].co
            cx+=co.x; cy+=co.y; cz+=co.z
        n=len(poly.vertices) or 1
        cx/=n; cy/=n
        face_keep.append(_inside_pad(cx,cy))
    try: ob.to_mesh_clear()
    except Exception: pass
    if all(face_keep):
        continue
    if not any(face_keep):
        bpy.data.objects.remove(ob, do_unlink=True); removed_objs+=1; continue
    # delete outside faces on original mesh
    bm=bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
    # recompute keep on original (may differ slightly from eval)
    kill=[]
    mw=ob.matrix_world
    for f in bm.faces:
        cx=cy=0.0
        for v in f.verts:
            co=mw @ v.co; cx+=co.x; cy+=co.y
        n=len(f.verts) or 1; cx/=n; cy/=n
        if not _inside_pad(cx,cy):
            kill.append(f)
    removed_faces += len(kill)
    bmesh.ops.delete(bm, geom=kill, context='FACES')
    bm.to_mesh(ob.data); bm.free(); ob.data.update()
print('PERIMETER_CLIP removed_faces', removed_faces, 'removed_objs', removed_objs)

# r5e: kill ALL ground/floor/curb faces south of real WH exterior south wall (y≈8.46)
# pad still contains a sidewalk tongue here; user flags it as trapezoid gray spur
def _south_of_wh(x,y):
    if x < 23.0 or x > 39.0: return False
    # WH south wall runs ~y=8.46 across x≈24..38 (slight tilt SE)
    y_wall = 8.46 - 0.05*(x - 31.0)
    return y < y_wall - 0.05

# bisect long ground meshes along WH south wall so vertex-test can drop the south half
_bisect_n=0
for _bn in ('SITE_SIDEWALK','SITE_PERIMETER_WALL'):
    _ob=bpy.data.objects.get(_bn)
    if not _ob or _ob.type!='MESH': continue
    bm=bmesh.new(); bm.from_mesh(_ob.data); bm.faces.ensure_lookup_table()
    # plane: y - (8.46 - 0.05*(x-31)) = 0  =>  0.05*x + y - (8.46+0.05*31) = 0
    # plane_no = (0.05, 1, 0), plane_co at (31, 8.46, 0)
    geo=bm.verts[:]+bm.edges[:]+bm.faces[:]
    ret=bmesh.ops.bisect_plane(bm, geom=geo, dist=0.001,
        plane_co=Vector((31.0, 8.46, 0.0)), plane_no=Vector((0.05, 1.0, 0.0)), clear_inner=False, clear_outer=False)
    bm.to_mesh(_ob.data); _ob.data.update(); bm.free(); _bisect_n+=1
print('WH_SOUTH_BISECT', _bisect_n)

spur_kill=0; spur_objs=0
_SPUR_PREFIX=('SITE_SIDEWALK','YARD_','ROAD_','CURB_','LANE_','SITE_PERIMETER','FLOOR_','PAD_','SIDEWALK','ASPHALT')
for ob in list(bpy.data.objects):
    if ob.type!='MESH': continue
    if not ob.name.startswith(_SPUR_PREFIX):
        continue
    bm=bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
    mw=ob.matrix_world; kill=[]
    for f in bm.faces:
        # kill if ANY vertex is south of WH wall (large sidewalk faces span the line)
        south_hit=False
        for v in f.verts:
            co=mw@v.co
            if _south_of_wh(co.x, co.y):
                south_hit=True; break
        if south_hit:
            kill.append(f)
    if kill:
        spur_kill += len(kill)
        if len(kill)==len(bm.faces):
            bm.free(); bpy.data.objects.remove(ob, do_unlink=True); spur_objs+=1; continue
        bmesh.ops.delete(bm, geom=kill, context='FACES')
        bm.to_mesh(ob.data); ob.data.update()
    bm.free()
print('WH_SOUTH_SPUR_KILL', spur_kill, 'removed_objs', spur_objs)

# also delete props (DUMPSTER/TREE/TRASH/LAMP) fully south of WH wall
prop_kill=0
for ob in list(bpy.data.objects):
    if ob.type!='MESH': continue
    if not ob.name.startswith(('DUMPSTER','TREE_','TRASH_','LAMP_','BENCH_','BARRIER_')): continue
    mw=ob.matrix_world; o=mw.translation
    if _south_of_wh(o.x, o.y):
        bpy.data.objects.remove(ob, do_unlink=True); prop_kill+=1
print('WH_SOUTH_PROP_KILL', prop_kill)

# also re-clip with STRICT outside (no edge eps) for ground-like meshes only
def _inside_pad_strict(x,y, pts=SITE_PAD):
    n=len(pts); c=False
    for i in range(n):
        x1,y1=pts[i]; x2,y2=pts[(i+1)%n]
        if ((y1>y)!=(y2>y)) and (x < (x2-x1)*(y-y1)/(y2-y1+1e-12)+x1):
            c=not c
    return c

strict_kill=0
for ob in list(bpy.data.objects):
    if ob.type!='MESH': continue
    if not ob.name.startswith(_SPUR_PREFIX): continue
    bm=bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
    mw=ob.matrix_world; kill=[]
    for f in bm.faces:
        # kill face if ANY vertex is clearly outside (more aggressive than centroid)
        outs=0; cx=cy=0.0
        for v in f.verts:
            co=mw@v.co; cx+=co.x; cy+=co.y
            if not _inside_pad_strict(co.x, co.y): outs+=1
        n=len(f.verts) or 1; cx/=n; cy/=n
        if outs>=2 or not _inside_pad_strict(cx,cy):
            kill.append(f)
    if kill:
        if len(kill)==len(bm.faces):
            bm.free(); bpy.data.objects.remove(ob, do_unlink=True); strict_kill+=len(kill); continue
        strict_kill += len(kill)
        bmesh.ops.delete(bm, geom=kill, context='FACES')
        bm.to_mesh(ob.data); ob.data.update()
    bm.free()
print('STRICT_PAD_GROUND_KILL', strict_kill)

# r5g: strip SITE_PERIMETER_WALL faces along WH south — they read as the trapezoid spur
peri_kill=0
ob=bpy.data.objects.get('SITE_PERIMETER_WALL')
if ob and ob.type=='MESH':
    bm=bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table()
    mw=ob.matrix_world; kill=[]
    for f in bm.faces:
        cx=cy=cz=0.0
        for v in f.verts:
            co=mw@v.co; cx+=co.x; cy+=co.y; cz+=co.z
        n=len(f.verts) or 1; cx/=n; cy/=n; cz/=n
        if 23.0 <= cx <= 39.0 and cy < 9.0:
            kill.append(f)
    if kill:
        peri_kill=len(kill)
        if peri_kill==len(bm.faces):
            bm.free(); bpy.data.objects.remove(ob, do_unlink=True)
        else:
            bmesh.ops.delete(bm, geom=kill, context='FACES')
            bm.to_mesh(ob.data); ob.data.update(); bm.free()
    else:
        bm.free()
print('PERI_WH_SOUTH_KILL', peri_kill)



# Camera 55/-20; fill frame using LAYOUT world extents (bound_box can be wrong pre-update)
bpy.context.view_layer.update()
DEPRESS=55.0; AZ=-20.0
# LAYOUT street+buildings roughly x[-4.5,39.5] y[-3.5,35]
minx,maxx,miny,maxy=-4.5,39.5,-3.5,35.0
span_x=maxx-minx; span_y=maxy-miny
# r4 framing: content aspect ~1.24 wider than tall → custom frame beats portrait 9:16 (less letterbox)
# 1600×1290 ≈ content AABB + margins; tighter than 1920×1080 side bars
RES_X, RES_Y = 1600, 1290
scene.render.resolution_x=RES_X; scene.render.resolution_y=RES_Y; scene.render.resolution_percentage=100
TARGET=Vector((17.0, 15.0, 0.5))
ORTHO=56.0   # r4 fill frame on 1600x1290; ≥40px margins
H_DIST=54.0
az=math.radians(AZ); dep=math.radians(DEPRESS)
CAM_LOC=TARGET+Vector((H_DIST*math.cos(az), H_DIST*math.sin(az), H_DIST*math.tan(dep)))
camd=bpy.data.cameras.new('CAM_V3E'); cam=bpy.data.objects.new('CAM_V3E',camd); env.objects.link(cam)
cam.location=CAM_LOC; camd.type='ORTHO'; camd.ortho_scale=ORTHO; camd.clip_end=900
look_at(cam,TARGET); scene.camera=cam
scene.render.filepath=PNG
scene['version']='v3e_r5'
# asphalt / sidewalk / yard material locks on named mats
for m in bpy.data.materials:
    if not m.use_nodes: continue
    bs=m.node_tree.nodes.get('Principled BSDF')
    if not bs: continue
    if m.name in ('MAT_G8','MAT_ROAD_SOUTH','MAT_ROAD_BEND_E','MAT_ROAD_NORTH','MAT_ROAD_LINK_W','MAT_ROAD_WEST','MAT_ROAD_MID_S','MAT_ROAD_MOUTH') or m.name.startswith('MAT_ROAD'):
        bs.inputs['Base Color'].default_value=(0.16,0.16,0.16,1)
    if m.name.startswith('MAT_SITE_SIDEWALK'):
        bs.inputs['Base Color'].default_value=(0.52,0.52,0.52,1)
    if m.name.startswith('MAT_YARD'):
        bs.inputs['Base Color'].default_value=(0.46,0.46,0.46,1)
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
Wpx,Hpx=RES_X,RES_Y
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
  'version':'v3e_r5',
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
  'street_layers':{'asphalt':0.16,'sidewalk':0.52,'yard':0.46,'interior_floor_A':0.38,'interior_floor_B':0.30,'wall_G1':0.78,'wall_G2':0.66,'wall_h':1.2,'wall_t':0.5,'road_mesh':'continuous_poly','sidewalk_z':SW_Z},
  'content_aabb':{'min':[minx,miny],'max':[maxx,maxy],'span':[span_x,span_y]},
  'camera':{'location':[round(float(v),4) for v in cam.location],'target':[round(float(v),4) for v in TARGET],'type':'ORTHO','ortho_scale':ORTHO,'depression_deg':DEPRESS,'azimuth_deg':AZ,'H_DIST':round(H_DIST,2)},
}
with open(META,'w',encoding='utf-8') as f: json.dump(meta,f,ensure_ascii=False,indent=2)

os.makedirs(W,exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT)

# --- r4 close-ups first (police / warehouse / clinic) ---
def _wall_aabb_center(pred):
    """Center of AABB of WALL_* objects whose XY falls inside pred(x,y)."""
    xs=[]; ys=[]; zs=[]
    for ob in bpy.data.objects:
        if not ob.name.startswith('WALL_'): continue
        # use object location as proxy + bound corners
        mw=ob.matrix_world
        for corner in ob.bound_box:
            co=mw @ Vector(corner)
            if pred(co.x, co.y):
                xs.append(co.x); ys.append(co.y); zs.append(co.z)
    if not xs:
        return None
    return Vector(((min(xs)+max(xs))*0.5, (min(ys)+max(ys))*0.5, 0.6))

def _in_poly(pts, x, y):
    n=len(pts); c=False
    for i in range(n):
        x1,y1=pts[i]; x2,y2=pts[(i+1)%n]
        if ((y1>y)!=(y2>y)) and (x < (x2-x1)*(y-y1)/(y2-y1+1e-12)+x1):
            c=not c
    return c

def _in_poly_near(pts, x, y, eps=1.25):
    """Inside footprint or within eps of edge (walls sit on boundary)."""
    if _in_poly(pts, x, y): return True
    n=len(pts)
    for i in range(n):
        x1,y1=pts[i]; x2,y2=pts[(i+1)%n]
        dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy) or 1
        tt=max(0,min(1,((x-x1)*dx+(y-y1)*dy)/(L*L)))
        if math.hypot(x-(x1+tt*dx), y-(y1+tt*dy)) <= eps:
            return True
    return False

# building footprints (same as hole polys / layout)
_POL=POL; _WH=WH; _CL=CL
tc_pol = _wall_aabb_center(lambda x,y: _in_poly_near(_POL, x,y)) or Vector((9.0,23.0,0.6))
tc_wh  = _wall_aabb_center(lambda x,y: _in_poly_near(_WH, x,y)) or Vector((31.0,12.0,0.6))
tc_cl  = _wall_aabb_center(lambda x,y: _in_poly_near(_CL, x,y)) or Vector((5.0,7.0,0.6))

def _refine_closeup_target(tgt, pred, ortho_c, iters=8):
    """Shift target so WALL AABB of building projects to image center."""
    camd.ortho_scale=ortho_c
    scene.render.resolution_x=1080; scene.render.resolution_y=1080
    for _ in range(iters):
        cam.location = tgt+Vector((H_DIST*math.cos(az), H_DIST*math.sin(az), H_DIST*math.tan(dep)))
        look_at(cam, tgt)
        bpy.context.view_layer.update()
        xs=[]; ys=[]
        for ob in bpy.data.objects:
            if not ob.name.startswith('WALL_'): continue
            mw=ob.matrix_world
            pts=[]
            for corner in ob.bound_box:
                co=mw @ Vector(corner)
                if co.z >= 0.85:  # wall tops — matches visible light-gray caps
                    pts.append(co)
            for co in pts:
                if not pred(co.x, co.y): continue
                ndc=world_to_camera_view(scene, cam, co)
                if ndc.z<=0: continue
                if not (0.0 <= ndc.x <= 1.0 and 0.0 <= ndc.y <= 1.0): continue
                xs.append(ndc.x); ys.append(ndc.y)
        if len(xs)<4: break
        cx=(min(xs)+max(xs))*0.5; cy=(min(ys)+max(ys))*0.5
        err_x=cx-0.5; err_y=cy-0.5
        print('REFINE', 'n',len(xs), 'cx',round(cx,4),'cy',round(cy,4),'err',round(err_x,4),round(err_y,4),'tgt',[round(tgt.x,3),round(tgt.y,3)])
        if abs(err_x)<0.01 and abs(err_y)<0.01: break
        Rm=cam.matrix_world.to_3x3()
        right=Rm @ Vector((1,0,0)); up=Rm @ Vector((0,1,0))
        # ortho: NDC err * ortho_scale = camera-plane meters; move target toward building mass
        tgt = tgt + right*(err_x*ortho_c) + up*(err_y*ortho_c)
        tgt=Vector((tgt.x, tgt.y, 0.6))
    return tgt

print('CLOSEUP_TARGETS', {'police':list(tc_pol), 'warehouse':list(tc_wh), 'clinic':list(tc_cl)})
CLOSEUPS = [
  ('K2_SCN01_closeup_police_v3e.png', tc_pol, 25.5),
  ('K2_SCN01_closeup_warehouse_v3e.png', tc_wh, 25.5),
  ('K2_SCN01_closeup_clinic_v3e.png', tc_cl, 25.5),
]
# refine targets to screen-center the building walls
CLOSEUPS = [
  (CLOSEUPS[0][0], _refine_closeup_target(CLOSEUPS[0][1], lambda x,y: _in_poly_near(_POL,x,y), CLOSEUPS[0][2]), CLOSEUPS[0][2]),
  (CLOSEUPS[1][0], _refine_closeup_target(CLOSEUPS[1][1], lambda x,y: _in_poly_near(_WH,x,y), CLOSEUPS[1][2]), CLOSEUPS[1][2]),
  (CLOSEUPS[2][0], _refine_closeup_target(CLOSEUPS[2][1], lambda x,y: _in_poly_near(_CL,x,y), CLOSEUPS[2][2]), CLOSEUPS[2][2]),
]
print('CLOSEUP_TARGETS_REFINED', {CLOSEUPS[i][0]:[round(float(v),3) for v in CLOSEUPS[i][1]] for i in range(3)})
close_meta=[]
_preds = {
  'K2_SCN01_closeup_police_v3e.png': lambda x,y: _in_poly_near(_POL,x,y),
  'K2_SCN01_closeup_warehouse_v3e.png': lambda x,y: _in_poly_near(_WH,x,y),
  'K2_SCN01_closeup_clinic_v3e.png': lambda x,y: _in_poly_near(_CL,x,y),
}

def _pixel_center_walls(pred, tgt, ortho_c, tmp_path):
    """Hide all but pred WALL_; render; return NDC center of non-dark pixels."""
    hidden=[]
    for ob in bpy.data.objects:
        if ob.type != 'MESH': continue
        want=False
        if ob.name.startswith('WALL_'):
            mw=ob.matrix_world
            for corner in ob.bound_box:
                co=mw @ Vector(corner)
                if pred(co.x, co.y):
                    want=True; break
        if want:
            continue
        if ob.hide_render: continue
        ob.hide_render=True; hidden.append(ob)
    camd.ortho_scale=ortho_c
    cam.location = tgt+Vector((H_DIST*math.cos(az), H_DIST*math.sin(az), H_DIST*math.tan(dep)))
    look_at(cam, tgt)
    bpy.context.view_layer.update()
    scene.render.resolution_x=540; scene.render.resolution_y=540
    scene.render.filepath=tmp_path
    bpy.ops.render.render(write_still=True)
    for ob in hidden:
        ob.hide_render=False
    # read via Blender image API (no numpy/PIL dependency inside Blender)
    img=bpy.data.images.load(tmp_path, check_existing=False)
    w,h=img.size
    px=list(img.pixels)  # RGBA float row-major bottom-up? Actually top-down in Blender
    # Blender image pixels: bottom-left origin
    xs=[]; ys=[]
    for y in range(h):
        for x in range(w):
            i=(y*w+x)*4
            lum=0.299*px[i]+0.587*px[i+1]+0.114*px[i+2]
            if lum > 0.15:
                xs.append(x); ys.append(y)
    bpy.data.images.remove(img)
    if len(xs) < 30:
        print('PIXEL_CENTER few', len(xs)); return None
    # Blender image y=0 at bottom (= NDC y)
    cx = (min(xs)+max(xs))*0.5 / float(w)
    cy = (min(ys)+max(ys))*0.5 / float(h)
    print('PIXEL_CENTER', 'bbox', min(xs),min(ys),max(xs),max(ys), 'ndc', round(cx,4), round(cy,4), 'n', len(xs))
    return cx, cy

# pixel-feedback refine then final render
CLOSEUPS_FINAL=[]
for fname, tgt, ortho_c in CLOSEUPS:
    pred=_preds[fname]
    tmp=os.path.join(W, '_probe_'+fname)
    for it in range(6):
        res=_pixel_center_walls(pred, tgt, ortho_c, tmp)
        if res is None: break
        cx,cy=res
        err_x=cx-0.5; err_y=cy-0.5
        print('PIXEL_REFINE', fname, 'iter', it, 'err', round(err_x,4), round(err_y,4), 'tgt', [round(tgt.x,3),round(tgt.y,3)])
        if abs(err_x)<0.02 and abs(err_y)<0.02: break
        camd.ortho_scale=ortho_c
        cam.location = tgt+Vector((H_DIST*math.cos(az), H_DIST*math.sin(az), H_DIST*math.tan(dep)))
        look_at(cam, tgt); bpy.context.view_layer.update()
        Rm=cam.matrix_world.to_3x3()
        right=Rm @ Vector((1,0,0)); up=Rm @ Vector((0,1,0))
        tgt = tgt + right*(err_x*ortho_c) + up*(err_y*ortho_c)
        tgt=Vector((tgt.x, tgt.y, 0.6))
    CLOSEUPS_FINAL.append((fname, tgt, ortho_c))

CLOSEUPS = CLOSEUPS_FINAL
print('CLOSEUP_TARGETS_PIXEL', {n:[round(float(v),3) for v in t] for n,t,_ in CLOSEUPS})

close_meta=[]
for fname, tgt, ortho_c in CLOSEUPS:
    camd.ortho_scale=ortho_c
    cam.location = tgt+Vector((H_DIST*math.cos(az), H_DIST*math.sin(az), H_DIST*math.tan(dep)))
    look_at(cam, tgt)
    bpy.context.view_layer.update()
    scene.render.resolution_x=1080; scene.render.resolution_y=1080
    outp=os.path.join(W, fname)
    scene.render.filepath=outp
    bpy.ops.render.render(write_still=True)
    close_meta.append({'file':fname,'target':[round(float(v),3) for v in tgt],'ortho_scale':ortho_c,
                       'depression_deg':DEPRESS,'azimuth_deg':AZ,'resolution':[1080,1080]})
    print('CLOSEUP_DONE', fname)

# panorama last (canonical)
scene.render.resolution_x=RES_X; scene.render.resolution_y=RES_Y
camd.ortho_scale=ORTHO
cam.location=CAM_LOC; look_at(cam, TARGET)
scene.render.filepath=PNG
bpy.ops.render.render(write_still=True)
meta['closeups']=close_meta
meta['camera']['resolution']=[RES_X,RES_Y]
meta['frame_choice']='custom_1600x1290_fit_aabb'
with open(META,'w',encoding='utf-8') as f: json.dump(meta,f,ensure_ascii=False,indent=2)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('ASSEMBLY_RENDER_DONE', json.dumps({'instances':len(asm.objects),'loot':loot_inv,'cam':meta['camera'],'kp':{k:v['px'] for k,v in kp_px.items()},'closeups':[c['file'] for c in close_meta]},ensure_ascii=False))
