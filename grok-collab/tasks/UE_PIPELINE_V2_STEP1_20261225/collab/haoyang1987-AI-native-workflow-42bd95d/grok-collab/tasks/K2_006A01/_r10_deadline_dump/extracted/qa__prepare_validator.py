"""Static inventory and byte-for-byte authorized source copy. No Blender imports."""
import ast
import datetime
import hashlib
import json
import os
import stat
from pathlib import Path

W = Path(__file__).resolve().parents[1]
QA = W / 'qa'
SESSION = os.environ['CODEX_THREAD_ID']
SOURCE = W.parent / 'K2_006A01_greybox_g1_flail_r6/_mcp/r6_collision.py'
EXPECTED = '3f7cf956ff03008ff4e001d887542241d52ce82b09d92c47feb24eb169596902'
PROV = W / 'ref/capsule_definition_provenance_r8.json'
PROV_SHA = '06d17114bca64474e2d5146339e869fbf86a4b060f6a98ebfd979adace3aa986'

def sha(path):
    return hashlib.file_digest(path.open('rb'), 'sha256').hexdigest()

def write(name, data):
    target = QA / name
    assert not target.exists(), target
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')

assert sha(W / 'work/K2_006A01_greybox_g1_flail.blend') == '517e044d0979af35621e41b8b4980dc3ba70675a0924c631b1654d4ee50b6c10'
assert sha(SOURCE) == EXPECTED
assert sha(PROV) == PROV_SHA
tree = ast.parse(SOURCE.read_text(encoding='utf-8'))
imports = [ast.unparse(n) for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom))]
constants = [n.targets[0].id for n in tree.body if isinstance(n, ast.Assign)]
assert constants == ['_R6_ROOT', '_R6_STATIC_PREFIXES', '_R6_DYNAMIC_PREFIXES', '_R6_EPS']
assert all(isinstance(n, (ast.Import, ast.ImportFrom, ast.Assign, ast.FunctionDef)) or (isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str)) for n in tree.body)
allowed_modules = {'csv','datetime','json','math','collections','pathlib','bpy','mathutils','mathutils.bvhtree','mathutils.geometry'}
for n in tree.body:
    if isinstance(n, ast.Import):
        assert all(a.name in allowed_modules for a in n.names)
    if isinstance(n, ast.ImportFrom):
        assert n.module in allowed_modules
destination = W / 'ref/collision_validator/r6_collision.py'
destination.parent.mkdir(exist_ok=True)
assert not destination.exists()
destination.write_bytes(SOURCE.read_bytes())
destination.chmod(stat.S_IREAD)
assert sha(destination) == EXPECTED
now = datetime.datetime.now().astimezone().isoformat()
write('collision_validator_manifest.json', {
    'stage':'G1_FLAIL_r10', 'session':SESSION, 'created_at':now,
    'entries':[{'source':str(SOURCE),'destination':str(destination),'purpose':'Frozen original capsule/static mesh algorithm; AST extraction only','expected_sha256':EXPECTED,'source_sha256':sha(SOURCE),'copy_sha256':sha(destination),'copy_read_only':not bool(destination.stat().st_mode & stat.S_IWRITE)},
               {'source':str(PROV),'destination':str(PROV),'purpose':'Already-provided provenance corroboration, not a runtime dependency','expected_sha256':PROV_SHA,'source_sha256':sha(PROV),'copy_sha256':sha(PROV)}],
    'imports':imports,'custom_external_dependencies':[], 'pending_dependencies_without_existing_sha':[],
    'runtime_dependency_classification':'Python standard library plus bpy/mathutils bundled in authorized Blender 5.2.4; no custom imported files or data',
    'top_level_inventory':constants + [n.name for n in tree.body if isinstance(n,ast.FunctionDef)],
    'side_effects':{'old_top_level_executed':False,'runtime':'frame_set with finally restore; temporary evaluated meshes; BVHs; JSON/CSV writes under injected W/qa','old_project_open_save_bake_or_playback':False},
    'isolation':'Whitelist AST imports, non-path constants and function definitions; inject only r10 _R6_ROOT; verify every function AST unchanged'
})
old = json.loads(PROV.read_text(encoding='utf-8'))
write('capsule_definition_provenance.json', {'stage':'G1_FLAIL_r10','session':SESSION,'created_at':now,'source_script':str(destination),'source_script_sha256':EXPECTED,'corroboration_path':str(PROV),'corroboration_sha256':PROV_SHA,'source_script_lines':old['source_script_lines'],'unchanged_definition':old['unchanged_definition'],'runtime_scope':'11 original actors; frames 1..270; current r10 only','old_results_reused':False,'pending_source_dependencies':[]})
mother = Path(r'C:\Users\Administrator\k2_scn01\v3e_r9_build')
base = {'assembled':('K2_SCN01_assembled_v3e_r9.blend','9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297'),'modules':('K2_SCN01_modules_v3e_r9.blend','17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399')}
rows = {}
for key, (name, expected) in base.items():
    actual = sha(mother / name)
    assert actual == expected
    rows[key] = {'path':str(mother / name),'expected_sha256':expected,'sha256':actual}
write('base_sha_before.json', {'session':SESSION,'sampled_at':now, **rows})
print(json.dumps({'manifest':'qa/collision_validator_manifest.json','source_sha256':sha(SOURCE),'copy_sha256':sha(destination),'base_sha_verified':True}))
