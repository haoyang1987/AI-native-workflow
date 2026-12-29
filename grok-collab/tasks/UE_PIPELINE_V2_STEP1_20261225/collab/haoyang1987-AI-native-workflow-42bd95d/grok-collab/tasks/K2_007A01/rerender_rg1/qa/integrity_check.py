import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

W = Path(r'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1')
ROOTS = {
    'M': Path(r'C:\Users\Administrator\k2_scn01\v3e_r9_build'),
    'L3': Path(r'C:\Users\Administrator\k2_replica\K2_007A01_layout_l3'),
    'G1': Path(r'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1'),
    'G2': Path(r'C:\Users\Administrator\k2_replica\K2_007A01_greybox_g2'),
    'L2': Path(r'C:\Users\Administrator\k2_replica\K2_007A01_layout_l2'),
}

def sha(path):
    with open(path, 'rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()

def write(name, value):
    with open(W / 'qa' / name, 'w', encoding='utf-8', newline='\n') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)

def snapshot():
    trees = {}
    for name, root in ROOTS.items():
        rows = []
        for folder, _, filenames in os.walk(root):
            for filename in filenames:
                path = Path(folder) / filename
                st = path.stat()
                rows.append({'path': str(path), 'size': st.st_size, 'mtime_ns': st.st_mtime_ns})
        trees[name] = {'root': str(root), 'files': sorted(rows, key=lambda row: row['path'].lower())}
    return {'checked_utc': datetime.now(timezone.utc).isoformat(), 'trees': trees}

def main():
    source_copy = json.loads((W / 'qa' / 'src_copy_sha_before.json').read_text(encoding='utf-8-sig'))
    session_start = (W / 'logs' / 'SESSION_RG1_START.txt').read_text(encoding='utf-8-sig').strip()
    rows = []
    def add(check, path, expected, mutable=False):
        rows.append({'check': check, 'path': str(path), 'expected_sha256': expected, 'may_change': mutable})
    add('mother_assembled', ROOTS['M'] / 'K2_SCN01_assembled_v3e_r9.blend', '9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297')
    add('mother_modules', ROOTS['M'] / 'K2_SCN01_modules_v3e_r9.blend', '17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399')
    blend_sha = 'b1df2dc80afbc9f258bcf1e9b67711e6a72a4760cef4e8167e55a48ecc2a8fa5'
    add('l3_work_blend', ROOTS['L3'] / 'work' / 'K2_007A01_layout_l3.blend', blend_sha)
    add('work_copy', W / 'work' / 'K2_007A01_rerender_rg1.blend', blend_sha, True)
    add('g1_film', ROOTS['G1'] / 'out' / 'K2_007A01_g1_S01-S04.mp4', '182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b')
    add('g2_film', ROOTS['G2'] / 'out' / 'K2_007A01_g2_S05-S06.mp4', 'e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15')
    add('reference_film', W / 'ref' / '1614_20260917-150825.mp4', '2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f')
    locks = {
        'camera_plan': '1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681',
        'squad_timeline': '82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282',
        'horde_plan': 'a9e7259a50f6e00ea1125c7ba24a5b22ce435909701c6d3a1799744ac7bc740d',
        'EXIT_L3': '9f827a0ce1c39d9e3dc18661307100fe6a6dc56e06898bdf3f291d799f742d84',
    }
    for name, expected in locks.items():
        add('ref_l3_' + name, W / 'ref' / 'l3' / (name + '.json'), expected)
        src = ROOTS['L3'] / ('' if name == 'EXIT_L3' else 'qa') / (name + '.json')
        add('source_l3_' + name, src, expected)
    corridor = ROOTS['L3'] / 'qa' / 'corridor_edits.json'
    corridor_sha = sha(corridor)
    add('source_l3_corridor_edits', corridor, corridor_sha)
    add('ref_l3_corridor_edits', W / 'ref' / 'l3' / 'corridor_edits.json', corridor_sha)
    add('rule_AGENTS', W / '_rules' / 'AGENTS.md', '0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc')
    add('rule_K2', W / '_rules' / 'K2.md', '6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505')
    results = []
    for row in rows:
        actual = sha(row['path'])
        results.append({**row, 'sha256': actual, 'matches_lock': actual == row['expected_sha256']})
    source_copy_ok = source_copy['src_sha'] == blend_sha and source_copy['copy_sha_at_start'] == blend_sha
    result = {
        'checked_utc': datetime.now(timezone.utc).isoformat(),
        'session_start': session_start,
        'all_match': all(row['matches_lock'] for row in results) and source_copy_ok,
        'src_copy_record_matches': source_copy_ok,
        'files': results,
    }
    result.update({row['check']: row['sha256'] for row in results})
    write('base_sha_before.json', result)
    write('integrity_manifest.json', {'session_start': session_start, 'files': rows})
    trees = snapshot()
    write('readonly_trees_before.json', trees)
    print(json.dumps({'all_match': result['all_match'], 'session_start': session_start, 'checks': len(results), 'mismatches': [row for row in results if not row['matches_lock']], 'tree_file_counts': {key: len(value['files']) for key, value in trees['trees'].items()}, 'work_copy_sha': blend_sha}, ensure_ascii=False))

if __name__ == '__main__':
    main()
