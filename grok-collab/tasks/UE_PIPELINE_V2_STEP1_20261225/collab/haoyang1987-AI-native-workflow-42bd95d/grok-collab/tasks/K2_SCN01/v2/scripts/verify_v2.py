# -*- coding: utf-8 -*-
import bpy, json, os

W=r"C:\Users\Administrator\k2_scn01\v2"
MOD=os.path.join(W,'K2_SCN01_modules_v2.blend'); ASM=os.path.join(W,'K2_SCN01_ash_studio_assembled_v2.blend'); PNG=os.path.join(W,'K2_SCN01_ash_studio_grey_panorama_v2.png')
NAMES=["WALL_STR_2M","WALL_STR_1M","WALL_CORNER_OUT","WALL_CORNER_IN","WALL_T_JUNC","WALL_DOOR_2M","WALL_WIN_2M","WALL_BREACH_3M","WALL_BREACH_DEBRIS","FLOOR_TILE_1M_A","FLOOR_TILE_1M_B","FLOOR_TILE_1M_BR","FLOOR_SIDEWALK_2M","FLOOR_ASPHALT_2M","DOOR_DOUBLE","DOOR_SINGLE","SIGN_ASH","BREACH_FRAME","WINDOW_SASH","DESK_WORK","CHAIR_OFFICE","CABINET_FILE","DESK_EXEC","SOFA_3S","TABLE_COFFEE","RUG_RECT","SHELF_TALL","SAFE_OPEN","MONITOR_DESK","PLANT_POT_M","PLANT_POT_S","BOX_STACK","PROP_CLUTTER","WATER_COOLER","DUMPSTER","CURB_2M","CROSSWALK_STRIP","CONTAINER_20FT","CAR_SEDAN","FENCE_WOOD_2M","LAMP_STREET","TREE_BLOB_M","BUSH_S"]
result={'failures':[],'modules':{},'assembly':{},'png':{}}

bpy.ops.wm.open_mainfile(filepath=MOD)
col=bpy.data.collections.get('MODULES'); objs=[o for o in col.objects if o.type=='MESH'] if col else []
actual=sorted(o.name for o in objs)
result['modules']={'collection_exists':bool(col),'count':len(objs),'names_exact':actual==sorted(NAMES),'names_missing':sorted(set(NAMES)-set(actual)),'names_extra':sorted(set(actual)-set(NAMES))}
if not col: result['failures'].append('MODULES collection missing')
if len(objs)!=43: result['failures'].append('MODULES mesh count != 43')
if actual!=sorted(NAMES): result['failures'].append('module names mismatch')
for o in objs:
    if not o.data.vertices: result['failures'].append('empty mesh '+o.name)
    for m in o.data.materials:
        if m and any(n.type=='TEX_IMAGE' for n in m.node_tree.nodes): result['failures'].append('texture node '+o.name)

bpy.ops.wm.open_mainfile(filepath=ASM)
asm=bpy.data.collections.get('ASH_STUDIO_ASSEMBLY'); env=bpy.data.collections.get('ENVIRONMENT'); cam=bpy.data.objects.get('CAM_ASH_PANORAMA'); sc=bpy.context.scene
tex_objs=[]
for o in ([x for x in asm.objects if x.type=='MESH'] if asm else []):
    if any(m and any(n.type=='TEX_IMAGE' for n in m.node_tree.nodes) for m in o.data.materials): tex_objs.append(o.name)
result['assembly']={'assembly_exists':bool(asm),'environment_exists':bool(env),'mesh_instances':len([o for o in asm.objects if o.type=='MESH']) if asm else 0,'resolution':[sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage],'engine':sc.render.engine,'camera_location':[round(float(x),3) for x in cam.location] if cam else None,'camera_lens':float(cam.data.lens) if cam else None,'gray_only':bool(sc.get('gray_only',False)),'layout_locked_to_v1':bool(sc.get('layout_locked_to_v1',False)),'texture_objects':tex_objs}
if not asm or len([o for o in asm.objects if o.type=='MESH'])<1: result['failures'].append('assembly mesh instances missing')
if [sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage]!=[1920,1080,100]: result['failures'].append('render resolution mismatch')
if not cam: result['failures'].append('camera missing')
if tex_objs: result['failures'].append('assembly texture nodes found')

try:
    im=bpy.data.images.load(PNG, check_existing=False); result['png']={'exists':True,'size':[int(im.size[0]),int(im.size[1])],'bytes':os.path.getsize(PNG)}
    if tuple(im.size)!=(1920,1080) or os.path.getsize(PNG)<=0: result['failures'].append('png dimension/size invalid')
except Exception as e:
    result['png']={'exists':False,'error':str(e)}; result['failures'].append('png unreadable')
result['failures_count']=len(result['failures']); result['ok']=result['failures_count']==0
with open(os.path.join(W,'validation_v2.json'),'w',encoding='utf-8') as f: json.dump(result,f,ensure_ascii=False,indent=2)
print('校验完成：通过=%s，failures=%d'%(result['ok'],result['failures_count']))
print(json.dumps(result,ensure_ascii=False))
