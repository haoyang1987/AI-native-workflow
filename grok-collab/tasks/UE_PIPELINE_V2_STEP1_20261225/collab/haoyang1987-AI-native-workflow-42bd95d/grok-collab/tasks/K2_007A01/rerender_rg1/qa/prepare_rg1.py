import bpy, json, pathlib, math, random, time
from mathutils import Vector

W = pathlib.Path(r'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1')
SESSION = '01a1cee6-5aa6-7d22-9cfb-79363352b744'
assert pathlib.Path(bpy.data.filepath) == W/'work/K2_007A01_rerender_rg1.blend'
assert bpy.app.background and bpy.app.version[:2] == (5,2)
ns = bpy.app.driver_namespace['k2_007_rg1']
s = bpy.context.scene
sr = bpy.data.objects['K2_L3_小队跟随根']
hr = bpy.data.objects['K2_L3_尸潮跟随根']
horde = sorted(hr.children, key=lambda o:o.name)
squad = sorted(sr.children, key=lambda o:o.name)
ns.update({'squad':squad,'horde':horde,'sr':sr,'hr':hr})

def bounds(o):
    vv = [o.matrix_world @ Vector(v) for v in o.bound_box]
    return [[min(v[i] for v in vv) for i in range(3)], [max(v[i] for v in vv) for i in range(3)]]

edits=[]
for o in list(s.objects):
    if o.type!='MESH' or o.hide_render or o.name.startswith('K2_'):
        continue
    bb=bounds(o)
    if bb[1][2] > .3 and (bb[1][1] <= 22.45 or bb[0][1]>=36.34):
        edits.append({'object':o.name,'action':'仅工作副本隐藏路外街区物件','bounds':bb,'previous_hide_render':False})
        o.hide_render=True

mat=bpy.data.materials.new('K2_RG1_路外空地灰')
mat.use_nodes=True
bsdf=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
bsdf.inputs['Base Color'].default_value=(.25,.25,.25,1)
bsdf.inputs['Roughness'].default_value=.95
mat.diffuse_color=(.25,.25,.25,1)
c=bpy.data.collections['K2_L3_连续道路布局']
for side,y in [('左',-27.65),('右',86.44)]:
    mesh=bpy.data.meshes.new('K2_RG1_路外空地'+side)
    mesh.from_pydata([(-160,y-50,.181),(112,y-50,.181),(112,y+50,.181),(-160,y+50,.181)],[],[(0,1,2,3)])
    o=bpy.data.objects.new(mesh.name,mesh);c.objects.link(o);o.data.materials.append(mat)
    edits.append({'object':o.name,'action':'护栏外新增无贴图灰色空地','bounds':bounds(o)})

hr.animation_data_clear()
hr.location=(0,29.39495849609375,0)
fc=hr.driver_add('location',0)
dr=fc.driver;dr.type='SCRIPTED'
v=dr.variables.new();v.name='sx';v.type='TRANSFORMS';v.targets[0].id=sr;v.targets[0].transform_type='LOC_X';v.targets[0].transform_space='WORLD_SPACE'
dr.expression='sx'

rng=random.Random(700701)
params=[]
for i,o in enumerate(horde):
    o.animation_data_clear()
    depth=rng.uniform(0,78)
    y=rng.uniform(-6.69,6.69)
    phase=rng.uniform(0,2*math.pi)
    frequency=rng.uniform(1.55,2.05)
    yaw=math.pi/2+rng.uniform(-.38,.38)
    front=1.35+rng.uniform(0,.95)
    speed=rng.uniform(2.25,2.65)
    # 每个实例独立相位，前端收缩回收、远端再进入，保持持续来流。
    d=f'(({depth:.7f}-{speed:.7f}*(frame-1)/30)%78)'
    stride=f'({frequency*2*math.pi/30:.7f}*(frame-1)+{phase:.7f})'
    exprs={('location',0):f'-{front:.7f}-{d}',
           ('location',1):f'{y:.7f}+.045*sin({stride}*.51)',
           ('location',2):f'.18+.024*(1+sin({stride}))',
           ('rotation_euler',2):f'{yaw:.7f}+.07*sin({stride})'}
    fade=f'min(1,max(0,{d}/.42),max(0,(78-{d})/1.2))'
    for axis in range(3):exprs[('scale',axis)]=f'.57*{fade}'
    for (prop,idx),expr in exprs.items():
        f=o.driver_add(prop,idx);f.driver.type='SCRIPTED';f.driver.expression=expr
    o['rg1_depth0']=depth;o['rg1_phase']=phase;o['rg1_speed']=speed;o['rg1_front_gap']=front
    params.append({'name':o.name,'depth0':depth,'lane_y':y,'phase':phase,'frequency':frequency,'speed':speed,'front_gap':front})

s.frame_start=1;s.frame_end=480;s.render.fps=30;s.render.fps_base=1
s.render.resolution_x=720;s.render.resolution_y=900;s.render.resolution_percentage=100
s.render.use_compositing=False;s.render.use_sequencer=False
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.render.film_transparent=False
for vl in s.view_layers:
    vl.use_pass_cryptomatte_object=False;vl.use_pass_cryptomatte_material=False;vl.use_pass_cryptomatte_asset=False
for m in bpy.data.materials:
    if m.use_nodes:
        assert all(n.type!='TEX_IMAGE' for n in m.node_tree.nodes), m.name

report={'session':SESSION,'stage':'RG1','instance_count':len(horde),'walk_action_found':False,
        'animation_method':'现有C18骷髅网格整体位移加轻微起伏；各实例独立速度、朝向和步幅相位；抵近前沿后短距缩小回收，在远端重新进入。',
        'ragged_front_gap_m':[1.35,2.30],'approach_relative_speed_mps':[2.25,2.65],
        'bob_range_m':[0,.048],'road_width_m':14.09356689453125,
        'camera_changed':False,'squad_changed':False,'library_registered':False,
        'roadside_edits':edits,'parameters':params}
(W/'qa/rg1_edits.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
ns['edits']=report
s.frame_set(61)
print(json.dumps({'instances':len(horde),'roadside_edits':len(edits),'drivers':sum(len(o.animation_data.drivers) for o in horde),'visible_nonl3_near_corridor':[(o.name,bounds(o)) for o in s.objects if o.type=='MESH' and not o.hide_render and not o.name.startswith('K2_') and bounds(o)[1][2]>.3 and bounds(o)[1][1]>22.3 and bounds(o)[0][1]<36.5]},ensure_ascii=False))
