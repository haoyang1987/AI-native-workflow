"""Read-only r6 baked character-capsule/static-mesh collision audit.

Import/exec only defines functions. Call run_collision() inside the existing
authorized Blender host. No animation, geometry, constraints or physics settings
are edited. The original animation frame is restored after sampling.
"""

import csv
import datetime
import json
import math
from collections import Counter
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import closest_point_on_tri


_R6_ROOT = Path(r'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r6')
_R6_STATIC_PREFIXES = ('WALL_', 'DOOR_', 'WINDOW_', 'BREACH_FRAME_',
                       'DESK_', 'CHAIR_', 'MONITOR_', 'LOOT_CRATE')
_R6_DYNAMIC_PREFIXES = ('GP_Shard_', 'R6_Shard_', 'R2_Flail')
_R6_EPS = 1e-6


def _r6c_bounds(points):
    return (Vector(tuple(min(p[i] for p in points) for i in range(3))),
            Vector(tuple(max(p[i] for p in points) for i in range(3))))


def _r6c_clamp(value):
    return max(0.0, min(1.0, value))


def _r6c_segment_segment(p1, q1, p2, q2):
    """Squared distance and closest points on two finite segments."""
    d1, d2, r = q1 - p1, q2 - p2, p1 - p2
    a, e, f = d1.dot(d1), d2.dot(d2), d2.dot(r)
    if a <= 1e-20 and e <= 1e-20:
        return (p1 - p2).length_squared, p1.copy(), p2.copy()
    if a <= 1e-20:
        s, t = 0.0, _r6c_clamp(f / e)
    else:
        c = d1.dot(r)
        if e <= 1e-20:
            t, s = 0.0, _r6c_clamp(-c / a)
        else:
            b = d1.dot(d2)
            denominator = a * e - b * b
            s = _r6c_clamp((b * f - c * e) / denominator) if denominator > 1e-20 else 0.0
            t = (b * s + f) / e
            if t < 0:
                t, s = 0.0, _r6c_clamp(-c / a)
            elif t > 1:
                t, s = 1.0, _r6c_clamp((b - c) / a)
    first, second = p1 + d1 * s, p2 + d2 * t
    return (first - second).length_squared, first, second


def _r6c_segment_triangle(start, end, a, b, c):
    """Exact segment/triangle distance via interior, endpoint and edge cases."""
    direction = end - start
    normal = (b - a).cross(c - a)
    denominator = normal.dot(direction)
    if abs(denominator) > 1e-14 * max(1.0, normal.length * direction.length):
        fraction = normal.dot(a - start) / denominator
        if 0.0 <= fraction <= 1.0:
            point = start + direction * fraction
            nearest = closest_point_on_tri(point, a, b, c)
            if (point - nearest).length_squared <= 1e-12:
                return 0.0, point, nearest
    first = closest_point_on_tri(start, a, b, c)
    best = ((start - first).length_squared, start.copy(), first)
    second = closest_point_on_tri(end, a, b, c)
    candidate = ((end - second).length_squared, end.copy(), second)
    if candidate[0] < best[0]:
        best = candidate
    for v1, v2 in ((a, b), (b, c), (c, a)):
        candidate = _r6c_segment_segment(start, end, v1, v2)
        if candidate[0] < best[0]:
            best = candidate
    return best


def _r6c_mesh(evaluated):
    mesh = evaluated.to_mesh()
    try:
        if not mesh or not mesh.vertices or not mesh.polygons:
            return None
        vertices = [evaluated.matrix_world @ vertex.co for vertex in mesh.vertices]
        mesh.calc_loop_triangles()
        polygons = []
        triangles = []
        for triangle in mesh.loop_triangles:
            indices = tuple(triangle.vertices)
            a, b, c = (vertices[index] for index in indices)
            if (b - a).cross(c - a).length_squared <= 1e-20:
                continue
            polygons.append(indices)
            triangles.append((a, b, c))
        if not triangles:
            return None
        edge_counts = Counter()
        for polygon in mesh.polygons:
            indices = tuple(polygon.vertices)
            for a, b in zip(indices, indices[1:] + indices[:1]):
                edge_counts[tuple(sorted((a, b)))] += 1
        closed = bool(edge_counts) and all(count == 2 for count in edge_counts.values())
        low, high = _r6c_bounds(vertices)
        return {'bvh': BVHTree.FromPolygons(vertices, polygons, all_triangles=True),
                'triangles': triangles, 'low': low, 'high': high,
                'closed_edge_manifold': closed}
    finally:
        evaluated.to_mesh_clear()


def _r6c_inside(tree_data, point):
    low, high = tree_data['low'], tree_data['high']
    if not all(low[i] <= point[i] <= high[i] for i in range(3)):
        return 'outside'
    if not tree_data['closed_edge_manifold']:
        return 'open_mesh_not_classified'
    extent = max((high - low).length, 1.0)
    epsilon = max(extent * 1e-7, _R6_EPS)
    parities = []
    for raw in ((1.0, 0.371, 0.219), (0.173, 1.0, 0.413), (0.297, 0.191, 1.0)):
        direction = Vector(raw).normalized()
        origin, remaining, count = point.copy(), extent * 3.0, 0
        finished = False
        for _ in range(1024):
            hit, normal, index, distance = tree_data['bvh'].ray_cast(origin, direction, remaining)
            if hit is None:
                finished = True
                break
            count += 1
            remaining -= float(distance) + epsilon
            origin = hit + direction * epsilon
            if remaining <= 0:
                finished = True
                break
        if not finished:
            return 'ambiguous_ray_limit'
        parities.append(count % 2)
    if all(parity == 1 for parity in parities):
        return 'inside'
    if all(parity == 0 for parity in parities):
        return 'outside'
    return 'ambiguous_ray_parity'


def _r6c_capsule_distance(capsule, tree_data):
    start, end, radius = capsule['start'], capsule['end'], capsule['radius']
    middle = (start + end) * 0.5
    midpoint_hit = tree_data['bvh'].find_nearest(middle)
    if midpoint_hit[0] is None:
        return None
    # Distance at the midpoint is an upper bound on segment distance. Every
    # triangle that can improve it lies within this sphere around the midpoint.
    query_radius = float(midpoint_hit[3]) + (end - start).length * 0.5 + _R6_EPS * 4
    candidates = tree_data['bvh'].find_nearest_range(middle, query_radius)
    indices = {int(row[2]) for row in candidates if row[2] is not None}
    indices.add(int(midpoint_hit[2]))
    best = (math.inf, None, None)
    for index in indices:
        a, b, c = tree_data['triangles'][index]
        candidate = _r6c_segment_triangle(start, end, a, b, c)
        if candidate[0] < best[0]:
            best = candidate
    distance = math.sqrt(max(0.0, float(best[0])))
    inside = _r6c_inside(tree_data, middle)
    clearance = (-distance - radius) if inside == 'inside' else (distance - radius)
    return {'surface_distance_m': distance, 'signed_clearance_m': clearance,
            'centerline_midpoint_inside': inside,
            'closest_centerline_point_world_m': list(best[1]),
            'closest_mesh_point_world_m': list(best[2]),
            'tested_triangle_count': len(indices)}


def _r6c_world_vertices(evaluated):
    mesh = evaluated.to_mesh()
    try:
        return [evaluated.matrix_world @ vertex.co for vertex in mesh.vertices] if mesh else []
    finally:
        evaluated.to_mesh_clear()


def _r6c_actor(root, depsgraph, scene):
    evaluated_root = root.evaluated_get(depsgraph)
    scales = evaluated_root.matrix_world.to_scale()
    if max(abs(float(value)) for value in scales) < 1e-4:
        return None
    if abs(evaluated_root.matrix_world.determinant()) < 1e-12:
        return None
    role = str(root.get('k2_role', '')).lower()
    if root.name == 'K2G1_Hero':
        points = _r6c_world_vertices(evaluated_root)
        if not points:
            return None
        low, high = _r6c_bounds(points)
        radius = float(root.get('collision_radius_m', 0.14))
        center = (low + high) * 0.5
        radius_source = 'hero collision_radius_m property in world metres'
    else:
        body = scene.objects.get(root.name + '_Body')
        head = scene.objects.get(root.name + '_Head')
        if body is None:
            body = next((obj for obj in root.children if obj.type == 'MESH' and obj.name.endswith('_Body')), None)
        if head is None:
            head = next((obj for obj in root.children if obj.type == 'MESH' and obj.name.endswith('_Head')), None)
        if body is None or head is None:
            raise ValueError('Actor body/head meshes are missing: ' + root.name)
        body_points = _r6c_world_vertices(body.evaluated_get(depsgraph))
        head_points = _r6c_world_vertices(head.evaluated_get(depsgraph))
        if not body_points or not head_points:
            return None
        low, high = _r6c_bounds(body_points + head_points)
        body_low, body_high = _r6c_bounds(body_points)
        center = (body_low + body_high) * 0.5
        radius = max(math.hypot(point.x - center.x, point.y - center.y)
                     for point in body_points + head_points)
        radius_source = 'maximum radial world-mesh extent of Body and Head about Body center'
    if radius <= 1e-5 or high.z - low.z < 1e-4:
        return None
    midpoint_z = (low.z + high.z) * 0.5
    lower_z = min(low.z + radius, midpoint_z)
    upper_z = max(high.z - radius, midpoint_z)
    return {'name': root.name, 'role': role, 'radius': radius,
            'start': Vector((center.x, center.y, lower_z)),
            'end': Vector((center.x, center.y, upper_z)),
            'bounds_min_world_m': list(low), 'bounds_max_world_m': list(high),
            'radius_source': radius_source}


def _r6c_obstacle_exclusion(evaluated):
    if evaluated.hide_render:
        return 'hidden_render'
    if abs(evaluated.matrix_world.determinant()) < 1e-12:
        return 'degenerate_scale'
    rb = evaluated.rigid_body
    if rb:
        if not any(rb.collision_collections):
            return 'all_collision_collections_disabled'
        if not rb.enabled:
            return 'rigid_body_disabled'
        if rb.type == 'ACTIVE' and not rb.kinematic:
            return 'dynamic_rigid_body'
    return None


def _r6c_aabb_lower_bound(capsule, low, high):
    start, end = capsule['start'], capsule['end']
    distance_squared = 0.0
    for axis in range(3):
        first, last = min(start[axis], end[axis]), max(start[axis], end[axis])
        distance_squared += max(low[axis] - last, 0.0, first - high[axis]) ** 2
    return math.sqrt(distance_squared) - capsule['radius']


def run_collision(scene=None, frames=None):
    """Return and write the actual sampled actor/obstacle intersections.

    hits counts penetrating actor-obstacle pairs across sampled frames, not the
    number of affected frames. A touching pair within 1e-6 m is not penetration.
    """
    scene = scene or bpy.context.scene
    if scene != bpy.context.scene:
        raise ValueError('Use the current context scene')
    expected = (_R6_ROOT / 'work/K2_006A01_greybox_g1_flail.blend').resolve()
    if Path(bpy.data.filepath).resolve() != expected or bpy.app.version[:3] != (5, 2, 4):
        raise ValueError('This audit is restricted to the authorized r6 file and Blender 5.2.4')
    cache = scene.rigidbody_world.point_cache if scene.rigidbody_world else None
    if not cache or not cache.is_baked or not cache.use_disk_cache:
        raise ValueError('An existing baked disk cache is required; this audit never bakes')
    sample_frames = list(range(1, 271)) if frames is None else list(frames)
    if not sample_frames or any(type(frame) is not int or not 1 <= frame <= 270 for frame in sample_frames):
        raise ValueError('Only integer frames 1..270 are authorized')
    if len(set(sample_frames)) != len(sample_frames):
        raise ValueError('Duplicate frames are not supported')
    sample_frames.sort()
    hero = scene.objects.get('K2G1_Hero')
    if hero is None or 'collision_radius_m' not in hero:
        raise ValueError('Required hero proxy or explicit collision_radius_m is missing')
    actors = [hero] + sorted(
        (obj for obj in scene.objects if obj.type == 'EMPTY'
         and str(obj.get('k2_role', '')).lower() in ('survivor', 'skeleton')),
        key=lambda obj: obj.name)
    obstacles = sorted(
        (obj for obj in scene.objects if obj.type == 'MESH'
         and obj.name.startswith(_R6_STATIC_PREFIXES)
         and not obj.name.startswith(_R6_DYNAMIC_PREFIXES)),
        key=lambda obj: obj.name)
    if not obstacles:
        raise ValueError('No authorized static obstacle meshes were found')
    original_frame, original_subframe = scene.frame_current, scene.frame_subframe
    fps = scene.render.fps / scene.render.fps_base
    started = datetime.datetime.now().astimezone().isoformat()
    tree_cache = {}
    exclusions = {obj.name: Counter() for obj in obstacles}
    actor_presence = {obj.name: 0 for obj in actors}
    actor_first_capsule = {}
    rows, hit_details, ambiguous_inside = [], [], []
    minimum = None
    total_exact_tests, total_triangles, total_rejections = 0, 0, 0
    try:
        for frame in sample_frames:
            scene.frame_set(frame, subframe=0.0)
            depsgraph = bpy.context.evaluated_depsgraph_get()
            capsules = []
            for root in actors:
                capsule = _r6c_actor(root, depsgraph, scene)
                if capsule is not None:
                    capsules.append(capsule)
                    actor_presence[root.name] += 1
                    if root.name not in actor_first_capsule:
                        actor_first_capsule[root.name] = {
                            key: list(value) if isinstance(value, Vector) else value
                            for key, value in capsule.items()}
            eligible = []
            for original in obstacles:
                evaluated = original.evaluated_get(depsgraph)
                reason = _r6c_obstacle_exclusion(evaluated)
                if reason:
                    exclusions[original.name][reason] += 1
                    continue
                corners = [evaluated.matrix_world @ Vector(point) for point in evaluated.bound_box]
                low, high = _r6c_bounds(corners)
                if (high - low).length < 1e-7:
                    exclusions[original.name]['degenerate_bounds'] += 1
                    continue
                eligible.append((original, evaluated, low, high))
            frame_minimum = None
            frame_hits, exact_tests, broad_rejections, triangle_tests = 0, 0, 0, 0
            for capsule in capsules:
                for original, evaluated, low, high in eligible:
                    lower_bound = _r6c_aabb_lower_bound(capsule, low, high)
                    best_clearance = frame_minimum['signed_clearance_m'] if frame_minimum else math.inf
                    if lower_bound > max(best_clearance, 0.0) + _R6_EPS:
                        broad_rejections += 1
                        continue
                    static_mesh = not original.modifiers and not original.data.shape_keys
                    signature = (original.data.as_pointer(),
                                 tuple(float(value) for row in evaluated.matrix_world for value in row))
                    cached = tree_cache.get(original.name)
                    if static_mesh and cached is not None and cached[0] == signature:
                        mesh_data = cached[1]
                    else:
                        mesh_data = _r6c_mesh(evaluated)
                        if static_mesh:
                            tree_cache[original.name] = (signature, mesh_data)
                    if mesh_data is None:
                        exclusions[original.name]['no_nondegenerate_triangles'] += 1
                        continue
                    measurement = _r6c_capsule_distance(capsule, mesh_data)
                    if measurement is None:
                        exclusions[original.name]['no_nearest_surface'] += 1
                        continue
                    exact_tests += 1
                    triangle_tests += measurement['tested_triangle_count']
                    measurement.update(frame=frame, time_s=(frame - 1) / fps,
                                       actor=capsule['name'], obstacle=original.name,
                                       capsule_radius_m=capsule['radius'],
                                       capsule_start_world_m=list(capsule['start']),
                                       capsule_end_world_m=list(capsule['end']))
                    if measurement['centerline_midpoint_inside'].startswith('ambiguous'):
                        ambiguous_inside.append({'frame': frame, 'actor': capsule['name'],
                                                 'obstacle': original.name,
                                                 'classification': measurement['centerline_midpoint_inside']})
                    if frame_minimum is None or measurement['signed_clearance_m'] < frame_minimum['signed_clearance_m']:
                        frame_minimum = measurement
                    if minimum is None or measurement['signed_clearance_m'] < minimum['signed_clearance_m']:
                        minimum = measurement
                    if measurement['signed_clearance_m'] < -_R6_EPS:
                        frame_hits += 1
                        hit_details.append(measurement)
            rows.append({
                'frame': frame, 'time_s': (frame - 1) / fps, 'hits': frame_hits,
                'minimum_clearance_m': frame_minimum['signed_clearance_m'] if frame_minimum else None,
                'actor': frame_minimum['actor'] if frame_minimum else None,
                'obstacle': frame_minimum['obstacle'] if frame_minimum else None,
                'active_actor_count': len(capsules), 'active_static_obstacle_count': len(eligible),
                'exact_pair_tests': exact_tests, 'triangle_tests': triangle_tests,
                'aabb_rejections': broad_rejections,
            })
            total_exact_tests += exact_tests
            total_triangles += triangle_tests
            total_rejections += broad_rejections
    finally:
        scene.frame_set(original_frame, subframe=original_subframe)
    all_frames = sample_frames == list(range(1, 271))
    no_measurement_frames = [row['frame'] for row in rows if row['minimum_clearance_m'] is None]
    summary = {
        'stage': 'G1_FLAIL_r6',
        'work_file': bpy.data.filepath,
        'blender_version': bpy.app.version_string,
        'started_at': started,
        'completed_at': datetime.datetime.now().astimezone().isoformat(),
        'hits': len(hit_details),
        'hits_definition': 'Count of penetrating actor-obstacle pairs over sampled frames; clearance < -1e-6 m.',
        'hit_frames_count': len({hit['frame'] for hit in hit_details}),
        'unique_hit_actor_obstacle_pairs': sorted({(hit['actor'], hit['obstacle']) for hit in hit_details}),
        'minimum_clearance_m': minimum['signed_clearance_m'] if minimum else None,
        'minimum': minimum,
        'frames_sampled': sample_frames,
        'all_270_frames_sampled': all_frames,
        'no_measurement_frames': no_measurement_frames,
        'complete': all_frames and not no_measurement_frames and not ambiguous_inside,
        'fps': fps,
        'time_formula': '(frame-1)/fps',
        'method': 'Exact finite capsule-centerline segment to evaluated world triangles, minus capsule radius. BVH and AABB only reject triangles or object pairs using distance bounds; no centerline stepping approximation.',
        'containment_method': 'For closed edge-manifold targets, three agreeing oblique ray parities at the capsule centerline midpoint identify fully contained segments.',
        'floating_point_contact_epsilon_m': _R6_EPS,
        'actor_selection': 'K2G1_Hero proxy plus EMPTY roots whose k2_role is survivor or skeleton; visual assets and armatures excluded.',
        'actor_presence_frame_counts': actor_presence,
        'first_observed_capsules': actor_first_capsule,
        'static_obstacle_names': [obj.name for obj in obstacles],
        'obstacle_excluded_sample_counts': {name: dict(counts) for name, counts in exclusions.items() if counts},
        'dynamic_debris_and_flail_included_in_static_bvh': False,
        'exact_pair_tests': total_exact_tests,
        'triangle_tests': total_triangles,
        'aabb_rejections': total_rejections,
        'ambiguous_inside_tests': ambiguous_inside,
        'hit_details': hit_details,
        'limitations': [
            'The audit measures specified vertical capsule proxies, not the detailed visible character mesh.',
            'Integer-frame checks do not prove continuous absence of inter-frame intersections.',
            'The hero radius uses its explicit collision_radius_m world-metre property; survivor/skeleton envelopes derive from evaluated Body and Head meshes.',
            'Fully enclosed capsules in nonclosed or nonmanifold target meshes cannot be classified as solid-volume containment; ordinary surface penetration is still checked.',
            'Signed negative clearance for a fully contained capsule is a collision indicator, not a globally minimal translation vector.',
            'The static audit excludes hidden or disabled targets and ACTIVE nonkinematic rigid bodies; it does not certify dynamic debris-ground or debris-wall Bullet contacts.',
        ],
    }
    qa = _R6_ROOT / 'qa'
    qa.mkdir(exist_ok=True)
    csv_path = qa / 'K2_006A01_g1_flail_collision_frames.csv'
    with csv_path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary['frames_csv'] = str(csv_path)
    (qa / 'K2_006A01_g1_flail_collision_summary.json').write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    return summary
