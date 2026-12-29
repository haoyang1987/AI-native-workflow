"""保存 RG1 工作副本后运行：只记录源文件与只读目录的收尾完整性事实。"""
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

W = Path(r'C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1')
QA = W / 'qa'
SESSION = '01a1cee6-5aa6-7d22-9cfb-79363352b744'
WORK = W / 'work' / 'K2_007A01_rerender_rg1.blend'


def load(name):
    return json.loads((QA / name).read_text(encoding='utf-8-sig'))


def write(name, value):
    # 输出文件名全部固定在本轮 qa；不改 before 证据或任何源目录。
    with (QA / name).open('w', encoding='utf-8', newline='\n') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')


def path_key(path):
    return os.path.normcase(os.path.abspath(path))


def epoch_ns(value):
    # 保留 SESSION_RG1_START 的七位小数，避免 datetime 微秒截断。
    match = re.fullmatch(r'(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})(?:\.(\d{1,9}))?(Z|[+-]\d{2}:\d{2})', value)
    if match is None:
        raise ValueError('会话开始时间格式不正确')
    base = datetime.fromisoformat(match[1] + match[3].replace('Z', '+00:00'))
    fraction = int((match[2] or '').ljust(9, '0'))
    return int(base.timestamp()) * 1_000_000_000 + fraction


def digest(path):
    path = Path(path)
    before = path.stat()
    with path.open('rb') as handle:
        value = hashlib.file_digest(handle, 'sha256').hexdigest()
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise RuntimeError('计算 SHA 时文件发生变化')
    return value


def snapshot(before):
    trees = {}
    errors = []
    for name, old_tree in before['trees'].items():
        root = Path(old_tree['root'])
        rows = []
        if not root.is_dir():
            errors.append({'tree': name, 'path': str(root), 'error': '只读根目录不存在'})
        else:
            def walk_error(error):
                errors.append({'tree': name, 'path': str(error.filename), 'error': str(error)})
            for folder, _, filenames in os.walk(root, onerror=walk_error, followlinks=False):
                for filename in filenames:
                    path = Path(folder) / filename
                    try:
                        st = path.stat()
                        rows.append({'path': str(path), 'size': st.st_size, 'mtime_ns': st.st_mtime_ns})
                    except OSError as error:
                        errors.append({'tree': name, 'path': str(path), 'error': str(error)})
        trees[name] = {'root': str(root), 'files': sorted(rows, key=lambda row: path_key(row['path']))}
    return {'session': SESSION, 'checked_utc': datetime.now(timezone.utc).isoformat(), 'trees': trees, 'errors': errors}


def compare_trees(before, after, session_start):
    start_ns = epoch_ns(session_start)
    result = {
        'session': SESSION,
        'session_start': session_start,
        'session_start_epoch_ns': start_ns,
        'before_checked_utc': before['checked_utc'],
        'after_checked_utc': after['checked_utc'],
        'method': '逐文件比较路径、大小和 mtime_ns；单独列出会话起点后修改时间的文件。内容 SHA 仅覆盖输入清单中的冻结文件。',
        'trees': {},
        'errors': after['errors'],
    }
    for name, old_tree in before['trees'].items():
        old = {path_key(row['path']): row for row in old_tree['files']}
        new = {path_key(row['path']): row for row in after['trees'][name]['files']}
        added = [new[key] for key in sorted(new.keys() - old.keys())]
        missing = [old[key] for key in sorted(old.keys() - new.keys())]
        changed = [
            {'path': new[key]['path'], 'before': old[key], 'after': new[key]}
            for key in sorted(old.keys() & new.keys())
            if (old[key]['size'], old[key]['mtime_ns']) != (new[key]['size'], new[key]['mtime_ns'])
        ]
        recent = [row for row in new.values() if row['mtime_ns'] > start_ns]
        tree_errors = [error for error in after['errors'] if error['tree'] == name]
        result['trees'][name] = {
            'root': old_tree['root'],
            'before_file_count': len(old),
            'after_file_count': len(new),
            'added': added,
            'changed': changed,
            'missing': missing,
            'writes_after_session_start': sorted(recent, key=lambda row: path_key(row['path'])),
            'metadata_unchanged': not added and not changed and not missing and not tree_errors,
            'no_writes_after_session_start': not recent and not tree_errors,
        }
    result['all_trees_metadata_unchanged'] = all(row['metadata_unchanged'] for row in result['trees'].values())
    result['all_trees_no_writes_after_session_start'] = all(row['no_writes_after_session_start'] for row in result['trees'].values())
    result['integrity_ok'] = result['all_trees_metadata_unchanged'] and result['all_trees_no_writes_after_session_start'] and not result['errors']
    return result


def main():
    manifest = load('integrity_manifest.json')
    before = load('readonly_trees_before.json')
    source_copy = load('src_copy_sha_before.json')
    expected_by_check = {row['check']: row['expected_sha256'] for row in manifest['files']}
    source_checks = {
        'src_sha': 'l3_work_blend',
        'copy_sha_at_start': 'work_copy',
        'g1_film_sha': 'g1_film',
        'g2_film_sha': 'g2_film',
        'mother_assembled': 'mother_assembled',
        'mother_modules': 'mother_modules',
        'ref_sha': 'reference_film',
        'camera_plan_sha': 'ref_l3_camera_plan',
        'squad_timeline_sha': 'ref_l3_squad_timeline',
        'horde_plan_sha': 'ref_l3_horde_plan',
        'exit_l3_sha': 'ref_l3_EXIT_L3',
    }
    source_copy_ok = all(source_copy.get(field) == expected_by_check[check] for field, check in source_checks.items())
    source_copy_ok = source_copy_ok and path_key(source_copy['copy_path']) == path_key(WORK)
    source_copy_ok = source_copy_ok and path_key(source_copy['src']) == path_key(next(row['path'] for row in manifest['files'] if row['check'] == 'l3_work_blend'))
    files = []
    for row in manifest['files']:
        record = dict(row)
        allowed_change = row['check'] == 'work_copy' and path_key(row['path']) == path_key(WORK)
        record['may_change'] = allowed_change
        try:
            actual = digest(row['path'])
            record.update({'sha256': actual, 'matches_lock': actual == row['expected_sha256'], 'accepted': allowed_change or actual == row['expected_sha256']})
            if bool(row.get('may_change')) != allowed_change:
                record.update({'accepted': False, 'error': '清单的允许修改标记与本轮授权不一致'})
        except (OSError, RuntimeError) as error:
            record.update({'sha256': None, 'matches_lock': False, 'accepted': False, 'error': str(error)})
        files.append(record)

    after = snapshot(before)
    comparison = compare_trees(before, after, manifest['session_start'])
    hashes = {row['check']: row['sha256'] for row in files}
    result = {
        'session': SESSION,
        'checked_utc': datetime.now(timezone.utc).isoformat(),
        'session_start': manifest['session_start'],
        'src_copy_record_matches': source_copy_ok,
        'all_immutable_match': all(row['matches_lock'] for row in files if not row['may_change']),
        'all_match': source_copy_ok and all(row['accepted'] for row in files),
        'work_copy_sha_at_start': source_copy['copy_sha_at_start'],
        'work_copy_changed_from_start': hashes['work_copy'] != source_copy['copy_sha_at_start'],
        'readonly_trees_metadata_unchanged': comparison['all_trees_metadata_unchanged'],
        'readonly_trees_no_writes_after_session_start': comparison['all_trees_no_writes_after_session_start'],
        'files': files,
        'note': '工作副本允许修改；all_match 表示其可读且其余冻结输入匹配。此文件不代替官方阶段验收。',
        **hashes,
    }
    result['integrity_ok'] = result['all_match'] and comparison['integrity_ok']
    write('readonly_trees_after.json', after)
    write('readonly_trees_comparison.json', comparison)
    write('base_sha_after.json', result)
    print(json.dumps({
        'message': '收尾完整性事实已写入 qa',
        'integrity_ok': result['integrity_ok'],
        'all_immutable_match': result['all_immutable_match'],
        'work_copy_sha256': hashes['work_copy'],
        'work_copy_changed_from_start': result['work_copy_changed_from_start'],
        'tree_counts': {name: {key: len(row[key]) for key in ['added', 'changed', 'missing', 'writes_after_session_start']} for name, row in comparison['trees'].items()},
        'invalid_checks': [row['check'] for row in files if not row['accepted']],
    }, ensure_ascii=False))
    return 0 if result['integrity_ok'] else 1


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
