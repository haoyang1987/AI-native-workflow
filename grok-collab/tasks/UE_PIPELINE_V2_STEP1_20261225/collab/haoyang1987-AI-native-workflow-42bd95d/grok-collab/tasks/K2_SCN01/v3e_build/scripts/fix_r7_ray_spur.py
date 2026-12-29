# -*- coding: utf-8 -*-
"""r7: ray-cast spur from pan cam; delete ONLY matched original faces; re-render CUs."""
import bpy, bmesh, math, os, json, hashlib
from mathutils import Vector

W = r"C:\Users\Administrator\k2_scn01\v3e_build"
BLEND = os.path.join(W, "K2_SCN01_assembled_v3e.blend")
REPORT = os.path.join(W, "ray_hit_report.json")
bpy.ops.wm.open_mainfile(filepath=BLEND)

scene = bpy.context.scene
cam = scene.camera
assert cam is not None and cam.data.type == "ORTHO"
RES_X, RES_Y = 1600, 1290
scene.render.resolution_x = RES_X
scene.render.resolution_y = RES_Y
bpy.context.view_layer.update()

SCALE = 1600 / 1024.0
THUMB_SPUR = [(630, 745), (600, 735), (680, 740), (650, 750), (610, 740), (670, 735)]
THUMB_GROUND = (350, 640)

# User-specified CU targets (no further refine)
CU_TARGETS = {
    "police": Vector((9.199, 23.393, 0.6)),
    "warehouse": Vector((30.438, 12.204, 0.6)),
    "clinic": Vector((4.806, 7.071, 0.6)),
}
CU_ORTHO = 25.5
DEPRESS, AZ = 55.0, -20.0

# Keep pan camera as-is (r4)
PAN_TARGET = Vector((17.0, 15.0, 0.5))
PAN_ORTHO = 56.0
PAN_LOC = Vector(cam.location)

def look_at(obj, target):
    direction = Vector(target) - obj.location
    rot = direction.to_track_quat("-Z", "Y")
    obj.rotation_euler = rot.to_euler()

def pixel_ray(cam, px, py, Wpx, Hpx):
    ortho = cam.data.ortho_scale
    aspect = Wpx / float(Hpx)
    if aspect >= 1.0:
        half_w = ortho * 0.5
        half_h = ortho * 0.5 / aspect
    else:
        half_h = ortho * 0.5
        half_w = ortho * 0.5 * aspect
    nx = ((px + 0.5) / Wpx) * 2.0 - 1.0
    ny = 1.0 - ((py + 0.5) / Hpx) * 2.0
    R = cam.matrix_world.to_3x3()
    direction = (R @ Vector((0.0, 0.0, -1.0))).normalized()
    origin = Vector(cam.location) + R @ Vector((nx * half_w, ny * half_h, 0.0))
    return origin, direction

def cast_px(px, py, label=""):
    dg = bpy.context.evaluated_depsgraph_get()
    origin, direction = pixel_ray(cam, px, py, RES_X, RES_Y)
    ok, loc, normal, face_i, obj, matrix = scene.ray_cast(dg, origin, direction, distance=500.0)
    info = {
        "label": label,
        "pixel_full": [round(px, 2), round(py, 2)],
        "hit": bool(ok),
        "object": obj.name if ok and obj else None,
        "face_index_eval": int(face_i) if ok else None,
        "world": [round(loc.x, 4), round(loc.y, 4), round(loc.z, 4)] if ok else None,
        "normal": [round(normal.x, 4), round(normal.y, 4), round(normal.z, 4)] if ok else None,
    }
    print("RAY", json.dumps(info, ensure_ascii=False))
    return info

def point_in_tri(p, a, b, c):
    """Barycentric in-triangle test (3d, assumes p on plane)."""
    v0, v1, v2 = c - a, b - a, p - a
    dot00 = v0.dot(v0); dot01 = v0.dot(v1); dot02 = v0.dot(v2)
    dot11 = v1.dot(v1); dot12 = v1.dot(v2)
    den = dot00 * dot11 - dot01 * dot01
    if abs(den) < 1e-12:
        return False
    u = (dot11 * dot02 - dot01 * dot12) / den
    v = (dot00 * dot12 - dot01 * dot02) / den
    return (u >= -1e-4) and (v >= -1e-4) and (u + v <= 1 + 1e-4)

def original_faces_for_hits(ob, hit_worlds, plane_tol=0.08):
    """Map world hits to ORIGINAL mesh face indices (ignore eval/solidify indices)."""
    mw = ob.matrix_world
    me = ob.data
    found = set()
    details = []
    for h in hit_worlds:
        hw = Vector(h)
        best = None  # (dist, fi)
        for fi, poly in enumerate(me.polygons):
            verts = [mw @ me.vertices[vi].co for vi in poly.vertices]
            if len(verts) < 3:
                continue
            n = (mw.to_3x3() @ poly.normal).normalized()
            c = sum(verts, Vector()) / len(verts)
            d_plane = abs((hw - c).dot(n))
            if d_plane > plane_tol:
                continue
            # project hit onto plane
            hp = hw - n * (hw - c).dot(n)
            # fan triangulate
            inside = False
            for i in range(1, len(verts) - 1):
                if point_in_tri(hp, verts[0], verts[i], verts[i + 1]):
                    inside = True
                    break
            # also accept near centroid within face AABB expanded
            xs = [v.x for v in verts]; ys = [v.y for v in verts]; zs = [v.z for v in verts]
            in_aabb = (min(xs) - 0.05 <= hw.x <= max(xs) + 0.05 and
                       min(ys) - 0.05 <= hw.y <= max(ys) + 0.05 and
                       min(zs) - 0.05 <= hw.z <= max(zs) + 0.05)
            if inside or (in_aabb and d_plane <= plane_tol):
                dist = (hw - c).length
                if best is None or dist < best[0]:
                    best = (dist, fi, verts)
        if best is not None:
            found.add(best[1])
            details.append({"hit": [round(x, 4) for x in h], "orig_face": best[1], "dist": round(best[0], 4)})
        else:
            # fallback: nearest face by centroid distance
            nearest = None
            for fi, poly in enumerate(me.polygons):
                verts = [mw @ me.vertices[vi].co for vi in poly.vertices]
                c = sum(verts, Vector()) / len(verts)
                d = (hw - c).length
                if nearest is None or d < nearest[0]:
                    nearest = (d, fi)
            if nearest and nearest[0] < 3.0:
                found.add(nearest[1])
                details.append({"hit": [round(x, 4) for x in h], "orig_face": nearest[1], "dist": round(nearest[0], 4), "fallback": True})
    return found, details

def delete_faces(ob_name, face_indices):
    ob = bpy.data.objects.get(ob_name)
    if not ob or ob.type != "MESH":
        print("SKIP_MISSING", ob_name)
        return []
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bm.faces.ensure_lookup_table()
    kill = []
    report = []
    for fi in sorted(face_indices):
        if fi < 0 or fi >= len(bm.faces):
            print("BAD_FACE_INDEX", ob_name, fi, "nfaces", len(bm.faces))
            continue
        f = bm.faces[fi]
        mw = ob.matrix_world
        cos = [mw @ v.co for v in f.verts]
        xs = [c.x for c in cos]; ys = [c.y for c in cos]; zs = [c.z for c in cos]
        report.append({
            "object": ob_name, "face_index": fi, "nverts": len(cos),
            "vert_x": [round(min(xs), 3), round(max(xs), 3)],
            "vert_y": [round(min(ys), 3), round(max(ys), 3)],
            "vert_z": [round(min(zs), 3), round(max(zs), 3)],
        })
        kill.append(f)
    n = len(kill)
    if kill:
        bmesh.ops.delete(bm, geom=kill, context="FACES")
        bm.to_mesh(ob.data)
        ob.data.update()
    bm.free()
    print("DELETED_ON", ob_name, "n", n, "faces", sorted(face_indices))
    return report

def spur_cast_all(tag):
    hits = []
    print(f"=== SPUR RAYS ({tag}) ===")
    for tx, ty in THUMB_SPUR:
        hits.append(cast_px(tx * SCALE, ty * SCALE, f"spur_{tag}_{tx}_{ty}"))
    return hits

def ground_cast(tag):
    print(f"=== GROUND CHECK ({tag}) ===")
    return cast_px(THUMB_GROUND[0] * SCALE, THUMB_GROUND[1] * SCALE, f"ground_{tag}")

# --- Pass loop ---
all_deleted = []
pass_logs = []
STOP = False
STOP_REASON = None

for pass_i in (1, 2):
    bpy.context.view_layer.update()
    spur_hits = spur_cast_all(f"pass{pass_i}_before")
    ginfo = ground_cast(f"pass{pass_i}")

    # group hits by object
    by_obj = {}
    for h in spur_hits:
        if h["hit"] and h["object"] and h["world"]:
            by_obj.setdefault(h["object"], []).append(h["world"])

    print("HIT_OBJECTS", {k: len(v) for k, v in by_obj.items()})

    # If all spur rays miss or only hit wall → done
    non_wall = {k: v for k, v in by_obj.items() if "PERIMETER_WALL" not in k and "WALL" not in k.upper() or k.startswith("YARD_") or k.startswith("SITE_SIDEWALK")}
    # refine: wall-only means success
    only_wall_or_empty = True
    for k in by_obj:
        if "PERIMETER_WALL" in k:
            continue
        only_wall_or_empty = False
        break
    if not by_obj or only_wall_or_empty:
        print("SPUR_CLEAR_OR_WALL pass", pass_i)
        pass_logs.append({"pass": pass_i, "status": "clear_or_wall", "hits": spur_hits, "ground": ginfo})
        break

    # Delete mapped original faces per object
    deleted_this = []
    map_details = {}
    for ob_name, worlds in by_obj.items():
        if "PERIMETER_WALL" in ob_name:
            print("SKIP_WALL", ob_name)
            continue
        ob = bpy.data.objects.get(ob_name)
        if not ob:
            continue
        faces, details = original_faces_for_hits(ob, worlds)
        map_details[ob_name] = details
        print("MAPPED", ob_name, "orig_faces", sorted(faces), "details", details)
        if not faces:
            print("NO_ORIG_FACE_MATCH", ob_name)
            continue
        deleted_this.extend(delete_faces(ob_name, faces))

    all_deleted.extend(deleted_this)
    bpy.context.view_layer.update()

    # re-cast after delete
    spur_after = spur_cast_all(f"pass{pass_i}_after")
    still = []
    for h in spur_after:
        if h["hit"] and h["object"] and "PERIMETER_WALL" not in h["object"]:
            still.append(h)
    pass_logs.append({
        "pass": pass_i,
        "mapped": map_details,
        "deleted": deleted_this,
        "after_non_wall": still,
        "ground": ginfo,
    })
    print("AFTER_PASS", pass_i, "non_wall_hits", len(still), "deleted_n", len(deleted_this))

    if not still:
        print("SPUR_CLEARED after pass", pass_i)
        break
    if pass_i == 2 and still:
        STOP = True
        STOP_REASON = "STOP_SPUR_REMAINS"
        print("STOP_SPUR_REMAINS after 2 passes")
        break
    if pass_i == 1 and len(deleted_this) == 0:
        # nothing deleted but still hitting — second pass will also fail; still try once more with looser map
        print("WARN_DELETED_0 pass1")

# Save report always
report = {
    "deleted": all_deleted,
    "passes": pass_logs,
    "stop": STOP,
    "stop_reason": STOP_REASON,
    "pan_camera": {"location": [round(float(v), 4) for v in cam.location], "ortho": cam.data.ortho_scale},
}
with open(REPORT, "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)

if STOP:
    bpy.ops.wm.save_as_mainfile(filepath=BLEND)
    print("EXIT_STOP")
    raise SystemExit(2)

# Ground final check
gfinal = ground_cast("final")
ok_ground = gfinal["hit"] and gfinal["object"] and any(
    gfinal["object"].startswith(p) for p in ("SITE_SIDEWALK", "YARD_", "ROAD_", "FLOOR_", "CURB_", "LANE_", "SITE_PAD")
)
print("GROUND_FINAL", "OK" if ok_ground else "BAD", gfinal)

# --- Render pan (restore r4 camera) ---
def set_cam(target, ortho, loc=None):
    cam.data.ortho_scale = ortho
    if loc is not None:
        cam.location = Vector(loc)
    else:
        # place camera from target with same az/dep & H_DIST as current offset length projected
        h_dist = 54.0  # r4
        az = math.radians(AZ)
        dep = math.radians(DEPRESS)
        cam.location = Vector(target) + Vector((h_dist * math.cos(az), h_dist * math.sin(az), h_dist * math.tan(dep)))
    look_at(cam, target)
    scene.camera = cam
    bpy.context.view_layer.update()

# Restore exact pan camera location from opened file
set_cam(PAN_TARGET, PAN_ORTHO, PAN_LOC)
scene.render.resolution_x = RES_X
scene.render.resolution_y = RES_Y
scene.render.filepath = os.path.join(W, "K2_SCN01_street_grey_panorama_v3e.png")
bpy.ops.render.render(write_still=True)
print("RENDERED_PAN", scene.render.filepath)

# --- CU renders ---
cu_meta = []
for name, tgt in CU_TARGETS.items():
    set_cam(tgt, CU_ORTHO, loc=None)
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1080
    fp = os.path.join(W, f"K2_SCN01_closeup_{name}_v3e.png")
    scene.render.filepath = fp
    bpy.ops.render.render(write_still=True)
    actual_loc = [round(float(v), 4) for v in cam.location]
    cu_meta.append({"name": name, "target": [round(float(v), 4) for v in tgt], "ortho": CU_ORTHO,
                    "camera_location": actual_loc, "file": os.path.basename(fp)})
    print("RENDERED_CU", name, "loc", actual_loc, "target", list(tgt))

# Restore pan cam into blend
set_cam(PAN_TARGET, PAN_ORTHO, PAN_LOC)
scene.render.resolution_x = RES_X
scene.render.resolution_y = RES_Y
bpy.ops.wm.save_as_mainfile(filepath=BLEND)

# CMP via finalize if present — skip heavy; just note
report["cu_meta"] = cu_meta
report["ground_final"] = gfinal
report["ok_ground"] = ok_ground
with open(REPORT, "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)

# STATUS
status_path = os.path.join(W, "STATUS.md")
lines = [
    "# K2_SCN01 v3e r7 STATUS",
    "",
    "## 射线删面",
    f"- deleted: {json.dumps(all_deleted, ensure_ascii=False)}",
    f"- stop: {STOP} {STOP_REASON}",
    f"- ground_final: {gfinal.get('object')} face_eval={gfinal.get('face_index_eval')}",
    "",
    "## 近景相机（实际 location）",
]
for c in cu_meta:
    lines.append(f"- {c['name']}: target={c['target']} ortho={c['ortho']} location={c['camera_location']}")
lines += [
    "",
    "## 全景相机（保持 r4）",
    f"- location={ [round(float(v),4) for v in PAN_LOC] } target=[17,15,0.5] ortho=56",
    "",
]
with open(status_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print("DONE_R7")
