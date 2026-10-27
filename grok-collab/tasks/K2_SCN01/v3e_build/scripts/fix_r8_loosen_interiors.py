# -*- coding: utf-8 -*-
"""r8: loosen 4 interiors + clear indoor lane dashes; street frozen; from r7 blend."""
import bpy, bmesh, math, os, json
from mathutils import Vector

W = r"C:\Users\Administrator\k2_scn01\v3e_build"
BLEND = os.path.join(W, "K2_SCN01_assembled_v3e.blend")
LIB = os.path.join(W, "K2_SCN01_modules_v3e.blend")
PNG = os.path.join(W, "K2_SCN01_street_grey_panorama_v3e.png")
META = os.path.join(W, "layout_metrics_v3e.json")
REPORT = os.path.join(W, "r8_interior_report.json")

bpy.ops.wm.open_mainfile(filepath=BLEND)
scene = bpy.context.scene

# --- building polys (same as r7; slight expand allowed later) ---
POL = [(4,18),(14,17),(16,22),(15,28),(8,29),(3,25),(2,20)]
WH  = [(24,8),(36,6),(38,16),(26,18)]
CL  = [(0,4),(9,3),(10,10),(1,11)]
MAIN = [(12.0,0.0),(22.0,0.0),(22.0,14.0),(12.0,14.0)]
BUILDINGS = {"police": POL, "warehouse": WH, "clinic": CL, "main": MAIN}

def inside_poly(poly, x, y):
    n = len(poly); c = False
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if ((y1 > y) != (y2 > y)) and (x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-12) + x1):
            c = not c
    return c

def which_building(x, y):
    for name, poly in BUILDINGS.items():
        if inside_poly(poly, x, y):
            return name
    # soft margin 0.4m for near-wall furniture
    for name, poly in BUILDINGS.items():
        # AABB inflate
        xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
        if min(xs) - 0.4 <= x <= max(xs) + 0.4 and min(ys) - 0.4 <= y <= max(ys) + 0.4:
            if inside_poly(poly, x, y) or True:
                # only if close to poly edge from outside still count as building for furniture cleanup
                pass
    for name, poly in BUILDINGS.items():
        if inside_poly(poly, x, y):
            return name
    return None

FURN_PREFIX = (
    "DESK_", "CHAIR_", "CABINET_", "SOFA_", "TABLE_", "RUG_", "SHELF_", "SAFE_",
    "MONITOR_", "PLANT_", "BOX_", "PROP_", "WATER_", "DUMPSTER"
)
LOOT_PREFIX = ("LOOT_",)
LINE_PREFIX = ("LANE_DASH", "ROAD_LANE", "PARKING_STALL", "CROSSWALK")

deleted = []
kept_outdoor_lines = 0
deleted_indoor_lines = 0

# 1) Remove indoor lane dashes / mark strips
for ob in list(bpy.data.objects):
    if not any(ob.name.startswith(p) for p in LINE_PREFIX):
        continue
    x, y = float(ob.location.x), float(ob.location.y)
    b = which_building(x, y)
    if b:
        deleted.append({"name": ob.name, "reason": f"indoor_line_{b}", "xy": [round(x,2), round(y,2)]})
        bpy.data.objects.remove(ob, do_unlink=True)
        deleted_indoor_lines += 1
    else:
        kept_outdoor_lines += 1

# Also kill south_rd dashes that fell in MAIN / WH bend dashes inside WH
# (already covered by which_building)

# 2) Remove ALL furniture+loot inside the 4 buildings (will re-place sparse set)
removed_furn = {k: 0 for k in BUILDINGS}
for ob in list(bpy.data.objects):
    is_f = any(ob.name.startswith(p) for p in FURN_PREFIX)
    is_l = any(ob.name.startswith(p) for p in LOOT_PREFIX)
    if not (is_f or is_l):
        continue
    x, y = float(ob.location.x), float(ob.location.y)
    b = which_building(x, y)
    if not b:
        continue
    # keep outdoor dumpsters etc. — DUMPSTER inside WH office corner: remove
    removed_furn[b] += 1
    deleted.append({"name": ob.name, "reason": f"clear_for_sparse_{b}", "xy": [round(x,2), round(y,2)]})
    bpy.data.objects.remove(ob, do_unlink=True)

print("REMOVED_FURN", removed_furn, "indoor_lines", deleted_indoor_lines, "outdoor_lines_kept", kept_outdoor_lines)

# 3) Load module prototypes if missing (instances were deleted; need lib)
need = [
    "DESK_WORK","CHAIR_OFFICE","CABINET_FILE","DESK_EXEC","SOFA_3S","TABLE_COFFEE",
    "RUG_RECT","SHELF_TALL","SAFE_OPEN","MONITOR_DESK","PLANT_POT_M","BOX_STACK",
    "WATER_COOLER","LOOT_CRATE_L","LOOT_CRATE_M","LOOT_CRATE_H"
]
have = {o.name.split('.')[0] for o in bpy.data.objects}
# prototypes may live as unused data; load from lib
with bpy.data.libraries.load(LIB, link=False) as (src, dst):
    want = [n for n in need if n in src.objects]
    dst.objects = want
proto = {}
for o in dst.objects:
    if o:
        proto[o.name] = o
        # keep prototypes hidden in a stash collection
print("PROTOS", sorted(proto.keys()))

furn_col = bpy.data.collections.get("FURNITURE_MARK") or bpy.data.collections.new("FURNITURE_MARK")
if furn_col.name not in [c.name for c in scene.collection.children]:
    scene.collection.children.link(furn_col)
loot_col = bpy.data.collections.get("LOOT_MARK") or bpy.data.collections.new("LOOT_MARK")
if loot_col.name not in [c.name for c in scene.collection.children]:
    scene.collection.children.link(loot_col)
asm = bpy.data.collections.get("STREET_ASSEMBLY") or scene.collection

def place(name, loc, rot=0.0, loot=False):
    src = proto.get(name) or bpy.data.objects.get(name)
    if src is None:
        print("MISSING_PROTO", name); return None
    ob = src.copy()
    if src.data:
        ob.data = src.data.copy()
    scene.collection.objects.link(ob)
    try:
        (loot_col if loot else furn_col).objects.link(ob)
        if ob.name in scene.collection.objects:
            pass
    except Exception:
        pass
    # also link into assembly if possible
    try:
        asm.objects.link(ob)
    except Exception:
        pass
    ob.location = Vector(loc)
    ob.rotation_euler = (0, 0, rot)
    ob.scale = (1, 1, 1)
    return ob

placed = []

def P(name, loc, rot=0.0, loot=False):
    ob = place(name, loc, rot, loot=loot)
    if ob:
        placed.append({"name": name, "loc": [round(float(v), 3) for v in loc], "rot": round(rot, 3)})
    return ob

# ========== MAIN HOUSE sparse (R1 south / R2 north), aisles ≥1.0m, center open ==========
OX, OY = 12.0, 0.0
# R1: exec desk south-center; one east work desk (not 3); one cabinet west; clear center
P("DESK_EXEC", (OX+5.0, OY+1.4, 0), 0)
P("CHAIR_OFFICE", (OX+5.0, OY+0.5, 0), 0)
P("MONITOR_DESK", (OX+5.0, OY+1.4, 0.9), 0)
P("DESK_WORK", (OX+9.0, OY+2.8, 0), -math.pi/2)   # only one along east
P("CHAIR_OFFICE", (OX+8.15, OY+2.8, 0), -math.pi/2)
P("MONITOR_DESK", (OX+9.0, OY+2.8, 0.9), -math.pi/2)
P("DESK_WORK", (OX+9.0, OY+5.6, 0), -math.pi/2)   # second east desk ~2.8m apart
P("CHAIR_OFFICE", (OX+8.15, OY+5.6, 0), -math.pi/2)
P("CABINET_FILE", (OX+1.0, OY+1.5, 0), 0)          # single cabinet
P("WATER_COOLER", (OX+1.0, OY+3.2, 0), 0)
P("LOOT_CRATE_M", (OX+3.8, OY+1.8, 0), 0, loot=True)
# R2 north: sofa on north wall, one shelf west, one desk east — center clear
P("SOFA_3S", (OX+2.6, OY+12.7, 0), math.pi)
P("TABLE_COFFEE", (OX+4.6, OY+12.5, 0), 0)
P("SHELF_TALL", (OX+0.75, OY+9.5, 0), 0)           # one shelf only
P("DESK_EXEC", (OX+9.0, OY+10.2, 0), -math.pi/2)
P("CHAIR_OFFICE", (OX+8.15, OY+10.2, 0), -math.pi/2)
P("SAFE_OPEN", (OX+9.0, OY+12.6, 0), 0)
P("LOOT_CRATE_L", (OX+6.2, OY+11.2, 0), 0, loot=True)

# ========== POLICE sparse ==========
# SW office: one exec desk + chairs, leave walk space to door at (8,20)
P("DESK_EXEC", (5.5, 19.0, 0), 0)
P("CHAIR_OFFICE", (5.5, 18.2, 0), 0)
P("MONITOR_DESK", (5.5, 19.0, 0.9), 0)
P("CABINET_FILE", (4.2, 19.0, 0), 0)
P("RUG_RECT", (5.8, 19.4, 0.04), 0)
# SE bullpen: TWO desks spaced ~2.2m (was 3 packed)
P("DESK_WORK", (11.8, 19.0, 0), math.radians(-6))
P("CHAIR_OFFICE", (11.8, 18.2, 0), 0)
P("MONITOR_DESK", (11.8, 19.0, 0.9), 0)
P("DESK_WORK", (14.0, 19.0, 0), math.radians(-6))
P("CHAIR_OFFICE", (14.0, 18.2, 0), 0)
P("MONITOR_DESK", (14.0, 19.0, 0.9), 0)
# mid meeting: coffee + 2 chairs, not sofa jammed
P("TABLE_COFFEE", (5.2, 22.5, 0), 0)
P("CHAIR_OFFICE", (4.4, 22.5, 0), 0)
P("CHAIR_OFFICE", (6.0, 22.5, 0), 0)
# north evidence: one shelf + one cabinet + safe — corridor clear
P("SHELF_TALL", (13.0, 26.0, 0), 0)
P("CABINET_FILE", (14.2, 26.0, 0), 0)
P("SAFE_OPEN", (14.2, 27.5, 0), 0)
P("LOOT_CRATE_H", (9.2, 27.0, 0), 0, loot=True)
P("LOOT_CRATE_M", (12.5, 27.0, 0), 0, loot=True)
P("WATER_COOLER", (9.6, 18.6, 0), 0)

# ========== WAREHOUSE sparse: 2 shelf rows, wide aisle ==========
# west hall: shelves along north & south walls, aisle ~2.2m clear center
for i, x in enumerate([27.0, 29.5, 32.0]):   # 3 shelves per wall, 2.5m apart (was 4 @ 2.15)
    P("SHELF_TALL", (x, 9.5, 0), math.radians(-8))   # south row pushed to wall
    P("SHELF_TALL", (x, 15.2, 0), math.radians(-8))  # north row — aisle ≈5.7m centers, clear walk ~4m+
# boxes only at ends of aisle, not mid
P("BOX_STACK", (27.2, 12.2, 0), 0)
P("BOX_STACK", (32.2, 12.2, 0), 0)
# east office corner: one desk, one shelf, one safe — not packed
P("DESK_WORK", (35.0, 13.5, 0), 0)
P("CHAIR_OFFICE", (35.0, 12.7, 0), 0)
P("SHELF_TALL", (36.2, 9.2, 0), 0)
P("SAFE_OPEN", (36.2, 10.6, 0), 0)
P("LOOT_CRATE_H", (28.5, 12.2, 0), 0, loot=True)
P("LOOT_CRATE_H", (35.0, 9.5, 0), 0, loot=True)
P("LOOT_CRATE_M", (35.5, 14.8, 0), 0, loot=True)

# ========== CLINIC sparse: one sofa waiting, one exam desk ==========
# waiting west: single sofa + coffee, not double sofa wall
P("SOFA_3S", (2.0, 5.8, 0), math.radians(8))
P("TABLE_COFFEE", (3.3, 6.6, 0), 0)
P("PLANT_POT_M", (1.5, 9.2, 0), 0)
# exam east: one desk + one chair + one cabinet row (not stuffed)
P("DESK_WORK", (7.2, 4.8, 0), 0)
P("CHAIR_OFFICE", (7.2, 4.0, 0), 0)
P("MONITOR_DESK", (7.2, 4.8, 0.9), 0)
P("CABINET_FILE", (8.0, 8.4, 0), 0)
P("SHELF_TALL", (8.8, 8.6, 0), 0)
P("LOOT_CRATE_L", (2.4, 8.8, 0), 0, loot=True)
P("LOOT_CRATE_M", (7.6, 8.6, 0), 0, loot=True)

print("PLACED", len(placed))

# 4) Hide leftover module prototypes that aren't placed instances (name exact match without .00x)
# Prototypes from lib load may sit at origin — remove those at near-zero without being in placed set
for ob in list(bpy.data.objects):
    if ob.name in proto and abs(ob.location.x) < 0.01 and abs(ob.location.y) < 0.01 and abs(ob.location.z) < 0.01:
        # check if any instance references — if object has no users in scene assembly copies, remove proto from view
        # keep data; unlink from scene collections so they don't render at origin
        for col in list(ob.users_collection):
            col.objects.unlink(ob)
        print("UNLINK_PROTO", ob.name)

# 5) Ensure no LANE_DASH remains inside buildings (second pass)
extra_lines = 0
for ob in list(bpy.data.objects):
    if not ob.name.startswith("LANE_DASH"):
        continue
    x, y = float(ob.location.x), float(ob.location.y)
    if which_building(x, y):
        bpy.data.objects.remove(ob, do_unlink=True); extra_lines += 1
print("EXTRA_INDOOR_LINES", extra_lines)

# 6) Camera / render — pan keep r7
def look_at(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()

cam = scene.camera
assert cam is not None
# record pan
PAN_TARGET = Vector((17.0, 15.0, 0.5))
PAN_ORTHO = 56.0
PAN_LOC = Vector(cam.location)
# if camera was moved by previous CU, restore
H_DIST = 54.0
az = math.radians(-20.0); dep = math.radians(55.0)
PAN_LOC = PAN_TARGET + Vector((H_DIST * math.cos(az), H_DIST * math.sin(az), H_DIST * math.tan(dep)))
cam.location = PAN_LOC
cam.data.type = "ORTHO"
cam.data.ortho_scale = PAN_ORTHO
look_at(cam, PAN_TARGET)
scene.render.resolution_x = 1600
scene.render.resolution_y = 1290
scene.render.filepath = PNG
bpy.ops.render.render(write_still=True)
print("RENDERED_PAN", PNG)

CU = {
    "police": Vector((9.199, 23.393, 0.6)),
    "warehouse": Vector((30.438, 12.204, 0.6)),
    "clinic": Vector((4.806, 7.071, 0.6)),
}
cu_meta = []
for name, tgt in CU.items():
    cam.data.ortho_scale = 25.5
    cam.location = tgt + Vector((H_DIST * math.cos(az), H_DIST * math.sin(az), H_DIST * math.tan(dep)))
    # wait H_DIST 54 is for pan; for CU use smaller distance so ortho 25.5 fills — location = target + offset with same angles
    # Use same H_DIST as r7 CU script (54) — ortho controls framing
    look_at(cam, tgt)
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1080
    fp = os.path.join(W, f"K2_SCN01_closeup_{name}_v3e.png")
    scene.render.filepath = fp
    bpy.ops.render.render(write_still=True)
    loc = [round(float(v), 4) for v in cam.location]
    cu_meta.append({"name": name, "target": [round(float(v), 4) for v in tgt], "ortho": 25.5, "camera_location": loc})
    print("RENDERED_CU", name, loc)

# restore pan into blend
cam.location = PAN_LOC
cam.data.ortho_scale = PAN_ORTHO
look_at(cam, PAN_TARGET)
scene.render.resolution_x = 1600
scene.render.resolution_y = 1290
bpy.ops.wm.save_as_mainfile(filepath=BLEND)

# aisle notes (approximate design widths)
aisles = {
    "main": "R1 east desks 2.8m apart; R1/R2 breach corridor kept; R2 center open",
    "police": "bullpen desks ~2.2m; mid corridor x~8–11 clear; north shelves single row",
    "warehouse": "shelf rows y=9.5 vs 15.2 → ~4.5m+ walk clear; boxes only at aisle ends",
    "clinic": "single sofa waiting; exam desk alone; center open between partition",
}

report = {
    "removed_furn": removed_furn,
    "deleted_indoor_lines": deleted_indoor_lines + extra_lines,
    "kept_outdoor_lines": kept_outdoor_lines,
    "placed_n": len(placed),
    "placed": placed,
    "cu_meta": cu_meta,
    "aisles": aisles,
    "expanded": False,
}
with open(REPORT, "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
print("DONE_R8", json.dumps({k: report[k] for k in ("removed_furn","deleted_indoor_lines","placed_n","expanded")}, ensure_ascii=False))
