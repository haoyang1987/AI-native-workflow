"""Convert the locked existing-cache measurements once in the verified r12 host."""
import collections
import datetime
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import bpy
import numpy as np
from bpy_extras.anim_utils import action_get_channelbag_for_slot

W = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(W / 'scripts'))
from prepare_r12 import sha, write, load, checked_copy

QA = W / 'qa'
PRE = QA / 'pre_keyframe_matrices'
POST = QA / 'post_keyframe_matrices.npy'
BLEND = W / 'work/K2_006A01_greybox_g1_flail.blend'
LIMIT = 3.814697265625e-06
LOCROT = {'location','rotation_quaternion','rotation_axis_angle','rotation_euler'}

def curves(obj):
    a = obj.animation_data
    if a and a.action:
        return action_get_channelbag_for_slot(a.action, a.action_slot).fcurves
    return []

def non_locrot(obj):
    return [(c.data_path,c.array_index,[(tuple(k.co), k.interpolation, tuple(k.handle_left), tuple(k.handle_right)) for k in c.keyframe_points]) for c in curves(obj) if c.data_path not in LOCROT]

def quaternions(matrices):
    # Closest proper rotation to each unparented cached unit-scale basis.
    # Use the symmetric quaternion matrix in float64 to avoid Euler singularities.
    m=matrices[:,:3,:3]
    k=np.zeros((len(m),4,4))
    k[:,0,0]=m.trace(axis1=1,axis2=2)
    k[:,1,0]=m[:,2,1]-m[:,1,2]
    k[:,2,0]=m[:,0,2]-m[:,2,0]
    k[:,3,0]=m[:,1,0]-m[:,0,1]
    for i in range(3):
        k[:,i+1,i+1]=2*m[:,i,i]-k[:,0,0]
        for j in range(i):
            k[:,i+1,j+1]=m[:,i,j]+m[:,j,i]
    q=np.linalg.eigh(k)[1][:,:,-1].copy()
    for f in range(1,len(q)):
        if np.dot(q[f],q[f-1])<0:
            q[f]*=-1
    return q

def key_tracks(obj, data_path, samples):
    # Only these two active paths are rebuilt. Preserve other curves and action slots.
    setattr(obj,data_path,samples[0])
    obj.keyframe_insert(data_path=data_path,frame=1,group='LocRot')
    cols=sorted((c for c in curves(obj) if c.data_path==data_path),key=lambda c:c.array_index)
    assert [c.array_index for c in cols]==list(range(samples.shape[1]))
    for i,c in enumerate(cols):
        keys=c.keyframe_points
        keys.clear()
        keys.add(len(samples))
        coords=np.column_stack((np.arange(1,len(samples)+1),samples[:,i])).astype(np.float32)
        keys.foreach_set('co',coords.ravel())
        for point in keys:
            point.interpolation='LINEAR'
        c.update()

def main():
    ready=load(W/'_mcp/state/host_ready.json')
    assert os.getpid()==ready['pid'] and Path(bpy.data.filepath)==BLEND and bpy.app.version[:3]==(5,2,4)
    assert not POST.exists() and sha(BLEND)==load(QA/'work_copy_verification.json')['source_blend_sha256']
    header=(W/'logs/HEADER_G1_FLAIL_r12.txt').read_text(encoding='utf-8-sig')
    assert 'result=HEADER_OK' in header
    cli=subprocess.check_output([bpy.app.binary_path,'--version'],text=True).splitlines()[0]
    version=dict(path=bpy.app.binary_path,version=bpy.app.version_string,cli=cli,background=bpy.app.background,host_pid=os.getpid(),zip_sha256=load(QA/'input_verification.json')['zip_sha256'],zip_url='https://download.blender.org/release/Blender5.2/blender-5.2.4-windows-x64.zip')
    if (QA/'blender_version.json').exists():
        assert version==load(QA/'blender_version.json')
    else:
        write(QA/'blender_version.json',version)
    pre=np.load(PRE/'world_matrices.npy',allow_pickle=False)
    sampling=load(PRE/'sampling.json')
    records=load(PRE/'objects.json')
    local=load(PRE/'bone_parent_local_channels.json')
    scene=bpy.context.scene
    world=scene.rigidbody_world
    names=sampling['names']
    objs=[scene.objects[n] for n in names]
    assert sorted(o.name for o in world.collection.all_objects)==names==[o['name'] for o in records['objects']]
    assert pre.shape==(270,171,4,4) and np.isfinite(pre).all()
    assert sha(PRE/'world_matrices.npy')==sampling['matrix_sha256']
    cache=world.point_cache
    cache_before={k:getattr(cache,k) for k in ('is_baked','is_outdated','use_disk_cache','info','frame_start','frame_end')}
    assert cache.is_baked and cache.use_disk_cache
    populations=collections.Counter(o.rigid_body.type for o in objs)
    assert populations=={'ACTIVE':118,'PASSIVE':53}
    before={o.name:non_locrot(o) for o in objs}
    backup=W/'backups'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S')/'work'/BLEND.name
    checked_copy(BLEND,backup)
    for i,o in enumerate(objs):
        if o.parent:
            assert o.parent.name=='GP_HeroRig' and o.parent_bone=='Wrist_R' and o.parent_type=='BONE'
            rows=[local[str(f)][o.name] for f in range(1,271)]
            assert all(row['world_matches_pre'] for row in rows)
            pos=np.array([row['location'] for row in rows])
            rot=np.array([row['rotation_quaternion'] for row in rows])
        else:
            scale=np.array(records['objects'][i]['scale'])
            assert np.array_equal(scale,np.array(o.scale)) and np.all(scale>0) and not len(o.constraints)
            pos=pre[:,i,:3,3]
            basis=pre[:,i].copy()
            basis[:,:3,:3]/=scale
            rot=quaternions(basis)
        o.rotation_mode='QUATERNION'
        key_tracks(o,'location',pos)
        key_tracks(o,'rotation_quaternion',rot)
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    assert set(bpy.context.selected_objects)==set(objs)
    assert bpy.ops.rigidbody.objects_remove()=={'FINISHED'}
    assert all(o.rigid_body is None for o in objs) and not world.collection.all_objects[:]
    nonloc_ok=all(before[o.name]==non_locrot(o) for o in objs)
    assert nonloc_ok
    scene.frame_set(1)
    # Keep the byte-verified .blend1 dependency in work and keep the explicit new backup above.
    bpy.context.preferences.filepaths.save_version=0
    assert bpy.ops.wm.save_as_mainfile(filepath=str(BLEND))=={'FINISHED'}
    post=np.empty_like(pre)
    for f in range(1,271):
        scene.frame_set(f)
        dg=bpy.context.evaluated_depsgraph_get()
        for i,o in enumerate(objs):
            post[f-1,i]=np.asarray(o.evaluated_get(dg).matrix_world)
    with POST.open('xb') as out:
        np.save(out,post,allow_pickle=False)
    scene.frame_set(1)
    valid=bool(np.isfinite(post).all())
    diff=np.abs(post-pre)
    worst=tuple(map(int,np.unravel_index(np.nanargmax(diff),diff.shape)))
    f,i,r,c=worst
    fail=diff>LIMIT
    coverage=[]
    for i_obj,o in enumerate(objs):
        tracks=[fc for fc in curves(o) if fc.data_path in ('location','rotation_quaternion')]
        complete=len(tracks)==7 and all([k.co.x for k in fc.keyframe_points]==list(range(1,271)) for fc in tracks)
        coverage.append(dict(name=o.name,complete_270_locrot_keys=complete,rigid_body_removed=o.rigid_body is None,
                             max_matrix_error=float(diff[:,i_obj].max())))
    trans=diff[:,:,:3,3]
    tf,ti,tr=map(int,np.unravel_index(trans.argmax(),trans.shape))
    report=dict(performed=True,stage='G1_FLAIL_r12',session=load(QA/'input_verification.json')['header_session'],object_count=len(objs),frame_start=1,frame_end=270,frames=270,objects=coverage,source_types=populations,
        generated_from_existing_cache=True,resimulated=False,hand_keyed=False,all_objects_removed_from_simulation=all(o.rigid_body is None for o in objs),
        world_objects_remaining=[o.name for o in world.collection.all_objects],rotation_storage='QUATERNION',ball_location_keyframes=True,
        pre_matrices=str(PRE/'world_matrices.npy'),pre_sha256=sha(PRE/'world_matrices.npy'),pre_reused_input=True,post_matrices=str(POST),post_sha256=sha(POST),
        post_method='r12 scene.frame_set F1-270; evaluated_get(depsgraph).matrix_world after removal and save',samples=270*171,elements=post.size,
        finite=valid,matrices_match=valid and not bool(fail.any()),pre_post_matrices_consistent=valid and not bool(fail.any()),maximum_permitted_float32_roundoff=LIMIT,
        max_matrix_error=float(diff[worst]),worst_frame=f+1,worst_object=names[i],worst_object_index=i,worst_row=r,worst_column=c,worst_pre=float(pre[worst]),worst_post=float(post[worst]),
        max_translation_error_m=float(trans[tf,ti,tr]),worst_translation_frame=tf+1,worst_translation_object=names[ti],worst_translation_axis=tr,
        failed_elements=int(fail.sum()),failed_object_frames=int(fail.any(axis=(2,3)).sum()),non_locrot_curves_unchanged=nonloc_ok,
        all_frames_keyed=all(item['complete_270_locrot_keys'] for item in coverage),parents_unchanged=all((o.parent.name if o.parent else None)==row['parent'] and o.parent_bone==row['parent_bone'] for o,row in zip(objs,records['objects'])),
        cache_before=cache_before,blend_backup=str(backup),blend_sha256=sha(BLEND),completed_at=datetime.datetime.now().astimezone().isoformat())
    write(QA/'keyframe_bake.json',report)
    print({k:report[k] for k in ['matrices_match','max_matrix_error','worst_object','worst_frame','failed_elements','all_frames_keyed','parents_unchanged']})

main()
