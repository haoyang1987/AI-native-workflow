import bpy,json
from pathlib import Path
from mathutils import Vector
ROOT=Path(r'C:\Users\Administrator\koa_18149u01'); p=ROOT/'r2_1'/'qa'/'scene_edits_track2.json'; d=json.loads(p.read_text(encoding='utf-8'))
def bb(o):
 ps=[o.matrix_world@Vector(c) for c in o.bound_box]; return {'min':[min(x.x for x in ps),min(x.y for x in ps),min(x.z for x in ps)],'max':[max(x.x for x in ps),max(x.y for x in ps),max(x.z for x in ps)]}
for seg in ('A','B'):
 bpy.ops.wm.open_mainfile(filepath=str(ROOT/'r2_1'/'scene'/f'r2_1_track2_{seg}.blend'),load_ui=False); bpy.context.evaluated_depsgraph_get().update()
 for e in d['segments'][seg]:
  o=bpy.data.objects.get(e['object'])
  if o: e['world_bbox']=bb(o); e['world_location']=[float(v) for v in o.matrix_world.translation]
 # Record key geometry states.
 d['segments'][seg].append({'object':'INDOOR_FLOOR_SLAB_main','operation':'selected as atrium slab','world_bbox':bb(bpy.data.objects['INDOOR_FLOOR_SLAB_main'])})
tmp=p.with_suffix('.json.tmp'); tmp.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8'); tmp.replace(p); print('SCENE_EDITS_REFRESHED',p.stat().st_size)
