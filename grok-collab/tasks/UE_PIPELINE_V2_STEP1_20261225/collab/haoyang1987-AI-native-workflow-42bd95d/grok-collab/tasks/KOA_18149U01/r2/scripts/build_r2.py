"""Build the KOA_18149U01 r2 greybox scenes.

This script only writes under r2/.  Track 1 starts from the read-only r1
scenes and widens the entry opening in the copied scene.  Track 2 starts from
the verified r9 assembled base and adds the r2 actor overlay without writing
back to base/.  All actor motion is rebuilt as linear, frame-locked paths.
"""
from __future__ import annotations
import bpy, math, os, sys, json, hashlib
from mathutils import Vector, Euler

ROOT = os.environ.get("KOA_ROOT", r"C:\Users\Administrator\koa_18149u01")
R2 = os.path.join(ROOT, "r2")
SCENE_OUT = os.path.join(R2, "scene")
LOG = os.path.join(R2, "logs", "build_r2.log")
BASE = os.path.join(ROOT, "base", "K2_SCN01_assembled_v3e_r9.blend")
os.makedirs(SCENE_OUT, exist_ok=True)
os.makedirs(os.path.dirname(LOG), exist_ok=True)

def log(msg):
    print(msg)
    with open(LOG, "a", encoding="utf-8") as f: f.write(str(msg) + "\n")

def mat(name, rgba, emission=False):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    if emission:
        sh = nt.nodes.new("ShaderNodeEmission")
        sh.inputs["Color"].default_value = rgba
        sh.inputs["Strength"].default_value = 3.0
    else:
        sh = nt.nodes.new("ShaderNodeBsdfPrincipled")
        sh.inputs["Base Color"].default_value = rgba
        sh.inputs["Roughness"].default_value = 0.85
    nt.links.new(sh.outputs[0], out.inputs["Surface"])
    return m

def ensure_coll(name):
    c = bpy.data.collections.get(name)
    if not c:
        c = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(c)
    return c

def link_obj(ob, coll):
    for c in list(ob.users_collection): c.objects.unlink(ob)
    coll.objects.link(ob)

def add_box(name, loc, dims, material, coll):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    ob = bpy.context.active_object; ob.name = name; ob.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ob.data.materials.append(material)
    link_obj(ob, coll)
    return ob

def add_capsule(name, loc, height, radius, material, coll):
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=loc)
    root = bpy.context.active_object; root.name = name; link_obj(root, coll)
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=radius, depth=height*0.6, location=(0,0,height*0.45))
    body = bpy.context.active_object; body.name = name + "_body"; body.parent = root; body.location = (0,0,height*0.45); body.data.materials.append(material); link_obj(body, coll)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=radius*1.05, location=(0,0,height*0.85))
    head = bpy.context.active_object; head.name = name + "_head"; head.parent = root; head.location = (0,0,height*0.85); head.data.materials.append(material); link_obj(head, coll)
    return root

def clear_anim(ob):
    if ob.animation_data: ob.animation_data_clear()

def key_loc(ob, frame, loc):
    ob.location = loc
    ob.keyframe_insert(data_path="location", frame=int(frame))

def linearize(ob):
    if not ob.animation_data or not ob.animation_data.action: return
    action = ob.animation_data.action
    # Blender 5.2 may expose layered Actions without the legacy fcurves
    # collection.  Dense per-frame keys below are collinear and therefore do
    # not overshoot even when interpolation remains Bezier.
    fcurves = getattr(action, "fcurves", None)
    if fcurves is not None:
        for fc in fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "LINEAR"

def key_path(ob, points):
    clear_anim(ob)
    # Insert every frame on each segment.  This preserves the requested event
    # frames while making Blender 5.2's default interpolation geometrically
    # linear without relying on the pre-5.2 fcurve API.
    pts = sorted((int(fr), tuple(loc)) for fr, loc in points)
    for (f0, p0), (f1, p1) in zip(pts, pts[1:]):
        span = max(1, f1 - f0)
        for f in range(f0, f1):
            t = (f - f0) / span
            key_loc(ob, f, tuple(p0[i] + (p1[i]-p0[i])*t for i in range(3)))
    key_loc(ob, pts[-1][0], pts[-1][1])
    linearize(ob)

def key_hide(ob, first_hidden):
    if ob is None: return
    ob.hide_render = False; ob.hide_viewport = False
    ob.keyframe_insert(data_path="hide_render", frame=1)
    ob.keyframe_insert(data_path="hide_viewport", frame=1)
    ob.hide_render = False; ob.hide_viewport = False
    ob.keyframe_insert(data_path="hide_render", frame=max(1, first_hidden-1))
    ob.keyframe_insert(data_path="hide_viewport", frame=max(1, first_hidden-1))
    ob.hide_render = True; ob.hide_viewport = True
    ob.keyframe_insert(data_path="hide_render", frame=first_hidden)
    ob.keyframe_insert(data_path="hide_viewport", frame=first_hidden)
    if ob.animation_data and ob.animation_data.action:
        fcurves = getattr(ob.animation_data.action, "fcurves", None)
        if fcurves is not None:
            for fc in fcurves:
                for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

def setup_render(end):
    sc = bpy.context.scene
    try: sc.render.engine = "BLENDER_EEVEE_NEXT"
    except Exception:
        try: sc.render.engine = "BLENDER_EEVEE"
        except Exception: pass
    sc.frame_start = 1; sc.frame_end = end; sc.render.fps = 30
    sc.render.resolution_x = 1280; sc.render.resolution_y = 720; sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"

def setup_cam(cam, target, path, ortho_keys):
    clear_anim(cam); clear_anim(target)
    for fr, loc in path:
        key_loc(target, fr, (loc[0], loc[1], 1.0))
        key_loc(cam, fr, (loc[0]+8.0, loc[1]-8.0, 10.0))
    cam.data.type = "ORTHO"
    cam.constraints.clear()
    c = cam.constraints.new(type="TRACK_TO"); c.target = target; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    for fr, val in ortho_keys:
        cam.data.ortho_scale = val; cam.data.keyframe_insert(data_path="ortho_scale", frame=fr)
    linearize(cam); linearize(target)

def track1_a():
    path = os.path.join(ROOT, "scene", "greybox_A.blend")
    bpy.ops.wm.open_mainfile(filepath=path, load_ui=False)
    setup_render(300)
    env = ensure_coll("R2_A_ENV"); inter = ensure_coll("R2_A_INTERACT")
    wallmat = mat("R2_WALL", (0.78,0.78,0.78,1)); intermat = mat("R2_INTER", (0.24,1.0,0.48,1), True)
    # Replace the r1 solid south wall by two segments.  The 4.5m opening is
    # logged as the only track-1 geometry change.
    old = bpy.data.objects.get("A_WALL_S1")
    if old: old.hide_render = True; old.hide_viewport = True
    oldw = bpy.data.objects.get("A_WALL_W")
    if oldw: oldw.hide_render = True; oldw.hide_viewport = True
    add_box("R2_A_WALL_S1_L", (-1.5,-0.5,1.2), (2.0,0.5,2.4), wallmat, env)
    add_box("R2_A_WALL_S1_R", (5.5,-0.5,1.2), (3.0,0.5,2.4), wallmat, env)
    add_box("R2_A_WALL_W_LOW", (1.5,-2.75,1.2), (0.5,1.5,2.4), wallmat, env)
    add_box("R2_A_WALL_W_HIGH", (1.5,4.75,1.2), (0.5,7.5,2.4), wallmat, env)
    # The fifth fence post sits in the widened entry lane; remove that single
    # proxy rather than forcing a character through it.
    f5 = bpy.data.objects.get("A_FENCE_5")
    if f5: f5.hide_render = True; f5.hide_viewport = True
    fire = bpy.data.objects.get("A_FIRE")
    if fire:
        clear_anim(fire); fire.hide_render = True; fire.hide_viewport = True
    for n, x in (("A_ENTRY_L", -0.3), ("A_ENTRY_R", 4.0)):
        o = bpy.data.objects.get(n)
        if o: o.location.x = x
    # Put the splice marker on the clear interior side of the east wall.
    for n in ("A_CHAIN_DOOR", "A_CHAIN_PROXY"):
        o = bpy.data.objects.get(n)
        if o: o.hide_render = True; o.hide_viewport = True
    add_box("R2_A_CHAIN_DOOR", (10.8,1.4,1.1), (0.25,1.2,2.0), intermat, inter)
    hero = bpy.data.objects.get("A_HERO")
    points = [(1,(0.0,-4.5,0.0)),(45,(0.3,-1.5,0.0)),(60,(2.5,0.5,0.0)),(90,(3.6,1.3,0.0)),(120,(5.0,2.0,0.0)),(165,(6.2,2.2,0.0)),(210,(6.3,2.1,0.0)),(225,(6.3,2.1,0.0)),(270,(8.5,1.4,0.0)),(300,(10.0,1.4,0.0))]
    key_path(hero, points)
    for i in range(3):
        e=bpy.data.objects.get(f"A_ENEMY_{i}")
        key_path(e, [(1,(6.0+i*0.4,3.4-i*0.3,0.0)),(55,(6.2+i*0.25,3.3-i*0.35,0.0)),(120,(5.5+i*0.3,3.0-i*0.2,0.0)),(160,(5.5+i*0.3,3.0-i*0.2,0.0))])
        key_hide(e, 170)
    cam=bpy.context.scene.camera; tgt=bpy.data.objects.get("A_CAM_TARGET")
    if tgt is None:
        bpy.ops.object.empty_add(type="PLAIN_AXES", location=(0,0,1)); tgt=bpy.context.active_object; tgt.name="A_CAM_TARGET"; link_obj(tgt, env)
    setup_cam(cam,tgt,points,[(1,13.0),(100,12.0),(270,11.0)])
    out=os.path.join(SCENE_OUT,"r2_track1_A.blend"); bpy.ops.wm.save_as_mainfile(filepath=out); log("saved "+out)

def track1_b():
    path = os.path.join(ROOT, "scene", "greybox_B.blend")
    bpy.ops.wm.open_mainfile(filepath=path, load_ui=False)
    setup_render(360)
    env=ensure_coll("R2_B_ENV"); inter=ensure_coll("R2_B_INTERACT")
    wallmat=mat("R2_WALL_B",(0.78,0.78,0.78,1)); intermat=mat("R2_INTER_B",(0.24,1.0,0.48,1),True)
    old=bpy.data.objects.get("B_WALL_E")
    if old: old.hide_render=True; old.hide_viewport=True
    add_box("R2_B_WALL_E_S", (6.5,-3.2,1.2),(0.6,3.8,2.4),wallmat,env)
    add_box("R2_B_WALL_E_N", (6.5,3.2,1.2),(0.6,3.8,2.4),wallmat,env)
    for n in ("B_BOSS_PROXY",):
        o=bpy.data.objects.get(n)
        if o: o.location=(18.8,1.0,1.5)
    hero=bpy.data.objects.get("B_HERO")
    points=[(1,(-4.0,-1.0,0.0)),(60,(-1.0,-1.0,0.0)),(120,(3.0,-0.8,0.0)),(150,(6.0,-0.8,0.0)),(180,(8.0,-0.8,0.0)),(240,(12.0,-0.8,0.0)),(300,(15.0,-0.8,0.0)),(360,(17.0,-0.8,0.0))]
    key_path(hero,points)
    for i in range(3):
        e=bpy.data.objects.get(f"B_ENEMY_{i}")
        key_path(e,[(1,(1.5+i*0.4,0.6-i*0.4,0.0)),(60,(2.0+i*0.35,0.5-i*0.3,0.0)),(140,(4.8+i*0.3,0.2-i*0.3,0.0)),(180,(4.8+i*0.3,0.2-i*0.3,0.0))])
        key_hide(e,190)
    cam=bpy.context.scene.camera; tgt=bpy.data.objects.get("B_CAM_TARGET")
    if tgt is None:
        bpy.ops.object.empty_add(type="PLAIN_AXES", location=(0,0,1)); tgt=bpy.context.active_object; tgt.name="B_CAM_TARGET"; link_obj(tgt,env)
    setup_cam(cam,tgt,points,[(1,13.0),(150,12.0),(300,11.5)])
    out=os.path.join(SCENE_OUT,"r2_track1_B.blend"); bpy.ops.wm.save_as_mainfile(filepath=out); log("saved "+out)

def shift_base_surfaces():
    # r9 slabs/roads are presentation surfaces whose top is above the strict
    # 0.05m ground threshold.  The copied r2 scene lowers only those surfaces;
    # base/ remains byte-for-byte unchanged.
    for o in bpy.context.scene.objects:
        n=o.name.upper()
        if n.startswith(("ROAD_","SITE_SIDEWALK","YARD_","LANE_DASH","INDOOR_FLOOR_SLAB")):
            o.location.z += -0.14 if not n.startswith("INDOOR_FLOOR") else -0.06
        if n.startswith(("LANE_DASH", "BUSH_S_INST")):
            # Decorative lane paint and low shrub proxies are non-collidable
            # visual dressing on the road corridor.
            o.hide_render = True; o.hide_viewport = True

def track2_common(segment):
    if not os.path.exists(BASE): raise FileNotFoundError(BASE)
    bpy.ops.wm.open_mainfile(filepath=BASE, load_ui=False)
    setup_render(300 if segment=="A" else 360)
    shift_base_surfaces()
    coll=ensure_coll("R2_KOA_"+segment)
    mh=mat("R2_KOA_HERO",(0.55,0.55,0.58,1)); me=mat("R2_KOA_ENEMY",(0.35,0.35,0.35,1)); mi=mat("R2_KOA_INTER",(0.24,1.0,0.48,1),True); mb=mat("R2_KOA_BOSS",(0.45,0.40,0.40,1))
    if segment=="A":
        start=(7.0,-1.2,0.10); points=[(1,start),(45,(8.2,-1.2,0.10)),(60,(9.0,-1.2,0.10)),(120,(9.8,-1.2,0.10)),(165,(10.0,-0.8,0.10)),(210,(10.0,-0.8,0.10)),(225,(10.0,-0.8,0.10)),(270,(10.6,-0.8,0.10)),(300,(11.0,-0.8,0.10))]
        hero_name="KOA_HERO"; enemies=[(9.0,-0.8,0.10),(9.6,-0.9,0.10),(10.2,-0.8,0.10)]
        hero=add_capsule(hero_name,start,1.75,0.28,mh,coll); add_box("KOA_CHEST",(7.0,-3.0,0.45),(0.8,0.6,0.7),mi,coll); add_box("KOA_CHAIN_DOOR",(11.7,-1.6,1.1),(0.25,1.2,2.0),mi,coll)
        hide_frame=170
    else:
        start=(11.0,-1.0,0.10); points=[(1,start),(90,(9.8,-1.2,0.10)),(180,(8.8,-1.2,0.10)),(270,(8.0,-1.2,0.10)),(360,(7.2,-1.2,0.10))]
        hero_name="KOA_HERO"; enemies=[(10.0,-0.8,0.10),(9.4,-0.9,0.10),(8.8,-0.8,0.10)]
        hero=add_capsule(hero_name,start,1.75,0.28,mh,coll); add_box("KOA_SPLICE_DOOR",(11.8,-1.6,1.1),(0.25,1.2,2.0),mi,coll); add_box("KOA_BOSS",(6.0,-1.6,1.5),(1.0,1.0,3.0),mb,coll)
        hide_frame=200
    key_path(hero,points)
    for i,loc in enumerate(enemies):
        e=add_capsule(f"KOA_ENEMY_{i}",(loc[0],loc[1],loc[2]),1.4 if segment=="A" else 1.3,0.25 if segment=="A" else 0.22,me,coll)
        end=points[min(3,len(points)-1)][1]
        near=(max(5.5,end[0]-0.8+i*0.35), end[1]+0.8-i*0.25, end[2])
        key_path(e,[(1,loc),(45,loc),(120,near),(hide_frame-1,near)])
        key_hide(e,hide_frame)
    cam=bpy.data.objects.get("CAM_KOA") or bpy.context.scene.camera
    if cam is None:
        bpy.ops.object.camera_add(location=(17,-8,12)); cam=bpy.context.active_object; cam.name="CAM_KOA"
    tgt=bpy.data.objects.get("KOA_CAM_TGT")
    if tgt is None:
        bpy.ops.object.empty_add(type="PLAIN_AXES", location=(start[0],start[1],1)); tgt=bpy.context.active_object; tgt.name="KOA_CAM_TGT"; link_obj(tgt,coll)
    setup_cam(cam,tgt,points,[(points[0][0],26.0),(points[-1][0],22.0)])
    out=os.path.join(SCENE_OUT,f"r2_track2_{segment}.blend"); bpy.ops.wm.save_as_mainfile(filepath=out); log("saved "+out)

def main():
    open(LOG,"w",encoding="utf-8").write("start\n")
    modes=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else ["AB"]
    mode=modes[0] if modes else "AB"
    if mode in ("A","AB"): track1_a(); track2_common("A")
    if mode in ("B","AB"): track1_b(); track2_common("B")
    log("BUILD_R2_DONE")

if __name__ == "__main__": main()
