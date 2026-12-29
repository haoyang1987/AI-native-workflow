import bpy
import json
import math
import os
import sys
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def arg_after(flag):
    i = sys.argv.index(flag)
    return sys.argv[i + 1]

def mat(name, rgb, rough=0.82):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1.0)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (*rgb, 1.0)
        bsdf.inputs['Roughness'].default_value = rough
    return m

def add_box(vs, fs, ms, center, dims, mi):
    x,y,z=center; sx,sy,sz=dims; i=len(vs)
    vs += [(x-sx/2,y-sy/2,z-sz/2),(x+sx/2,y-sy/2,z-sz/2),(x+sx/2,y+sy/2,z-sz/2),(x-sx/2,y+sy/2,z-sz/2),
           (x-sx/2,y-sy/2,z+sz/2),(x+sx/2,y-sy/2,z+sz/2),(x+sx/2,y+sy/2,z+sz/2),(x-sx/2,y+sy/2,z+sz/2)]
    fs += [(i,i+1,i+2,i+3),(i+4,i+7,i+6,i+5),(i,i+4,i+5,i+1),(i+1,i+5,i+6,i+2),(i+2,i+6,i+7,i+3),(i+4,i,i+3,i+7)]
    ms.extend([mi]*6)

def add_cylinder(vs, fs, ms, center, radius, depth, mi, n=16, top_radius=None):
    x,y,z=center; top_radius=radius if top_radius is None else top_radius; i=len(vs)
    for zz,rr in ((z-depth/2,radius),(z+depth/2,top_radius)):
        for k in range(n):
            a=2*math.pi*k/n; vs.append((x+rr*math.cos(a),y+rr*math.sin(a),zz))
    fs.append(tuple(i+k for k in range(n-1,-1,-1))); fs.append(tuple(i+n+k for k in range(n)))
    for k in range(n):
        j=(k+1)%n; fs.append((i+k,i+j,i+n+j,i+n+k))
    ms.extend([mi]*(n+2))

def add_uv_sphere(vs, fs, ms, center, radius, mi, seg=16, rings=8):
    x,y,z=center; base=len(vs)
    for r in range(rings+1):
        phi=math.pi*r/rings
        for s in range(seg):
            th=2*math.pi*s/seg; vs.append((x+radius*math.sin(phi)*math.cos(th),y+radius*math.sin(phi)*math.sin(th),z+radius*math.cos(phi)))
    for r in range(rings):
        for s in range(seg):
            j=(s+1)%seg; a=base+r*seg+s; b=base+r*seg+j; c=base+(r+1)*seg+j; d=base+(r+1)*seg+s
            fs.append((a,b,c,d)); ms.append(mi)

def make_mesh_object(name, materials, fn):
    vs,fs,ms=[],[],[]; fn(vs,fs,ms)
    mesh=bpy.data.meshes.new(name+'_MESH'); mesh.from_pydata(vs,[],fs); mesh.update()
    obj=bpy.data.objects.new(name,mesh)
    for m in materials: mesh.materials.append(m)
    for p,idx in zip(mesh.polygons,ms): p.material_index=idx
    return obj

def build_modules(src,out):
    bpy.ops.wm.open_mainfile(filepath=src)
    coll=bpy.data.collections.get('MODULES') or bpy.data.collections.new('MODULES')
    if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
    C={'wall':mat('R9_WALL_C7',(0.78,0.78,0.78)),'terracotta':mat('R9_TERRACOTTA',(0.72,0.42,0.29)),'dark':mat('R9_DARK_G6',(0.25,0.25,0.25)),'black':mat('R9_BLACK_G7',(0.16,0.16,0.16)),'steel':mat('R9_STEEL',(0.43,0.46,0.48)),'olive':mat('R9_OLIVE',(0.34,0.40,0.24)),'water':mat('R9_WATER',(0.38,0.58,0.62))}
    def house(v,f,m):
        add_box(v,f,m,(0,0,1.5),(6,8,3),0); i=len(v); v += [(-3,-4,3),(3,-4,3),(3,4,3),(-3,4,3),(0,-4,4.5),(0,4,4.5)]; f += [(i,i+1,i+4),(i+3,i+5,i+2),(i,i+4,i+5,i+3),(i+1,i+2,i+5,i+4)]; m += [1]*4
        add_box(v,f,m,(0,-4.06,1.15),(1.25,0.14,2.3),2); add_box(v,f,m,(-1.7,-4.06,1.8),(1.0,0.14,0.9),3); add_box(v,f,m,(1.7,-4.06,1.8),(1.0,0.14,0.9),3)
    def umbrella(v,f,m):
        add_cylinder(v,f,m,(0,0,1.35),0.07,2.7,1,n=12); add_cylinder(v,f,m,(0,0,2.7),1.7,0.22,1,n=20,top_radius=0.15); add_cylinder(v,f,m,(0,0,2.84),0.18,0.18,1,n=12)
    def table(v,f,m):
        add_cylinder(v,f,m,(0,0,0.78),0.86,0.14,0,n=20); add_cylinder(v,f,m,(0,0,0.38),0.10,0.72,1,n=12)
        for a in (0,2.1,4.2): add_box(v,f,m,(1.12*math.cos(a),1.12*math.sin(a),0.35),(0.48,0.48,0.7),1)
    def hedge(v,f,m): add_box(v,f,m,(0,0,0.55),(2.0,0.55,1.1),0)
    def fence(v,f,m):
        add_box(v,f,m,(0,0.22,0.82),(2.0,0.10,0.10),0); add_box(v,f,m,(0,0.22,0.34),(2.0,0.10,0.10),0)
        for x in (-0.92,-0.46,0,0.46,0.92): add_box(v,f,m,(x,0.22,0.60),(0.08,0.08,1.2),0)
    def bench(v,f,m):
        add_box(v,f,m,(0,0,0.62),(1.8,0.45,0.14),0); add_box(v,f,m,(0,0.16,1.05),(1.8,0.12,0.8),0)
        for x in (-0.65,0.65): add_box(v,f,m,(x,0,0.31),(0.12,0.35,0.62),1)
    def fountain(v,f,m):
        add_cylinder(v,f,m,(0,0,0.12),1.0,0.24,0,n=24); add_cylinder(v,f,m,(0,0,0.38),0.65,0.25,1,n=20); add_cylinder(v,f,m,(0,0,0.78),0.18,0.75,1,n=16); add_cylinder(v,f,m,(0,0,1.17),0.42,0.10,2,n=16)
    def tree(v,f,m): add_cylinder(v,f,m,(0,0,0.75),0.18,1.5,0,n=12); add_uv_sphere(v,f,m,(0,0,2.05),1.05,1,seg=16,rings=8)
    def person(v,f,m):
        add_cylinder(v,f,m,(0,0,0.78),0.22,1.25,1,n=12); add_uv_sphere(v,f,m,(0,0,1.62),0.23,0,seg=12,rings=6)
        add_box(v,f,m,(-0.16,0,0.28),(0.12,0.18,0.56),1); add_box(v,f,m,(0.16,0,0.28),(0.12,0.18,0.56),1)
    defs=[('HOUSE_ORANGE_ROOF',[C['wall'],C['terracotta'],C['dark'],C['black']],house),('CAFE_UMBRELLA',[C['wall'],C['steel']],umbrella),('CAFE_TABLE',[C['wall'],C['dark']],table),('PARK_HEDGE',[C['olive']],hedge),('PARK_IRON_FENCE',[C['steel']],fence),('PARK_BENCH',[C['dark'],C['black']],bench),('PARK_FOUNTAIN',[C['wall'],C['dark'],C['water']],fountain),('PARK_TREE',[C['dark'],C['olive']],tree),('PERSON_SCALE',[C['wall'],C['dark']],person)]
    made=[]
    for name,mats,fn in defs:
        if bpy.data.objects.get(name): bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
        o=make_mesh_object(name,mats,fn); coll.objects.link(o); o['r9_module']=True; o['r9_source']='PLAN_r9.md'; made.append(name)
    bpy.ops.wm.save_as_mainfile(filepath=out); print(json.dumps({'mode':'modules','created':made,'out':out},ensure_ascii=False))

def bbox_xy(obj):
    pts=[obj.matrix_world@Vector(c) for c in obj.bound_box]
    return (min(p.x for p in pts),max(p.x for p in pts),min(p.y for p in pts),max(p.y for p in pts),min(p.z for p in pts),max(p.z for p in pts))
def overlap(a,b): return a[0]<b[1] and a[1]>b[0] and a[2]<b[3] and a[3]>b[2]

def build_assembled(src,modules,out,report_path):
    bpy.ops.wm.open_mainfile(filepath=src); scene=bpy.context.scene; scene.render.engine='BLENDER_EEVEE'; scene.render.resolution_x=1600; scene.render.resolution_y=1290; scene.render.resolution_percentage=100; scene.camera=bpy.data.objects.get('CAM_V3E') or scene.camera; scene.camera.data.type='ORTHO'; scene.camera.data.ortho_scale=56.0
    street=bpy.data.collections.get('STREET_ASSEMBLY') or bpy.data.collections.new('STREET_ASSEMBLY')
    if street.name not in scene.collection.children: scene.collection.children.link(street)
    names=['HOUSE_ORANGE_ROOF','CAFE_UMBRELLA','CAFE_TABLE','PARK_HEDGE','PARK_IRON_FENCE','PARK_BENCH','PARK_FOUNTAIN','PARK_TREE','PERSON_SCALE']
    with bpy.data.libraries.load(modules,link=False) as (df,dt): dt.objects=[n for n in names if n in df.objects]
    T={n:bpy.data.objects.get(n) for n in names}; new=[]
    def inst(tname,name,loc,scale=(1,1,1),rot=0.0,anchor=None):
        t=T.get(tname) or bpy.data.objects.get(tname)
        if not t: raise RuntimeError('template missing '+tname)
        o=bpy.data.objects.new(name,t.data); street.objects.link(o); o.location=loc; o.scale=scale; o.rotation_euler[2]=rot; o['r9_new']=True; o['r9_module']=tname
        if anchor: o['r9_plan_anchor']=anchor
        new.append(o); return o
    inst('HOUSE_ORANGE_ROOF','R9_HOUSE_ORANGE_ROOF_INST_000',(29.5,34.0,0),(0.82,0.62,1),0,'(29.5,32.0)')
    inst('HOUSE_ORANGE_ROOF','R9_HOUSE_ORANGE_ROOF_INST_001',(34.6,33.5,0),(0.82,0.62,1),0,'(34.5,27.5)')
    inst('CAFE_UMBRELLA','R9_CAFE_UMBRELLA_INST_000',(23.5,31.0,0),(0.92,0.92,1),0,'(23.5,31.2)'); inst('CAFE_UMBRELLA','R9_CAFE_UMBRELLA_INST_001',(26.5,31.0,0),(0.92,0.92,1),0,'(26.5,31.2)'); inst('CAFE_TABLE','R9_CAFE_TABLE_INST_000',(25,29.7,0),(0.72,0.72,1),0,'(25,31.2)')
    for i,x in enumerate((19,21,23,25,27,29,31)):
        inst('PARK_IRON_FENCE',f'R9_PARK_FENCE_N_{i:02d}',(x,32.55,0),(0.92,0.8,1),0,'(25,31.5)'); inst('PARK_IRON_FENCE',f'R9_PARK_FENCE_S_{i:02d}',(x,30.15,0),(0.92,0.8,1),0,'(25,31.5)')
    for i,y in enumerate((30.75,32.0)):
        for j,x in enumerate((18.5,31.5)): inst('PARK_IRON_FENCE',f'R9_PARK_FENCE_SIDE_{i}_{j}',(x,y,0),(0.72,0.8,1),math.pi/2,'(25,31.5)')
    for i,x in enumerate((20,22,28,30)): inst('PARK_HEDGE',f'R9_PARK_HEDGE_{i:02d}',(x,32.9,0),(0.92,0.72,1),0,'(25,31.5)')
    inst('PARK_FOUNTAIN','R9_PARK_FOUNTAIN_INST_000',(25,31.5,0),(0.62,0.62,1),0,'(25,31.5)'); inst('PARK_BENCH','R9_PARK_BENCH_INST_000',(28.5,30.8,0),(0.72,0.72,1),0,'(25,31.5)')
    for i,p in enumerate(((20.2,31.4),(29.8,31.7))): inst('PARK_TREE',f'R9_PARK_TREE_INST_{i:02d}',(p[0],p[1],0),(0.78,0.78,0.82),0,'(25,31.5)')
    sedan=bpy.data.objects['CAR_SEDAN_INST_000'].data; van=bpy.data.objects['CAR_VAN_ABANDON_INST_000'].data
    for i,(p,typ,sc,rot) in enumerate([((39.0,5.0,0),'sedan',0.45,0),((39.0,20.5,0),'van',0.45,0),((24,-1,0),'sedan',0.88,0),((28,-1,0),'van',0.82,0),((-2,13,0),'sedan',0.82,math.pi/2)]):
        o=bpy.data.objects.new(f'R9_VEHICLE_INST_{i:02d}',sedan if typ=='sedan' else van); street.objects.link(o); o.location=p; o.scale=(sc,sc,sc); o.rotation_euler[2]=rot; o['r9_new']=True; o['r9_module']='CAR_SEDAN' if typ=='sedan' else 'CAR_VAN_ABANDON'; o['r9_plan_anchor']=str(p[:2]); new.append(o)
    lamp=bpy.data.objects['LAMP_STREET_INST_000'].data
    for i,(x,y) in enumerate(((20,34),(30.5,34),(36.8,23),(39,9.5),(21.5,-2.1),(31,-2.1),(1.2,26),(7.5,16))):
        o=bpy.data.objects.new(f'R9_LAMP_STREET_INST_{i:02d}',lamp); street.objects.link(o); o.location=(x,y,0); o['r9_new']=True; o['r9_module']='LAMP_STREET'; o['r9_plan_anchor']=str((x,y)); new.append(o)
    for i,(x,y) in enumerate(((19,28.7),(28,28.7),(33,30),(35,21),(23.5,1.5),(4,16),(-1,22))): inst('PERSON_SCALE',f'R9_PERSON_SCALE_INST_{i:02d}',(x,y,0),(1,1,1),0,str((x,y)))
    for t in list(T.values()):
        if t and t.users==0: bpy.data.objects.remove(t,do_unlink=True)
    bpy.context.view_layer.update()
    slabs={'police':(2,16,17,29),'warehouse':(24,38,6,18),'clinic':(0,10,3,11),'main':(12,22,0,14)}; slab_hits=[]
    for o in new:
        b=bbox_xy(o)
        for s,sb in slabs.items():
            if overlap(b,sb): slab_hits.append((o.name,s,b))
    checks={'camera':scene.camera and scene.camera.data.type=='ORTHO' and abs(scene.camera.data.ortho_scale-56)<1e-6 and scene.render.resolution_x==1600 and scene.render.resolution_y==1290,'new_count':len(new)>0,'module_counts':{'houses':sum(o.name.startswith('R9_HOUSE_') for o in new)==2,'umbrellas':sum(o.name.startswith('R9_CAFE_UMBRELLA') for o in new)==2,'vehicles':sum(o.name.startswith('R9_VEHICLE_') for o in new)==5,'lamps':sum(o.name.startswith('R9_LAMP_') for o in new)==8,'people':sum(o.name.startswith('R9_PERSON_') for o in new)==7},'no_slab_overlap':not slab_hits,'perimeter_unchanged':tuple(round(x,3) for x in bbox_xy(bpy.data.objects['SITE_PERIMETER_WALL']))[:4]==(-5.05,40.239,-3.45,35.75),'road_objects_present':all(n in bpy.data.objects for n in ['ROAD_SOUTH','ROAD_BEND_E','ROAD_NORTH','ROAD_LINK_W','ROAD_WEST','ROAD_MID_S']),'r8_interior_present':all(bpy.data.objects.get('INDOOR_FLOOR_SLAB_'+n) for n in slabs)}
    all_ok=[checks['camera'],checks['new_count'],all(checks['module_counts'].values()),checks['no_slab_overlap'],checks['perimeter_unchanged'],checks['road_objects_present'],checks['r8_interior_present']]
    report={'version':'v3e_r9','new_objects':[o.name for o in new],'new_object_bounds':{o.name:bbox_xy(o) for o in new},'checks':checks,'slab_hits':slab_hits,'failures':0 if all(all_ok) else sum(not x for x in all_ok),'camera':{'type':scene.camera.data.type,'ortho':scene.camera.data.ortho_scale,'resolution':[scene.render.resolution_x,scene.render.resolution_y],'location':list(scene.camera.location),'rotation':list(scene.camera.rotation_euler)}}
    bpy.ops.wm.save_as_mainfile(filepath=out)
    with open(report_path,'w',encoding='utf-8') as f: json.dump(report,f,ensure_ascii=False,indent=2)
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if report['failures']: raise RuntimeError('r9 geometry self-check failed')

def main():
    mode=arg_after('--mode')
    if mode=='modules': build_modules(arg_after('--src'),arg_after('--out'))
    elif mode=='assembled': build_assembled(arg_after('--src'),arg_after('--modules'),arg_after('--out'),arg_after('--report'))
    else: raise RuntimeError('unknown mode')
if __name__=='__main__': main()
