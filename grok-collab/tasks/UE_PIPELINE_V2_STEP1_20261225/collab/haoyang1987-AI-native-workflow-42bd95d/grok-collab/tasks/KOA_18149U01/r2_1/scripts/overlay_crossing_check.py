import bpy,json,math
from pathlib import Path
from mathutils import Vector
ROOT=Path(r'C:\Users\Administrator\koa_18149u01'); QA=ROOT/'r2_1'/'qa'; Z0,Z1=0.10,1.90
paths=json.loads((QA/'paths.json').read_text(encoding='utf-8'))['paths']

def bb(o):
 ps=[o.matrix_world@Vector(c) for c in o.bound_box]; return [min(p.x for p in ps),min(p.y for p in ps),min(p.z for p in ps),max(p.x for p in ps),max(p.y for p in ps),max(p.z for p in ps)]
def tri_hit(px,py,a,b,c):
 v0=(c[0]-a[0],c[1]-a[1]);v1=(b[0]-a[0],b[1]-a[1]);v2=(px-a[0],py-a[1]);den=v0[0]*v1[1]-v1[0]*v0[1]
 if abs(den)<1e-8:return False
 u=(v2[0]*v1[1]-v1[0]*v2[1])/den;v=(v0[0]*v2[1]-v2[0]*v0[1])/den
 return u>=-1e-6 and v>=-1e-6 and u+v<=1+1e-6
def tris(o):
 ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh(); out=[]
 if me is None:return out
 vs=[ev.matrix_world@v.co for v in me.vertices]
 for poly in me.polygons:
  ind=list(poly.vertices)
  for j in range(1,len(ind)-1):
   p=[(vs[ind[0]].x,vs[ind[0]].y),(vs[ind[j]].x,vs[ind[j]].y),(vs[ind[j+1]].x,vs[ind[j+1]].y)]
   tbb=(min(x for x,y in p),min(y for x,y in p),max(x for x,y in p),max(y for x,y in p))
   if tbb[2]-tbb[0]>1e-8 and tbb[3]-tbb[1]>1e-8:out.append((p,tbb))
 ev.to_mesh_clear();return out
def crosses(a,b,ts,bbox):
 dx=b[0]-a[0];dy=b[1]-a[1];n=max(2,int(math.ceil(math.hypot(dx,dy)/0.025)))
 for i in range(n+1):
  t=i/n;x=a[0]+dx*t;y=a[1]+dy*t
  if x<bbox[0]-0.01 or x>bbox[3]+0.01 or y<bbox[1]-0.01 or y>bbox[4]+0.01:continue
  for tri,tbb in ts:
   if tbb[0]-0.01<=x<=tbb[2]+0.01 and tbb[1]-0.01<=y<=tbb[3]+0.01 and tri_hit(x,y,*tri):return True
 return False
def actor_objs():
 roots=[o for o in bpy.context.scene.objects if o.type=='EMPTY' and ('HERO' in o.name.upper() or 'ENEMY' in o.name.upper())];s=set(roots)
 for r in roots:s.update(r.children_recursive)
 return s
results=[]
for key in ('track2_A','track2_B'):
 seg=key[-1]; blend=ROOT/'r2_1'/'scene'/f'r2_1_track2_{seg}.blend';bpy.ops.wm.open_mainfile(filepath=str(blend),load_ui=False);bpy.context.scene.frame_set(1);skip=actor_objs();obs=[]
 for o in bpy.context.scene.objects:
  if o.type!='MESH' or o in skip or o.hide_render or o.hide_viewport or o.hide_get():continue
  b=bb(o);ts=tris(o)
  if not ts:continue
  ground=b[5]<=0.05 and b[5]-b[2]<=0.20
  obs.append((o.name,b,ts,ground,b[5]>=Z0 and b[2]<=Z1))
 data=paths[key]; cs=[]
 for role,seq in [('hero',data['hero'])]+[(f'enemy_{i}',e) for i,e in enumerate(data['enemies'])]:
  for name,b,ts,g,zov in obs:
   ints=[]
   for p,q in zip(seq,seq[1:]):
    if crosses((p[1],p[2]),(q[1],q[2]),ts,b):ints.append({'frame_start':p[0],'frame_end':q[0]})
   if ints and (g or zov):cs.append({'object':name,'world_bbox_min_xyz':b[:3],'world_bbox_max_xyz':b[3:],'ground_classification':g,'audit_obstacle':not g,'capsule_z_overlap':zov,'roles':[{'role':role,'crossing_intervals_frames':ints}]})
 # merge entries with same object into roles
 merged={}
 for c in cs:
  m=merged.setdefault(c['object'],{k:c[k] for k in ('object','world_bbox_min_xyz','world_bbox_max_xyz','ground_classification','audit_obstacle','capsule_z_overlap')});m.setdefault('roles',[]).extend(c['roles'])
 results.append({'segment':seg,'blend':str(blend),'crossed_objects':list(merged.values()),'solid_obstacle_crossings':sum(1 for c in merged.values() if c['audit_obstacle'] and c['capsule_z_overlap'])})
solid=sum(s['solid_obstacle_crossings'] for s in results)
out={'schema':'koa_r2_1_overlay_crossing_check_v1','method':'Blender 5.2 evaluated mesh triangle XY projection sampled <=0.025m','capsule_z_interval_m':[Z0,Z1],'segments':results,'conclusion':{'solid_obstacle_crossings':solid,'ground_only_crossings':solid==0,'crossed_object_names':sorted({c['object'] for s in results for c in s['crossed_objects']})}}
(QA/'overlay_crossing_check.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print('OVERLAY_CHECK_DONE solid',solid,'objects',out['conclusion']['crossed_object_names'])
