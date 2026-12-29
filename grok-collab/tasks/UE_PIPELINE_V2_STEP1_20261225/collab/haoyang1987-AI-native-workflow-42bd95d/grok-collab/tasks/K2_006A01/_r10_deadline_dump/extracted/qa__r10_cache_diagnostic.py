"""Cache-only diagnostic in the existing r10 host; no physical settings changed."""
import datetime
import hashlib
import json
import shutil
from pathlib import Path
import bpy

W=Path(r'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10')
QA=W/'qa'
SESSION='01a1e788-b72c-7c91-8e29-47e7a2971d48'

def now():
    return datetime.datetime.now().astimezone().isoformat()

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def put(name,data):
    path=QA/name
    if path.exists():
        shutil.copyfile(path,path.with_name(path.name+'.bak_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f')))
    path.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')

def guard():
    assert Path(bpy.data.filepath).resolve()==(W/'work/K2_006A01_greybox_g1_flail.blend').resolve()
    assert bpy.app.version[:3]==(5,2,4)
    assert bpy.context.scene.rigidbody_world.point_cache.use_disk_cache

def status():
    p=bpy.context.scene.rigidbody_world.point_cache
    return {k:getattr(p,k) for k in ['name','filepath','is_baked','is_outdated','use_disk_cache','use_external','frame_start','frame_end','index','info']}

def inventory():
    folder=W/'work/blendcache_K2_006A01_greybox_g1_flail'
    return [{'path':str(p),'bytes':p.stat().st_size,'mtime_ns':p.stat().st_mtime_ns,'sha256':sha(p)} for p in sorted(folder.rglob('*')) if p.is_file()]

def properties(block):
    if block is None:
        return None
    result={}
    for p in block.bl_rna.properties:
        if p.identifier=='rna_type' or p.type=='COLLECTION':
            continue
        v=getattr(block,p.identifier)
        if p.type=='POINTER':
            result[p.identifier]=getattr(v,'name',None)
        elif getattr(p,'is_array',False):
            result[p.identifier]=list(v)
        elif isinstance(v,(str,bool,int,float)) or v is None:
            result[p.identifier]=v
    return result

def frozen_snapshot():
    s=bpy.context.scene
    objects=[]
    for o in sorted(s.objects,key=lambda x:x.name):
        objects.append({'name':o.name,'location':list(o.location),'rotation_euler':list(o.rotation_euler),'rotation_quaternion':list(o.rotation_quaternion),'scale':list(o.scale),'parent':o.parent.name if o.parent else None,'parent_bone':o.parent_bone,'rigid_body':properties(o.rigid_body),'rigid_body_constraint':properties(o.rigid_body_constraint)})
    return {'frame':s.frame_current,'objects':objects,'world':properties(s.rigidbody_world),'frame_start':s.frame_start,'frame_end':s.frame_end,'fps':s.render.fps,'fps_base':s.render.fps_base,'camera':s.camera.name,'camera_type':s.camera.data.type,'gravity':list(s.gravity),'hero_radius':s.objects['K2G1_Hero']['collision_radius_m']}

def capture(label):
    guard()
    s=bpy.context.scene
    entry_status=status()
    files_before=inventory()
    original=s.frame_current
    subframe=s.frame_subframe
    rb=sorted([o for o in s.objects if o.rigid_body],key=lambda o:o.name)
    rows=[]
    transitions=[]
    previous=entry_status
    try:
        for frame in range(1,271):
            s.frame_set(frame,subframe=0)
            dg=bpy.context.evaluated_depsgraph_get()
            rows.append({'frame':frame,'matrices':[[float(v) for row in o.evaluated_get(dg).matrix_world for v in row] for o in rb]})
            current=status()
            if current!=previous:
                transitions.append({'frame':frame,'status':current})
                previous=current
    finally:
        s.frame_set(original,subframe=subframe)
    put('cache_matrices_'+label+'.json',{'session':SESSION,'object_names':[o.name for o in rb],'rows':rows})
    report={'stage':'G1_FLAIL_r10','session':SESSION,'sampled_at':now(),'work_file':bpy.data.filepath,'work_sha256':sha(Path(bpy.data.filepath)),'entry_status':entry_status,'exit_status':status(),'status_transitions':transitions,'cache_inventory_before':files_before,'cache_inventory_after':inventory(),'matrix_frames':270,'rigid_body_count':len(rb),'matrix_path':str(QA/('cache_matrices_'+label+'.json'))}
    put('cache_'+label+'.json',report)
    put('frozen_scene_'+label+'.json',frozen_snapshot())
    print(json.dumps({'label':label,'entry':entry_status,'exit':status(),'frames':270,'rb_count':len(rb),'files':len(files_before)}))
    return report

def rebake():
    guard()
    s=bpy.context.scene
    p=s.rigidbody_world.point_cache
    report={'session':SESSION,'started_at':now(),'before':status()}
    # Only the current r10 cache is freed and rebuilt; physical settings are untouched.
    assert not p.use_external and not p.filepath
    s.frame_set(1)
    with bpy.context.temp_override(scene=s,point_cache=p):
        report['free_bake_result']=list(bpy.ops.ptcache.free_bake())
        report['after_free']=status()
        report['bake_result']=list(bpy.ops.ptcache.bake(bake=True))
    report.update(after_bake=status(),completed_at=now())
    put('cache_rebake_operation.json',report)
    print(json.dumps(report))
    return report
