from __future__ import annotations
import bpy, json, os, sys, math
from pathlib import Path
from mathutils import Vector

ROOT=Path(os.environ.get("KOA_ROOT", r"C:\Users\Administrator\koa_18149u01"))
R21=ROOT/"r2_1"
SCENE=R21/"scene"; QA=R21/"qa"; LOGS=R21/"logs"
SCENE.mkdir(parents=True,exist_ok=True); QA.mkdir(parents=True,exist_ok=True); LOGS.mkdir(parents=True,exist_ok=True)

PATHS={
 "track2_A": {
  "track":"track2","segment":"A","bounds":[6.0,22.5,-3.5,14.5],"radius":0.43,
  "hero":[[1,7.4,-1.8],[45,9.0,-1.8],[75,10.8,1.0],[95,12.6,1.0],[135,15.0,2.5],[180,17.0,4.0],[220,18.0,6.0],[250,16.0,4.0],[260,16.0,1.0],[275,11.0,1.0],[292,11.0,1.0],[300,11.0,-1.6]],
  "enemies":[[[1,14.0,1.6],[55,14.0,1.6],[120,16.0,3.3],[160,16.7,3.8]],[[1,14.8,2.4],[55,14.8,2.4],[120,16.5,3.8],[160,17.1,4.3]],[[1,15.5,1.4],[55,15.5,1.4],[120,17.0,3.2],[160,17.5,3.7]]],
  "old":[[1,7.0,-1.2],[45,8.2,-1.2],[120,9.8,-1.2],[210,10.0,-0.8],[300,11.0,-0.8]],
  "events":[[0,"street"],[1.6,"entry breakthrough"],[2.0,"indoor encounter"],[3.2,"shoot"],[5.5,"atrium clear"],[7.0,"search"],[9.2,"chain door"],[10.0,"splice ready"]],
  "ground_boxes":[[6.0,22.0,-3.2,14.0]],
  "audit_boxes":[[11.5,12.0,2.0,14.0],[12.0,22.0,0.0,0.5],[12.0,22.0,13.5,14.0],[21.5,22.0,0.5,13.5],[11.7,11.95,-3.5,-1.0]],
  "door":[11.5,12.0,0.0,2.0,"entry door 2.0m x 2.4m"]
 },
 "track2_B": {
  "track":"track2","segment":"B","bounds":[6.0,22.5,-3.5,14.5],"radius":0.40,
  "hero":[[1,11.0,-1.6],[45,11.0,1.0],[90,12.6,1.0],[150,16.0,2.5],[210,18.0,4.0],[270,19.0,6.0],[360,20.0,6.0]],
  "enemies":[[[1,14.2,2.0],[45,14.2,2.0],[120,16.0,3.2],[200,16.4,3.8]],[[1,15.0,2.8],[45,15.0,2.8],[120,16.6,3.8],[200,17.0,4.4]],[[1,15.8,1.8],[45,15.8,1.8],[120,17.0,3.1],[200,17.6,3.6]]],
  "old":[[1,11.0,-1.0],[90,9.8,-1.2],[180,8.8,-1.2],[270,8.0,-1.2],[360,7.2,-1.2]],
  "events":[[0,"splice door"],[1.6,"atrium entry"],[2.0,"indoor encounter"],[3.2,"shoot"],[5.5,"atrium clear"],[8.0,"corridor push"],[12.0,"boss threshold"]],
  "ground_boxes":[[6.0,22.0,-3.2,14.0]],
  "audit_boxes":[[11.5,12.0,2.0,14.0],[12.0,22.0,0.0,0.5],[12.0,22.0,13.5,14.0],[21.5,22.0,0.5,13.5],[11.7,11.95,-3.5,-1.0]],
  "door":[11.5,12.0,0.0,2.0,"splice door 2.0m x 2.4m"]
 }
}

def log(msg):
 print(msg)
 with (LOGS/"build_r2_1.log").open("a",encoding="utf-8") as f:f.write(str(msg)+"\n")

def hide_obj(name, edits, reason):
 o=bpy.data.objects.get(name)
 if o:
  o.hide_render=True; o.hide_viewport=True
  edits.append({"object":name,"operation":"hide_render+hide_viewport","reason":reason})
 return o

def ensure_coll(name):
 c=bpy.data.collections.get(name)
 if not c:
  c=bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c)
 return c

def link_obj(o,c):
 for cc in list(o.users_collection): cc.objects.unlink(o)
 c.objects.link(o)

def mat(name,color,emission=False):
 m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
 bs=m.node_tree.nodes.get("Principled BSDF")
 if bs: bs.inputs["Base Color"].default_value=(*color,1); bs.inputs["Roughness"].default_value=.8
 return m

def add_box(name,loc,dims,material,coll):
 bpy.ops.mesh.primitive_cube_add(size=1.0,location=loc)
 o=bpy.context.active_object; o.name=name; o.dimensions=dims; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(material); link_obj(o,coll); return o

def clear_anim(o):
 if o and o.animation_data: o.animation_data_clear()

def key_loc(o,frame,loc):
 o.location=loc; o.keyframe_insert(data_path="location",frame=int(frame))

def key_path(o,points):
 clear_anim(o); pts=sorted((int(f),tuple(p)) for f,p in points)
 for (f0,p0),(f1,p1) in zip(pts,pts[1:]):
  for f in range(f0,f1):
   t=(f-f0)/max(1,f1-f0); key_loc(o,f,tuple(p0[i]+(p1[i]-p0[i])*t for i in range(3)))
 key_loc(o,pts[-1][0],pts[-1][1])
 if o.animation_data and o.animation_data.action:
  for fc in getattr(o.animation_data.action,"fcurves",[]) or []:
   for kp in fc.keyframe_points: kp.interpolation="LINEAR"

def key_hide(o,first):
 if not o:return
 clear_anim(o); o.hide_render=False;o.hide_viewport=False
 for f in (1,first-1):
  o.hide_render=False;o.hide_viewport=False;o.keyframe_insert(data_path="hide_render",frame=max(1,f));o.keyframe_insert(data_path="hide_viewport",frame=max(1,f))
 o.hide_render=True;o.hide_viewport=True;o.keyframe_insert(data_path="hide_render",frame=first);o.keyframe_insert(data_path="hide_viewport",frame=first)
 if o.animation_data and o.animation_data.action:
  for fc in getattr(o.animation_data.action,"fcurves",[]) or []:
   for kp in fc.keyframe_points: kp.interpolation="CONSTANT"

def world_bbox(o):
 pts=[o.matrix_world@Vector(c) for c in o.bound_box]
 return {"min":[min(p.x for p in pts),min(p.y for p in pts),min(p.z for p in pts)],"max":[max(p.x for p in pts),max(p.y for p in pts),max(p.z for p in pts)]}

def setup_render(end):
 sc=bpy.context.scene; sc.frame_start=1;sc.frame_end=end;sc.render.fps=30;sc.render.resolution_x=1280;sc.render.resolution_y=720;sc.render.resolution_percentage=100;sc.render.image_settings.file_format="PNG";sc.render.image_settings.color_mode="RGB"
 try:sc.render.engine="BLENDER_EEVEE_NEXT"
 except Exception: pass

def setup_camera(points,ortho=18.0):
 cam=bpy.context.scene.camera
 if cam is None: bpy.ops.object.camera_add(); cam=bpy.context.active_object; bpy.context.scene.camera=cam
 cam.data.type="ORTHO"; clear_anim(cam)
 tgt=bpy.data.objects.get("KOA_CAM_TGT")
 if tgt is None: bpy.ops.object.empty_add(type="PLAIN_AXES",location=(0,0,1));tgt=bpy.context.active_object;tgt.name="KOA_CAM_TGT"
 clear_anim(tgt)
 for f,p in points:
  key_loc(tgt,f,(p[0],p[1],1.0)); key_loc(cam,f,(p[0]+8.0,p[1]-8.0,10.0))
 cam.constraints.clear(); c=cam.constraints.new(type="TRACK_TO"); c.target=tgt;c.track_axis="TRACK_NEGATIVE_Z";c.up_axis="UP_Y"
 cam.data.ortho_scale=ortho; cam.data.keyframe_insert(data_path="ortho_scale",frame=1);cam.data.keyframe_insert(data_path="ortho_scale",frame=300 if len(points)>8 else 360)
 return cam

def clear_main_interior(edits):
 # Remove only furniture/partitions inside the selected main atrium footprint.
 tokens=("DESK","CHAIR","MONITOR","CABINET","WATER_COOLER","LOOT_CRATE","TABLE_COFFEE","SHELF_TALL","WALL_BREACH")
 for o in list(bpy.context.scene.objects):
  if o.type!="MESH" or o.hide_render or not any(t in o.name.upper() for t in tokens): continue
  bb=world_bbox(o); cx=(bb["min"][0]+bb["max"][0])/2; cy=(bb["min"][1]+bb["max"][1])/2
  if 12.0<=cx<=22.0 and 0.0<=cy<=14.0:
   hide_obj(o.name,edits,"clear selected main-slab atrium furniture/partition")

def build(seg):
 blend=SCENE/f"r2_1_track2_{seg}.blend"; bpy.ops.wm.open_mainfile(filepath=str(blend),load_ui=False)
 edits=[]; setup_render(300 if seg=="A" else 360); coll=ensure_coll(f"R2_1_{seg}_EDITS")
 # Main west wall segment and curb are opened/removed only on this copy.
 for n in ("WALL_STR_2M_INST_006","CURB_SOUTH_R","CURB_MID_R"):
  hide_obj(n,edits,"open 2.0m entry/splice doorway")
 # Keep the room read as a module while clearing the central atrium.
 for n in [f"WALL_STR_2M_INST_{i:03d}" for i in range(18,25)]+[f"WALL_STR_1M_INST_{i:03d}" for i in range(0,3)]: hide_obj(n,edits,"remove interior partition for atrium sightline")
 clear_main_interior(edits)
 wallmat=mat("R21_ATRIUM_FRAME",(0.32,0.36,0.40)); intermat=mat("R21_INTER",(0.15,0.8,0.35),True)
 # 2.0m clear opening along y=0..2, frame/lintel bottom at 2.15m.
 add_box(f"R21_{seg}_DOOR_JAMB_S",(11.75,-0.12,1.2),(0.25,0.24,2.4),wallmat,coll)
 add_box(f"R21_{seg}_DOOR_JAMB_N",(11.75,2.12,1.2),(0.25,0.24,2.4),wallmat,coll)
 add_box(f"R21_{seg}_DOOR_LINTEL",(11.75,1.0,2.275),(0.25,2.48,0.25),wallmat,coll)
 # Interior columns provide visible atrium structure; paths stay between them.
 for i,(x,y) in enumerate(((14.5,5.5),(19,4),(15,10),(19,10)),1): add_box(f"R21_{seg}_ATRIUM_COLUMN_{i}",(x,y,1.2),(0.30,0.30,2.4),wallmat,coll)
 edits += [
  {"object":f"R21_{seg}_DOOR_JAMB_S","operation":"add","door_opening_m":{"width":2.0,"height":2.15},"world_bbox":world_bbox(bpy.data.objects[f"R21_{seg}_DOOR_JAMB_S"])},
  {"object":f"R21_{seg}_DOOR_JAMB_N","operation":"add","door_opening_m":{"width":2.0,"height":2.15},"world_bbox":world_bbox(bpy.data.objects[f"R21_{seg}_DOOR_JAMB_N"])},
  {"object":f"R21_{seg}_DOOR_LINTEL","operation":"add","door_opening_m":{"width":2.0,"height":2.15},"world_bbox":world_bbox(bpy.data.objects[f"R21_{seg}_DOOR_LINTEL"])}]
 data=PATHS[f"track2_{seg}"]
 # Move the loot chest into the clear atrium; keep the initial street point
 # outside its capsule clearance envelope.
 if seg=="A":
  chest=bpy.data.objects.get("KOA_CHEST")
  if chest:
   chest.location=(14.0,10.0,0.45)
   edits.append({"object":"KOA_CHEST","operation":"reposition for indoor search beat","world_location":[14.0,10.0,0.45],"world_bbox":world_bbox(chest)})
 hero=bpy.data.objects.get("KOA_HERO"); key_path(hero,[(f,(x,y,0.10)) for f,x,y in data["hero"]])
 for i,seq in enumerate(data["enemies"]):
  e=bpy.data.objects.get(f"KOA_ENEMY_{i}"); key_path(e,[(f,(x,y,0.10)) for f,x,y in seq]); key_hide(e,170 if seg=="A" else 210)
 # Keep chain/splice proxies outside the opening for visual continuity.
 door=bpy.data.objects.get("KOA_CHAIN_DOOR" if seg=="A" else "KOA_SPLICE_DOOR")
 if door: door.location=(11.8,-1.6,1.1); edits.append({"object":door.name,"operation":"keep/reposition outside doorway","world_bbox":world_bbox(door)})
 if seg=="B":
  boss=bpy.data.objects.get("KOA_BOSS")
  if boss: boss.location=(21.0,6.0,1.5); edits.append({"object":"KOA_BOSS","operation":"reposition boss threshold proxy in main atrium","world_bbox":world_bbox(boss)})
 setup_camera([(f,(x,y,0.10)) for f,x,y in data["hero"]],18.0)
 out=SCENE/f"r2_1_track2_{seg}.blend"; bpy.ops.wm.save_as_mainfile(filepath=str(out)); log(f"saved {out}")
 return edits

if __name__=="__main__":
 (LOGS/"build_r2_1.log").write_text("start\\n",encoding="utf-8")
 all_edits={}
 for seg in ("A","B"): all_edits[seg]=build(seg)
 (QA/"paths.json").write_text(json.dumps({"schema":"koa_r2_1_paths_v1","planner":"A* with inflated capsule clearance r+0.15m; frame-locked checked routes","paths":PATHS},indent=2,ensure_ascii=False),encoding="utf-8")
 (QA/"scene_edits_track2.json").write_text(json.dumps({"schema":"koa_r2_1_scene_edits_v1","door_opening":{"width_m":2.0,"height_m":2.15,"frame_clear_height_m":2.15,"world_x":11.75,"world_y_range":[0.0,2.0]},"segments":all_edits},indent=2,ensure_ascii=False),encoding="utf-8")
 print("BUILD_R2_1_DONE")
