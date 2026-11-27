"""在本工程根目录运行 Blender --background --factory-startup --python-exit-code 1 --python evidence/conversion/convert_k2.py。"""
import hashlib
import json
import math
import pathlib
import struct
import tempfile

import bpy
from mathutils import Matrix, Vector

ROOT = pathlib.Path.cwd().resolve()
OUT = ROOT / 'out/assets/k2'
EVIDENCE = ROOT / 'evidence/conversion'
MANIFEST = json.loads((ROOT / 'raw/ASSET_SOURCES.json').read_text())
ROWS = {r['asset_id']: r for r in MANIFEST['assets']}
IDS = ['SKL-0052', 'TEX-0001', 'ANM-0088', 'ANM-0089', 'CHR-0074', 'CHR-0074-TEX']
LICENSE = '公司 K2/KOA 内部资产，仅授权本次 006 试玩内部试装。禁止外传、上传外部 AI 或公开发布。'
OUT.mkdir(parents=True, exist_ok=True)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source(key):
    row = ROWS[key]
    path = ROOT / row['file']
    assert path.stat().st_size == row['bytes'] and sha(path) == row['sha256'], path
    return path


def load_fbx(key):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=str(source(key)), use_image_search=False)
    return set(bpy.data.objects) - before


def bounds(mesh, evaluated=False):
    obj = mesh.evaluated_get(bpy.context.evaluated_depsgraph_get()) if evaluated else mesh
    points = [obj.matrix_world @ v.co for v in obj.data.vertices]
    return [[round(fn(p[i] for p in points), 7) for i in range(3)] for fn in (min, max)]


def sample_frame(mesh, rig, frame):
    bpy.context.scene.frame_set(frame)
    bb = bounds(mesh, True)
    return {'frame': frame, 'bounds_blender_xyz_m': bb,
            'wrist_R_xyz_m': [round(x, 5) for x in rig.matrix_world @ rig.pose.bones['Wrist_R'].head]}


def bind_material(mesh, key, report):
    layers = mesh.data.uv_layers
    assert layers.active
    uvs = layers.active.data
    names = [slot.name for slot in mesh.material_slots]
    report['materials_original'] = names
    report['uv_original'] = {'name': layers.active.name, 'loops': len(uvs),
                             'min_max': [[round(fn(l.uv[i] for l in uvs), 5) for i in range(2)] for fn in (min, max)]}
    image = bpy.data.images.load(str(source(key)), check_existing=False)
    report['texture_original_pixels'] = list(image.size)
    image.colorspace_settings.name = 'sRGB'
    if image.size[0] > 1024:
        image.scale(1024, 1024)
    # Write a dedicated copy so exporter embeds the resampled opaque image, not the source PNG.
    tex_path = pathlib.Path(tempdir) / (key + '.jpg')
    image.filepath_raw = str(tex_path)
    image.file_format = 'JPEG'
    image.save()
    texture = bpy.data.images.load(str(tex_path), check_existing=False)
    texture.colorspace_settings.name = 'sRGB'
    report['texture_export_pixels'] = list(texture.size)
    material = bpy.data.materials.new(key + '_albedo')
    material.use_nodes = True
    nodes = material.node_tree.nodes
    bsdf = nodes.get('Principled BSDF')
    bsdf.inputs['Roughness'].default_value = 0.92
    bsdf.inputs['Metallic'].default_value = 0.0
    tex = nodes.new('ShaderNodeTexImage')
    tex.image = texture
    material.node_tree.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
    mesh.data.materials.clear()
    mesh.data.materials.append(material)
    for poly in mesh.data.polygons:
        poly.material_index = 0
    mesh.data.calc_loop_triangles()
    report.update(vertices=len(mesh.data.vertices), triangles=len(mesh.data.loop_triangles))


def export(name, animated):
    file = OUT / (name + '.glb')
    bpy.ops.export_scene.gltf(filepath=str(file), export_format='GLB', export_yup=True,
                             export_animations=animated, export_animation_mode='ACTIONS',
                             export_anim_slide_to_zero=True, export_force_sampling=True,
                             export_optimize_animation_size=True, export_image_format='AUTO',
                             export_copyright=LICENSE, export_leaf_bone=False,
                             export_extras=False, export_lights=False, export_cameras=False)
    data = file.read_bytes()
    n, = struct.unpack_from('<I', data, 12)
    gltf = json.loads(data[20:20+n])
    assert len(gltf['meshes']) == 1 and len(gltf['images']) == 1 and 'uri' not in gltf['images'][0]
    assert all('TEXCOORD_0' in p['attributes'] for m in gltf['meshes'] for p in m['primitives'])
    img = gltf['images'][0]
    assert img['mimeType'] == 'image/jpeg'
    assert 'baseColorTexture' in gltf['materials'][0]['pbrMetallicRoughness']
    meta = {'path': file.relative_to(ROOT).as_posix(), 'bytes': len(data), 'sha256': sha(file),
            'baseColorTexture_mimeType': img['mimeType'],
            'embedded_texture_bytes': gltf['bufferViews'][img['bufferView']]['byteLength'],
            'exported_primitives': sum(len(m['primitives']) for m in gltf['meshes'])}
    if animated:
        assert len(gltf['skins']) == 1
        meta['joints'] = len(gltf['skins'][0]['joints'])
        meta['clips'] = {a['name']: {'channels': len(a['channels']),
                        'duration_s': round(max(gltf['accessors'][s['input']]['max'][0] for s in a['samplers']), 6)}
                         for a in gltf['animations']}
        assert set(meta['clips']) == {'Run', 'Idle'}, meta
    return meta


def hero():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    objects = load_fbx('SKL-0052')
    rig = next(o for o in objects if o.type == 'ARMATURE')
    mesh = next(o for o in objects if o.type == 'MESH')
    root = rig.parent
    report = {'source_bounds_blender_xyz_m': bounds(mesh), 'rest_bones': len(rig.data.bones),
              'axes': 'GLB +Y 向上、+Z 为面朝方向，角色右侧为 -X。', 'actions': {}}
    root.location.z -= report['source_bounds_blender_xyz_m'][0][2]
    bpy.context.view_layer.update()
    report['rest_bounds_blender_xyz_m'] = bounds(mesh)
    bind_material(mesh, 'TEX-0001', report)
    rig.animation_data_create()
    for key, name in [('ANM-0088', 'Run'), ('ANM-0089', 'Idle')]:
        group = next(o for o in load_fbx(key) if o.type == 'ARMATURE')
        action = group.animation_data.action
        pairs = [(b, group.data.bones[b.name]) for b in rig.data.bones]
        assert len(pairs) == len(group.data.bones)
        assert all((a.parent and a.parent.name) == (b.parent and b.parent.name) for a,b in pairs)
        rest_error = max(abs(a.matrix_local[i][j]-b.matrix_local[i][j]) for a,b in pairs for i in range(4) for j in range(4))
        assert rest_error < 0.001, rest_error
        action.name = name
        action.use_fake_user = True
        curves = action.layers[0].strips[0].channelbags[0].fcurves
        for c in list(curves):
            # Ani FBX stores 0.01 at rig level; mesh FBX stores that same factor at its parent.
            # Transfer the bone channels only; applying the anim-armature object scale would shrink it twice.
            if not c.data_path.startswith('pose.bones['):
                curves.remove(c)
        start, end = map(int, action.frame_range)
        slot = action.slots[0]
        group.animation_data_clear()
        bpy.data.objects.remove(group, do_unlink=True)
        anim = rig.animation_data
        anim.action = action
        anim.action_slot = slot
        bpy.context.scene.render.fps = 30
        measured = [sample_frame(mesh, rig, f) for f in range(start, end + 1)]
        report['actions'][name] = {'source': key, 'frames': [start, end], 'fps': 30,
                                  'bone_names_and_hierarchy_matched': len(pairs),
                                  'largest_rest_matrix_delta': rest_error, 'samples': measured}
    anim.action = None
    for bone in rig.pose.bones:
        bone.matrix_basis = Matrix.Identity(4)
    bpy.context.view_layer.update()
    report['output'] = export('hero', True)
    return report


def survivor():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    objects = load_fbx('CHR-0074')
    mesh = next(o for o in objects if o.name == 'hero_civilian_1_lod1')
    report = {'used_lod': mesh.name, 'source_lod_meshes': sorted(o.name for o in objects if o.type == 'MESH'),
              'axes': '与英雄一致；投影核对正反面的脸、头发与鞋尖。只保留一个原始 LOD。'}
    for obj in objects - {mesh}:
        bpy.data.objects.remove(obj, do_unlink=True)
    original = bounds(mesh)
    height = original[1][2] - original[0][2]
    factor = 1.36 / height
    mesh.scale *= factor
    mesh.location.z -= original[0][2] * factor
    bpy.context.view_layer.update()
    report.update(source_bounds_blender_xyz_m=original, display_scale_factor=factor, rest_bounds_blender_xyz_m=bounds(mesh))
    bind_material(mesh, 'CHR-0074-TEX', report)
    report['output'] = export('survivor', False)
    return report


def write_json(path, content):
    path.write_text(json.dumps(content, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


with tempfile.TemporaryDirectory(prefix='k2-convert-') as tempdir:
    reports = {'hero': hero(), 'survivor': survivor()}
    records = {'license_note': LICENSE, 'source_catalog': r'D:\K2_AssetLib', 'index_sha256': MANIFEST['index_sha256'],
               'sources': [{k: ROWS[key][k] for k in ['asset_id', 'pc_source', 'role', 'bytes', 'sha256']} for key in IDS],
               'outputs': [{**r['output'], 'path': pathlib.Path(r['output']['path']).name,
                            'embedded_texture_pixels': r['texture_export_pixels']} for r in reports.values()]}
    write_json(OUT / 'SOURCES.json', records)
    write_json(EVIDENCE / 'conversion.json', {'blender': bpy.app.version_string, 'blender_build': bpy.app.build_hash.decode(),
               'unit': '米，FBX 读取坐标为 Blender Z 向上，GLB 转为 glTF Y 向上。', **reports})
