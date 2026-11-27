import bpy, json, pathlib, math, csv, time, hashlib
from mathutils import Vector
from mathutils.bvhtree import BVHTree

W=pathlib.Path(r'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1')
SESSION='01a1cee6-5aa6-7d22-9cfb-79363352b744'
ns=bpy.app.driver_namespace['k2_007_rg1']
s=bpy.context.scene

def bb(o):
    vs=[o.matrix_world@Vector(v) for v in o.bound_box]
    return [[min(v[i] for v in vs) for i in range(3)],[max(v[i] for v in vs) for i in range(3)]]

def visible(o):
    return not o.hide_render and any(not c.hide_render for c in o.users_collection)

def camera_record():
    o=s.camera;d=o.data
    return {'object':o.name,'location':list(o.matrix_world.translation),'rotation_euler_rad':list(o.matrix_world.to_euler()),
            'lens_mm':d.lens,'sensor_width_mm':d.sensor_width,'sensor_height_mm':d.sensor_height,
            'sensor_fit':d.sensor_fit,'shift_x':d.shift_x,'shift_y':d.shift_y,'type':d.type}

def initialize():
    s.frame_set(1)
    exclusions=[];colliders=[];verts=[];polys=[]
    actor_names={o.name for o in ns['horde']+ns['squad']}
    for o in s.objects:
        if o.type!='MESH' or not visible(o):continue
        reason=None
        if o.name in actor_names:reason='已按动态角色胶囊逐帧检测'
        elif any(k in o.name for k in ['ROAD','直线补片','路缘线','中线','路外空地','远端地基','FLOOR','YARD','SITE_SIDEWALK','RUG_RECT']):reason='可行走地面或道路标线，不是墙门家具障碍'
        elif any(k in o.name for k in ['K2_L3_加','K2_L3_倍增门','K2_L3_首件武器','K2_L3_左后武器','K2_L3_右后武器','K2_L3_持枪']):reason='L3非实体玩法或持枪锚点，占位板不是实体门扇'
        if reason:
            if o.name not in actor_names:exclusions.append({'name':o.name,'reason':reason})
            continue
        m=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        off=len(verts);verts.extend([o.matrix_world@v.co for v in m.vertices]);polys.extend([tuple(off+i for i in p.vertices) for p in m.polygons])
        o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh_clear()
        colliders.append({'name':o.name,'bounds':bb(o),'category':'护栏' if '护栏' in o.name else '实体障碍'})
    ns['collision_bvh']=BVHTree.FromPolygons(verts,polys)
    ns['colliders']=colliders;ns['rows']=[];ns['frame_geometry']=[];ns['path']=[];ns['hit_details']=[]
    ns['camera_records']=[]
    body_checks=[]
    for kind,objects,radius in [('horde',ns['horde'],.28),('squad',ns['squad'],.36)]:
        for mesh in {o.data for o in objects}:
            vs=[v.co*.57 for v in mesh.vertices]
            z0=min(v.z for v in vs)+.08;z1=max(v.z for v in vs)-.10
            dmax=max(math.sqrt(v.x*v.x+v.y*v.y+(v.z-min(z1,max(z0,v.z)))**2) for v in vs)
            assert dmax<=radius,(mesh.name,dmax,radius)
            body_checks.append({'kind':kind,'mesh':mesh.name,'radius_m':radius,'max_vertex_to_axis_m':dmax,'axis_z_m':[z0,z1]})
    ns['body_checks']=body_checks
    (W/'qa/collision_scope.json').write_text(json.dumps({'session':SESSION,'static_obstacles':colliders,'excluded':exclusions,'capsule_enclosure':body_checks,'method':'逐帧实求值胶囊轴对实体网格BVH最近距离；自适应分段用1-Lipschitz距离下界证明整条轴净空。包围盒内点保守判作碰撞，避免闭合实体内部漏检。'},ensure_ascii=False,indent=2),encoding='utf-8')
    print('COLLISION_INIT',len(colliders),len(verts),len(polys))

def capsule_clearance(o,radius,height):
    scale=max(abs(v) for v in o.scale)/.57
    if scale<1e-5:return 999.0
    p=o.matrix_world.translation
    r=radius*scale
    z0=p.z+.08*scale;z1=p.z+(height-.10)*scale
    # 内部点检查：对盒状护栏及路缘保守包围盒，避免近表面方法漏掉实体内部。
    for c in ns['colliders']:
        a,b=c['bounds']
        if a[0]<=p.x<=b[0] and a[1]<=p.y<=b[1] and z1>=a[2] and z0<=b[2]:return -r
    tree=ns['collision_bvh'];stack=[(z0,z1)];cert=999.0
    while stack:
        a,b=stack.pop();mid=(a+b)*.5
        dist=tree.find_nearest(Vector((p.x,p.y,mid)))[3]
        bound=dist-r-(b-a)*.5
        if bound>0:
            cert=min(cert,bound);continue
        if dist<r:return dist-r
        if b-a<.0002:
            return min(cert,bound)
        stack.extend([(a,mid),(mid,b)])
    return cert

def process_frames(start,end):
    tic=time.perf_counter()
    for f in range(start,end+1):
        assert 1<=f<=481
        s.frame_set(f)
        sq=[o for o in ns['squad'] if visible(o)]
        sqdata=[{'name':o.name,'location':list(o.matrix_world.translation),'radius':.36} for o in sq]
        sm=999.;hm=999.;sh=0;hh=0
        for o in sq:
            d=capsule_clearance(o,.36,1.026);sm=min(sm,d)
            if d<0:sh+=1;ns['hit_details'].append({'frame':f,'name':o.name,'clearance':d})
        active=0;miny=999.;maxy=-999.;maxx=-999.;gap=999.;fronts=[]
        for o in ns['horde']:
            if not visible(o):continue
            scale=max(abs(v) for v in o.scale)/.57
            if scale<.001:continue
            active+=1
            d=capsule_clearance(o,.28,.855);hm=min(hm,d)
            if d<0:hh+=1;ns['hit_details'].append({'frame':f,'name':o.name,'clearance':d})
            p=o.matrix_world.translation
            miny=min(miny,p.y-.24353*scale);maxy=max(maxy,p.y+.24353*scale);maxx=max(maxx,p.x)
            for q in sq:
                qp=q.matrix_world.translation
                dist=math.hypot(p.x-qp.x,p.y-qp.y)-.28*scale-.36
                gap=min(gap,dist)
        cam=camera_record()
        ns['rows'].append({'frame':f,'time_s':(f-1)/30,'squad_count':len(sq),'horde_count':active,'hits':sh,'horde_wall_hits':hh,'squad_min_clearance_m':sm,'horde_min_clearance_m':hm,'min_clearance_m':min(sm,hm),'horde_width_m':maxy-miny,'horde_width_ratio':(maxy-miny)/14.09356689453125,'closest_squad_horde_capsule_gap_m':gap})
        ns['path'].append({'frame':f,'time_s':(f-1)/30,'camera':cam,'squad':sqdata})
        if f in [1,20,21,61,121,181,241,301,361,410,411,421,480,481]:
            anchors=[o for o in s.objects if o.type=='MESH' and visible(o) and any(k in o.name for k in ['K2_L3_加','K2_L3_倍增门','K2_L3_首件武器','K2_L3_左后武器','K2_L3_右后武器'])]
            ns['frame_geometry'].append({'frame':f,'time_s':(f-1)/30,'camera':cam,'squad':sqdata,'horde':[{'name':o.name,'location':list(o.matrix_world.translation),'radius':.28*max(abs(v) for v in o.scale)/.57} for o in ns['horde'] if visible(o)],'anchors':[{'name':o.name,'location':list(o.matrix_world.translation),'bounds':bb(o)} for o in anchors]})
    print(json.dumps({'frames':[start,end],'seconds':time.perf_counter()-tic,'hits':sum(r['hits'] for r in ns['rows']),'horde_wall_hits':sum(r['horde_wall_hits'] for r in ns['rows']),'min_clearance':min(r['min_clearance_m'] for r in ns['rows'])}))

def finalize_checks():
    rows=ns['rows'];assert [r['frame'] for r in rows]==list(range(1,482))
    film=rows[:480]
    with (W/'qa/K2_007A01_rg1_collision_per_frame.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(film[0]));w.writeheader();w.writerows(film)
    summary={'session':SESSION,'stage':'RG1','frame_start':1,'frame_end':480,'frames_checked':480,'hits':sum(r['hits'] for r in film),'horde_wall_hits':sum(r['horde_wall_hits'] for r in film),'min_clearance_m':min(r['min_clearance_m'] for r in film),'squad_min_clearance_m':min(r['squad_min_clearance_m'] for r in film),'horde_min_clearance_m':min(r['horde_min_clearance_m'] for r in film),'collider_count':len(ns['colliders']),'method':'实际逐帧求值；胶囊对本段保留的8个路缘与14个护栏网格BVH最近距离，轴段自适应下界。道路内墙门家具沿用L3移除，路外街区本轮隐藏；非实体玩法锚点与可行走地面排除，名单见collision_scope.json。','min_horde_width_ratio':min(r['horde_width_ratio'] for r in film),'closest_squad_horde_gap_m_range':[min(r['closest_squad_horde_capsule_gap_m'] for r in film),max(r['closest_squad_horde_capsule_gap_m'] for r in film)],'end_frame_481':rows[-1],'hit_details':ns['hit_details']}
    (W/'qa/K2_007A01_rg1_collision_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    camlock=json.loads((W/'ref/l3/camera_plan.json').read_text(encoding='utf-8'))
    records=[]
    for shot in camlock['shots'][:4]:
        for tag in ['start','still','end']:
            lock=shot[tag];f=round(lock['time_s']*30)+1;actual=ns['path'][f-1]['camera']
            loc=[a-b for a,b in zip(actual['location'],lock['location'])]
            rot=[a-b for a,b in zip(actual['rotation_euler_rad'],lock['rotation_euler_rad'])]
            records.append({'shot':shot['shot'],'sample':tag,'frame':f,'time_s':lock['time_s'],'location_delta_m':loc,'location_delta_norm_m':math.sqrt(sum(v*v for v in loc)),'rotation_delta_rad':rot,'rotation_max_abs_deg':max(abs(v)*180/math.pi for v in rot),'lens_delta_mm':actual['lens_mm']-lock['lens_mm'],'actual':actual})
    observed_types=sorted({p['camera']['type'] for p in ns['path']})
    observed_names=sorted({p['camera'].get('object',camlock['camera_object']) for p in ns['path']})
    marker_cameras=[{'frame':m.frame,'camera':m.camera.name} for m in s.timeline_markers if m.camera and 1<=m.frame<=481]
    assert observed_types==[camlock['projection']] and observed_names==[camlock['camera_object']] and not marker_cameras
    (W/'qa/camera_vs_l3.json').write_text(json.dumps({'session':SESSION,'projection':observed_types[0],'camera_objects':observed_names,'camera_marker_bindings':marker_cameras,'camera_cut_count':len(observed_names)-1,'camera_plan_sha256':hashlib.sha256((W/'ref/l3/camera_plan.json').read_bytes()).hexdigest(),'samples':records,'max_location_delta_m':max(r['location_delta_norm_m'] for r in records),'max_rotation_delta_deg':max(r['rotation_max_abs_deg'] for r in records),'max_lens_delta_mm':max(abs(r['lens_delta_mm']) for r in records)},ensure_ascii=False,indent=2),encoding='utf-8')
    end={'session':SESSION,'stage':'RG1','frame':481,'time_s':16.0,**ns['path'][480]['camera']}
    (W/'qa/camera_end_16s.json').write_text(json.dumps(end,ensure_ascii=False,indent=2),encoding='utf-8')
    changes=[];last=None
    for r in rows:
        if r['squad_count']!=last:changes.append({'frame':r['frame'],'time_s':r['time_s'],'count':r['squad_count']});last=r['squad_count']
    squadlock=json.loads((W/'ref/l3/squad_timeline.json').read_text(encoding='utf-8'))
    expected=[{'frame':1,'time_s':0,'count':squadlock['counts'][0]['count']}]
    expected += [{'frame':e['layout_frame'],'time_s':(e['layout_frame']-1)/30,'count':e['count_after']} for e in squadlock['events'] if 'count_before' in e and e.get('layout_frame',99999)<=481]
    (W/'qa/squad_vs_l3.json').write_text(json.dumps({'session':SESSION,'squad_timeline_sha256':hashlib.sha256((W/'ref/l3/squad_timeline.json').read_bytes()).hexdigest(),'events_actual':changes,'events_l3':expected,'match':changes==expected,'semantic_beats_s':[0,.65,13.65],'frame_quantization_delta_s':[0,20/30-.65,410/30-13.65],'max_count_this_segment':max(r['squad_count'] for r in rows),'note':'沿用L3第21与411帧；0.65和13.65秒是语义拍点，30fps实际落帧为0.666667与13.666667秒。21.65秒增加三人不在本段。'},ensure_ascii=False,indent=2),encoding='utf-8')
    (W/'qa/scene_geometry.json').write_text(json.dumps({'session':SESSION,'road_bounds':[[-147.58,22.348175048828125,.12],[110.11,36.441741943359375,.18]],'static_obstacles':ns['colliders'],'frames':ns['frame_geometry'],'path':ns['path']},ensure_ascii=False),encoding='utf-8')
    print(json.dumps({'collision':summary,'squad':changes,'camera_max_delta_m':max(r['location_delta_norm_m'] for r in records)},ensure_ascii=False))

ns.update({'initialize_checks':initialize,'process_frames':process_frames,'finalize_checks':finalize_checks})
