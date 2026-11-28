# -*- coding: utf-8 -*-
import hashlib, json, pathlib, sys
W = pathlib.Path(r'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_3')
expected = {
    'BRIEF_IMPLEMENT_v1_3.md': '29bd3cc59ea0e33412f26102baddf272baa7f78008144db7fe91c19b4404f555',
    'BRIEF_IMPLEMENT_v1_3.md.pre_deadline_backup': '29bd3cc59ea0e33412f26102baddf272baa7f78008144db7fe91c19b4404f555',
    'TECH_PLAN.md': 'c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49',
    'TECH_PLAN_v1_3.md': '4743f1c87c51a93178c316c3ce5b1e979da99671e8bdd01fc72b5952a342d4fa',
    'FREEZE_TECH_PLAN.md': 'c142afd1551d05e0c9b1fd62517705a1ae47f44bdd0f39e475eecc83e89389c6',
    'FREEZE_TECH_PLAN.md.bak_v1.2': '7cdde285fe341846e270a74371e7382751961e697be8895812d786c7999ab5c9',
    'K2_ASSETS_RAW_INVENTORY_v1_3.md': '9d7199aa53e141bf6a2a09bc05529b96beed60f0f73ae2a870ed62fbedd316bf',
    'EFFECT_GOALS_v1_3.md': '248ebff00c7a10c21a321661983550609eb8454a44ef2e1f004e6e300b2901d7',
    'EFFECT_GOALS_v1_3_DECISIONS.md': '0ccf6fd5ec3105e2736a828d624127498d6aee2d424abe0d0603fc59039f3c14',
    'CREATIVE_PLAN.md': '931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f',
    'APPROVED_RUNTIME_KEYS.md': '619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71',
    'inputs/CONFIG_APPROVED_SNAPSHOT.json': '90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e',
    'inputs/APPROVED_RUNTIME_KEYS_37_SUBSET.json': '6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096',
    'rules/AGENTS_SECTION6.md': 'ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54',
    'readonly_packages/006_v1.2_playable.zip': 'c538492f862a4a5e336450fd7de43bc33054ed93c0f5cbf0fe2a0a02e350eb05',
    'START_K2_SKIN.md': '377ffb84c34ad4113e73aee478e0941dca3dc7356658df865a380738b8f39cca',
    'BRIEF_K2_SKIN_v02.md': '0be379b187ad2446e8ae6105e58f185b6ee83e45ab8f01874a6186c934ae2e72',
    'K2_ASSET_INTAKE.md': '363029ce4ac15a8bc3de0c9e231b74b059a52cacf9339a0cf7153e9f74d4ec6b',
}
errors = []
for rel, want in expected.items():
    fp = W / rel
    if not fp.is_file():
        errors.append('missing:' + rel)
        continue
    got = hashlib.sha256(fp.read_bytes()).hexdigest()
    if got != want:
        errors.append('sha:' + rel + ':' + got)
# source starting point
for rel in ['src', 'index.html', 'package.json']:
    if not (W / rel).exists():
        errors.append('missing_start_copy:' + rel)
# must not be in forbidden identity: workdir name already
out = {'ok': not errors, 'errors': errors, 'workdir': str(W)}
print(json.dumps(out, ensure_ascii=False, indent=2))
sys.exit(0 if not errors else 1)
