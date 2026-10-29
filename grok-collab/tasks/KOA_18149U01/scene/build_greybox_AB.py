"""
KOA_18149U01 Greybox A (0-10s) + B (12-28 mapped to local 0-16s) + splice.
Blender 5.2 --background --factory-startup --python this_file
Soft-poly greyscale, open-top walls, modular, capsule hero. No Seedance.
"""
import bpy, math, os, json, sys
from mathutils import Vector, Euler

ROOT = os.environ.get('KOA_ROOT', r'C:\Users\Administrator\koa_18149u01')
OUT_A = os.path.join(ROOT, 'greybox')
OUT_B = os.path.join(ROOT, 'greybox_b')
OUT_S = os.path.join(ROOT, 'greybox')
SCENE_DIR = os.path.join(ROOT, 'scene')
LOG = os.path.join(ROOT, 'logs', 'blender_greybox.log')
os.makedirs(OUT_A, exist_ok=True)
os.makedirs(OUT_B, exist_ok=True)
os.makedirs(SCENE_DIR, exist_ok=True)

def log(msg):
    line = str(msg)
    print(line)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(line + '\n')


def encode_png_seq(seq_dir, mp4_path, fps=30):
    """Encode frame_####.png to H264 mp4 via ffmpeg."""
    import subprocess
    pattern = os.path.join(seq_dir, 'frame_%04d.png')
    cmd = [
        'ffmpeg', '-y', '-framerate', str(fps), '-i', pattern,
        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-an', mp4_path
    ]
    log('encode: ' + ' '.join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    log('ffmpeg rc=' + str(r.returncode))
    if r.returncode != 0:
        log(r.stderr[-2000:])
        raise RuntimeError('ffmpeg encode failed')
    log('encoded ' + mp4_path)

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    # ensure objects
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob, do_unlink=True)

def mat(name, rgba):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
    bsdf.inputs['Base Color'].default_value = rgba
    bsdf.inputs['Roughness'].default_value = 0.85
    if 'Specular IOR Level' in bsdf.inputs:
        bsdf.inputs['Specular IOR Level'].default_value = 0.1
    elif 'Specular' in bsdf.inputs:
        bsdf.inputs['Specular'].default_value = 0.1
    # emission for interact
    if rgba[3] < 0:  # hack unused
        pass
    nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    return m

def emit_mat(name, rgba, strength=3.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = rgba
    em.inputs['Strength'].default_value = strength
    nt.links.new(em.outputs['Emission'], out.inputs['Surface'])
    return m

def link_obj(ob, collection):
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    collection.objects.link(ob)

def ensure_coll(name):
    c = bpy.data.collections.get(name)
    if not c:
        c = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(c)
    return c

def add_box(name, loc, scale, material, coll):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material:
        if ob.data.materials:
            ob.data.materials[0] = material
        else:
            ob.data.materials.append(material)
    link_obj(ob, coll)
    return ob

def add_capsule(name, loc, height, radius, material, coll):
    # approximate capsule with cylinder + sphere
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=height*0.6, location=(loc[0], loc[1], loc[2]+height*0.45))
    body = bpy.context.active_object
    body.name = name + '_body'
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius*1.05, location=(loc[0], loc[1], loc[2]+height*0.85))
    head = bpy.context.active_object
    head.name = name + '_head'
    for ob in (body, head):
        if material:
            if ob.data.materials:
                ob.data.materials[0] = material
            else:
                ob.data.materials.append(material)
        link_obj(ob, coll)
    # parent head to body empty
    bpy.ops.object.empty_add(type='PLAIN_AXES', location=loc)
    root = bpy.context.active_object
    root.name = name
    link_obj(root, coll)
    body.parent = root
    head.parent = root
    body.location = (0, 0, height*0.45)
    head.location = (0, 0, height*0.85)
    return root

def set_key(ob, frame, loc=None):
    if loc is not None:
        ob.location = loc
        ob.keyframe_insert(data_path='location', frame=frame)

def setup_world_grey():
    world = bpy.data.worlds.new('WorldGrey')
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get('Background')
    if bg:
        bg.inputs['Color'].default_value = (0.08, 0.08, 0.09, 1)
        bg.inputs['Strength'].default_value = 0.6

def setup_render(fps=30, frame_end=300, res=None):
    if res is None:
        res = (1280, 720) if os.environ.get('KOA_FAST') == '1' else (1920, 1080)
    sc = bpy.context.scene
    # Blender 5.2: EEVEE_NEXT; image formats no longer include FFMPEG — render PNG then ffmpeg.
    try:
        sc.render.engine = 'BLENDER_EEVEE_NEXT'
    except Exception:
        try:
            sc.render.engine = 'BLENDER_EEVEE'
        except Exception:
            sc.render.engine = 'CYCLES'
    sc.frame_start = 1
    sc.frame_end = frame_end
    sc.render.fps = fps
    sc.render.resolution_x = res[0]
    sc.render.resolution_y = res[1]
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGB'
    sc.render.filepath = '//'  # set later

def add_sun():
    bpy.ops.object.light_add(type='SUN', location=(5, -5, 12))
    sun = bpy.context.active_object
    sun.name = 'SUN_KEY'
    sun.data.energy = 2.5
    sun.rotation_euler = Euler((math.radians(50), math.radians(0), math.radians(35)), 'XYZ')
    return sun

def add_spot_follow(target):
    bpy.ops.object.light_add(type='POINT', location=(0,0,3))
    lt = bpy.context.active_object
    lt.name = 'LIGHT_FOLLOW'
    lt.data.energy = 80
    lt.data.shadow_soft_size = 1.0
    # constraint
    c = lt.constraints.new(type='COPY_LOCATION')
    c.target = target
    c.use_offset = True
    lt.location = (0, 0, 2.8)
    return lt

def add_camera_iso(name='CAM_ISO'):
    bpy.ops.object.camera_add(location=(8, -8, 10))
    cam = bpy.context.active_object
    cam.name = name
    cam.data.type = 'ORTHO'
    cam.data.ortho_scale = 12.5
    cam.rotation_euler = Euler((math.radians(55), 0, math.radians(45)), 'XYZ')
    bpy.context.scene.camera = cam
    return cam

def track_to(cam, target):
    c = cam.constraints.new(type='TRACK_TO')
    c.target = target
    c.track_axis = 'TRACK_NEGATIVE_Z'
    c.up_axis = 'UP_Y'
    return c

# ---------------- BUILD A ----------------
def build_A():
    clear_scene()
    setup_world_grey()
    setup_render(fps=30, frame_end=300)
    M_WALL = mat('M_WALL', (0.78,0.78,0.78,1))
    M_FLOOR = mat('M_FLOOR', (0.58,0.58,0.58,1))
    M_PATH = mat('M_PATH', (0.52,0.52,0.52,1))
    M_PROP = mat('M_PROP', (0.25,0.25,0.25,1))
    M_HERO = mat('M_HERO', (0.55,0.55,0.58,1))
    M_ENEMY = mat('M_ENEMY', (0.35,0.35,0.35,1))
    M_INTER = emit_mat('M_INTER', (0.24,1.0,0.48,1), 4.0)
    M_FIRE = emit_mat('M_FIRE', (1.0,0.55,0.15,1), 6.0)

    COL_ENV = ensure_coll('COL_ENV')
    COL_ACTORS = ensure_coll('COL_ACTORS')
    COL_INTERACT = ensure_coll('COL_INTERACT')
    COL_FX = ensure_coll('COL_FX')

    # outdoor ground
    add_box('A_GROUND_OUT', (0, -4, -0.05), (10, 8, 0.1), M_PATH, COL_ENV)
    # indoor floor
    add_box('A_FLOOR_IN', (6, 2, -0.05), (12, 8, 0.1), M_FLOOR, COL_ENV)
    # fence
    for i in range(6):
        add_box(f'A_FENCE_{i}', (2.2, -6+i*1.2, 0.6), (0.08, 1.0, 1.2), M_PROP, COL_ENV)
    # trees proxies
    for i, loc in enumerate([(-1.5,-5,0), (-2.2,-3,0), (1.0,-6.5,0)]):
        add_box(f'A_TREE_{i}', (loc[0], loc[1], 1.0), (0.4,0.4,2.0), M_PROP, COL_ENV)

    # L building walls open-top (height 2.4)
    # corridor walls
    add_box('A_WALL_N', (6, 5.5, 1.2), (10, 0.25, 2.4), M_WALL, COL_ENV)
    add_box('A_WALL_S1', (3, -0.5, 1.2), (4, 0.25, 2.4), M_WALL, COL_ENV)
    add_box('A_WALL_S2', (9, 0.5, 1.2), (4, 0.25, 2.4), M_WALL, COL_ENV)
    add_box('A_WALL_W', (1.5, 2.5, 1.2), (0.25, 6, 2.4), M_WALL, COL_ENV)
    add_box('A_WALL_E', (11.5, 2.5, 1.2), (0.25, 5, 2.4), M_WALL, COL_ENV)
    # entry gap markers
    add_box('A_ENTRY_L', (1.5, -0.2, 1.2), (0.3, 0.3, 2.4), M_PROP, COL_ENV)
    add_box('A_ENTRY_R', (2.8, -0.2, 1.2), (0.3, 0.3, 2.4), M_PROP, COL_ENV)

    # props
    add_box('A_BENCH', (8.5, 4.5, 0.4), (1.8, 0.5, 0.8), M_PROP, COL_ENV)
    add_box('A_SHELF', (10.5, 3.5, 1.0), (0.6, 1.2, 2.0), M_PROP, COL_ENV)

    # loot chest
    chest = add_box('A_CHEST', (7.5, 3.2, 0.35), (0.8, 0.6, 0.7), M_INTER, COL_INTERACT)
    # chain door at end
    door = add_box('A_CHAIN_DOOR', (11.2, 2.5, 1.2), (0.2, 1.4, 2.2), M_INTER, COL_INTERACT)
    add_box('A_CHAIN_PROXY', (11.0, 2.5, 1.3), (0.15, 1.5, 0.2), M_INTER, COL_INTERACT)

    # fire proxy near entry
    fire = add_box('A_FIRE', (3.0, 0.8, 0.6), (0.5,0.5,1.2), M_FIRE, COL_FX)
    fire.hide_render = True
    fire.hide_viewport = True

    # hero
    hero = add_capsule('A_HERO', (0.0, -4.5, 0.0), 1.75, 0.28, M_HERO, COL_ACTORS)
    # enemies
    enemies = []
    for i, loc in enumerate([(5.5, 3.5, 0), (6.5, 4.0, 0), (4.8, 2.8, 0)]):
        e = add_capsule(f'A_ENEMY_{i}', loc, 1.4, 0.25, M_ENEMY, COL_ACTORS)
        enemies.append(e)

    cam = add_camera_iso('A_CAM')
    # camera empty follow
    bpy.ops.object.empty_add(type='PLAIN_AXES', location=(0,-4.5,1))
    cam_tgt = bpy.context.active_object
    cam_tgt.name = 'A_CAM_TARGET'
    link_obj(cam_tgt, COL_ACTORS)
    track_to(cam, cam_tgt)
    add_sun()
    add_spot_follow(hero)

    # animation path (frames 1-300 = 0-10s @30fps)
    # hero path points (world)
    path = [
        (1, (0.0, -4.5, 0.0)),
        (45, (1.5, -1.5, 0.0)),   # 1.5s near door
        (60, (3.0, 0.5, 0.0)),    # 2.0s enter
        (100, (5.0, 2.0, 0.0)),   # ~3.3s shoot
        (160, (6.5, 2.8, 0.0)),   # ~5.3s clear
        (210, (7.5, 3.2, 0.0)),   # 7.0s loot
        (270, (10.2, 2.5, 0.0)),  # 9.0s to door
        (300, (10.6, 2.5, 0.0)),  # 10s
    ]
    for fr, loc in path:
        set_key(hero, fr, loc)
        set_key(cam_tgt, fr, (loc[0], loc[1], 1.0))
        # camera location offset isometric
        set_key(cam, fr, (loc[0]+7.5, loc[1]-7.5, 10.0))

    # show fire briefly
    fire.hide_render = False
    fire.hide_viewport = False
    fire.keyframe_insert('hide_render', frame=50)
    fire.keyframe_insert('hide_viewport', frame=50)
    fire.hide_render = True
    fire.hide_viewport = True
    fire.keyframe_insert('hide_render', frame=85)
    fire.keyframe_insert('hide_viewport', frame=85)

    # enemies approach then sink (cleared)
    for i, e in enumerate(enemies):
        set_key(e, 55, (5.5+i*0.4, 3.8-i*0.2, 0))
        set_key(e, 140, (5.0+i*0.3, 2.5, 0))
        set_key(e, 170, (5.0+i*0.3, 2.5, -2.0))  # fall away

    # ortho scale keys
    cam.data.ortho_scale = 13.0
    cam.data.keyframe_insert('ortho_scale', frame=1)
    cam.data.ortho_scale = 12.0
    cam.data.keyframe_insert('ortho_scale', frame=100)
    cam.data.ortho_scale = 11.0
    cam.data.keyframe_insert('ortho_scale', frame=270)

    blend_path = os.path.join(SCENE_DIR, 'greybox_A.blend')
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    log(f'saved {blend_path}')

    # render PNG sequence then ffmpeg
    sc = bpy.context.scene
    seq = os.path.join(OUT_A, 'frames')
    os.makedirs(seq, exist_ok=True)
    sc.render.filepath = os.path.join(seq, 'frame_')
    if hasattr(sc, 'eevee'):
        try:
            sc.eevee.taa_render_samples = 8
        except Exception:
            pass
    log('render A start')
    bpy.ops.render.render(animation=True)
    mp4 = os.path.join(OUT_A, 'plate_main.mp4')
    encode_png_seq(seq, mp4, fps=30)
    log('render A done')
    return blend_path

# ---------------- BUILD B ----------------
def build_B():
    clear_scene()
    setup_world_grey()
    # B local timeline 16s = 12-28 source @30fps display (even if source 60fps)
    setup_render(fps=30, frame_end=360)  # 12s local = source 12-24s
    M_WALL = mat('M_WALL', (0.78,0.78,0.78,1))
    M_FLOOR = mat('M_FLOOR', (0.55,0.55,0.58,1))
    M_PROP = mat('M_PROP', (0.25,0.25,0.25,1))
    M_HERO = mat('M_HERO', (0.55,0.55,0.58,1))
    M_ENEMY = mat('M_ENEMY', (0.35,0.35,0.35,1))
    M_BOSS = mat('M_BOSS', (0.45,0.40,0.40,1))
    M_INTER = emit_mat('M_INTER', (0.24,1.0,0.48,1), 3.0)

    COL_ENV = ensure_coll('COL_ENV')
    COL_ACTORS = ensure_coll('COL_ACTORS')

    # atrium
    add_box('B_FLOOR_ATRIUM', (0, 0, -0.05), (14, 12, 0.1), M_FLOOR, COL_ENV)
    add_box('B_WALL_N', (0, 5.5, 1.2), (14, 0.3, 2.4), M_WALL, COL_ENV)
    add_box('B_WALL_S', (0, -5.5, 1.2), (14, 0.3, 2.4), M_WALL, COL_ENV)
    add_box('B_WALL_W', (-6.5, 0, 1.2), (0.3, 11, 2.4), M_WALL, COL_ENV)
    add_box('B_WALL_E', (6.5, 0, 1.2), (0.3, 8, 2.4), M_WALL, COL_ENV)
    add_box('B_CAGE', (-1.5, 0.5, 1.0), (2.0, 2.0, 2.0), M_PROP, COL_ENV)
    add_box('B_BENCH1', (-2, 4.5, 0.4), (2.0, 0.5, 0.8), M_PROP, COL_ENV)
    # corridor
    add_box('B_FLOOR_CORR', (10, 0, -0.05), (8, 4, 0.1), M_FLOOR, COL_ENV)
    add_box('B_CORR_N', (10, 1.8, 1.2), (8, 0.25, 2.4), M_WALL, COL_ENV)
    add_box('B_CORR_S', (10, -1.8, 1.2), (8, 0.25, 2.4), M_WALL, COL_ENV)
    # arena threshold
    add_box('B_FLOOR_ARENA', (20, 0, -0.05), (10, 10, 0.1), M_FLOOR, COL_ENV)
    add_box('B_ARENA_WALL', (20, 4.5, 1.2), (10, 0.3, 2.4), M_WALL, COL_ENV)
    boss = add_box('B_BOSS_PROXY', (22, 1.5, 1.5), (2.5, 2.5, 3.0), M_BOSS, COL_ACTORS)

    hero = add_capsule('B_HERO', (-4.0, -1.0, 0.0), 1.75, 0.28, M_HERO, COL_ACTORS)
    enemies=[]
    for i, loc in enumerate([(-5.5, 2.0, 0), (-5.0, 1.0, 0), (-4.5, 2.5, 0)]):
        enemies.append(add_capsule(f'B_ENEMY_{i}', loc, 1.3, 0.22, M_ENEMY, COL_ACTORS))

    # splice-in door marker (matches A chain door)
    add_box('B_SPLICE_DOOR', (-6.2, -1.0, 1.2), (0.2, 1.4, 2.2), M_INTER, COL_ENV)

    cam = add_camera_iso('B_CAM')
    bpy.ops.object.empty_add(type='PLAIN_AXES', location=(-4,-1,1))
    cam_tgt = bpy.context.active_object
    cam_tgt.name = 'B_CAM_TARGET'
    link_obj(cam_tgt, COL_ACTORS)
    track_to(cam, cam_tgt)
    add_sun()
    add_spot_follow(hero)

    # path: atrium clear -> corridor -> arena threshold (16s)
    path = [
        (1, (-4.0, -1.0, 0.0)),     # splice in
        (60, (-2.0, 0.5, 0.0)),
        (150, (1.0, 0.0, 0.0)),     # ~5s clear atrium
        (240, (8.0, 0.0, 0.0)),     # corridor
        (360, (14.0, 0.0, 0.0)),
        (360, (16.0, 0.5, 0.0)),    # corridor/arena threshold
    ]
    for fr, loc in path:
        set_key(hero, fr, loc)
        set_key(cam_tgt, fr, (loc[0], loc[1], 1.0))
        set_key(cam, fr, (loc[0]+7.5, loc[1]-7.5, 10.0))

    for i,e in enumerate(enemies):
        set_key(e, 30, (-5.5+i*0.3, 2.0-i*0.3, 0))
        set_key(e, 140, (-1.0, 0.5, 0))
        set_key(e, 180, (-1.0, 0.5, -2.0))

    blend_path = os.path.join(SCENE_DIR, 'greybox_B.blend')
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    log(f'saved {blend_path}')
    sc = bpy.context.scene
    seq = os.path.join(OUT_B, 'frames')
    os.makedirs(seq, exist_ok=True)
    sc.render.filepath = os.path.join(seq, 'frame_')
    if hasattr(sc, 'eevee'):
        try:
            sc.eevee.taa_render_samples = 8
        except Exception:
            pass
    log('render B start')
    bpy.ops.render.render(animation=True)
    mp4 = os.path.join(OUT_B, 'plate_main.mp4')
    encode_png_seq(seq, mp4, fps=30)
    log('render B done')
    return blend_path

def main():
    open(LOG, 'w', encoding='utf-8').write('start\n')
    mode = 'AB'
    if '--' in sys.argv:
        args = sys.argv[sys.argv.index('--')+1:]
        if args:
            mode = args[0]
    log(f'mode={mode} root={ROOT}')
    if mode in ('A','AB'):
        build_A()
    if mode in ('B','AB'):
        build_B()
    log('ALL_DONE')

if __name__ == '__main__':
    main()
