"""Run the original r6 measurement loop in the converted scene. Only its entry guard changes."""
import ast
import csv
import hashlib
import math
import sys
from pathlib import Path

import bpy

W=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(W/'scripts'))
from prepare_r12 import load,write,checked_copy,R10,sha
QA=W/'qa'
stage='G1_FLAIL_r12'
expected='3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902'

def main():
    copied=W/'ref/collision_validator/r6_collision.py'
    entry=checked_copy(R10/'ref/collision_validator/r6_collision.py',copied,expected)
    tree=ast.parse(copied.read_bytes())
    source=load(R10/'qa/capsule_definition_provenance.json')
    assert sha(R10/'qa/capsule_definition_provenance.json')==load(QA/'input_verification.json')['locked_inputs']['r10_capsule_definition_provenance.json']
    nodes=[]
    changes=[]
    for n in tree.body:
        if isinstance(n,(ast.Import,ast.ImportFrom,ast.FunctionDef)) or (isinstance(n,ast.Assign) and n.targets[0].id in ('_R6_STATIC_PREFIXES','_R6_DYNAMIC_PREFIXES','_R6_EPS')):
            nodes.append(n)
        if isinstance(n,ast.FunctionDef) and n.name=='run_collision':
            for k,stmt in enumerate(n.body):
                if isinstance(stmt,ast.If) and ast.unparse(stmt.test)=='not cache or not cache.is_baked or (not cache.use_disk_cache)':
                    replacement=ast.parse("if not removed_from_simulation(): raise ValueError('Expected verified r12 keyframes and empty rigid-body world')").body[0]
                    changes.append({'original':ast.unparse(stmt),'replacement':ast.unparse(replacement),'lines':[stmt.lineno,stmt.end_lineno]})
                    n.body[k]=replacement
    assert len(changes)==1
    def removed():
        return (load(QA/'runner_matrix_validation.json')['result']=='PASS' and not bpy.context.scene.rigidbody_world.collection.all_objects[:]
                and all(bpy.context.scene.objects[n].rigid_body is None for n in load(QA/'pre_keyframe_matrices/sampling.json')['names']))
    ns={'__name__':'r12_capsules','_R6_ROOT':W,'removed_from_simulation':removed}
    orig=ast.parse(copied.read_bytes())
    alg=[n for n in orig.body if isinstance(n,ast.FunctionDef)]
    for n in nodes:
        if isinstance(n,ast.FunctionDef):
            src=next(old for old in alg if old.name==n.name)
            for old,new in zip(src.body,n.body,strict=True):
                if n.name=='run_collision' and old.lineno==changes[0]['lines'][0]:
                    continue
                assert ast.dump(old)==ast.dump(new)
    exec(compile(ast.fix_missing_locations(ast.Module(body=nodes,type_ignores=[])),str(copied),'exec'),ns)
    states=load(QA/'pre_keyframe_matrices/obstacle_states.json')
    pre={r['frame']:r['obstacles'] for r in states['frames']}
    original_exclusion=ns['_r6c_obstacle_exclusion']
    compared=set()
    def check_exclusion(ev):
        f=bpy.context.scene.frame_current
        reason=original_exclusion(ev)
        assert reason==pre[f][ev.name]['exclusion'],(f,ev.name,reason,pre[f][ev.name])
        compared.add((f,ev.name))
        return reason
    ns['_r6c_obstacle_exclusion']=check_exclusion
    write(QA/'collision_validator_manifest.json',dict(stage=stage,entries=[entry],source_script_sha256=expected,original_module_top_level_executed=False,entry=str(Path(__file__).resolve()),entry_sha256=sha(__file__),dependencies=['Blender 5.2.4 bpy, mathutils','Python standard library'],missing_dependencies=[]))
    write(QA/'collision_algorithm_equivalence.json',dict(stage=stage,source_sha256=expected,entry_guard_changes=changes,root_injected=str(W),old_module_top_level_executed=False,
        original_geometry_functions_ast_identical=True,original_measurement_loop_ast_identical=True,eligibility='original r6 result returned unchanged; assert equality with locked pre-conversion per-frame state for each obstacle',hit_predicate='signed_clearance_m < -1e-6'))
    write(QA/'capsule_definition_provenance.json',dict(stage=stage,origin=source['source_script'],source_script_sha256=expected,unchanged_definition=source['unchanged_definition'],old_results_reused=False))
    names=['K2G1_Hero']+['K2G1_Skeleton_%02d'%i for i in range(1,7)]+['K2G1_Survivor_%02d'%i for i in range(1,5)]
    assert bpy.context.scene.objects['K2G1_Hero']['collision_radius_m']==0.14
    p=QA/'K2_006A01_g1_flail_collision_summary.json'
    csvfile=QA/'K2_006A01_g1_flail_collision_frames.csv'
    assert not p.exists() and not csvfile.exists()
    summary=ns['run_collision']()
    with csvfile.open(encoding='utf-8',newline='') as handle:
        rows=list(csv.DictReader(handle))
    checks=dict(all_270_unique_ordered_rows=[int(r['frame']) for r in rows]==list(range(1,271)),
                all_frames_11_actors=all(int(r['active_actor_count'])==11 for r in rows),
                all_actors_270_frames=summary['actor_presence_frame_counts']==dict.fromkeys(names,270),
                all_frames_finite_measurements=all(math.isfinite(float(r['minimum_clearance_m'])) for r in rows),
                hits_csv_summary_match=sum(int(r['hits']) for r in rows)==summary['hits']==len(summary['hit_details']),
                eligibility_matches_pre_entire_scan=len(compared)==sum(map(len,pre.values())),original_complete=summary['complete'])
    p.rename(QA/'collision_r6_raw_output.json')
    summary.update(stage=stage,session=load(QA/'input_verification.json')['header_session'],revalidation_completed=all(checks.values()),completeness_checks=checks,source_script_sha256=expected,old_results_reused=False,obstacle_eligibility_comparisons=len(compared))
    write(p,summary)
    print('capsule hits',summary['hits'],'minimum',summary['minimum'],'checks',checks)

main()
