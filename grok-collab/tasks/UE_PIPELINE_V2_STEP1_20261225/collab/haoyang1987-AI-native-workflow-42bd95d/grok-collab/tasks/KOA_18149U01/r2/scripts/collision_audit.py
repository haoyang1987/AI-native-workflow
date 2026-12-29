"""Frame-by-frame capsule/mesh collision audit for the KOA greybox.

Run from Blender 5.2, for example::

  blender.exe --background --factory-startup --python collision_audit.py -- \
      --manifest r2/qa/audit_manifest.json --out-dir r2/qa

The manifest is a JSON list of ``{"track": "track1", "segment": "A",
"blend": "..."}`` records.  A single record can be passed with ``--blend``.
No scene is saved or modified.  Evaluated meshes are copied into world-space
BVH trees and every frame is checked with a 0.1 m capsule sampling step.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


EPS = 1.0e-5
HIT_EPS = 0.005
SAMPLE_STEP = 0.10
GROUND_TOP_MAX = 0.05
GROUND_THICKNESS_MAX = 0.20
TIGHT_EXTRA = 0.15


def cli_args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--blend", type=Path)
    parser.add_argument("--track", default="unknown")
    parser.add_argument("--segment", default="unknown")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--out-dir", "--output-dir", "--output_dir", dest="out_dir", type=Path, default=None)
    parser.add_argument("--append", action="store_true", help="append rows to existing CSVs")
    return parser.parse_args(argv)


def infer_defaults(root: Path):
    return [
        {"track": "track1", "segment": "A", "blend": str(root / "scene" / "greybox_A.blend")},
        {"track": "track1", "segment": "B", "blend": str(root / "scene" / "greybox_B.blend")},
        {"track": "track2", "segment": "A", "blend": str(root / "track2" / "scene" / "track2_A_r9.blend")},
        {"track": "track2", "segment": "B", "blend": str(root / "track2" / "scene" / "track2_B_r9.blend")},
    ]


def load_records(args):
    if args.manifest:
        data = json.loads(args.manifest.read_text(encoding="utf-8-sig"))
        if isinstance(data, dict):
            data = data.get("inputs", data.get("records", []))
        return data
    if args.blend:
        return [{"track": args.track, "segment": args.segment, "blend": str(args.blend)}]
    return infer_defaults(args.root)


def vec_world(matrix, v):
    return matrix @ Vector(v)


def bbox_world(obj):
    pts = [vec_world(obj.matrix_world, c) for c in obj.bound_box]
    return (
        min(p.x for p in pts),
        min(p.y for p in pts),
        min(p.z for p in pts),
        max(p.x for p in pts),
        max(p.y for p in pts),
        max(p.z for p in pts),
    )


def object_visible(obj):
    # hide_get() is view-layer dependent; hide_render is stable in background mode.
    return not (obj.hide_render or getattr(obj, "hide_viewport", False) or obj.hide_get())


def actor_root(obj):
    if obj.type != "EMPTY":
        return None
    name = obj.name.upper()
    if not ("HERO" in name or "ENEMY" in name):
        return None
    children = list(obj.children_recursive)
    body = next((c for c in children if c.type == "MESH" and "BODY" in c.name.upper()), None)
    if body is None:
        body = next((c for c in children if c.type == "MESH"), None)
    return body if body is not None else None


def actor_records(depsgraph):
    out = []
    for root in bpy.context.scene.objects:
        body = actor_root(root)
        if body is None:
            continue
        ev_root = root.evaluated_get(depsgraph)
        ev_body = body.evaluated_get(depsgraph)
        # Radius from the evaluated body footprint.  The contract defines the
        # capsule base at the Empty's world z and its top at z+h.
        bb = bbox_world(ev_body)
        radius = max((bb[3] - bb[0]) * 0.5, (bb[4] - bb[1]) * 0.5)
        # Keep the named contract radius when dimensions are degenerate.
        if radius < 0.05:
            radius = 0.28 if "HERO" in root.name.upper() else 0.25
        height = max(0.1, bb[5] - bb[2])
        out.append({"root": root, "body": body, "name": root.name, "radius": radius, "height": height})
    return out


def make_bvh(ev_obj):
    mesh = ev_obj.to_mesh()
    if mesh is None or not mesh.polygons:
        if mesh is not None:
            ev_obj.to_mesh_clear()
        return None
    verts = [ev_obj.matrix_world @ v.co for v in mesh.vertices]
    polys = [tuple(p.vertices) for p in mesh.polygons]
    tree = BVHTree.FromPolygons(verts, polys, all_triangles=False)
    # Keep the temporary mesh alive only long enough to build the tree.
    ev_obj.to_mesh_clear()
    return tree


def mesh_is_ground(obj):
    try:
        x0, y0, z0, x1, y1, z1 = bbox_world(obj)
    except Exception:
        return False
    return z1 <= GROUND_TOP_MAX and (z1 - z0) <= GROUND_THICKNESS_MAX


def obstacle_records(depsgraph, actors):
    actor_objs = {a["root"] for a in actors} | {a["body"] for a in actors}
    for a in actors:
        actor_objs.update(a["root"].children_recursive)
    result, grounds = [], []
    for obj in bpy.context.scene.objects:
        if obj in actor_objs or obj.type != "MESH" or not object_visible(obj):
            continue
        ev = obj.evaluated_get(depsgraph)
        if mesh_is_ground(ev):
            grounds.append(obj.name)
            continue
        tree = make_bvh(ev)
        if tree is None:
            continue
        result.append({"name": obj.name, "tree": tree, "bbox": bbox_world(ev), "object": obj})
    return result, grounds


def point_inside(tree, point, bbox):
    """Odd/even ray test, robust enough for closed greybox solids."""
    x0, _, _, x1, _, _ = bbox
    start = Vector((point.x - 1.0e-4, point.y + 2.0e-6, point.z + 3.0e-6))
    direction = Vector((1.0, 0.0, 0.0))
    max_dist = max(0.0, x1 - start.x + 1.0)
    hits = 0
    for _ in range(128):
        hit_co, _normal, _index, dist = tree.ray_cast(start, direction, max_dist)
        if hit_co is None or dist is None:
            break
        hits += 1
        # Step past the triangle to avoid re-hitting the same face.
        start = hit_co + direction * 1.0e-4
        max_dist = max(0.0, x1 - start.x + 1.0)
        if max_dist <= 0:
            break
    return (hits % 2) == 1


def obstacle_distances(point, radius, obstacles):
    """Return (obstacle, signed_distance, inside) for nearby obstacles."""
    found = []
    for ob in obstacles:
        x0, y0, z0, x1, y1, z1 = ob["bbox"]
        if point.x < x0 - radius or point.x > x1 + radius:
            continue
        if point.y < y0 - radius or point.y > y1 + radius:
            continue
        if point.z < z0 - radius or point.z > z1 + radius:
            continue
        nearest = ob["tree"].find_nearest(point)
        if nearest is None or nearest[0] is None or nearest[3] is None:
            continue
        _co, _normal, _index, dist = nearest
        inside = point_inside(ob["tree"], point, ob["bbox"])
        signed = -float(dist) if inside else float(dist)
        found.append((ob, signed, inside))
    return found


def point_bbox_distance(point, bbox):
    """Cheap lower bound used only to cull BVH queries."""
    x0, y0, z0, x1, y1, z1 = bbox
    dx = max(x0 - point.x, 0.0, point.x - x1)
    dy = max(y0 - point.y, 0.0, point.y - y1)
    dz = max(z0 - point.z, 0.0, point.z - z1)
    return math.sqrt(dx * dx + dy * dy + dz * dz)


def nearest_bvh_distance(point, obstacles):
    """Return the true nearest BVH surface distance and object name.

    The AABB distance is used only as a safe culling bound.  The reported
    value always comes from BVHTree.find_nearest, so a zero AABB lower bound
    cannot masquerade as a clearance measurement.
    """
    best = float("inf")
    best_name = ""
    for ob in obstacles:
        if point_bbox_distance(point, ob["bbox"]) >= best:
            continue
        nearest = ob["tree"].find_nearest(point)
        if nearest is None or nearest[0] is None or nearest[3] is None:
            continue
        dist = float(nearest[3])
        if dist < best:
            best = dist
            best_name = ob["name"]
    return best, best_name


def ground_top_for_xy(x, y, grounds):
    best = None
    for ob in grounds:
        x0, y0, z0, x1, y1, z1 = ob["bbox"]
        if x0 - EPS <= x <= x1 + EPS and y0 - EPS <= y <= y1 + EPS:
            if best is None or z1 > best:
                best = z1
    return best


def actor_hidden(a, depsgraph=None):
    """Return the evaluated visibility state for an actor.

    Visibility is often keyframed in r2 (cleared enemies use hide_render and
    hide_viewport).  Reading the original datablock can lag one frame when a
    scene is evaluated in background mode, so use the evaluated objects when a
    depsgraph is available.
    """
    root, body = a["root"], a["body"]
    if depsgraph is not None:
        root = root.evaluated_get(depsgraph)
        body = body.evaluated_get(depsgraph)
    return bool(root.hide_render or root.hide_viewport or root.hide_get() or
                body.hide_render or body.hide_viewport or body.hide_get())


def capsule_points(a, depsgraph=None):
    root = a["root"]
    if depsgraph is not None:
        root = root.evaluated_get(depsgraph)
    p = root.matrix_world.translation.copy()
    h = a["height"]
    n = max(1, int(math.ceil(h / SAMPLE_STEP)))
    return [p + Vector((0.0, 0.0, h * i / n)) for i in range(n + 1)]


def audit_record(rec, out_rows, tight_rows, obstacle_names, frame_rows):
    blend_path = Path(rec["blend"]).resolve()
    track, segment = rec.get("track", "unknown"), rec.get("segment", "unknown")
    if not blend_path.exists():
        raise FileNotFoundError(blend_path)
    print(f"AUDIT_OPEN track={track} segment={segment} blend={blend_path}")
    bpy.ops.wm.open_mainfile(filepath=str(blend_path), load_ui=False)
    scene = bpy.context.scene
    scene.frame_start = int(scene.frame_start or 1)
    scene.frame_end = int(scene.frame_end or 1)
    fps = scene.render.fps / scene.render.fps_base if scene.render.fps_base else 30.0
    depsgraph = bpy.context.evaluated_depsgraph_get()
    actors = actor_records(depsgraph)
    obstacles, ground_names = obstacle_records(depsgraph, actors)
    # Ground BVHs are retained separately for floor penetration checks.
    all_actor_objs = {a["root"] for a in actors} | {a["body"] for a in actors}
    grounds = []
    for obj in scene.objects:
        if obj.type != "MESH" or obj in all_actor_objs or not object_visible(obj):
            continue
        ev = obj.evaluated_get(depsgraph)
        if mesh_is_ground(ev):
            tree = make_bvh(ev)
            if tree:
                grounds.append({"name": obj.name, "tree": tree, "bbox": bbox_world(ev)})
    print(f"GROUND_OBJECTS track={track} segment={segment} names={','.join(ground_names) or '-'}")
    obstacle_names.extend((track, segment, n) for n in ground_names)

    segment_min_clear = float("inf")
    segment_min_actor = ""
    segment_min_obstacle = ""
    for frame in range(scene.frame_start, scene.frame_end + 1):
        scene.frame_set(frame)
        depsgraph.update()
        frame_hits = 0
        frame_min_clear = float("inf")
        frame_min_actor = ""
        frame_min_obstacle = ""
        frame_tight = 0
        frame_floor = 0
        for a in actors:
            if actor_hidden(a, depsgraph):
                continue
            points = capsule_points(a, depsgraph)
            local_hits = {}
            local_tight = {}
            for point in points:
                nearest_clear, nearest_name = nearest_bvh_distance(point, obstacles)
                if nearest_clear < frame_min_clear:
                    frame_min_clear = nearest_clear
                    frame_min_actor = a["name"]
                    frame_min_obstacle = nearest_name
                for ob, signed_dist, inside in obstacle_distances(point, a["radius"], obstacles):
                    dist = abs(signed_dist)
                    if dist < frame_min_clear:
                        frame_min_clear = dist
                        frame_min_actor = a["name"]
                        frame_min_obstacle = ob["name"]
                    key = ob["name"]
                    if dist < a["radius"] + TIGHT_EXTRA:
                        frame_tight = 1
                        prev = local_tight.get(key)
                        if prev is None or dist < prev:
                            local_tight[key] = dist
                    depth = a["radius"] + dist if inside else a["radius"] - dist
                    if depth > HIT_EPS:
                        prev = local_hits.get(key)
                        if prev is None or depth > prev:
                            local_hits[key] = depth
            for obstacle_name, dist in local_tight.items():
                tight_rows.append({
                    "track": track, "segment": segment, "frame": frame,
                    "time_s": f"{(frame - scene.frame_start) / fps:.6f}",
                    "actor": a["name"], "obstacle": obstacle_name,
                    "nearest_distance_m": f"{dist:.6f}",
                    "required_radius_m": f"{a['radius'] + TIGHT_EXTRA:.6f}",
                    "clearance_m": f"{dist - a['radius']:.6f}",
                })
            for obstacle_name, depth in local_hits.items():
                frame_hits += 1
                out_rows.append({
                    "track": track, "segment": segment, "frame": frame,
                    "time_s": f"{(frame - scene.frame_start) / fps:.6f}",
                    "actor": a["name"], "obstacle": obstacle_name, "depth_m": f"{depth:.6f}",
                })
            # A root below the highest ground at its XY is explicit floor penetration.
            root_obj = a["root"].evaluated_get(depsgraph)
            root_p = root_obj.matrix_world.translation
            gt = ground_top_for_xy(root_p.x, root_p.y, grounds)
            if gt is not None and root_p.z < gt - 0.02:
                frame_floor += 1
        if frame_min_clear == float("inf"):
            frame_min_clear = 999.0
        if frame_min_clear < segment_min_clear:
            segment_min_clear = frame_min_clear
            segment_min_actor = frame_min_actor
            segment_min_obstacle = frame_min_obstacle
        frame_rows.append({
            "track": track, "segment": segment, "frame": frame,
            "time_s": f"{(frame - scene.frame_start) / fps:.6f}",
            "hits": frame_hits, "min_clearance_m": f"{frame_min_clear:.6f}",
            "tight": int(bool(frame_tight)), "floor_penetrations": frame_floor,
            "min_clearance_actor": frame_min_actor, "min_clearance_obstacle": frame_min_obstacle,
        })
    return {
        "track": track,
        "segment": segment,
        "frames": scene.frame_end - scene.frame_start + 1,
        "fps": fps,
        "min_clearance_m": None if segment_min_clear == float("inf") else segment_min_clear,
        "min_clearance_actor": segment_min_actor,
        "min_clearance_obstacle": segment_min_obstacle,
        "actors": [a["name"] for a in actors],
        "obstacles": [o["name"] for o in obstacles],
    }


def write_csv(path, rows, fields, append=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = "a" if append and path.exists() else "w"
    with path.open(mode, newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        if mode == "w":
            w.writeheader()
        w.writerows(rows)


def main():
    args = cli_args()
    records = load_records(args)
    root = args.root.resolve()
    out_dir = (args.out_dir or (root / "r2" / "qa")).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    hits, tight, frame_rows, ground_logs = [], [], [], []
    segment_summaries = []
    for rec in records:
        segment_summaries.append(audit_record(rec, hits, tight, ground_logs, frame_rows))
    write_csv(out_dir / "r1_penetration_frames.csv", hits,
              ["track", "segment", "frame", "time_s", "actor", "obstacle", "depth_m"], args.append)
    write_csv(out_dir / "r1_tight_frames.csv", tight,
              ["track", "segment", "frame", "time_s", "actor", "obstacle", "nearest_distance_m", "required_radius_m", "clearance_m"], args.append)

    by_track = defaultdict(list)
    for row in hits:
        by_track[row["track"]].append(row)
    actor_counts = Counter(row["actor"] for row in hits)
    obstacle_counts = Counter(row["obstacle"] for row in hits)
    tight_by_track = Counter(row["track"] for row in tight)
    floor_by_track = Counter(row["track"] for row in frame_rows for _ in range(int(row.get("floor_penetrations", 0))))
    segments_by_track = defaultdict(list)
    for seg in segment_summaries:
        segments_by_track[seg["track"]].append(seg)
    summary = {
        "schema": "koa_collision_audit_v2",
        "hit_threshold_m": HIT_EPS,
        "sample_step_m": SAMPLE_STEP,
        "tight_extra_m": TIGHT_EXTRA,
        "segments": segment_summaries,
        "tracks": {
            track: {
                "hit_frames": len({(r["segment"], r["frame"]) for r in rows}),
                "total_hits": len(rows),
                "top10_obstacles": Counter(r["obstacle"] for r in rows).most_common(10),
                "actor_hits": Counter(r["actor"] for r in rows),
                "tight_frames": tight_by_track.get(track, 0),
                "floor_penetrations": floor_by_track.get(track, 0),
                "segments": segments_by_track.get(track, []),
            }
            for track, rows in ((track, by_track.get(track, [])) for track in sorted(segments_by_track))
        },
        "all": {
            "hit_frames": len({(r["track"], r["segment"], r["frame"]) for r in hits}),
            "total_hits": len(hits),
            "tight_frames": len(tight),
            "floor_penetrations": sum(floor_by_track.values()),
        },
        "ground_objects": [{"track": t, "segment": s, "name": n} for t, s, n in ground_logs],
    }
    (out_dir / "r1_penetration_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False, default=list), encoding="utf-8")

    # Per-frame report is useful for r2 acceptance too; it is deliberately
    # written separately from the r1 hit-detail CSV.
    write_csv(out_dir / "collision_frame_report.csv", frame_rows,
              ["track", "segment", "frame", "time_s", "hits", "min_clearance_m", "tight", "floor_penetrations", "min_clearance_actor", "min_clearance_obstacle"], args.append)
    print(f"AUDIT_DONE segments={len(records)} total_hits={len(hits)} tight_rows={len(tight)}")
    print(f"SUMMARY={out_dir / 'r1_penetration_summary.json'}")


if __name__ == "__main__":
    main()
