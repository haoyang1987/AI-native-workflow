import bpy, json, math, pathlib, types
from mathutils import Matrix
W=pathlib.Path(r'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1')
ns=bpy.app.driver_namespace['k2_007_rg1']
proof={'session':'01a1cee6-5aa6-7d22-9cfb-79363352b744','actors':[],'colliders':[],'parents':[],'camera':{}}
for p in [ns['sr'],ns['hr']]:
    assert not p.parent and not p.constraints
    assert max(abs(v-1) for v in p.scale)<1e-6 and max(abs(v) for v in p.rotation_euler)<1e-6
    proof['parents'].append({'name':p.name,'scale':list(p.scale),'rotation':list(p.rotation_euler),'constraints':0})
for kind,objs,radius,height in [('horde',ns['horde'],.28,.855),('squad',ns['squad'],.36,1.026)]:
    distinct={o.data for o in objs}
    for o in objs:
        assert not o.modifiers and not o.constraints
        assert abs(o.rotation_euler.x)<1e-6 and abs(o.rotation_euler.y)<1e-6
        assert max(o.scale)-min(o.scale)<1e-6
        assert any(c.name=='K2_L3_连续道路布局' and not c.hide_render for c in o.users_collection)
    for mesh in distinct:
        blocks=list(mesh.shape_keys.key_blocks) if mesh.shape_keys else []
        lists=[k.data for k in blocks] if blocks else [mesh.vertices]
        maxd=max(math.sqrt((v.co.x*.57)**2+(v.co.y*.57)**2+(v.co.z*.57-min(height-.10,max(.08,v.co.z*.57)))**2) for vs in lists for v in vs)
        assert maxd<radius,(mesh.name,maxd)
        curves=[]
        if blocks:
            assert len(blocks)==2
            action=mesh.shape_keys.animation_data.action if mesh.shape_keys.animation_data else None
            if action:
                for layer in action.layers:
                    for strip in layer.strips:
                        for bag in strip.channelbags:
                            for fc in bag.fcurves:
                                if fc.data_path.startswith('key_blocks'):
                                    values=[fc.evaluate(f) for f in range(1,482)]
                                    assert min(values)>=0 and max(values)<=1
                                    curves.append({'path':fc.data_path,'min_1_481':min(values),'max_1_481':max(values)})
            else:assert 0<=blocks[1].value<=1
        proof['actors'].append({'kind':kind,'mesh':mesh.name,'shape_blocks':len(blocks),'max_all_shape_vertex_distance_m':maxd,'capsule_radius_m':radius,'shape_curve_bounds':curves})
for rec in ns['colliders']:
    o=bpy.data.objects[rec['name']]
    assert not o.animation_data and not o.constraints and not o.parent and not o.data.animation_data and not o.data.shape_keys
    assert all(m.type=='BEVEL' for m in o.modifiers)
    proof['colliders'].append({'name':o.name,'static':True,'modifiers':[m.type for m in o.modifiers]})
assert not [m for m in bpy.context.scene.timeline_markers if m.camera]
assert bpy.context.scene.camera.name=='K2_L3_纵向连续透视'
assert bpy.context.scene.camera.data.type=='PERSP'
proof['camera']={'object':bpy.context.scene.camera.name,'type':bpy.context.scene.camera.data.type,'camera_marker_bindings':[],'camera_name_animation_supported':False}
# 半径增加后的既有帧直接使用已保存的实测位置重新检测；不改场景、不重放尸潮计算。
for row,path in zip(ns['rows'],ns['path']):
    sm=999.;hits=0
    for q in path['squad']:
        o=types.SimpleNamespace(scale=(.57,.57,.57),matrix_world=Matrix.Translation(q['location']))
        d=ns['capsule_clearance'](o,.36,1.026);sm=min(sm,d);hits+=int(d<0);q['radius']=.36
    row['squad_min_clearance_m']=sm;row['hits']=hits
    row['min_clearance_m']=min(sm,row['horde_min_clearance_m'])
    row['closest_squad_horde_capsule_gap_m']-=.02
for g in ns['frame_geometry']:
    for q in g['squad']:q['radius']=.36
scope=json.loads((W/'qa/collision_scope.json').read_text(encoding='utf-8'))
scope['capsule_enclosure']=proof['actors'];scope['geometry_proof']='qa/geometry_proofs.json'
(W/'qa/collision_scope.json').write_text(json.dumps(scope,ensure_ascii=False,indent=2),encoding='utf-8')
(W/'qa/geometry_proofs.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'shape_enclosure_verified':True,'static_colliders':len(proof['colliders']),'squad_rechecked_frames':len(ns['rows']),'squad_hits':sum(r['hits'] for r in ns['rows'])}))
