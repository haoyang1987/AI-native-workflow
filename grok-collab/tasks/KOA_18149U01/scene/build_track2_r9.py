"""
Track2: greybox on K2_SCN01 r9 assembled base (must open verified blend).
Does NOT modify base file in-place permanently; saves copies under track2/scene.
Blender 5.2 --background --factory-startup --python this -- A|B|AB
"""
import bpy, math, os, sys, json, subprocess
from mathutils import Vector, Euler

ROOT = os.environ.get('KOA_ROOT', r'C:\Users\Administrator\koa_18149u01')
BASE = os.path.join(ROOT, 'base', 'K2_SCN01_assembled_v3e_r9.blend')
EXPECT = 'DD325ECD673F4404AC8D58695F8DEBDCDC03703E4FC4253FE68CECA817DFD13B'
OUT_A = os.path.join(ROOT, 'track2', 'greybox_A')
OUT_B = os.path.join(ROOT, 'track2', 'greybox_B')
SCENE = os.path.join(ROOT, 'track2', 'scene')
LOG = os.path.join(ROOT, 'logs', 'blender_track2.log')
for d in (OUT_A, OUT_B, SCENE):
    os.makedirs(d, exist_ok=True)

def log(m):
    print(m)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(str(m)+'\n')

def sha256(path):
    import hashlib
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for c in iter(lambda:f.read(1<<20), b''):
            h.update(c)
    return h.hexdigest().upper()

def encode_png_seq(seq_dir, mp4_path, fps=30):
    pattern = os.path.join(seq_dir, 'frame_%04d.png')
    cmd = ['ffmpeg','-y','-framerate',str(fps),'-i',pattern,'-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-an',mp4_path]
    log('encode: '+' '.join(cmd))
    r=subprocess.run(cmd, capture_output=True, text=True)
    log('ffmpeg rc='+str(r.returncode))
    if r.returncode!=0:
        log(r.stderr[-2000:])
        raise RuntimeError('ffmpeg failed')

def ensure_coll(name):
    c=bpy.data.collections.get(name)
    if not c:
        c=bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(c)
    return c

def mat(name, rgba):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes=True
    nt=m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out=nt.nodes.new('ShaderNodeOutputMaterial')
    bsdf=nt.nodes.new('ShaderNodeBsdfPrincipled')
    bsdf.inputs['Base Color'].default_value=rgba
    bsdf.inputs['Roughness'].default_value=0.85
    nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    return m

def emit_mat(name, rgba, strength=3.0):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes=True
    nt=m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out=nt.nodes.new('ShaderNodeOutputMaterial')
    em=nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value=rgba
    em.inputs['Strength'].default_value=strength
    nt.links.new(em.outputs['Emission'], out.inputs['Surface'])
    return m

def link_obj(ob, coll):
    for c in list(ob.users_collection): c.objects.unlink(ob)
    coll.objects.link(ob)

def add_box(name, loc, scale, material, coll):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    ob=bpy.context.active_object; ob.name=name; ob.scale=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if ob.data.materials: ob.data.materials[0]=material
    else: ob.data.materials.append(material)
    link_obj(ob, coll); return ob

def add_capsule(name, loc, height, radius, material, coll):
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=height*0.6, location=(loc[0],loc[1],loc[2]+height*0.45))
    body=bpy.context.active_object; body.name=name+'_body'
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius*1.05, location=(loc[0],loc[1],loc[2]+height*0.85))
    head=bpy.context.active_object; head.name=name+'_head'
    for ob in (body, head):
        if ob.data.materials: ob.data.materials[0]=material
        else: ob.data.materials.append(material)
        link_obj(ob, coll)
    bpy.ops.object.empty_add(type='PLAIN_AXES', location=loc)
    root=bpy.context.active_object; root.name=name; link_obj(root, coll)
    body.parent=root; head.parent=root
    body.location=(0,0,height*0.45); head.location=(0,0,height*0.85)
    return root

def set_key(ob, frame, loc=None):
    if loc is not None:
        ob.location=loc
        ob.keyframe_insert(data_path='location', frame=frame)

def setup_render(frame_end, res=None):
    if res is None:
        res=(1280,720) if os.environ.get('KOA_FAST','1')=='1' else (1920,1080)
    sc=bpy.context.scene
    try: sc.render.engine='BLENDER_EEVEE_NEXT'
    except Exception:
        try: sc.render.engine='BLENDER_EEVEE'
        except Exception: sc.render.engine='CYCLES'
    sc.frame_start=1; sc.frame_end=frame_end; sc.render.fps=30
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage=100
    sc.render.image_settings.file_format='PNG'
    sc.render.image_settings.color_mode='RGB'
    if hasattr(sc,'eevee'):
        try: sc.eevee.taa_render_samples=8
        except Exception: pass

def open_base():
    if not os.path.exists(BASE):
        raise FileNotFoundError(BASE)
    h=sha256(BASE)
    log(f'base_sha={h}')
    if h!=EXPECT:
        raise RuntimeError(f'base SHA mismatch got {h} expect {EXPECT}')
    bpy.ops.wm.open_mainfile(filepath=BASE)
    log(f'opened {BASE}')
    # never write back to base path
    return h

def clear_overlay():
    # remove previous KOA overlay if re-run on a saved track2 blend
    for name in list(bpy.data.collections.keys()):
        if name.startswith('COL_KOA'):
            coll=bpy.data.collections[name]
            for ob in list(coll.objects):
                bpy.data.objects.remove(ob, do_unlink=True)
            bpy.data.collections.remove(coll)

def get_or_make_cam():
    cam=bpy.data.objects.get('CAM_KOA')
    if cam is None:
        bpy.ops.object.camera_add(location=(20,-5,18))
        cam=bpy.context.active_object
        cam.name='CAM_KOA'
    cam.data.type='ORTHO'
    cam.data.ortho_scale=28.0
    cam.rotation_euler=Euler((math.radians(55),0,math.radians(-20)),'XYZ')
    bpy.context.scene.camera=cam
    return cam

def build_A():
    open(LOG,'w',encoding='utf-8').write('track2 A start\n')
    open_base()
    clear_overlay()
    setup_render(300)
    COL=ensure_coll('COL_KOA_A')
    M_HERO=mat('KOA_HERO',(0.55,0.55,0.58,1))
    M_ENEMY=mat('KOA_ENEMY',(0.35,0.35,0.35,1))
    M_INTER=emit_mat('KOA_INTER',(0.24,1.0,0.48,1),4.0)
    M_PROP=mat('KOA_PROP',(0.25,0.25,0.25,1))

    # Map 18149 0-10s onto r9: south road approach -> police entry-ish -> yard path -> chain-door proxy near east
    # Using world anchors near SOUTH entry / police / north-east houses from r9 plan.
    hero=add_capsule('KOA_HERO', (17.0, -1.0, 0.0), 1.75, 0.28, M_HERO, COL)
    enemies=[]
    for i,loc in enumerate([(10.0,20.0,0),(11.0,21.0,0),(9.5,19.5,0)]):
        enemies.append(add_capsule(f'KOA_ENEMY_{i}', loc, 1.4, 0.25, M_ENEMY, COL))
    chest=add_box('KOA_CHEST', (12.0, 22.5, 0.35), (0.8,0.6,0.7), M_INTER, COL)
    door=add_box('KOA_CHAIN_DOOR', (29.0, 18.0, 1.2), (0.25,1.4,2.2), M_INTER, COL)

    cam=get_or_make_cam()
    bpy.ops.object.empty_add(type='PLAIN_AXES', location=(17,-1,1))
    tgt=bpy.context.active_object; tgt.name='KOA_CAM_TGT'; link_obj(tgt, COL)
    # clear old constraints
    cam.constraints.clear()
    c=cam.constraints.new(type='TRACK_TO'); c.target=tgt; c.track_axis='TRACK_NEGATIVE_Z'; c.up_axis='UP_Y'

    # path narrative on r9 street/buildings
    path=[
        (1, (17.0, -1.0, 0.0)),    # outdoor approach SOUTH
        (45, (14.0, 8.0, 0.0)),    # toward mid street
        (70, (11.0, 16.0, 0.0)),   # near police / indoor-ish
        (120, (10.5, 20.0, 0.0)),  # combat
        (180, (11.5, 22.0, 0.0)),  # clear
        (220, (12.0, 22.5, 0.0)),  # loot
        (270, (24.0, 19.0, 0.0)),  # move to chain door / east houses
        (300, (28.0, 18.2, 0.0)),  # splice pose
    ]
    for fr,loc in path:
        set_key(hero, fr, loc)
        set_key(tgt, fr, (loc[0], loc[1], 1.0))
        set_key(cam, fr, (loc[0]+10.0, loc[1]-12.0, 16.0))
        cam.data.ortho_scale=26.0 if fr<100 else 22.0
        cam.data.keyframe_insert('ortho_scale', frame=fr)

    for i,e in enumerate(enemies):
        set_key(e, 60, (10.0+i*0.4, 21.0-i*0.2, 0))
        set_key(e, 150, (10.5, 20.5, 0))
        set_key(e, 175, (10.5, 20.5, -2.0))

    blend=os.path.join(SCENE, 'track2_A_r9.blend')
    bpy.ops.wm.save_as_mainfile(filepath=blend)
    log('saved '+blend)
    seq=os.path.join(OUT_A,'frames'); os.makedirs(seq, exist_ok=True)
    bpy.context.scene.render.filepath=os.path.join(seq,'frame_')
    log('render A start')
    bpy.ops.render.render(animation=True)
    encode_png_seq(seq, os.path.join(OUT_A,'plate_main.mp4'))
    meta={'track':'2_r9_base','segment':'A','base_sha':EXPECT,'blend':blend,'duration_sec':10}
    open(os.path.join(OUT_A,'plate_meta.json'),'w',encoding='utf-8').write(json.dumps(meta,indent=2))
    log('render A done')

def build_B():
    open(LOG,'a',encoding='utf-8').write('track2 B start\n')
    open_base()
    clear_overlay()
    setup_render(360)  # 12s
    COL=ensure_coll('COL_KOA_B')
    M_HERO=mat('KOA_HERO',(0.55,0.55,0.58,1))
    M_ENEMY=mat('KOA_ENEMY',(0.35,0.35,0.35,1))
    M_BOSS=mat('KOA_BOSS',(0.45,0.40,0.40,1))
    M_INTER=emit_mat('KOA_INTER',(0.24,1.0,0.48,1),3.0)

    # B: splice-in near east houses / warehouse approach as next combat zone on r9 base
    hero=add_capsule('KOA_HERO', (28.0, 18.0, 0.0), 1.75, 0.28, M_HERO, COL)
    add_box('KOA_SPLICE_DOOR', (27.5, 18.0, 1.2), (0.2,1.4,2.2), M_INTER, COL)
    enemies=[]
    for i,loc in enumerate([(30.0,14.0,0),(31.0,13.0,0),(29.5,12.5,0)]):
        enemies.append(add_capsule(f'KOA_ENEMY_{i}', loc, 1.3, 0.22, M_ENEMY, COL))
    boss=add_box('KOA_BOSS', (34.0, 12.0, 1.5), (2.5,2.5,3.0), M_BOSS, COL)

    cam=get_or_make_cam()
    bpy.ops.object.empty_add(type='PLAIN_AXES', location=(28,18,1))
    tgt=bpy.context.active_object; tgt.name='KOA_CAM_TGT'; link_obj(tgt, COL)
    cam.constraints.clear()
    c=cam.constraints.new(type='TRACK_TO'); c.target=tgt; c.track_axis='TRACK_NEGATIVE_Z'; c.up_axis='UP_Y'

    path=[
        (1, (28.0, 18.0, 0.0)),     # splice in (matches A end)
        (90, (30.0, 15.0, 0.0)),    # atrium-like clear near warehouse
        (180, (31.5, 13.5, 0.0)),
        (270, (33.0, 12.5, 0.0)),   # corridor-ish push
        (360, (33.5, 12.2, 0.0)),   # boss threshold
    ]
    for fr,loc in path:
        set_key(hero, fr, loc)
        set_key(tgt, fr, (loc[0], loc[1], 1.0))
        set_key(cam, fr, (loc[0]+10.0, loc[1]-12.0, 16.0))
        cam.data.ortho_scale=24.0
        cam.data.keyframe_insert('ortho_scale', frame=fr)
    for i,e in enumerate(enemies):
        set_key(e, 30, (30.0+i*0.3, 14.0-i*0.3, 0))
        set_key(e, 140, (31.0, 13.5, 0))
        set_key(e, 170, (31.0, 13.5, -2.0))

    blend=os.path.join(SCENE, 'track2_B_r9.blend')
    bpy.ops.wm.save_as_mainfile(filepath=blend)
    log('saved '+blend)
    seq=os.path.join(OUT_B,'frames'); os.makedirs(seq, exist_ok=True)
    bpy.context.scene.render.filepath=os.path.join(seq,'frame_')
    log('render B start')
    bpy.ops.render.render(animation=True)
    encode_png_seq(seq, os.path.join(OUT_B,'plate_main.mp4'))
    meta={'track':'2_r9_base','segment':'B','base_sha':EXPECT,'blend':blend,'duration_sec':12,'maps_source':'12933_12_24'}
    open(os.path.join(OUT_B,'plate_meta.json'),'w',encoding='utf-8').write(json.dumps(meta,indent=2))
    log('render B done')

def main():
    mode='AB'
    if '--' in sys.argv:
        args=sys.argv[sys.argv.index('--')+1:]
        if args: mode=args[0]
    log(f'mode={mode}')
    if mode in ('A','AB'): build_A()
    if mode in ('B','AB'): build_B()
    log('TRACK2_ALL_DONE')

if __name__=='__main__':
    main()
