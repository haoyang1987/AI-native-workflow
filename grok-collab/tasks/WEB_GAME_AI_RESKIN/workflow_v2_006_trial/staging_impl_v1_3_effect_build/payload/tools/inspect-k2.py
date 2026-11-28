"""Read the selected K2 FBX exports in Blender without modifying the inputs."""
import json
import sys
from pathlib import Path

import bpy

root = Path(__file__).resolve().parents[1]
raw = root / 'assets_raw_k2'


def xyz(vector):
    return [round(vector.x, 5), round(vector.y, 5), round(vector.z, 5)]


report = {}
for file in sorted(raw.glob('*.fbx')):
    # A separate empty scene preserves each import and allows isolated inspection.
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=str(file), use_image_search=False)
    rows = []
    for obj in bpy.context.scene.objects:
        row = {'name': obj.name, 'type': obj.type, 'parent': obj.parent.name if obj.parent else None,
               'matrix': [list(v) for v in obj.matrix_world]}
        if obj.type == 'MESH':
            points = [obj.matrix_world @ v.co for v in obj.data.vertices]
            row.update(vertices=len(points), lo=[min(v[i] for v in points) for i in range(3)],
                       hi=[max(v[i] for v in points) for i in range(3)],
                       materials=[m.name if m else None for m in obj.data.materials],
                       vertex_groups=[g.name for g in obj.vertex_groups])
        if obj.type == 'ARMATURE':
            row['bones'] = {b.name: {'p': b.parent.name if b.parent else None,
                                    'h': xyz(obj.matrix_world @ b.head_local), 't': xyz(obj.matrix_world @ b.tail_local),
                                    'basis': [list(v) for v in b.matrix_local]}
                            for b in obj.data.bones}
            if obj.animation_data and obj.animation_data.action:
                action = obj.animation_data.action
                row['action'] = {'name': action.name, 'frames': list(action.frame_range),
                                 'slots': [slot.identifier for slot in action.slots]}
        rows.append(row)
    report[file.name] = rows
Path(sys.argv[-1]).write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
