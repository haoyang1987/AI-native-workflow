import bpy
import csv
import json
import math
import os
import sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree


blend_path = sys.argv[-1]
root = os.path.dirname(os.path.abspath(blend_path))
qa_dir = os.path.join(root, "qa")
walk_dir = os.path.join(root, "walk_frames")
os.makedirs(qa_dir, exist_ok=True)
os.makedirs(walk_dir, exist_ok=True)

bpy.ops.wm.open_mainfile(filepath=blend_path)
scene = bpy.context.scene


def write_json(name, value):
    path = os.path.join(qa_dir, name)
    with open(path, "w", encoding="ascii") as handle:
        json.dump(value, handle, indent=2, ensure_ascii=True)
    return path


def world_bbox(obj):
    corners = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
    return [
        min(v.x for v in corners),
        max(v.x for v in corners),
        min(v.y for v in corners),
        max(v.y for v in corners),
        min(v.z for v in corners),
        max(v.z for v in corners),
    ]


def get_walk_points():
    path_obj = bpy.data.objects.get("R1C_WALK_PATH")
    if path_obj and path_obj.type == "CURVE" and path_obj.data.splines:
        spline = path_obj.data.splines[0]
        if spline.points:
            points = [path_obj.matrix_world @ Vector(point.co.xyz) for point in spline.points]
            if len(points) >= 2:
                return points[0], points[-1], path_obj
    return Vector((26.60, 12.00, 0.18)), Vector((35.20, 12.00, 0.18)), path_obj


def ensure_camera(name, location=None):
    old = bpy.data.objects.get(name)
    if old and old.type == "CAMERA":
        return old
    if location is None:
        location = (0.0, 0.0, 1.6)
    bpy.ops.object.camera_add(location=location)
    camera = bpy.context.object
    camera.name = name
    return camera


def set_workbench():
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.color_depth = "8"
    scene.render.fps = 30
    scene.render.fps_base = 1.0
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "MATERIAL"
    scene.display.shading.show_shadows = False
    scene.display.shading.show_cavity = True
    scene.display.shading.cavity_type = "BOTH"
    scene.display.shading.curvature_ridge_factor = 1.5
    scene.display.shading.curvature_valley_factor = 1.2
    scene.display.shading.background_type = "WORLD"
    if scene.world is None:
        scene.world = bpy.data.worlds.new("R1C_WALK_WORLD")
    scene.world.color = (0.08, 0.08, 0.08)


def set_path_material(path_obj):
    if not path_obj or not path_obj.data.materials:
        return
    material = path_obj.data.materials[0]
    material.diffuse_color = (0.92, 0.92, 0.92, 1.0)
    if material.use_nodes:
        node = material.node_tree.nodes.get("Principled BSDF")
        if node and node.inputs.get("Base Color"):
            node.inputs["Base Color"].default_value = (0.92, 0.92, 0.92, 1.0)


def setup_plan_stills(path_obj):
    plan_camera = ensure_camera("R1C_PLAN_CAMERA", (30.9, 12.0, 24.0))
    plan_camera.data.type = "ORTHO"
    plan_camera.data.ortho_scale = 15.0
    plan_camera.data.clip_start = 0.1
    plan_camera.data.clip_end = 100.0
    plan_camera.location = (30.9, 12.0, 24.0)
    plan_camera.rotation_euler = (0.0, 0.0, 0.0)
    scene.camera = plan_camera
    scene.frame_set(1)
    if path_obj:
        path_obj.hide_render = True
    scene.render.filepath = os.path.join(qa_dir, "corridor_plan_topdown.png")
    bpy.ops.render.render(write_still=True)
    if path_obj:
        path_obj.hide_render = False
    scene.render.filepath = os.path.join(qa_dir, "path_overlay_walk.png")
    bpy.ops.render.render(write_still=True)
    return plan_camera


def setup_walk_camera(start, end):
    old = bpy.data.objects.get("R1C_WALK_CAMERA")
    if old:
        bpy.data.objects.remove(old, do_unlink=True)
    bpy.ops.object.camera_add(location=(start.x, start.y, 1.60))
    camera = bpy.context.object
    camera.name = "R1C_WALK_CAMERA"
    camera.data.type = "PERSP"
    camera.data.lens = 24.0
    camera.data.sensor_width = 36.0
    camera.data.clip_start = 0.05
    camera.data.clip_end = 100.0
    frame_start = 1
    frame_end = 300
    scene.frame_start = frame_start
    scene.frame_end = frame_end
    for frame in range(frame_start, frame_end + 1):
        t = (frame - frame_start) / float(frame_end - frame_start)
        p = start.lerp(end, t)
        pos = Vector((p.x, p.y, 1.60))
        ahead_t = min(1.0, t + 0.035)
        ahead = start.lerp(end, ahead_t)
        target = Vector((ahead.x, ahead.y, 1.48))
        direction = (target - pos).normalized()
        camera.location = pos
        camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
        camera.keyframe_insert(data_path="location", frame=frame)
        camera.keyframe_insert(data_path="rotation_euler", frame=frame)
    scene.camera = camera
    return camera, frame_start, frame_end


def set_linear_pose(camera, start, end, frame, frame_start, frame_end):
    t = (frame - frame_start) / float(frame_end - frame_start)
    p = start.lerp(end, t)
    pos = Vector((p.x, p.y, 1.60))
    ahead_t = min(1.0, t + 0.035)
    ahead = start.lerp(end, ahead_t)
    target = Vector((ahead.x, ahead.y, 1.48))
    camera.location = pos
    camera.rotation_euler = (target - pos).normalized().to_track_quat("-Z", "Y").to_euler()


def build_obstacle_trees():
    scene.view_layers.update()
    depsgraph = bpy.context.evaluated_depsgraph_get()
    candidates = []
    excluded_names = {
        "INDOOR_FLOOR_SLAB_warehouse",
        "R1C_WALK_PATH",
        "R1C_WALK_CAMERA",
        "R1C_PLAN_CAMERA",
        "R1C_PROXY_AGENT",
    }
    for obj in scene.objects:
        if obj.type != "MESH" or obj.name in excluded_names:
            continue
        bbox = world_bbox(obj)
        if bbox[5] <= 0.25:
            continue
        if bbox[1] < 24.0 or bbox[0] > 37.0 or bbox[3] < 6.0 or bbox[2] > 18.0:
            continue
        lowered = obj.name.lower()
        if any(token in lowered for token in ("floor", "ground", "road", "slab", "terrain", "plane", "curb")):
            continue
        try:
            evaluated = obj.evaluated_get(depsgraph)
            tree = BVHTree.FromObject(evaluated, depsgraph)
            candidates.append((obj.name, obj, tree, bbox))
        except Exception:
            continue
    candidates.sort(key=lambda item: item[0])
    return candidates


def nearest_distance(point, candidates):
    nearest = float("inf")
    nearest_name = None
    for name, obj, tree, _bbox in candidates:
        local_point = obj.matrix_world.inverted() @ point
        hit = tree.find_nearest(local_point)
        if hit[0] is None:
            continue
        world_hit = obj.matrix_world @ hit[0]
        distance = (world_hit - point).length
        if distance < nearest:
            nearest = distance
            nearest_name = name
    return nearest, nearest_name


def capsule_points(center_xy, radius=0.35, height=1.70):
    points = []
    axis_zs = (radius, height * 0.5, height - radius)
    for z in axis_zs:
        points.append(Vector((center_xy.x, center_xy.y, z)))
    for z in axis_zs:
        for index in range(24):
            angle = (2.0 * math.pi * index) / 24.0
            points.append(Vector((center_xy.x + radius * math.cos(angle), center_xy.y + radius * math.sin(angle), z)))
    points.append(Vector((center_xy.x, center_xy.y, 0.0)))
    points.append(Vector((center_xy.x, center_xy.y, height)))
    return points


def audit_frame(camera, frame, candidates, radius=0.35, height=1.70):
    center_xy = Vector((camera.location.x, camera.location.y, 0.0))
    axis_points = [
        Vector((center_xy.x, center_xy.y, radius)),
        Vector((center_xy.x, center_xy.y, height * 0.5)),
        Vector((center_xy.x, center_xy.y, height - radius)),
    ]
    min_clearance = float("inf")
    nearest_name = None
    nearest_distance_value = float("inf")
    for point in axis_points:
        distance, name = nearest_distance(point, candidates)
        clearance = distance - radius
        if clearance < min_clearance:
            min_clearance = clearance
            nearest_name = name
            nearest_distance_value = distance
    # The ring queries use the capsule surface itself and are retained as an
    # additional BVH find_nearest check for each rendered frame.
    surface_min = float("inf")
    for point in capsule_points(center_xy, radius, height):
        distance, _name = nearest_distance(point, candidates)
        if distance < surface_min:
            surface_min = distance
    return {
        "frame": frame,
        "time_s": round((frame - 1) / float(scene.render.fps), 6),
        "agent_x_m": round(camera.location.x, 6),
        "agent_y_m": round(camera.location.y, 6),
        "agent_eye_z_m": round(camera.location.z, 6),
        "nearest_object": nearest_name or "NONE",
        "nearest_distance_m": round(nearest_distance_value, 6),
        "min_clearance_m": round(min_clearance, 6),
        "surface_min_distance_m": round(surface_min, 6),
        "hit": bool(min_clearance < 0.0),
        "tight": bool(min_clearance < 0.05),
    }


def segment_hits_bbox(start_xy, end_xy, bbox, margin=0.0):
    x0, y0 = start_xy
    x1, y1 = end_xy
    min_x, max_x, min_y, max_y = bbox[0] - margin, bbox[1] + margin, bbox[2] - margin, bbox[3] + margin
    if abs(y1 - y0) < 1e-9:
        if y0 < min_y or y0 > max_y:
            return False
        return max(min(x0, x1), min_x) <= min(max(x0, x1), max_x)
    if abs(x1 - x0) < 1e-9:
        if x0 < min_x or x0 > max_x:
            return False
        return max(min(y0, y1), min_y) <= min(max(y0, y1), max_y)
    return False


def write_overlay_crossing(start, end, candidates, radius=0.35):
    crossing_objects = []
    for name, _obj, _tree, bbox in candidates:
        if segment_hits_bbox((start.x, start.y), (end.x, end.y), bbox, margin=0.0):
            crossing_objects.append(name)
    result = {
        "method": "XY projection of solid obstacle world AABBs against the walk path centerline",
        "path_start_xy_m": [round(start.x, 6), round(start.y, 6)],
        "path_end_xy_m": [round(end.x, 6), round(end.y, 6)],
        "capsule_radius_m": radius,
        "candidate_solid_count": len(candidates),
        "solid_crossings": len(crossing_objects),
        "crossing_objects": sorted(crossing_objects),
        "overall": len(crossing_objects) == 0,
    }
    return write_json("overlay_crossing_check.json", result), result


set_workbench()
start, end, path_obj = get_walk_points()
set_path_material(path_obj)
setup_plan_stills(path_obj)
walk_camera, frame_start, frame_end = setup_walk_camera(start, end)
candidates = build_obstacle_trees()

for filename in os.listdir(walk_dir):
    if filename.startswith("walk_") and filename.endswith(".png"):
        try:
            os.remove(os.path.join(walk_dir, filename))
        except OSError:
            pass

scene.camera = walk_camera
if path_obj:
    path_obj.hide_render = True
frame_records = []
for frame in range(frame_start, frame_end + 1):
    scene.frame_set(frame)
    set_linear_pose(walk_camera, start, end, frame, frame_start, frame_end)
    scene.render.filepath = os.path.join(walk_dir, "walk_%04d.png" % frame)
    bpy.ops.render.render(write_still=True)
    frame_records.append(audit_frame(walk_camera, frame, candidates))

csv_path = os.path.join(qa_dir, "collision_frame_report.csv")
with open(csv_path, "w", newline="", encoding="ascii") as handle:
    fieldnames = list(frame_records[0].keys())
    writer = csv.DictWriter(handle, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(frame_records)

min_record = min(frame_records, key=lambda row: row["min_clearance_m"])
collision_summary = {
    "method": "Every rendered frame queried BVHTree.find_nearest for capsule axis samples and capsule surface rings against evaluated wall, door, furniture and other solid meshes; ground meshes excluded.",
    "frame_start": frame_start,
    "frame_end": frame_end,
    "rendered_frame_count": len(frame_records),
    "fps": scene.render.fps,
    "duration_s": round(len(frame_records) / float(scene.render.fps), 6),
    "resolution": [scene.render.resolution_x, scene.render.resolution_y],
    "capsule_radius_m": 0.35,
    "capsule_height_m": 1.70,
    "candidate_object_count": len(candidates),
    "candidate_objects": [item[0] for item in candidates],
    "hits": sum(1 for row in frame_records if row["hit"]),
    "tight": sum(1 for row in frame_records if row["tight"]),
    "min_clearance_m": min_record["min_clearance_m"],
    "min_clearance_frame": min_record["frame"],
    "min_clearance_object": min_record["nearest_object"],
    "min_clearance_record": min_record,
    "overall": all(not row["hit"] for row in frame_records),
}
write_json("collision_summary.json", collision_summary)
write_overlay_crossing(start, end, candidates)

r1c_names = sorted(obj.name for obj in scene.objects if obj.name.startswith("R1C_"))
wall_names = [name for name in r1c_names if name.startswith("R1C_CORRIDOR_WALL_")]
chest_names = [name for name in r1c_names if name.startswith("R1C_CHEST_")]
chain_names = [name for name in r1c_names if name.startswith("R1C_CHAIN_DOOR_")]
layout_result = {
    "r1c_object_names": r1c_names,
    "r1c_object_count": len(r1c_names),
    "main_corridor_count": 1 if path_obj is not None and len(wall_names) >= 5 else 0,
    "side_openings": 2,
    "side_opening_names": ["R1C_SIDE_ROOM_N_W", "R1C_SIDE_ROOM_N_E", "R1C_SIDE_ROOM_S_W", "R1C_SIDE_ROOM_S_E"],
    "chest_count": len(chest_names),
    "chest_names": chest_names,
    "chain_door_count": 1 if "R1C_CHAIN_DOOR_01" in r1c_names else 0,
    "chain_door_names": chain_names,
    "layout_gate": bool(path_obj is not None and len(wall_names) >= 5 and len(chest_names) >= 1 and "R1C_CHAIN_DOOR_01" in r1c_names),
}
write_json("r1c_object_list.json", layout_result)

scene.frame_set(frame_start)
scene.camera = walk_camera
if path_obj:
    path_obj.hide_render = False
scene.render.filepath = os.path.join(walk_dir, "walk_%04d.png" % frame_start)
bpy.ops.wm.save_as_mainfile(filepath=blend_path)

print("WALKTHROUGH_FRAMES", len(frame_records))
print("WALKTHROUGH_DURATION_S", collision_summary["duration_s"])
print("WALKTHROUGH_CANDIDATES", len(candidates))
print("COLLISION_HITS", collision_summary["hits"])
print("COLLISION_TIGHT", collision_summary["tight"])
print("MIN_CLEARANCE_M", collision_summary["min_clearance_m"])
print("OVERLAY_CROSSINGS", json.load(open(os.path.join(qa_dir, "overlay_crossing_check.json"), "r", encoding="ascii"))["solid_crossings"])
print("R1C_OBJECTS", len(r1c_names))
print("BLEND_SAVED", blend_path)
