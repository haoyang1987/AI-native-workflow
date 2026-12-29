import bpy, json, math, time, csv
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree

W = Path(r'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2')
SESSION = '01a1cf51-0841-7c50-abeb-b5a3fdee5c88'
def write_json(name, data):
    (W/name).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

def setup():
    global scene, squad, horde, solids, solid_boxes, bvh, audit_rows, motion_rows, geometry, camera_before
    assert Path(bpy.data.filepath) == W/'work/K2_007A01_rerender_rg2.blend'
    assert bpy.app.background and bpy.app.version[:2] == (5,2)
    pre = json.loads((W/'qa/base_sha_before.json').read_text(encoding='utf-8-sig'))
    scene = bpy.context.scene
    scene.frame_set(481)
    lock = json.loads((W/'ref/rg1/camera_end_16s.json').read_text(encoding='utf-8-sig'))
    cam=scene.camera
    assert list(cam.location)==lock['location']
    assert list(cam.rotation_euler)==lock['rotation_euler_rad']
    assert cam.data.lens==lock['lens_mm']
    camera_before={'frame':481,'location':list(cam.location),'rotation_euler_rad':list(cam.rotation_euler),'lens_mm':cam.data.lens,'location_delta_norm_m':0.0,'rotation_max_abs_deg':0.0,'lens_delta_mm':0.0}
    write_json('qa/mcp_smoke.json',{'session':SESSION,'filepath':bpy.data.filepath,'background':bpy.app.background,'version':bpy.app.version_string,'camera':camera_before})
    changes=[]
    for name in ['K2_RG1_路外空地左','K2_RG1_路外空地右']:
        o=bpy.data.objects[name]
        old=sorted(set(round(v.co.z,6) for v in o.data.vertices))
        for v in o.data.vertices:v.co.z=0.285
        o.data.update()
        changes.append({'object':name,'old_local_z':old,'new_local_z':0.285,'purpose':'仅工作副本中抬高护栏外灰色空地，遮盖低矮路缘；相机与道路不改。'})
    scene.frame_start=481;scene.frame_end=780
    scene.render.fps=30;scene.render.fps_base=1
    scene.render.resolution_x=720;scene.render.resolution_y=900;scene.render.resolution_percentage=100
    scene.render.use_persistent_data=True
    formats=[i.identifier for i in bpy.types.ImageFormatSettings.bl_rna.properties['file_format'].enum_items]
    assert 'PNG' in formats
    scene.render.image_settings.file_format='PNG'
    scene.render.image_settings.color_mode='RGB'
    scene.render.image_settings.color_depth='8'
    scene.render.image_settings.compression=15
    (W/'out/frames').mkdir(parents=True,exist_ok=True)
    squad=sorted([o for o in scene.objects if o.name.startswith('K2_L3_队员_')],key=lambda o:o.name)
    horde=sorted([o for o in scene.objects if o.name.startswith(('K2_L3_骷髅_','K2_L3_前沿散兵_'))],key=lambda o:o.name)
    assert len(horde)==4441
    solids=[]; excluded=[];anchors=[]
    ground_prefix=('ROAD_','SITE_','YARD_','INDOOR_FLOOR_','K2_L3_ROAD','K2_L3_直线补片','K2_L3_路缘线','K2_L3_中线','K2_L3_远端地基','K2_RG1_路外空地')
    for o in scene.objects:
        if o.type!='MESH':continue
        if o in squad or o in horde:continue
        if o.hide_render or any(c.hide_render for c in o.users_collection):
            excluded.append({'name':o.name,'reason':'继承布局中不参与当前场景的隐藏对象'})
            continue
        if o.get('layout_anchor') or o.name.startswith('K2_L3_持枪锚点'):
            anchors.append({'name':o.name,'points':[list(o.matrix_world@Vector(p)) for p in o.bound_box],'solid':False})
            excluded.append({'name':o.name,'reason':'非实体门板或武器锚点'})
            continue
        if o.name.startswith(ground_prefix):
            excluded.append({'name':o.name,'reason':'承托地面或平面道路标线，不是墙门家具障碍'})
            continue
        solids.append(o)
    verts=[];faces=[];wall_geo=[]
    dg=bpy.context.evaluated_depsgraph_get()
    for o in solids:
        eo=o.evaluated_get(dg);me=eo.to_mesh()
        vs=[list(eo.matrix_world@v.co) for v in me.vertices]
        ps=[list(p.vertices) for p in me.polygons]
        wall_geo.append({'name':o.name,'vertices':vs,'polygons':ps})
        offset=len(verts);verts.extend(vs);faces.extend([[i+offset for i in p] for p in ps]);eo.to_mesh_clear()
    bvh=BVHTree.FromPolygons(verts,faces,all_triangles=False)
    geometry={'walls':wall_geo,'anchors':anchors,'samples':[]}
    solid_boxes=[([min(v[i] for v in w['vertices']) for i in range(3)],[max(v[i] for v in w['vertices']) for i in range(3)]) for w in wall_geo]
    audit_rows=[];motion_rows=[]
    write_json('qa/scene_changes.json',{'session':SESSION,'changes':changes,'camera_redesigned':False,'horde_animation':'沿用 RG1 位移与轻微起伏驱动，未复用骨骼走路 action','image_texture_nodes':sum(n.type=='TEX_IMAGE' for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes),'solid_objects':[o.name for o in solids],'excluded':excluded})
    print(json.dumps({'setup':'完成','solids':len(solids),'squad_total':len(squad),'horde_total':len(horde),'camera_start_deltas':[0,0,0]},ensure_ascii=False))

def capsule(o):
    pts=[o.matrix_world@Vector(p) for p in o.bound_box]
    x=(min(p.x for p in pts)+max(p.x for p in pts))/2
    y=(min(p.y for p in pts)+max(p.y for p in pts))/2
    z0=min(p.z for p in pts);z1=max(p.z for p in pts)
    radius=max(math.hypot(p.x-x,p.y-y) for p in pts)
    return x,y,z0,z1,radius

def clearance(cap):
    x,y,z0,z1,radius=cap
    # 距离函数为 1-Lipschitz；减去采样半间距得到整段轴线的保守下界。
    steps=8
    middle=(z0+z1)/2
    inside=any(lo[0]<=x<=hi[0] and lo[1]<=y<=hi[1] and lo[2]<=middle<=hi[2] for lo,hi in solid_boxes)
    for steps in (8,32,128,512):
        distances=[]
        for k in range(steps+1):
            p=Vector((x,y,z0+(z1-z0)*k/steps))
            near,normal,index,d=bvh.find_nearest(p)
            if near is None:raise RuntimeError('BVH 最近点缺失')
            distances.append(d)
        lower=min(distances)-radius-(z1-z0)/(2*steps)
        if lower>=0:break
    return lower, inside or lower<0

def audit(first,last):
    assert 481<=first<=last<=780
    started=time.perf_counter()
    sample_frames={481,541,601,631,650,651,691,780}
    for f in range(first,last+1):
        scene.frame_set(f)
        active=[o for o in squad if not o.hide_render]
        expected=4 if f<651 else 7
        squad_min=1e20;horde_min=1e20;hits=0;hh=0
        for o in active:
            lower,hit=clearance(capsule(o));squad_min=min(squad_min,lower);hits+=int(hit)
        horde_ymin=1e20;horde_ymax=-1e20;horde_front=-1e20;horde_rear=1e20
        for o in horde:
            cap=capsule(o);lower,hit=clearance(cap);horde_min=min(horde_min,lower);hh+=int(hit)
            horde_ymin=min(horde_ymin,cap[1]-cap[4]);horde_ymax=max(horde_ymax,cap[1]+cap[4]);horde_front=max(horde_front,cap[0]+cap[4]);horde_rear=min(horde_rear,cap[0]-cap[4])
        cam=scene.camera
        root=bpy.data.objects['K2_L3_小队跟随根']
        row={'frame':f,'time_s':(f-1)/30,'squad_count':len(active),'expected_squad_count':expected,'hits':hits,'horde_wall_hits':hh,'squad_min_clearance_lower_bound_m':squad_min,'horde_min_clearance_lower_bound_m':horde_min,'horde_instances':len(horde),'horde_width_span_m':horde_ymax-horde_ymin,'horde_front_x':horde_front,'horde_rear_x':horde_rear}
        audit_rows.append(row)
        motion_rows.append({'frame':f,'time_s':(f-1)/30,'camera_location':list(cam.location),'camera_rotation':list(cam.rotation_euler),'camera_name':cam.name,'lens_mm':cam.data.lens,'squad_root':list(root.matrix_world.translation),'squad_count':len(active)})
        if f in sample_frames:
            geometry['samples'].append({'frame':f,'time_s':(f-1)/30,'camera':{'location':list(cam.location),'rotation':list(cam.rotation_euler),'lens':cam.data.lens},'squad':[{'name':o.name,'position':list(o.matrix_world.translation),'radius':capsule(o)[4]} for o in active],'horde':[[*list(o.matrix_world.translation),float(o.scale.x)] for o in horde]})
    print(json.dumps({'frames':[first,last],'hits':sum(r['hits'] for r in audit_rows if first<=r['frame']<=last),'horde_wall_hits':sum(r['horde_wall_hits'] for r in audit_rows if first<=r['frame']<=last),'seconds':round(time.perf_counter()-started,3)},ensure_ascii=False))

def finish_audit():
    assert [r['frame'] for r in audit_rows]==list(range(481,781))
    with (W/'qa/K2_007A01_rg2_collision_per_frame.csv').open('w',encoding='utf-8',newline='') as fp:
        wr=csv.DictWriter(fp,fieldnames=list(audit_rows[0]));wr.writeheader();wr.writerows(audit_rows)
    summary={'session':SESSION,'stage':'RG2','frame_start':481,'frame_end':780,'frames_checked':300,'hits':sum(r['hits'] for r in audit_rows),'horde_wall_hits':sum(r['horde_wall_hits'] for r in audit_rows),'min_clearance_m':min(min(r['squad_min_clearance_lower_bound_m'],r['horde_min_clearance_lower_bound_m']) for r in audit_rows),'squad_min_clearance_lower_bound_m':min(r['squad_min_clearance_lower_bound_m'] for r in audit_rows),'horde_min_clearance_lower_bound_m':min(r['horde_min_clearance_lower_bound_m'] for r in audit_rows),'method':'每帧：角色世界包围盒的水平外接圆为胶囊半径，轴线覆盖包围盒全部高度；轴线9点，必要时加密到33/129/513点，对全部有效墙、护栏、路缘和家具网格求 BVH 最近距离，减半径与半采样间距；实体包围盒内部守卫避免整胶囊处于实体内。正数是整段胶囊保守净空下界，不是实际几何最小距离。','solid_objects':[o.name for o in solids],'non_solid_anchor_policy':'layout_anchor 门板与武器为非实体示意，允许视觉遮挡，未当作实体门。','horde_capsules_checked':300*len(horde),'squad_capsules_checked':sum(r['squad_count'] for r in audit_rows),'horde_width_span_min_m':min(r['horde_width_span_m'] for r in audit_rows),'horde_width_span_max_m':max(r['horde_width_span_m'] for r in audit_rows)}
    write_json('qa/K2_007A01_rg2_collision_summary.json',summary)
    write_json('qa/motion_per_frame.json',motion_rows)
    write_json('qa/scene_geometry.json',geometry)
    plan=json.loads((W/'ref/l3/camera_plan.json').read_text(encoding='utf-8-sig'))
    samples=[]
    for shot in plan['shots']:
        for key in ['start','still','end']:
            p=shot[key];f=round(p['time_s']*30)+1
            if not 481<=f<=780:continue
            a=next(r for r in motion_rows if r['frame']==f)
            samples.append({'frame':f,'shot':shot['shot'],'sample':key,'time_s':p['time_s'],'actual':{'location':a['camera_location'],'rotation_euler_rad':a['camera_rotation'],'lens_mm':a['lens_mm']},'location_delta_norm_m':math.dist(a['camera_location'],p['location']),'rotation_max_abs_deg':max(abs(x-y)*180/math.pi for x,y in zip(a['camera_rotation'],p['rotation_euler_rad'])),'lens_delta_mm':abs(a['lens_mm']-p['lens_mm'])})
    samples.append({**camera_before,'reference':'ref/rg1/camera_end_16s.json','comparison':'RG1 接续锁，精确相等'})
    cuts=sum(a['camera_name']!=b['camera_name'] for a,b in zip(motion_rows,motion_rows[1:]))
    assert len({r['camera_name'] for r in motion_rows})==1
    write_json('qa/camera_vs_l3.json',{'session':SESSION,'camera_cut_count':cuts,'projection':'PERSP','samples':samples,'all_frames_checked':300,'frame_481_vs_rg1':camera_before,'max_location_delta_m':max(r['location_delta_norm_m'] for r in samples),'max_rotation_delta_deg':max(r['rotation_max_abs_deg'] for r in samples),'max_lens_delta_mm':max(r['lens_delta_mm'] for r in samples),'max_adjacent_location_step_m':max(math.dist(a['camera_location'],b['camera_location']) for a,b in zip(motion_rows,motion_rows[1:])),'camera_changed':False,'note':'31.8毫米、45度、路面上8.8米是单目可行解假设；本段保持已接受 L3 动线。分镜证据按本轮 S05 16–21秒、S06 21–26秒分组。'})
    write_json('qa/squad_vs_l3.json',{'session':SESSION,'frame_start':481,'frame_end':780,'frames_checked':300,'semantic_event_time_s':21.65,'actual_event_frame':651,'actual_event_time_s':650/30,'events_actual':[{'frame':481,'count':4},{'frame':651,'count':7}],'mismatches':[r for r in audit_rows if r['squad_count']!=r['expected_squad_count']],'per_frame':[{'frame':r['frame'],'count':r['squad_count'],'expected':r['expected_squad_count']} for r in audit_rows]})
    print(json.dumps(summary,ensure_ascii=False))

def render(first,last):
    assert 481<=first<=last<=780
    t=time.perf_counter()
    for f in range(first,last+1):
        if (W/f'out/frames/f{f:04d}.png').exists():continue
        scene.frame_set(f)
        scene.render.filepath=str(W/f'out/frames/f{f:04d}.png')
        bpy.ops.render.render(write_still=True)
    print(json.dumps({'rendered':[first,last],'seconds':round(time.perf_counter()-t,3)}))
