import bpy
import collections
import datetime
import hashlib
import inspect
import json
import sys
from pathlib import Path

import numpy as np
from bl_operators.rigidbody import BakeToKeyframes

W = Path(r'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r11')
sys.path.insert(0, str(W / 'scripts'))
from verify_inputs import sha, write_json

scene = bpy.context.scene
world = scene.rigidbody_world
cache = world.point_cache
assert bpy.app.version[:3] == (5, 2, 4)
assert Path(bpy.data.filepath).resolve() == (W / 'work/K2_006A01_greybox_g1_flail.blend').resolve()
assert cache.is_baked and cache.use_disk_cache
assert scene.frame_current == 1
target = W / 'qa/pre_keyframe_matrices'
target.mkdir(parents=True, exist_ok=True)
assert not (target / 'world_matrices.npy').exists(), 'Preserve any existing baseline before another sample'

detector_path = W / 'ref/collision_validator/r6_collision.py'
assert sha(detector_path) == '3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902'
detector = {'__name__': 'r11_pre_detector', '__file__': str(detector_path)}
exec(compile(detector_path.read_text(encoding='utf-8-sig'), str(detector_path), 'exec'), detector)
objects = sorted(world.collection.all_objects, key=lambda obj: obj.name)
assert len(objects) == 171 and all(obj.rigid_body for obj in objects)
obstacles = sorted((obj for obj in scene.objects if obj.type == 'MESH'
                    and obj.name.startswith(detector['_R6_STATIC_PREFIXES'])
                    and not obj.name.startswith(detector['_R6_DYNAMIC_PREFIXES'])), key=lambda obj: obj.name)


def cache_state():
    return {key: getattr(cache, key) for key in ('is_baked', 'is_outdated', 'use_disk_cache', 'frame_start', 'frame_end', 'name', 'info')}


def rb_state(rb):
    if rb is None:
        return None
    return {'type': rb.type, 'enabled': rb.enabled, 'kinematic': rb.kinematic,
            'collision_collections': list(rb.collision_collections)}


def physics_values(rb):
    values = {}
    for prop in rb.bl_rna.properties:
        if prop.identifier == 'rna_type' or prop.type not in ('BOOLEAN', 'INT', 'FLOAT', 'ENUM', 'STRING'):
            continue
        value = getattr(rb, prop.identifier)
        values[prop.identifier] = list(value) if getattr(prop, 'is_array', False) else value
    return values


before_cache = cache_state()
records = [{'name': obj.name, 'type': obj.type, 'physics': physics_values(obj.rigid_body),
            'parent': obj.parent.name if obj.parent else None, 'parent_type': obj.parent_type,
            'parent_bone': obj.parent_bone, 'rotation_mode': obj.rotation_mode,
            'location': list(obj.location), 'rotation_euler': list(obj.rotation_euler),
            'rotation_quaternion': list(obj.rotation_quaternion), 'scale': list(obj.scale),
            'matrix_parent_inverse': [list(row) for row in obj.matrix_parent_inverse],
            'custom_properties': {key: str(obj[key]) for key in obj.keys()}}
           for obj in objects]
actor_roots = [obj for obj in scene.objects if obj.type == 'EMPTY' and str(obj.get('k2_role', '')).lower() in ('survivor', 'skeleton')]
frozen_actors = [{'name': obj.name, 'location': list(obj.location), 'matrix_world': [list(row) for row in obj.matrix_world]} for obj in actor_roots]
write_json(target / 'objects.json', {'objects': records, 'count': len(records), 'actor_roots': frozen_actors})
operator_source = inspect.getsource(BakeToKeyframes)
(target / 'blender_524_bake_to_keyframes_source.py').write_text(operator_source, encoding='utf-8', newline='\n')

matrices = np.empty((270, len(objects), 4, 4), dtype=np.float64)
obstacle_frames = []
original_matrix_max_difference = 0.0
cache_flags = []
for frame in range(1, 271):
    scene.frame_set(frame, subframe=0.0)
    depsgraph = bpy.context.evaluated_depsgraph_get()
    assert cache.is_baked and cache.use_disk_cache, f'Existing cache became unavailable at {frame}'
    for index, obj in enumerate(objects):
        evaluated = obj.evaluated_get(depsgraph)
        matrices[frame - 1, index] = np.array(evaluated.matrix_world)
        difference = np.max(np.abs(np.array(obj.matrix_world) - matrices[frame - 1, index]))
        original_matrix_max_difference = max(original_matrix_max_difference, float(difference))
    obstacle_states = {}
    for obj in obstacles:
        evaluated = obj.evaluated_get(depsgraph)
        obstacle_states[obj.name] = {'rigid_body': rb_state(evaluated.rigid_body),
                                     'hide_render': evaluated.hide_render,
                                     'exclusion': detector['_r6c_obstacle_exclusion'](evaluated)}
    obstacle_frames.append({'frame': frame, 'obstacles': obstacle_states})
    cache_flags.append({'frame': frame, **cache_state()})

np.save(target / 'world_matrices.npy', matrices)
write_json(target / 'obstacle_states.json', {'frames': obstacle_frames, 'source_detector_sha256': sha(detector_path)})
write_json(target / 'sampling.json', {
    'completed': True, 'sampled_at': datetime.datetime.now().astimezone().isoformat(),
    'frames': 270, 'frame_start': 1, 'frame_end': 270, 'objects_count': len(objects),
    'names': [obj.name for obj in objects], 'matrix_shape': list(matrices.shape),
    'matrix_dtype': str(matrices.dtype), 'matrix_sha256': sha(target / 'world_matrices.npy'),
    'cache_before': before_cache, 'cache_after': cache_state(), 'cache_flags': cache_flags,
    'original_vs_evaluated_max_difference': original_matrix_max_difference,
    'sampling_method': 'scene.frame_set over existing is_baked disk cache; no free/bake/resimulation operations',
    'resimulated': False, 'physics_changed': False,
})
scene.frame_set(1, subframe=0.0)
version_path = W / 'qa/blender_version.json'
version = json.loads(version_path.read_text(encoding='utf-8-sig'))
version.update({'bpy_version': bpy.app.version_string, 'bpy_version_tuple': list(bpy.app.version),
                'background': bpy.app.background, 'binary_path': bpy.app.binary_path,
                'blend_path': bpy.data.filepath, 'verified_at': datetime.datetime.now().astimezone().isoformat()})
write_json(version_path, version)
print(json.dumps({'sampled_frames': 270, 'sampled_objects': len(objects),
                  'types': dict(collections.Counter(obj.rigid_body.type for obj in objects)),
                  'original_vs_evaluated_max_difference': original_matrix_max_difference,
                  'actor_roots': frozen_actors, 'cache': cache_state()}, ensure_ascii=False))
