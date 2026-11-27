"""Measure the evaluated r12 meshes and the imported rigid-body release channels."""
import sys
from pathlib import Path
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector

W=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(W/'scripts'))
from prepare_r12 import load,write
QA=W/'qa'
walls=['WALL_BREACH_3M_INST_000','WALL_BREACH_DEBRIS_INST_000','BREACH_FRAME_INST_000']
furniture={'DESK_WORK.002':23,'DESK_WORK.001':32,'CHAIR_OFFICE.003':47,'DESK_EXEC.001':67,'CHAIR_OFFICE.004':238}

def geometry(ev):
    mesh=ev.to_mesh()
    try:
        v=[ev.matrix_world@p.co for p in mesh.vertices]
        mesh.calc_loop_triangles()
        tri=[tuple(t.vertices) for t in mesh.loop_triangles]
        return BVHTree.FromPolygons(v,tri,all_triangles=True,epsilon=0.0),v
    finally:
        ev.to_mesh_clear()

def main():
    assert Path(bpy.data.filepath)==W/'work/K2_006A01_greybox_g1_flail.blend'
    assert load(QA/'runner_matrix_validation.json')['result']=='PASS'
    s=bpy.context.scene
    rig=s.objects['GP_HeroRig']
    heroes=[o for o in s.objects if o.type=='MESH' and not o.hide_render and any(m.type=='ARMATURE' and m.object==rig for m in o.modifiers)]
    assert heroes
    ball=s.objects['R2_FlailBall']
    parts={n:[o for o in s.objects if o.get('source_target')==n or o.get('r6_source')==n] for n in [*walls,*furniture]}
    assert all(parts.values())
    rows=[]; hero_rows=[]; furniture_rows=[]
    for f in range(1,271):
        s.frame_set(f)
        dg=bpy.context.evaluated_depsgraph_get()
        bev=ball.evaluated_get(dg)
        bt,bv=geometry(bev)
        center=bev.matrix_world.translation
        hero_geoms={}
        for n in walls:
            ev=s.objects[n].evaluated_get(dg)
            intact=not ev.hide_render
            sh=parts[n]
            row=dict(frame=f,seconds=(f-1)/30,wall=n,wall_visible=intact,shard_count=len(sh),shards_visible=sum(not o.evaluated_get(dg).hide_render for o in sh))
            if intact:
                wt,wv=geometry(ev)
                pt,norm,_,_=wt.find_nearest(center)
                if (center-pt).dot(norm)<0:
                    norm=-norm
                witness=min(bv,key=lambda p:(p-pt).dot(norm))
                gap=(witness-pt).dot(norm)
                row.update(ball_triangle_wall_triangle_overlap_count=len(bt.overlap(wt)),signed_supporting_plane_clearance_m=gap,
                    support_projection_distance_to_wall_mesh_m=wt.find_nearest(witness-gap*norm)[3],ball_support_vertex=list(witness),
                    nearest_wall_point=list(pt),normal=list(norm),ball_center=list(center),
                    ball_y_max_m=max(p.y for p in bv),wall_y_min_m=min(p.y for p in wv))
                for h in heroes:
                    he=h.evaluated_get(dg)
                    # The object bounding box encloses the evaluated vertices.
                    corners=[he.matrix_world@Vector(p) for p in he.bound_box]
                    sep=any(max(v[k] for v in corners)<min(v[k] for v in wv) or min(v[k] for v in corners)>max(v[k] for v in wv) for k in range(3))
                    pairs=0
                    if not sep:
                        if h.name not in hero_geoms:
                            hero_geoms[h.name]=geometry(he)[0]
                        pairs=len(hero_geoms[h.name].overlap(wt))
                    hero_rows.append(dict(frame=f,actor=h.name,wall=n,aabb_disjoint=sep,overlap_triangle_pairs=pairs))
            rows.append(row)
        for n,target in furniture.items():
            if f not in (target-1,target,target+1):
                continue
            ev=s.objects[n].evaluated_get(dg)
            mt,_=geometry(ev)
            furniture_rows.append(dict(frame=f,object=n,intact_visible=not ev.hide_render,fragment_count=len(parts[n]),visible_fragments=sum(not o.evaluated_get(dg).hide_render for o in parts[n]),triangle_overlap_pairs=len(bt.overlap(mt))))
    s.frame_set(1)
    write(QA/'wall_contact_frames.json',rows)
    hits=[r for r in rows if r.get('ball_triangle_wall_triangle_overlap_count',0)>0]
    transitions=[r for r in rows if r['wall']==walls[0] and not r['wall_visible'] and r['shards_visible']==r['shard_count']]
    pivot=[r for r in rows if r['wall']==walls[0] and r['frame'] in (104,105,106)]
    trigger=transitions[0]['frame'] if transitions else None
    contact=min((r['frame'] for r in hits),default=None)
    ok=contact==105 and trigger==106 and all(r['wall_visible'] and r['shards_visible']==0 for r in rows if r['frame']<=105)
    wall=dict(stage='G1_FLAIL_r12',result='PASS' if ok else 'FAIL',contact_then_break_verified=ok,contact_frame=contact,
        contact_seconds=(contact-1)/30 if contact else None,trigger_frame=trigger,trigger_seconds=(trigger-1)/30 if trigger else None,
        wall_names=walls,first_contact=hits[0] if hits else None,visible_mesh_contact_frames=sorted({r['frame'] for r in hits}),
        pivot=pivot,scope='all F1..270; actual triangles at epsilon 0 while intact visible; release measured by visibility of original and full shard assembly',rows_file=str(QA/'wall_contact_frames.json'))
    write(QA/'wall_impact.json',wall)
    overlap_frames=sorted({r['frame'] for r in hero_rows if r['overlap_triangle_pairs']})
    write(QA/'hero_wall_mesh_overlap.json',dict(stage='G1_FLAIL_r12',frames_scanned=270,actor_meshes=[h.name for h in heroes],intact_wall_frames=len({r['frame'] for r in hero_rows}),overlap_frames=overlap_frames,overlap_frame_count=len(overlap_frames),rows=hero_rows))
    obj=s.objects['K2G1_Skeleton_06']
    before=next(r for r in load(QA/'pre_keyframe_matrices/objects.json')['actor_roots'] if r['name']==obj.name)['location']
    now=list(obj.location)
    write(QA/'skeleton06_offset.json',dict(object=obj.name,x_before=before[0],x_after=now[0],y_before=before[1],y_after=now[1],z_before=before[2],z_after=now[2],unchanged=before==now,offset_applied_m=[a-b for a,b in zip(now,before)]))
    write(QA/'furniture_contact_samples.json',dict(method='r12 evaluated actual triangles, intended contact and adjacent frames; visibility and exact BVH surface intersection; visual review pending',rows=furniture_rows))
    print('wall',wall['result'],'first visible contact',contact,'release',trigger,'hero mesh overlap frames',overlap_frames)
    print([(r['frame'],r.get('signed_supporting_plane_clearance_m'),r.get('ball_triangle_wall_triangle_overlap_count')) for r in pivot])
    print('furniture contact samples',[(r['object'],r['frame'],r['triangle_overlap_pairs']) for r in furniture_rows if r['frame']==furniture[r['object']]])

main()
