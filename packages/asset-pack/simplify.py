"""Blender subprocess for QEM decimation of a single static skinnable actor."""
import sys
from pathlib import Path
import bpy

source, dest, budget = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
suffix=Path(source).suffix.lower()
if suffix=='.fbx':
    bpy.ops.import_scene.fbx(filepath=source)
elif suffix=='.blend':
    bpy.ops.wm.open_mainfile(filepath=source,load_ui=False,use_scripts=False)
elif suffix in ('.glb','.gltf'):
    bpy.ops.import_scene.gltf(filepath=source)
else:
    raise ValueError('Unsupported source format: '+suffix)
for obj in bpy.context.scene.objects:
    if obj.type != 'MESH':
        continue
    if obj.data.shape_keys:
        obj.shape_key_clear()
    if not int(budget):
        continue
    bpy.context.view_layer.objects.active = obj
    mod = obj.modifiers.new('Runtime triangle budget', 'DECIMATE')
    mod.ratio = min(1, (int(budget) - 1) / sum(len(p.vertices) - 2 for p in obj.data.polygons))
    bpy.ops.object.modifier_apply(modifier=mod.name)
bpy.ops.export_scene.gltf(filepath=dest, export_format='GLB', export_morph=False,
                          export_yup=True, export_lights=False)
