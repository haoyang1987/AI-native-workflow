import bpy
import json
import csv
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree

W = Path(r'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r9')
SESSION = '01a1e482-a9be-7673-9cde-66997152ab18'
s = bpy.context.scene
assert Path(bpy.data.filepath) == W / 'work/K2_006A01_greybox_g1_flail.blend'
assert bpy.app.version == (5, 2, 4)
assert s.rigidbody_world.point_cache.is_baked
assert abs(bpy.data.objects['K2G1_Skeleton_06'].location.x - 20.393) < 1e-6

def mesh_world(obj, dg):
    ev = obj.evaluated_get(dg)
    me = ev.to_mesh()
    me.calc_loop_triangles()
    verts = [ev.matrix_world @ v.co for v in me.vertices]
    triangles = [tuple(t.vertices) for t in me.loop_triangles]
    ev.to_mesh_clear()
    return verts, triangles, BVHTree.FromPolygons(verts, triangles, all_triangles=True, epsilon=0.0)

def inside_convex(point, verts, triangles):
    # The authorized wall is a closed box. Use its oriented triangle planes.
    center = sum(verts, Vector()) / len(verts)
    for tri in triangles:
        a, b, c = [verts[i] for i in tri]
        normal = (b-a).cross(c-a)
        if normal.length_squared < 1e-20:
            continue
        normal.normalize()
        if normal.dot(center-a) > 0:
            normal = -normal
        if normal.dot(point-a) >= -1e-9:
            return False
    return True

wall_names = ['WALL_BREACH_3M_INST_000', 'WALL_BREACH_DEBRIS_INST_000', 'BREACH_FRAME_INST_000']
wall = bpy.data.objects[wall_names[0]]
hero = bpy.data.objects['K2G1_ASSET_hero_对象001']
ball = bpy.data.objects['R2_FlailBall']
rows = []
wall_samples = []
hero_hits = []
skel_mesh_hits = []
first_release = None
first_contact = None
s.frame_set(1)
dg = bpy.context.evaluated_depsgraph_get()
wall_geometry = {n: mesh_world(bpy.data.objects[n], dg) for n in wall_names}
front_y = min(v.y for v in wall_geometry[wall_names[0]][0])
proxy = [o for o in bpy.data.objects if o.get('source_target') in wall_names and o.rigid_body]
proxy_front = min((o.matrix_world @ v.co).y for o in proxy for v in o.data.vertices)
desk = bpy.data.objects['DESK_WORK.002']
desk_geometry = mesh_world(desk, dg)
skel_children = [bpy.data.objects['K2G1_Skeleton_06_Body'], bpy.data.objects['K2G1_Skeleton_06_Head']]

for f in range(1, 271):
    s.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    intact = not wall.hide_render
    released = any(not o.rigid_body.kinematic for o in proxy)
    if released and first_release is None:
        first_release = f
    bv, bt, bb = mesh_world(ball, dg)
    per_wall_pairs = {n: len(bb.overlap(wall_geometry[n][2])) if intact else 0 for n in wall_names}
    overlap_count = sum(per_wall_pairs.values())
    gap = front_y - max(v.y for v in bv)
    if overlap_count and first_contact is None:
        first_contact = f
    if f <= 110:
        wall_samples.append({'frame': f, 'seconds': (f-1)/30, 'wall_intact': intact,
                             'proxy_released': released, 'triangle_pairs': overlap_count,
                             'triangle_pairs_by_object': per_wall_pairs,
                             'visible_ball_front_support_clearance_m': gap})
    hero_overlap = 0
    hero_contained_vertices = 0
    if intact:
        hv, ht, hb = mesh_world(hero, dg)
        wv, wt, wb = wall_geometry[wall_names[0]]
        hero_overlap = len(hb.overlap(wb))
        hero_contained_vertices = sum(inside_convex(v, wv, wt) for v in hv)
        if hero_overlap or hero_contained_vertices:
            hero_hits.append({'frame':f,'triangle_pairs':hero_overlap,'contained_vertices':hero_contained_vertices})
    skeleton_pairs = 0
    if not desk.hide_render:
        for child in skel_children:
            sv, st, sb = mesh_world(child, dg)
            skeleton_pairs += len(sb.overlap(desk_geometry[2]))
        if skeleton_pairs:
            skel_mesh_hits.append({'frame':f,'triangle_pairs':skeleton_pairs})
    rows.append({'frame': f, 'seconds': (f-1)/30, 'capsule_hits': '',
                 'capsule_revalidation_state': 'blocked_original_capsule_definition_missing',
                 'hero_wall_intact': intact, 'hero_wall_triangle_pairs': hero_overlap,
                 'hero_vertices_inside_wall': hero_contained_vertices,
                 'skeleton06_desk002_triangle_pairs_supplemental': skeleton_pairs})

wall_result = {'session':SESSION,'stage':'G1_FLAIL_r9','revalidated_after_rebake_and_reopen':True,
               'contact_frame':first_contact,'contact_seconds':(first_contact-1)/30 if first_contact else None,
               'trigger_frame':first_release,'trigger_seconds':(first_release-1)/30 if first_release else None,
               'actual_contact_before_release':first_contact is not None and first_release==first_contact+1,
               'visible_wall_front_y_m':front_y,'hidden_proxy_front_y_m':proxy_front,
               'clearance_source_conclusion':'可见墙面与隐藏刚体碎片前表面存在几何偏移；同时记录可见铁球三角面相交及支撑点净空，未使用代理净空替代可见接触。',
               'fixed_time_auto_break_restored':False,'animation_modified':False,
               'source_trigger_rule':wall.get('r8_trigger_rule'), 'samples':wall_samples}
(W/'qa/wall_impact.json').write_text(json.dumps(wall_result,ensure_ascii=False,indent=2),encoding='utf-8')
hero_result = {'session':SESSION,'actor':hero.name,'obstacle':wall.name,'frames_scanned':270,
               'intact_wall_frames_checked':sum(r['hero_wall_intact'] for r in rows),
               'overlap_frames':len(hero_hits),'hits':hero_hits,
               'method':'evaluated world mesh BVH triangle overlap plus hero vertex containment against the closed convex wall',
               'revalidation_completed':True}
(W/'qa/hero_wall_mesh_overlap.json').write_text(json.dumps(hero_result,ensure_ascii=False,indent=2),encoding='utf-8')
summary = {'session':SESSION,'stage':'G1_FLAIL_r9','frames_scanned':270,'hits':None,
           'revalidation_completed':False,'result':'ASK','hero_radius_m':0.14,'threshold_m':-1e-6,
           'blocker':'当前工作工程仅有 K2G1_Hero.collision_radius_m=0.14；无原胶囊轴端点及骷髅/幸存者半径定义，不能以新推导的代理替代冻结检测口径。',
           'original_definition_search':{'embedded_text_blocks':len(bpy.data.texts),
                'capsule_radius_properties':[(o.name,k,str(v)) for o in bpy.data.objects for k,v in o.items() if any(t in k.lower() for t in ['capsule','radius','proxy','height'])]},
           'full_frame_geometry_scan_completed':True,'supplemental_skeleton06_desk002_mesh_overlap_frames':len(skel_mesh_hits),
           'supplemental_mesh_hits':skel_mesh_hits,'mesh_check_is_not_capsule_gate':True,
           'new_proxy_created':False,'threshold_changed':False,'proxy_shrunk':False,'exemptions_added':False,
           'required_obstacle_rules':{'released_furniture_exits_static_solids':True,'dynamic_debris_excluded':True,'flail_excluded':True},
           'minimum_capsule_clearance_m':None}
(W/'qa/K2_006A01_g1_flail_collision_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
with (W/'qa/K2_006A01_g1_flail_collision_frames.csv').open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
s.frame_set(1)
print(json.dumps({'wall_contact':first_contact,'wall_release':first_release,
                  'contact_before_release':wall_result['actual_contact_before_release'],
                  'wall_F104_F106':[x for x in wall_samples if 104<=x['frame']<=106],
                  'hero_wall':hero_result,'capsule_hits':None,'capsule_revalidation_completed':False,
                  'supplemental_mesh_overlap_frames':len(skel_mesh_hits)},ensure_ascii=False))
