import datetime
import hashlib
import json
from pathlib import Path

W=Path(__file__).resolve().parents[1]
Q=W/'qa'
SESSION='01a1e788-b72c-7c91-8e29-47e7a2971d48'
def read(name):return json.loads((Q/name).read_text(encoding='utf-8'))
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def put(name,data):
    p=Q/name
    assert not p.exists(),p
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

def compare(a,b):
    x=read('cache_matrices_'+a+'.json');y=read('cache_matrices_'+b+'.json')
    assert x['object_names']==y['object_names']
    assert [r['frame'] for r in x['rows']]==[r['frame'] for r in y['rows']]==list(range(1,271))
    changed=[]
    for r,t in zip(x['rows'],y['rows']):
        for name,m,n in zip(x['object_names'],r['matrices'],t['matrices']):
            assert len(m)==len(n)==16
            delta=max(abs(v-w) for v,w in zip(m,n))
            if delta:changed.append({'frame':r['frame'],'object':name,'max_matrix_element_delta':delta})
    return {'before':a,'after':b,'frames':270,'rigid_body_objects':len(x['object_names']),'matrix_element_comparisons':270*len(x['object_names'])*16,'changed_object_frame_count':len(changed),'exactly_equal':not changed,'maximum_difference':max(changed,key=lambda r:r['max_matrix_element_delta']) if changed else {'max_matrix_element_delta':0},'first_differences':changed[:20],'evidence_paths':['qa/cache_matrices_'+a+'.json','qa/cache_matrices_'+b+'.json']}

initial_vs_bake=compare('before_rebake','rebuilt')
bake_vs_reopen=compare('rebuilt','reopened')
put('cache_matrix_comparison.json',{'session':SESSION,'input_cache_to_fresh_bake':initial_vs_bake,'fresh_bake_to_reopen':bake_vs_reopen})
before=read('frozen_scene_before_rebake.json');rebuilt=read('frozen_scene_rebuilt.json');reopen=read('frozen_scene_reopened.json')
assert before['objects']==rebuilt['objects']==reopen['objects']
assert rebuilt==reopen
changes={k:[before['world'][k],rebuilt['world'][k]] for k in before['world'] if before['world'][k]!=rebuilt['world'][k]}
assert changes=={'point_cache':['K2_G1_FLAIL_r7','K2_G1_FLAIL_r10']}
assert all(before[k]==rebuilt[k] for k in before if k!='world')
put('frozen_scene_comparison.json',{'session':SESSION,'objects_compared':len(before['objects']),'object_transform_and_rigid_body_settings_unchanged':True,'rigid_body_constraints_unchanged':True,'render_frame_camera_gravity_unchanged':True,'only_world_pointer_name_change':changes,'rebuilt_and_reopened_scene_snapshots_identical':True,'scope':'All scene object local location/rotation/scale/parents, rigid body and rigid body constraint RNA settings, rigid body world RNA, camera type, frame range, fps, gravity, hero radius; no claims about unmeasured vertex or FCurve serialization.'})
actor=next(o for o in before['objects'] if o['name']=='K2G1_Skeleton_06')
after=next(o for o in reopen['objects'] if o['name']=='K2G1_Skeleton_06')
offset={'stage':'G1_FLAIL_r10','session':SESSION,'object':actor['name'],'location_unchanged':actor['location']==after['location'],'authorized_x_m':20.393,'additional_retreat_m':0}
for i,axis in enumerate('xyz'):
    offset[axis+'_before']=actor['location'][i];offset[axis+'_after']=after['location'][i]
assert offset['x_after']==20.39299964904785 and offset['location_unchanged']
put('skeleton06_offset.json',offset)

immediate=read('cache_reopen_immediate.json')
baked=read('cache_rebuilt.json')
opened=read('cache_reopened.json')
save=read('cache_save.json')
operation=read('cache_empty_directory_rebake.json')
files=lambda rows:{Path(r['path']).name:(r['bytes'],r['sha256'],r['mtime_ns']) for r in rows}
disk_same=files(baked['cache_inventory_after'])==files(opened['cache_inventory_before'])==files(opened['cache_inventory_after'])
assert disk_same
assert len(operation['output_files'])==270
fresh=all(r['mtime_ns']>=int(datetime.datetime.fromisoformat(operation['started_at']).timestamp()*1e9) for r in operation['output_files'])
assert fresh
work_sha=sha(W/'work/K2_006A01_greybox_g1_flail.blend')
saved_verified=immediate['open_result']==['FINISHED'] and immediate['pid_before']==immediate['pid_after'] and save['saved_sha256']==work_sha and bake_vs_reopen['exactly_equal']
persist=saved_verified and disk_same and not immediate['immediate_reopen_status']['is_outdated']
put('flail_bake.json',{'stage':'G1_FLAIL_r10','session':SESSION,'result':'ASK','sampled_at':datetime.datetime.now().astimezone().isoformat(),'work_file':str(W/'work/K2_006A01_greybox_g1_flail.blend'),'work_sha256':work_sha,'persistent_disk_cache_verification_completed':persist,'saved_work_reopen_verified':saved_verified,'fresh_bake_confirmed_by_270_new_file_mtimes':fresh,'use_disk_cache':True,'same_host_pid':immediate['pid_after'],'before_save':save['before_save'],'after_save':save['after_save'],'immediate_reopen_status':immediate['immediate_reopen_status'],'reopened_sampling_entry_status':opened['entry_status'],'reopened_sampling_exit_status':opened['exit_status'],'native_status_transitions_during_sampling':opened['status_transitions'],'disk_bytes_hashes_mtimes_unchanged_after_reopen_sampling':disk_same,'full_270_frame_171_body_matrix_comparison':bake_vs_reopen,'input_cache_to_new_simulation_difference':initial_vs_bake,'gate_5_2_passed':persist and saved_verified,'blocking_fact':'After fresh disk bake, save and reopen, is_outdated is still true before frame sampling. It turns false naturally at F2; this does not waive the required reopen gate.','cause':'unverified; no Blender cache-loading source inspection authorized in this session','physical_values_changed':False,'cache_metadata_change':{'name_before':'K2_G1_FLAIL_r7','name_after':'K2_G1_FLAIL_r10'},'old_input_cache_preserved':'qa/cache_input_preserved','no_outdated_flag_assignment':True,'no_disk_cache_or_persistence_gate_disabled':True,'diagnostic_paths':['qa/cache_initial_observation.json','qa/cache_before_rebake.json','qa/cache_rebake_operation.json','qa/cache_fresh_rebake_operation.json','qa/cache_empty_directory_rebake.json','qa/cache_rebuilt.json','qa/cache_save.json','qa/cache_reopen_immediate.json','qa/cache_reopened.json','qa/cache_matrix_comparison.json','qa/frozen_scene_comparison.json']})

# Normalize only the CSV line endings; preserve all sampled values.
csv_path=Q/'K2_006A01_g1_flail_collision_frames.csv'
csv_text=csv_path.read_text(encoding='utf-8')
csv_path.write_text(csv_text,encoding='utf-8',newline='\n')
put('diagnostic_stage_gate.json',{'stage':'G1_FLAIL_r10','session':SESSION,'result':'ASK','5.1':'PASS - final saved/reopened file; 270 frames, 11 actors, hits=0','5.2':'ASK - immediate reopen is_outdated=true','5.3':'NOT_RUN - gated by 5.2','4.3_furniture_visual':'NOT_RUN - gated by 5.2','film':'NOT_RENDERED','G5':'NOT_RUN','matrix_input_cache_difference_requires_future_wall_and_furniture_revalidation':True,'no_render_or_old_film_acceptance':True,'csv_serialization':'UTF-8, LF; sampled values unchanged'})
print(json.dumps({'saved_work_reopen_verified':saved_verified,'persistent_disk_cache_verification_completed':persist,'new_cache_files':len(operation['output_files']),'matrices_equal':bake_vs_reopen['exactly_equal'],'input_to_rebake_changed_object_frames':initial_vs_bake['changed_object_frame_count'],'work_sha256':work_sha}))
