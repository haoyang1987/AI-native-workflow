"""Read-only pre-edit measurements, including intact chair geometry after it is hidden."""
import ast
import csv
import math
import os
import runpy
import sys
from pathlib import Path

import bpy
import numpy as np
from bpy_extras.anim_utils import action_get_channelbag_for_slot
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from prepare_r16 import BLEND, PRE, Q, R15, STAGE, W, load, sha, write

CHAIR = "CHAIR_OFFICE.004"
MAIN = "WALL_BREACH_3M_INST_000"
WALLS = [MAIN, "WALL_BREACH_DEBRIS_INST_000", "BREACH_FRAME_INST_000"]
FOUR = {"DESK_WORK.002":23, "DESK_WORK.001":32, "CHAIR_OFFICE.003":47, "DESK_EXEC.001":67}
FURN = [*FOUR, CHAIR]
CAP = 3.814697265625e-06


def geometry(obj):
    mesh = obj.to_mesh()
    try:
        vertices = [obj.matrix_world @ p.co for p in mesh.vertices]
        mesh.calc_loop_triangles()
        triangles = [tuple(t.vertices) for t in mesh.loop_triangles]
        return BVHTree.FromPolygons(vertices, triangles, all_triangles=True, epsilon=0.0), vertices
    finally:
        obj.to_mesh_clear()


def bounds(verts):
    return [[op(p[k] for p in verts) for k in range(3)] for op in (min, max)]


def wall_fit(scene, pieces):
    prior = load(R15 / "qa/wall_fragment_fit.json")
    detail, rays = {}, []
    for frame in (105, 106):
        scene.frame_set(frame)
        dg = bpy.context.evaluated_depsgraph_get()
        groups, visible = {}, {}
        for name in WALLS:
            e = scene.objects[name].evaluated_get(dg)
            tree, vertices = geometry(e)
            if not e.hide_render:
                visible[name] = tree
            group = dict(original_visible=not e.hide_render, original_bounds=bounds(vertices), shards=[])
            for obj in pieces[name]:
                e = obj.evaluated_get(dg)
                tree, verts = geometry(e)
                if not e.hide_render:
                    visible[obj.name] = tree
                group["shards"].append(dict(name=obj.name, visible=not e.hide_render, bounds=bounds(verts), matrix_world=[list(row) for row in e.matrix_world]))
            group["visible_shards"] = sum(s["visible"] for s in group["shards"])
            group["shard_count"] = len(group["shards"])
            group["combined_shard_bounds"] = [[op(s["bounds"][i][k] for s in group["shards"]) for k in range(3)] for i,op in enumerate((min,max))]
            groups[name] = group
        detail[str(frame)] = groups
        rest = detail["105"][MAIN]
        for part in rest["shards"]:
            b = part["bounds"]
            x,z = ((b[0][k]+b[1][k])/2 for k in (0,2))
            origin = Vector((x, rest["original_bounds"][0][1]-1, z))
            hits = [(p.y,n) for n,t in visible.items() if (p:=t.ray_cast(origin,Vector((0,1,0)))[0]) is not None]
            nearest = None
            if hits:
                y,n = min(hits)
                nearest = dict(y_m=y,object=n)
            rays.append(dict(frame=frame,source_shard=part["name"],x_m=x,z_m=z,nearest_visible=nearest))
    rest = detail["105"][MAIN]
    front, rear = (p[1] for p in rest["original_bounds"])
    sfront, srear = (p[1] for p in rest["combined_shard_bounds"])
    assert (front,rear,sfront,srear) == (6.78974723815918,7.5,6.79574728012085,7.49399995803833)
    assert len(rest["shards"]) == 30 and all((s["bounds"][0][1],s["bounds"][1][1])==(sfront,srear) for s in rest["shards"])
    assert detail == prior["frames"] and rays == prior["paired_surface_samples"] and all(r["nearest_visible"] for r in rays)
    write(Q/"wall_fragment_fit.json",dict(stage=STAGE, result="PASS", frames=detail, paired_surface_samples=rays,
        front_y_m=front,rear_y_m=rear,main_shards_rest_front_y_m=sfront,main_shards_rest_rear_y_m=srear,
        seam_at_105_mm=(sfront-front)*1000,matched_rays=30,all_static_and_transition_checks_pass=True,
        match_locked_r15_record_sha256=sha(R15/"qa/wall_fragment_fit.json")))


def matrix_report(scene, names, post):
    sampling = load(PRE/"sampling.json")
    scope = load(Q/"matrix_scope_r16.json")
    for prefix in ("authorized","unauthorized"):
        assert [names[i] for i in scope[prefix+"_object_indices"]] == scope[prefix+"_object_names"]
    assert set(scope["authorized_object_indices"]).isdisjoint(scope["unauthorized_object_indices"])
    assert sorted(scope["authorized_object_indices"]+scope["unauthorized_object_indices"])==list(range(171))
    base = np.load(PRE/"world_matrices.npy",allow_pickle=False)
    assert post.shape == base.shape == (270,171,4,4) and np.isfinite(post).all()
    with (Q/"post_keyframe_matrices.npy").open("xb") as output:
        np.save(output,post,allow_pickle=False)
    checker = W/"_runner/check_matrix_r16.py"
    old = sys.argv
    sys.argv = [str(checker),str(W)]
    try:
        runpy.run_path(str(checker),run_name="__main__")
    except SystemExit as err:
        if err.code:
            raise RuntimeError("Frozen matrix gate failed") from err
    finally:
        sys.argv = old
    result = load(Q/"runner_matrix_validation.json")
    assert np.max(np.abs(post-base)) <= CAP and result["maximum_permitted_float32_roundoff"]==CAP
    assert not list(scene.rigidbody_world.collection.all_objects)
    for n in names:
        obj=scene.objects[n]
        assert obj.rigid_body is None
        ad=obj.animation_data
        curves=action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves
        tracks=[c for c in curves if c.data_path in {"location","rotation_quaternion"}]
        assert len(tracks)==7 and all([p.co.x for p in c.keyframe_points]==list(range(1,271)) for c in tracks)
    assert sampling["cache_before"]["is_baked"] and sampling["cache_before"]["use_disk_cache"]
    write(Q/"keyframe_bake.json",dict(**result,stage=STAGE,object_count=171,frame_start=1,frame_end=270,
        reviewed_blend_sha256=sha(BLEND),generated_from_existing_cache=True,resimulated=False,hand_keyed=False,
        all_objects_removed_from_simulation=True,all_frames_keyed=True,pre_reused_input=True,newly_baked_this_session=False,
        post_kind="fresh evaluation of pristine r16 working file",all_171_within_cap_before_edits=True))


def capsules(scene):
    src=W/"ref/collision_validator/r6_collision.py"
    assert sha(src)=="3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902"
    code=src.read_text(encoding="utf-8-sig")
    def replace_once(a,b):
        nonlocal code
        assert code.count(a)==1
        code=code.replace(a,b)
    replace_once("_R6_ROOT = Path(r'C:\\Users\\Administrator\\k2_replica\\K2_006A01_greybox_g1_flail_r6')","_R6_ROOT = Path("+repr(str(W))+")")
    # The converted file has no live rigid bodies. Only the entry precondition is adapted.
    replace_once("if not cache or not cache.is_baked or not cache.use_disk_cache:", "if not verified_converted_scene():")
    original=ast.parse(src.read_bytes())
    derived=ast.parse(code)
    for a,b in zip(original.body,derived.body,strict=True):
        if isinstance(a,ast.Assign) and ast.unparse(a.targets[0])=="_R6_ROOT":
            continue
        if isinstance(a,ast.FunctionDef) and a.name=="run_collision":
            for x,y in zip(a.body,b.body,strict=True):
                if isinstance(x,ast.If) and ast.unparse(x.test)=="not cache or not cache.is_baked or (not cache.use_disk_cache)":
                    assert ast.unparse(y.test)=="not verified_converted_scene()"
                    continue
                assert ast.dump(x)==ast.dump(y)
        else:
            assert ast.dump(a)==ast.dump(b)
    ns={"verified_converted_scene":lambda:load(Q/"keyframe_bake.json")["all_objects_removed_from_simulation"] and not list(scene.rigidbody_world.collection.all_objects)}
    exec(compile(code,str(src),"exec"),ns)
    states=load(PRE/"obstacle_states.json")["frames"]
    original_exclusion=ns["_r6c_obstacle_exclusion"]
    count=0
    def exclusion(obj):
        nonlocal count
        reason=original_exclusion(obj)
        assert reason==states[scene.frame_current-1]["obstacles"][obj.name]["exclusion"]
        count+=1
        return reason
    ns["_r6c_obstacle_exclusion"]=exclusion
    assert scene.objects["K2G1_Hero"]["collision_radius_m"]==0.14
    report=ns["run_collision"]()
    csvfile=Q/"K2_006A01_g1_flail_collision_frames.csv"
    with csvfile.open(encoding="utf-8",newline="") as f:
        rows=list(csv.DictReader(f))
    assert [int(r["frame"]) for r in rows]==list(range(1,271))
    assert len(report["actor_presence_frame_counts"])==11 and all(n==270 for n in report["actor_presence_frame_counts"].values())
    assert all(int(r["hits"])==0 and int(r["active_actor_count"])==11 and math.isfinite(float(r["minimum_clearance_m"])) for r in rows)
    assert report["complete"] and report["hits"]==0 and count==sum(len(s["obstacles"]) for s in states)
    report.update(stage=STAGE,source_script_sha256=sha(src),old_results_reused=False,obstacle_eligibility_comparisons=count,
        revalidation_completed=True,adaptation="Workspace path and verified converted-scene entry guard only. Measurement loop, actor definitions and exclusion results unchanged.")
    path=Q/"K2_006A01_g1_flail_collision_summary.json"
    path.replace(Q/"collision_r6_raw_output.json")
    write(path,report)


def main():
    ready=load(W/"_mcp/state/host_ready.json")
    assert os.getpid()==ready["pid"]==load(Q/"host_owned_before_edit.json")["ProcessId"]
    assert Path(bpy.data.filepath)==Path(ready["blend"])==BLEND and bpy.app.version[:3]==(5,2,4) and bpy.app.background
    assert sha(BLEND)==load(Q/"work_copy_verification.json")["pristine_copy_sha256"]
    scene=bpy.context.scene
    for lib in bpy.data.libraries:
        path=Path(bpy.path.abspath(lib.filepath,library=lib.parent)).resolve()
        assert W in path.parents and path.is_file() and not lib.is_missing, path
    pieces={n:sorted((o for o in scene.objects if n in (o.get("r6_source"),o.get("source_target"))), key=lambda o:o.name) for n in [*FURN,*WALLS]}
    parts=[o for n in FURN for o in pieces[n]]
    assert len(parts)==54 and len(pieces[CHAIR])==12
    names=load(PRE/"sampling.json")["names"]
    objs=[scene.objects[n] for n in names]
    post=np.empty((270,171,4,4),dtype=np.float64)
    hero_rig=scene.objects["GP_HeroRig"]
    heroes=[o for o in scene.objects if o.type=="MESH" and not o.hide_render and any(m.type=="ARMATURE" and m.object==hero_rig for m in o.modifiers)]
    assert heroes
    chair_rows, wall_rows, hero_hits, final, hero_pairs, hero_tests=[],[],[],[],0,0
    furniture_rows={n:[] for n in FURN}
    camera_types,flail_hidden=set(),[]
    handle=scene.objects["R2_FlailHandle"]
    ball=scene.objects["R2_FlailBall"]
    chain=[handle,*[scene.objects["R2_FlailLink_%02d"%i] for i in range(12)],ball]
    original, sub=scene.frame_current,scene.frame_subframe
    try:
        wall_fit(scene,pieces)
        for f in range(1,271):
            scene.frame_set(f)
            dg=bpy.context.evaluated_depsgraph_get()
            for i,o in enumerate(objs):
                post[f-1,i]=np.asarray(o.evaluated_get(dg).matrix_world,dtype=np.float64)
            b=ball.evaluated_get(dg)
            bt,bv=geometry(b)
            center=b.matrix_world.translation.copy()
            camera_types.add(scene.camera.data.type)
            if any(o.evaluated_get(dg).hide_render for o in chain):
                flail_hidden.append(f)
            ht={}
            for n in WALLS:
                e=scene.objects[n].evaluated_get(dg)
                r=dict(frame=f,wall=n,intact_visible=not e.hide_render,visible_shards=sum(not o.evaluated_get(dg).hide_render for o in pieces[n]),total_shards=len(pieces[n]))
                if not e.hide_render:
                    wt,wv=geometry(e)
                    pt,norm,_,_=wt.find_nearest(center)
                    if (center-pt).dot(norm)<0:
                        norm=-norm
                    r.update(triangle_pairs=len(bt.overlap(wt)),gap_m=min((v-pt).dot(norm) for v in bv))
                    wb=bounds(wv)
                    for h in heroes:
                        he=h.evaluated_get(dg)
                        hb=bounds([he.matrix_world@Vector(v) for v in he.bound_box])
                        hero_tests+=1
                        if any(hb[1][k]<wb[0][k] or wb[1][k]<hb[0][k] for k in range(3)):
                            continue
                        if h.name not in ht:
                            ht[h.name]=geometry(he)[0]
                        pairs=len(ht[h.name].overlap(wt))
                        hero_pairs+=pairs
                        if pairs:
                            hero_hits.append(dict(frame=f,actor=h.name,wall=n,pairs=pairs))
                wall_rows.append(r)
            for n in FURN:
                e=scene.objects[n].evaluated_get(dg)
                on=not e.hide_render
                r=dict(frame=f,intact_visible=on,visible_shards=sum(not o.evaluated_get(dg).hide_render for o in pieces[n]))
                if on or n==CHAIR:
                    tree,verts=geometry(e)
                    point,_,_,d=tree.find_nearest(center)
                    r["gap_m"]=d-.52
                    if n==CHAIR:
                        if f==1:
                            fixed=tree
                            reference_verts=tuple(tuple(p) for p in verts)
                        witness=dict(**r,original_gap_m=fixed.find_nearest(center)[3]-.52,
                            triangle_pairs=len(bt.overlap(tree)),intact_F1_triangle_pairs=len(bt.overlap(fixed)),
                            original_same_as_F1=reference_verts==tuple(tuple(p) for p in verts),
                            center=list(center),closest_original_point=list(point))
                        chair_rows.append(witness)
                furniture_rows[n].append(r)
            if f==269:
                prev={o.name:o.evaluated_get(dg).matrix_world.translation.copy() for o in parts}
            if f==270:
                floors={o.name:bounds(geometry(o.evaluated_get(dg))[1]) for o in scene.objects if o.name=="GP_PhysicsFloor" or o.name.startswith("INDOOR_FLOOR_SLAB_")}
                for o in parts:
                    e=o.evaluated_get(dg)
                    if e.hide_render:
                        continue
                    box=bounds(geometry(e)[1])
                    under=[n for n,fb in floors.items() if all(box[1][k]>=fb[0][k] and box[0][k]<=fb[1][k] for k in (0,1))]
                    v=(e.matrix_world.translation-prev[o.name])*30
                    final.append(dict(name=o.name,source=o["r6_source"],bounds=box,center=list(e.matrix_world.translation),
                        bottom_z_m=box[0][2],velocity_m_s=list(v),speed_m_s=v.length,overlapping_floors=under,
                        wholly_below_all_floors=box[1][2]<min(b[0][2] for b in floors.values()),
                        above_all_tops=box[0][2]>max(b[1][2] for b in floors.values()),
                        bottom_below_all_floors=box[0][2]<min(b[0][2] for b in floors.values())))
        matrix_report(scene,names,post)
        capsules(scene)
        write(Q/"wall_contact_frames.json",wall_rows)
        pivot=[r for r in wall_rows if r["wall"]==MAIN and r["frame"] in (104,105,106)]
        hits=[r["frame"] for r in wall_rows if r.get("triangle_pairs",0)>0]
        visible_ok=all(r["intact_visible"]==(r["frame"]<=105) and r["visible_shards"]==(0 if r["frame"]<=105 else r["total_shards"]) for r in wall_rows)
        wall_ok=bool(hits) and min(hits)==105 and visible_ok and pivot[0]["gap_m"]>0 and pivot[1]["triangle_pairs"]>0
        write(Q/"wall_impact.json",dict(stage=STAGE,result="PASS" if wall_ok else "FAIL",contact_then_break_verified=wall_ok,contact_frame=min(hits,default=None),
            trigger_frame=next((r["frame"] for r in wall_rows if r["wall"]==MAIN and not r["intact_visible"] and r["visible_shards"]==30),None),
            pivot=pivot,frames=270,wall_names=WALLS))
        write(Q/"hero_wall_mesh_overlap.json",dict(stage=STAGE,actor_meshes=[h.name for h in heroes],actor_wall_frame_tests=hero_tests,
            triangle_overlap_pairs=hero_pairs,overlap_frame_count=len({r["frame"] for r in hero_hits}),hits=hero_hits))
        sk=list(scene.objects["K2G1_Skeleton_06"].location)
        reference=next(o["location"] for o in load(PRE/"objects.json")["actor_roots"] if o["name"]=="K2G1_Skeleton_06")
        write(Q/"skeleton06_offset.json",dict(object="K2G1_Skeleton_06",current_xyz=sk,pre_xyz=reference,unchanged=sk==reference))
        texture=[m.name for m in [*bpy.data.materials,*bpy.data.node_groups] if any(n.type=="TEX_IMAGE" for n in (m.node_tree.nodes if getattr(m,"node_tree",None) else getattr(m,"nodes",[])))]
        write(Q/"flail_setup.json",dict(stage=STAGE,hand_attachment=handle.parent_type=="BONE",grip_parent=handle.parent.name+"/"+handle.parent_bone,
            camera_types=sorted(camera_types),hidden_part_frames=flail_hidden,chain_part_names=[o.name for o in chain],image_texture_nodes_in=texture,
            shot_length_changed=(scene.frame_start,scene.frame_end,scene.render.fps,scene.render.fps_base)!=(1,270,30,1.0),motion_visual_review_completed=False))
        assert all(r["original_same_as_F1"] and r["original_gap_m"]==r["gap_m"] for r in chair_rows)
        close=min(chair_rows,key=lambda r:r["gap_m"])
        contacts=[r["frame"] for r in chair_rows if r["original_gap_m"]<=0 or r["intact_F1_triangle_pairs"]>0]
        sequence={}
        for n,rs in furniture_rows.items():
            sequence[n]=dict(first_visible_contact=next((r["frame"] for r in rs if r["intact_visible"] and r["gap_m"]<=0),None),
                release_frame=next((r["frame"] for r in rs if not r["intact_visible"] and r["visible_shards"]==len(pieces[n])),None),shards=len(pieces[n]))
            if n in FOUR:
                t=FOUR[n]
                sequence[n]["expected_sequence_verified"]=sequence[n]["first_visible_contact"]==t and all(r["intact_visible"]==(r["frame"]<=t) and r["visible_shards"]==(0 if r["frame"]<=t else len(pieces[n])) for r in rs)
        write(Q/"chair_release_r16.json",dict(stage=STAGE,object=CHAIR,working_blend_sha256=sha(BLEND),
            contact_definition="R7 F1 intact furniture BVH nearest surface distance to evaluated ball center minus 0.52 m <= 0. Supplementary exact epsilon-zero triangle intersection at every integer frame.",
            definition_source_sha256=sha(W/"ref/contact_validator/r7_contact.py"),frames_checked=270,prior_release_frame=sequence[CHAIR]["release_frame"],
            current_saved_release_frame=sequence[CHAIR]["release_frame"],approved_timing_edit_applied=False,changed_objects=[],changed_channels=[],
            measured_contact_frame=min(contacts,default=None),eligible_release_frame=min(contacts)+1 if contacts else None,closest=close,
            closest_after_238=min(chair_rows[238:],key=lambda r:r["gap_m"]),frames_with_triangle_overlap=sum(r["triangle_pairs"]>0 for r in chair_rows),
            contact_frames=contacts,all_intact_meshes_match_F1=True,samples=chair_rows))
        outside=[r["name"] for r in final if not r["overlapping_floors"]]
        below=[r["name"] for r in final if r["bottom_below_all_floors"]]
        write(Q/"furniture_landing_r16.json",dict(stage=STAGE,frame=270,working_blend_sha256=sha(BLEND),geometry_state="pristine, before editing",
            no_edit_reason="no integer-frame contact" if not contacts else "initial measurement",trajectories_edited=False,changed_objects=[],changed_channels=[],
            floors=floors,visible=len(final),outside_all_floors=outside,bottom_below_all_floors=below,fragments=final,
            after_edit=None,all_fragments_landed_verified=False))
        write(Q/"furniture_break.json",dict(stage=STAGE,objects=sequence,frames_measured=270,full_release_sequences=furniture_rows,visible_fragments_at_F270=len(final),
            all_fragments_landed_verified=False,visual_verification_completed=False,outside_all_floors=outside))
        print("R16_PROBE_COMPLETE", "closest",close["frame"],close["gap_m"],"contact",contacts,"outside",outside)
    finally:
        scene.frame_set(original,subframe=sub)


if __name__=="__main__":
    main()
