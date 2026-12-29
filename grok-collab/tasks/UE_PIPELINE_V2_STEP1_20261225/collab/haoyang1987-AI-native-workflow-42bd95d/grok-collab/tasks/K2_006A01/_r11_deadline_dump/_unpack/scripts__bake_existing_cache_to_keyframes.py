"""Bake the recorded rigid-body result to animation, without simulation.

The LocRot conversion follows Blender 5.2.4 BakeToKeyframes. This strict variant
includes PASSIVE objects, retains every frame, and preserves non-LocRot channels.
The existing bone-parented kinematic handle retains its evaluated local channels.
"""
import bpy
import datetime
import json
import shutil
import sys
from pathlib import Path

import numpy as np
from mathutils import Matrix
from bpy_extras.anim_utils import action_get_channelbag_for_slot

W = Path(r'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11')
sys.path.insert(0, str(W / 'scripts'))
from verify_inputs import sha, write_json

pre_dir = W / 'qa/pre_keyframe_matrices'
sampling = json.loads((pre_dir / 'sampling.json').read_text(encoding='utf-8'))
records = json.loads((pre_dir / 'objects.json').read_text(encoding='utf-8'))
matrices = np.load(pre_dir / 'world_matrices.npy')
names = sampling['names']
scene = bpy.context.scene
world = scene.rigidbody_world
cache = world.point_cache
objects = [scene.objects[name] for name in names]
assert sampling['completed'] and sha(pre_dir / 'world_matrices.npy') == sampling['matrix_sha256']
assert sorted(obj.name for obj in world.collection.all_objects) == names
assert cache.is_baked and cache.use_disk_cache
assert all(obj.rigid_body is not None for obj in objects)
assert not (W / 'qa/post_keyframe_matrices.npy').exists(), 'Do not repeat conversion'


def curves_state(obj, exclude_locrot=False):
    if not obj.animation_data or not obj.animation_data.action:
        return []
    bag = action_get_channelbag_for_slot(obj.animation_data.action, obj.animation_data.action_slot)
    if bag is None:
        return []
    rows = []
    for curve in bag.fcurves:
        if exclude_locrot and curve.data_path in ('location', 'rotation_euler', 'rotation_quaternion', 'rotation_axis_angle'):
            continue
        rows.append({'path': curve.data_path, 'index': curve.array_index,
                     'points': [[*point.co, point.interpolation, *point.handle_left, *point.handle_right] for point in curve.keyframe_points]})
    return rows


nonlocrot_before = {obj.name: curves_state(obj, True) for obj in objects}
cache_before = {'is_baked': cache.is_baked, 'is_outdated': cache.is_outdated, 'use_disk_cache': cache.use_disk_cache}
backup = W / 'backups' / datetime.datetime.now().strftime('%Y%m%d_%H%M%S') / 'work/K2_006A01_greybox_g1_flail.blend'
backup.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(bpy.data.filepath, backup)

# Capture the sole bone-parented kinematic object's exact local animation.
# This preserves the existing Wrist_R attachment, including its animated scale.
parented = [obj for obj in objects if obj.parent]
assert all(obj.rigid_body.kinematic and obj.parent_type == 'BONE' for obj in parented)
local_channels = {}
for frame in range(1, 271):
    scene.frame_set(frame)
    assert cache.is_baked and cache.use_disk_cache
    local_channels[frame] = {obj.name: {'location': list(obj.location),
                                      'rotation_quaternion': list(obj.rotation_quaternion),
                                      'scale': list(obj.scale),
                                      'world_matches_pre': bool(np.array_equal(np.array(obj.matrix_world), matrices[frame - 1, names.index(obj.name)]))}
                             for obj in parented}
assert all(value['world_matches_pre'] for row in local_channels.values() for value in row.values())
write_json(pre_dir / 'bone_parent_local_channels.json', local_channels)
scene.frame_set(1)
roundtrip_errors = np.zeros((270, len(objects)), dtype=np.float64)


class R11BakeToKeyframes(bpy.types.Operator):
    bl_idname = 'rigidbody.r11_bake_to_keyframes'
    bl_label = 'Bake Existing Cache to Keyframes (F1-270, All Bodies)'

    def execute(self, context):
        for frame in range(1, 271):
            scene.frame_set(frame)
            assert cache.is_baked and cache.use_disk_cache
            for index, obj in enumerate(objects):
                matrix = Matrix(matrices[frame - 1, index].tolist())
                if obj.parent:
                    saved = local_channels[frame][obj.name]
                    obj.location = saved['location']
                    obj.rotation_quaternion = saved['rotation_quaternion']
                    rotation_path = 'rotation_quaternion'
                else:
                    obj.location = matrix.to_translation()
                    if obj.rotation_mode == 'QUATERNION':
                        rotation = matrix.to_quaternion()
                        if obj.rotation_quaternion.dot(rotation) < 0:
                            rotation = -rotation
                        obj.rotation_quaternion = rotation
                        rotation_path = 'rotation_quaternion'
                    elif obj.rotation_mode == 'AXIS_ANGLE':
                        axis, angle = matrix.to_quaternion().to_axis_angle()
                        obj.rotation_axis_angle = (angle, *axis)
                        rotation_path = 'rotation_axis_angle'
                    else:
                        obj.rotation_euler = matrix.to_euler(obj.rotation_mode, obj.rotation_euler)
                        rotation_path = 'rotation_euler'
                    rotation = obj.rotation_quaternion if rotation_path == 'rotation_quaternion' else obj.rotation_euler
                    if rotation_path == 'rotation_axis_angle':
                        rotation = matrix.to_quaternion()
                    reconstructed = Matrix.LocRotScale(obj.location, rotation, obj.scale)
                    roundtrip_errors[frame - 1, index] = np.max(np.abs(np.array(reconstructed) - matrices[frame - 1, index]))
                obj.keyframe_insert(data_path='location', frame=frame, group='LocRot')
                obj.keyframe_insert(data_path=rotation_path, frame=frame, group='LocRot')

        bpy.ops.object.select_all(action='DESELECT')
        for obj in objects:
            obj.select_set(True)
        context.view_layer.objects.active = objects[0]
        assert set(context.selected_objects) == set(objects)
        bpy.ops.rigidbody.objects_remove()
        for obj in objects:
            bag = action_get_channelbag_for_slot(obj.animation_data.action, obj.animation_data.action_slot)
            for curve in bag.fcurves:
                if curve.data_path in ('location', 'rotation_euler', 'rotation_quaternion', 'rotation_axis_angle'):
                    for point in curve.keyframe_points:
                        point.interpolation = 'LINEAR'
        scene.frame_set(1)
        return {'FINISHED'}


bpy.utils.register_class(R11BakeToKeyframes)
try:
    result = bpy.ops.rigidbody.r11_bake_to_keyframes()
finally:
    bpy.utils.unregister_class(R11BakeToKeyframes)

after = np.empty_like(matrices)
for frame in range(1, 271):
    scene.frame_set(frame)
    depsgraph = bpy.context.evaluated_depsgraph_get()
    for index, obj in enumerate(objects):
        after[frame - 1, index] = np.array(obj.evaluated_get(depsgraph).matrix_world)
np.save(W / 'qa/post_keyframe_matrices.npy', after)
np.save(W / 'qa/keyframe_decomposition_roundtrip_errors.npy', roundtrip_errors)
errors = np.max(np.abs(after - matrices), axis=(2, 3))
worst_frame, worst_object = np.unravel_index(np.argmax(errors), errors.shape)
nonlocrot_after = {obj.name: curves_state(obj, True) for obj in objects}
coverage = []
for obj in objects:
    curves = curves_state(obj)
    transform_curves = [curve for curve in curves if curve['path'] in ('location', 'rotation_euler', 'rotation_quaternion', 'rotation_axis_angle')]
    complete = bool(transform_curves) and all(set(range(1, 271)).issubset({int(point[0]) for point in curve['points']}) for curve in transform_curves)
    coverage.append({'name': obj.name, 'complete_270_locrot_keys': complete, 'rigid_body_removed': obj.rigid_body is None,
                     'max_matrix_error': float(np.max(errors[:, names.index(obj.name)]))})
max_error = float(np.max(errors))
roundtrip_max = float(np.max(roundtrip_errors))
# The measured reconstruction residual must be at float32 rounding scale.
# No tolerance is used to excuse trajectory, scale or parent-transform changes.
rounding_limit = 32 * float(np.finfo(np.float32).eps)
decomposition_explains_errors = bool(np.all(errors <= roundtrip_errors + 8 * np.finfo(np.float32).eps))
noise_accounted = decomposition_explains_errors and roundtrip_max <= rounding_limit
matches = max_error <= rounding_limit and roundtrip_max <= rounding_limit and noise_accounted
scene.frame_set(1)
skeleton = scene.objects['K2G1_Skeleton_06']
original_skeleton = next(row for row in records['actor_roots'] if row['name'] == skeleton.name)
write_json(W / 'qa/skeleton06_offset.json', {
    'object': skeleton.name, 'x_before': original_skeleton['location'][0], 'x_after': skeleton.location.x,
    'y_before': original_skeleton['location'][1], 'y_after': skeleton.location.y,
    'z_before': original_skeleton['location'][2], 'z_after': skeleton.location.z,
    'unchanged': list(skeleton.location) == original_skeleton['location'], 'offset_applied_m': [0, 0, 0],
})
report = {
    'performed': True, 'operator': 'rigidbody.r11_bake_to_keyframes', 'result': list(result),
    'source_operator': 'Blender 5.2.4 bl_operators.rigidbody.BakeToKeyframes',
    'adaptations': ['Include all ACTIVE and PASSIVE objects without changing rigid-body type',
                    'Use verified pre-sampled existing disk-cache matrices and preserve all F1-270 keys',
                    'Keep non-LocRot curves unchanged',
                    'Preserve exact cached kinematic handle local channels for the Wrist_R bone parent'],
    'generated_from_existing_cache': True, 'resimulated': False, 'hand_keyed': False,
    'frame_start': 1, 'frame_end': 270, 'frames': 270, 'object_count': len(objects), 'objects': coverage,
    'pre_matrices': str(pre_dir / 'world_matrices.npy'), 'pre_sha256': sha(pre_dir / 'world_matrices.npy'),
    'post_matrices': str(W / 'qa/post_keyframe_matrices.npy'), 'post_sha256': sha(W / 'qa/post_keyframe_matrices.npy'),
    'matrices_match': matches, 'pre_post_matrices_consistent': matches, 'max_matrix_error': max_error,
    'worst_object': names[worst_object], 'worst_frame': int(worst_frame + 1),
    'decomposition_roundtrip_max': roundtrip_max, 'numerical_noise_accounted': noise_accounted,
    'decomposition_explains_errors': decomposition_explains_errors,
    'maximum_permitted_float32_roundoff': rounding_limit,
    'non_locrot_curves_unchanged': nonlocrot_before == nonlocrot_after,
    'all_objects_removed_from_simulation': all(obj.rigid_body is None for obj in objects),
    'world_objects_remaining': [obj.name for obj in world.collection.all_objects],
    'cache_before': cache_before,
    'cache_after': {'is_baked': cache.is_baked, 'is_outdated': cache.is_outdated, 'use_disk_cache': cache.use_disk_cache},
    'blend_backup': str(backup), 'completed_at': datetime.datetime.now().astimezone().isoformat(),
}
write_json(W / 'qa/keyframe_bake.json', report)
bpy.ops.wm.save_as_mainfile(filepath=str(W / 'work/K2_006A01_greybox_g1_flail.blend'))
print(json.dumps({key: report[key] for key in ('matrices_match', 'object_count', 'max_matrix_error', 'worst_object', 'worst_frame', 'decomposition_roundtrip_max', 'numerical_noise_accounted', 'non_locrot_curves_unchanged', 'all_objects_removed_from_simulation', 'world_objects_remaining')}))
