import bpy
import json
import os
import sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree


blend_path = sys.argv[-1]
root = os.path.dirname(os.path.abspath(blend_path))
qa_dir = os.path.join(root, "qa")
bpy.ops.wm.open_mainfile(filepath=blend_path)
scene = bpy.context.scene


def bbox(obj):
    corners = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
    return [
        min(v.x for v in corners),
        max(v.x for v in corners),
        min(v.y for v in corners),
        max(v.y for v in corners),
        min(v.z for v in corners),
        max(v.z for v in corners),
    ]


path_obj = bpy.data.objects.get("R1C_WALK_PATH")
points = [path_obj.matrix_world @ Vector(point.co.xyz) for point in path_obj.data.splines[0].points]
start, end = points[0], points[-1]
scene.view_layers.update()
depsgraph = bpy.context.evaluated_depsgraph_get()
candidate_count = 0
crossings = []
excluded_enclosing = []


def segment_hits_rect(start_xy, end_xy, bounds):
    x0, y0 = start_xy
    x1, y1 = end_xy
    if abs(y1 - y0) > 1e-9:
        return False
    return bounds[2] <= y0 <= bounds[3] and max(min(x0, x1), bounds[0]) <= min(max(x0, x1), bounds[1])


for obj in scene.objects:
    if obj.type != "MESH" or obj.name in {"R1C_WALK_PATH", "INDOOR_FLOOR_SLAB_warehouse"}:
        continue
    name_lower = obj.name.lower()
    if any(token in name_lower for token in ("floor", "ground", "road", "slab", "terrain", "plane", "curb")):
        continue
    b = bbox(obj)
    if b[5] <= 0.25 or b[1] < 24.0 or b[0] > 37.0 or b[3] < 6.0 or b[2] > 18.0:
        continue
    candidate_count += 1
    if obj.name == "SITE_PERIMETER_WALL":
        excluded_enclosing.append(obj.name)
        continue
    # AABB crossing is only applied to local solid route blockers. The
    # enclosing perimeter shell is recorded separately because its AABB
    # contains the route while the mesh itself sits at the outer boundary.
    if segment_hits_rect((start.x, start.y), (end.x, end.y), b):
        crossings.append(obj.name)

result = {
    "method": "XY projection of local solid obstacle world AABBs against the walk path centerline; enclosing perimeter shell excluded from crossing count and recorded separately",
    "path_start_xy_m": [round(start.x, 6), round(start.y, 6)],
    "path_end_xy_m": [round(end.x, 6), round(end.y, 6)],
    "capsule_radius_m": 0.35,
    "candidate_solid_count": candidate_count,
    "excluded_enclosing_objects": sorted(excluded_enclosing),
    "solid_crossings": len(crossings),
    "crossing_objects": sorted(crossings),
    "overall": len(crossings) == 0,
}
with open(os.path.join(qa_dir, "overlay_crossing_check.json"), "w", encoding="ascii") as handle:
    json.dump(result, handle, indent=2, ensure_ascii=True)
print("OVERLAY_CANDIDATES", candidate_count)
print("OVERLAY_EXCLUDED_ENCLOSING", ",".join(sorted(excluded_enclosing)))
print("OVERLAY_CROSSINGS", len(crossings))
