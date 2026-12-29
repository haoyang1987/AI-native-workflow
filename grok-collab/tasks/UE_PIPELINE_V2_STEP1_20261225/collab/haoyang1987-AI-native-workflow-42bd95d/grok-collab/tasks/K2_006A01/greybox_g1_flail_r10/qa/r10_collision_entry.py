"""r10-only entry: execute selected verified definitions, never the old module."""
import ast
import csv
import datetime
import hashlib
import json
import math
import shutil
from pathlib import Path
import bpy

W = Path(r'C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r10')
QA = W / 'qa'
SESSION = '01a1e788-b72c-7c91-8e29-47e7a2971d48'
EXPECTED = '3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902'
ACTORS = ['K2G1_Hero'] + ['K2G1_Skeleton_%02d' % i for i in range(1,7)] + ['K2G1_Survivor_%02d' % i for i in range(1,5)]

def backup(path):
    if path.exists():
        target = path.with_name(path.name + '.bak_' + datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
        shutil.copyfile(path, target)

def initialize():
    assert Path(bpy.data.filepath).resolve() == (W / 'work/K2_006A01_greybox_g1_flail.blend').resolve()
    assert bpy.app.version[:3] == (5,2,4)
    source = W / 'ref/collision_validator/r6_collision.py'
    raw = source.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == EXPECTED
    tree = ast.parse(raw.decode('utf-8'))
    selected = []
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef)):
            selected.append(node)
        elif isinstance(node, ast.Assign) and node.targets[0].id in ('_R6_STATIC_PREFIXES','_R6_DYNAMIC_PREFIXES','_R6_EPS'):
            selected.append(node)
    extracted = ast.Module(body=selected,type_ignores=[])
    ns = {'__name__':'r10_verified_collision_definitions', '_R6_ROOT':W}
    exec(compile(extracted, str(source)+'::selected_definitions', 'exec'), ns)
    canonical = lambda n: ast.dump(n, include_attributes=False)
    equivalence = {n.name: canonical(n) == canonical(next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name==n.name)) for n in selected if isinstance(n,ast.FunctionDef)}
    assert all(equivalence.values())
    report = {'stage':'G1_FLAIL_r10','session':SESSION,'source_sha256':EXPECTED,'old_module_top_level_executed':False,'selected_nodes':[{'type':type(n).__name__,'name':getattr(n,'name',None),'lines':[n.lineno,n.end_lineno]} for n in selected],'all_functions_ast_identical':equivalence,'root_injected':str(W),'function_algorithm_changes':[],'output_metadata_adaptation':'After run, stage r6 to r10; retain complete raw source-produced report as backup; add strict actor/frame completion checks','error_text_note':'The unchanged source error text mentions r6; the actual path guard uses injected r10 root'}
    path=QA / 'collision_algorithm_equivalence.json'
    backup(path)
    path.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    state = bpy.app.driver_namespace.setdefault('k2_g1_flail_r10',{})
    state['collision_audit'] = ns
    return ns

def run():
    ns = initialize()
    s = bpy.context.scene
    hero = s.objects.get('K2G1_Hero')
    assert hero is not None and 'collision_radius_m' in hero
    assert math.isfinite(float(hero['collision_radius_m'])) and hero['collision_radius_m'] == 0.14
    names = [o.name for o in s.objects if o.name=='K2G1_Hero' or (o.type=='EMPTY' and str(o.get('k2_role','')).lower() in ('skeleton','survivor'))]
    assert sorted(names) == sorted(ACTORS), names
    output = QA / 'K2_006A01_g1_flail_collision_summary.json'
    frames = QA / 'K2_006A01_g1_flail_collision_frames.csv'
    backup(output)
    backup(frames)
    summary = ns['run_collision']()
    backup(output)
    with frames.open(encoding='utf-8',newline='') as f:
        rows = list(csv.DictReader(f))
    checks = {'all_270_unique_ordered_rows':[int(r['frame']) for r in rows] == list(range(1,271)),
              'all_frames_11_actors':all(int(r['active_actor_count'])==11 for r in rows),
              'all_actors_270_frames':summary['actor_presence_frame_counts']==dict.fromkeys(ACTORS,270),
              'all_frames_finite_measurements':all(r['minimum_clearance_m'] and math.isfinite(float(r['minimum_clearance_m'])) for r in rows),
              'hits_csv_summary_match':sum(int(r['hits']) for r in rows)==summary['hits']==len(summary['hit_details']),
              'original_complete':summary['complete']}
    summary.update(stage='G1_FLAIL_r10',session=SESSION,revalidation_completed=all(checks.values()),completeness_checks=checks,source_script_sha256=EXPECTED,old_results_reused=False)
    summary['gate_5_1_passed']=summary['revalidation_completed'] and summary['hits']==0
    output.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:summary[k] for k in ['hits','hit_frames_count','minimum','revalidation_completed','completeness_checks','gate_5_1_passed']}))
    return summary
