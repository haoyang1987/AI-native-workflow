"""Convert the approved v0.2 character inputs to the two bundled glTF assets."""
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

root = Path(__file__).resolve().parents[1]
raw = root / 'assets_raw_k2'
out = Path(sys.argv[-1]).resolve()
out.mkdir(parents=True, exist_ok=True)


def new_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.render.fps = 30


def load(file):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=str(raw / file), use_image_search=False)
    return [obj for obj in bpy.context.scene.objects if obj not in before]


def material(mesh, name, file):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Roughness'].default_value = 0.84
    texture = mat.node_tree.nodes.new('ShaderNodeTexImage')
    texture.image = bpy.data.images.load(str(raw / file))
    mat.node_tree.links.new(texture.outputs['Color'], shader.inputs['Base Color'])
    mesh.data.materials.clear()
    mesh.data.materials.append(mat)
    for face in mesh.data.polygons:
        face.material_index = 0


def write_gltf(file, objects, animations=False):
    bpy.ops.object.select_all(action='DESELECT')
    for obj in objects:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.export_scene.gltf(filepath=str(out / file), export_format='GLB', use_selection=True,
                            export_animations=animations, export_animation_mode='NLA_TRACKS',
                            export_frame_range=False, export_yup=True, export_lights=False)


def minmax(mesh, evaluated=False):
    if evaluated:
        mesh = mesh.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [mesh.matrix_world @ vert.co for vert in mesh.data.vertices]
    return [[min(v[i] for v in points) for i in range(3)],
            [max(v[i] for v in points) for i in range(3)]]


def strip_motion(action, slot):
    from bpy_extras.anim_utils import action_get_channelbag_for_slot
    bag = action_get_channelbag_for_slot(action, slot)
    if bag is None:
        raise RuntimeError('Missing animation channels for ' + action.name)
    # This world root is in Blender armature space. Keep any vertical offset
    # and the authored pelvis pose on Root_M.
    paths = ['location', 'rotation_euler', 'rotation_quaternion', 'scale',
             'pose.bones["DeformationSystem"].location']
    for curve in list(bag.fcurves):
        if curve.data_path in paths[:-1] or (curve.data_path == paths[-1] and curve.array_index in (0, 2)):
            bag.fcurves.remove(curve)


def hero():
    new_scene()
    selected = load('SKL-0052_zhujiao_Rig_mesh.fbx')
    rig = next(x for x in selected if x.type == 'ARMATURE')
    mesh = next(x for x in selected if x.type == 'MESH')
    rig_world = rig.matrix_world.copy()
    rig.parent = None
    rig.matrix_world = rig_world
    rig.name = 'SKL-0052'
    mesh.name = 'K2 Plaid Hero'
    material(mesh, 'npc_man_01_d', 'npc_man_01_d.png')
    bpy.context.view_layer.update()
    rest = minmax(mesh, True)

    motion = []
    for name, fbx in [('idle', 'ANM-0089_hero_idle.fbx'), ('run', 'ANM-0088_hero_run.fbx')]:
        src = next(x for x in load(fbx) if x.type == 'ARMATURE')
        if set(src.data.bones.keys()) != set(rig.data.bones.keys()):
            raise RuntimeError('Unexpected animation bone set for ' + fbx)
        worst = max(abs(a - b) for bone in rig.data.bones
                    for row_a, row_b in zip(bone.matrix_local, src.data.bones[bone.name].matrix_local)
                    for a, b in zip(row_a, row_b))
        if worst > 0.01:
            raise RuntimeError('Unexpected animation bind basis for ' + fbx + ': ' + str(worst))
        action = src.animation_data.action
        slot = src.animation_data.action_slot
        action.name = name
        strip_motion(action, slot)
        motion.append((name, action, slot, list(action.frame_range), worst))
        src.hide_render = True

    rig.animation_data_create()
    animation = rig.animation_data
    idle_bounds = None
    for name, action, slot, frames, _ in motion:
        animation.action = action
        animation.action_slot = slot
        bpy.context.scene.frame_set(round(frames[0]))
        if name == 'idle':
            idle_bounds = minmax(mesh, True)
        animation.action = None
        track = animation.nla_tracks.new()
        track.name = name
        clip = track.strips.new(name, round(frames[0]), action)
        clip.action_slot = slot
        track.mute = True

    for track in animation.nla_tracks:
        track.mute = False
    write_gltf('hero.glb', [rig, mesh], True)
    return {'bind_bounds_blender_m': rest, 'idle_first_bounds_blender_m': idle_bounds,
            'clips': {name: {'frames': frames, 'max_bind_difference': worst}
                      for name, _, _, frames, worst in motion}}


def smooth(start, end, value):
    t = min(1.0, max(0.0, (value - start) / (end - start)))
    return t * t * (3 - 2 * t)


def bent_arm(point, side, waving):
    # These landmarks are measured on the static CHR-0074 LOD0 in meters.
    shoulder, elbow, wrist = (Vector(p) for p in (
        (side * 0.16, -0.02, 1.13), (side * 0.323, -0.028, 0.925),
        (side * 0.47, -0.111, 0.735)))
    high = Vector((side * 0.155, -0.165, 0.745))
    middle = Vector((side * (0.217 if waving else 0.247), -0.213, 0.837 if waving else 0.565))
    low = Vector((side * (0.275 if waving else 0.138), -0.224, 1.046 if waving else 0.592))
    upper_axis = elbow - shoulder
    lower_axis = wrist - elbow
    upper_turn = upper_axis.rotation_difference(middle - high)
    lower_turn = lower_axis.rotation_difference(low - middle)
    a = middle + upper_turn @ (point - elbow)
    b = middle + lower_turn @ (point - elbow)
    weight = smooth(-0.058, 0.067, (point - elbow).dot((wrist - shoulder).normalized()))
    return a.lerp(b, weight)


def crouched(point, waving=False):
    x, y, z = point
    # Compress the bend below the pelvis and carry the upper body down as
    # a unit. Knees move forward, the original boot soles stay grounded.
    hip_drop = 0.59 * smooth(0.045, 0.86, z)
    knee = 0.18 * smooth(0.04, 0.38, z) * (1 - smooth(0.45, 0.82, z))
    forward = -y + knee + 0.075 * smooth(0.67, 1.48, z)
    body = Vector((x, -min(0.300, forward), z - hip_drop))
    side = 1 if x >= 0 else -1
    # The shoulder transition excludes the hair and the equipment behind it.
    influence = smooth(0.147, 0.26, abs(x)) * smooth(0.57, 0.68, z) * (1 - smooth(1.14, 1.28, z))
    pose = body.lerp(bent_arm(point, side, waving and side == 1), influence)
    pose.y = max(-0.300, pose.y)
    if waving and side == 1:
        if pose.x > 0.37:
            pose.x = 0.37 + 0.075 * math.tanh((pose.x - 0.37) / 0.075)
        pose.z -= influence * 0.017 * smooth(0.99, 1.17, pose.z)
    return pose


def survivor():
    new_scene()
    meshes = load('CHR-0074_hero_civilian_1.fbx')
    mesh = next(x for x in meshes if x.name == 'hero_civilian_1')
    mesh.name = 'CHR-0074'
    material(mesh, 'hero_civilian_1_d', 'CHR-0074_hero_civilian_1_d.png')
    lo, hi = minmax(mesh)
    # Keep the original low-poly LOD0 and atlas. A single uniform transform
    # brings the source centimeters into the in-game actor's local frame.
    # Skinning/posing uses the render mesh alone.
    unit = 1.78 / (hi[2] - lo[2])
    original = mesh.matrix_world.copy()
    mesh.matrix_world.identity()
    for vertex in mesh.data.vertices:
        x, y, z = original @ vertex.co
        vertex.co = (x * unit, y * unit, (z - lo[2]) * unit)

    info = {'source_bounds_blender_m': [lo, hi], 'standing_height_m': 1.78}
    if '--inspect' in sys.argv:
        verts = [tuple(v.co) for v in mesh.data.vertices]
        (out / 'survivor-vertices.json').write_text(json.dumps(verts), encoding='utf-8')
    mesh.shape_key_add(name='Basis')
    for name, waving in [('Shelter', False), ('Call', True)]:
        shape = mesh.shape_key_add(name=name)
        for vertex in mesh.data.vertices:
            shape.data[vertex.index].co = crouched(vertex.co, waving)
        coords = [v.co for v in shape.data]
        info[name] = [[min(v[i] for v in coords) for i in range(3)],
                      [max(v[i] for v in coords) for i in range(3)]]
    for name, stride in [('StepLeft', 1), ('StepRight', -1)]:
        shape = mesh.shape_key_add(name=name)
        for vertex in mesh.data.vertices:
            x, _, z = vertex.co
            amount = (1 if x >= 0 else -1) * stride * (1 - smooth(0.10, 0.64, z))
            shape.data[vertex.index].co = vertex.co + Vector((0, -0.115 * amount, 0.052 * max(0, amount)))
    write_gltf('survivor.glb', [mesh])
    return info


report = {'hero': hero(), 'survivor': survivor()}
(out / 'conversion.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
