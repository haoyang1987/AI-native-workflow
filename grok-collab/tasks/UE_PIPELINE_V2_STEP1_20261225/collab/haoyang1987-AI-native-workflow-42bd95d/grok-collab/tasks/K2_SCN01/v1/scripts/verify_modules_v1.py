# -*- coding: utf-8 -*-
"""K2_SCN01 v1 模块库独立复核脚本。"""
import bpy, csv, json, os
W=r"C:\Users\Administrator\k2_scn01\v1"
INPUT=r"C:\Users\Administrator\k2_scn01\input\modules_ash_studio_v0.csv"
BLEND=os.path.join(W,"K2_SCN01_modules_v1.blend")
OUT=os.path.join(W,"module_checklist_v1.json")
with open(INPUT,'r',encoding='utf-8-sig',newline='') as f:
    expected=[r['模块名'] for r in csv.DictReader(f)]
bpy.ops.wm.open_mainfile(filepath=BLEND)
coll=bpy.data.collections.get('MODULES')
objs={o.name:o for o in coll.objects if o.type=='MESH'} if coll else {}
missing=sorted(set(expected)-set(objs))
extra=sorted(set(objs)-set(expected))
check={}
tex_issues=[]
for n in sorted(expected):
    o=objs.get(n)
    if not o:
        check[n]={'verts':0,'dims':[0,0,0],'ok':False}
        continue
    dims=[round(float(x),4) for x in o.dimensions]
    has_tex=False
    for m in o.data.materials:
        if m and m.use_nodes:
            if any(nd.type=='TEX_IMAGE' for nd in m.node_tree.nodes): has_tex=True
    tex_issues.append(n) if has_tex else None
    check[n]={'verts':len(o.data.vertices),'dims':dims,'ok':bool(len(o.data.vertices)>0 and all(x>0 for x in dims) and not has_tex)}
with open(OUT,'w',encoding='utf-8') as f:
    json.dump({'module_count':len(objs),'expected_count':len(expected),'missing':missing,'extra':extra,'texture_issues':tex_issues,'items':check},f,ensure_ascii=False,indent=2)
print('VERIFY_MODULES count=%d expected=%d missing=%d extra=%d texture_issues=%d'%(len(objs),len(expected),len(missing),len(extra),len(tex_issues)))
if missing or extra or tex_issues or len(objs)!=len(expected):
    raise RuntimeError('模块库复核失败')

