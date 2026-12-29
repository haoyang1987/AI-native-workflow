#!/usr/bin/env python3
# EDITOR_COMPARE runner. NEVER delete any file or directory.
# No rm, rmdir, del, Remove-Item, os.remove, Path.unlink, shutil.rmtree,
# directory emptying, or truncating a file to fake a cleanup.
# FAIL/ASK do not auto-reopen. Empty evidence cannot be PASS.
# Never rewrite FAIL into PASS.

import pathlib, sys, os, subprocess, json, hashlib, datetime, time, re, traceback, argparse

W = pathlib.Path(__file__).resolve().parent.parent
R = W / 'runner'
R.mkdir(exist_ok=True)
TZ = datetime.timezone(datetime.timedelta(hours=8))
start_mono = time.time()
started_iso = datetime.datetime.now(TZ).isoformat(timespec='seconds')
hdr = None
child = None
done = False
MODEL = EFFORT = TIER = None
MID = 'd812de87-cbd5-4df2-999c-d02ba6616ca1'
MACHINE = 'BJQJPC-0853'
PREFERRED_OFFICIAL = r'C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe'
FORBIDDEN_EXE_PREFIXES = (
    r'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin',
    r'C:\Users\Administrator\.local\bin',
)
EXPECTED_OFFICIAL_VERSION_PREFIX = 'codex-cli 0.171.0-alpha.13.2'
STAGE = 'EDITOR_COMPARE'
HOP = 1
FORBIDDEN_SESSION_PREFIXES = (
    '01a22590-c1e7-7881-ac9d-6f3f2a06a391',
    '01a224bc-c8ad-7000-8dbf-78571eb83b57',
    '01a2216d-67d5-7c13-bd82-b6d3cc0b4ac2',
    '01a22165-c96f-7f11-9b74-861a4ab83c47',
    '01a21d0f-b664-7963-98d9-84c35a422a37',
    '01a21db6-078a-7231-a7a1-d6140ac3fc99',
    '01a21fac-eb81-7940-a2a7-f73e088eb90b',
    '01a21e20-c5bf-7972-a599-7a834fc17977',
    '01a220d8-cf51-7a03-a371-b4e88fa2a182',
    '01a21bbb-5f7a-7351-abe4-6502ab9e5dd8',
    '01a21aff',
    '01a21738',
    '01a21712',
    '01a21735',
    '01a21746',
    '01a21797',
    '01a2132e',
    '01a21690',
    '01a21183',
)
INPUT_SHA = {
    'whitebox_editor.html': 'b6fada8f626b187667ef34942ff3f3649bfec31d5f60d2f4858071567d29b301',
    'LEVEL_PLAN.md': '8df8bcb9474e4c890bcc4625512b4fa262a8041c7d6ed6c0e7a44c3d12779bc8',
    'WORDING.md': '72d94c78d0635ffd5c70190e246c4355f80fa10b33179ce16dc90cde30c8b4b8',
    'SOURCES.md': '71b01b4a7b786eea92205906aa54d083541739fad451c2e2d3bdf1e61dae3e67',
    r'compare\006_v1.3_effect_3_playable.zip': '08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9',
}
BRIEF_PRE_DEADLINE_SHA = 'c1cce272f5c3e8d4a3542cd3c68a88382488a7c7105da307a2e09b7788a84fa1'
EXPECTED_WORKDIR = r'C:\Users\Administrator\Documents\Codex\2026-11-30\006_editor_compare'
FORBIDDEN_WRITE_DIRS = [
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_impl',
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2',
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_revise_techplan',
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale',
    r'C:\Users\Administrator\codex-runs\board_next',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3',
    r'C:\Users\Administrator\codex-runs\006_gemini_codex_trial',
    r'C:\Users\Administrator\k2_replica',
]
OUT_LOG = R / 'codex_editor_compare.out.jsonl'
ERR_LOG = R / 'codex_editor_compare.err.log'
PID_FILE = R / 'codex_editor_compare.pid'
LAST_MSG = R / 'last_message_editor_compare.md'
RUN_LOG = R / 'runner_editor_compare.log'
PROMPT = W / 'PROMPT_EDITOR_COMPARE.md'
BRIEF = W / 'BRIEF_CODEX_EDITOR_COMPARE.md'
HEADER_PATH = W / 'HEADER_EDITOR_COMPARE.json'
EXIT_PATH = W / 'EXIT_EDITOR_COMPARE.json'
STATUS_PATH = W / 'STATUS_EDITOR_COMPARE.md'
ASK_PATH = W / 'ASK_EDITOR_COMPARE.json'
brief_deadline_appended = False
OFFICIAL = None
IGNORE_USER_CONFIG_REASON = (
    'Company PC C:\\Users\\Administrator\\.codex\\config.toml currently sets model=gpt-6.2-astra and [windows] sandbox=elevated; '
    '--ignore-user-config is required to pin gpt-6.2-astra / reasoning max / service_tier default for this new session. '
    'Authorized this hop only: CLI -c windows.sandbox="elevated" so the sandbox can be workspace-write under ignore-user-config. '
    'Global config.toml was not modified. danger-full-access / bypass were not passed.'
)
exe = None


def now():
    return datetime.datetime.now(TZ).isoformat(timespec='seconds')


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def write(p, d):
    p = pathlib.Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    q = p.with_name(p.name + '.tmp')
    q.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(q, p)


def log(t):
    with RUN_LOG.open('a', encoding='utf-8') as f:
        f.write(now() + ' ' + t + '\n')


def normpath(p):
    return os.path.normcase(os.path.normpath(str(p)))


def lock_payload(state='running'):
    return {
        'state': state,
        'pid': os.getpid(),
        'codex_pid': child.pid if child else None,
        'session': hdr['session_id'] if hdr else None,
        'started': started_iso,
        'heartbeat': now(),
        'hop': HOP,
        'try': 1,
        'stage': STAGE,
        'machine': MACHINE,
        'machineId': MID,
        'workdir': str(W),
        'model': MODEL,
        'effort': EFFORT,
        'tier': TIER,
        'header_ok': hdr['header_ok_time'] if hdr else None,
        'deadline': hdr['deadline_time'] if hdr else None,
        'machine_change_reason': None,
        'note': 'EDITOR_COMPARE company PC workdir lock only. Never delete any file or directory. Must not touch other 006 or 007 locks.',
    }


def lock(state='running'):
    write(W / 'RUNNING.lock', lock_payload(state))


def terminate_own():
    if child and child.poll() is None:
        subprocess.run(['taskkill', '/PID', str(child.pid), '/T', '/F'], capture_output=True)


def preserve_session_exit(exit_path):
    exit_path = pathlib.Path(exit_path)
    if not exit_path.is_file():
        return None
    dest = W / 'EXIT_EDITOR_COMPARE.json.session_written'
    raw = exit_path.read_bytes()
    if dest.exists():
        stamp = datetime.datetime.now(TZ).strftime('%Y%m%d_%H%M%S')
        dest = W / ('EXIT_EDITOR_COMPARE.json.session_written_' + stamp)
    dest.write_bytes(raw)
    return dest


def fail_exit(reason):
    preserved = preserve_session_exit(EXIT_PATH)
    d = {
        'result': 'FAIL',
        'stage': STAGE,
        'session': hdr['session_id'] if hdr else None,
        'reason': reason,
        'evidence': [],
    }
    if preserved:
        d['session_exit_preserved'] = str(preserved)
        d['session_exit_preserved_sha256'] = sha(preserved)
    write(EXIT_PATH, d)
    return d


def input_sha_ok():
    errors = []
    for name, want in INPUT_SHA.items():
        fp = W / name
        if not fp.is_file():
            errors.append('input_missing:' + name)
            continue
        got = sha(fp)
        if got != want:
            errors.append('input_sha_changed:' + name + ':' + got)
    return errors


def workspace_has_write(profile, workdir):
    if not isinstance(profile, dict):
        return False
    entries = ((profile.get('file_system') or {}).get('entries') or [])
    work = normpath(workdir).rstrip('\\')
    for ent in entries:
        if ent.get('access') != 'write':
            continue
        path = ent.get('path') or {}
        if path.get('type') == 'path':
            pth = normpath(path.get('path') or '').rstrip('\\')
            if pth == work or work.startswith(pth + '\\') or pth.startswith(work + '\\'):
                return True
    return False


def header_block_reason(h):
    sb = h.get('sandbox') or {}
    st = sb.get('type') if isinstance(sb, dict) else sb
    perm = h.get('permission_profile') or {}
    if st == 'read-only':
        return 'HEADER_SANDBOX_STILL_READ_ONLY'
    if st == 'danger-full-access':
        return 'HEADER_SANDBOX_DANGER_FULL_ACCESS_FORBIDDEN'
    if st != 'workspace-write':
        return 'HEADER_SANDBOX_UNEXPECTED:' + str(st)
    if perm.get('type') == 'managed' and not workspace_has_write(perm, W):
        return 'HEADER_MANAGED_PROFILE_NO_WORKSPACE_WRITE'
    if h.get('service_tier') != 'default' or h.get('service_tier_rollout') != 'default':
        return 'HEADER_TIER_NOT_DEFAULT'
    sid = str(h.get('session_id') or '')
    for pref in FORBIDDEN_SESSION_PREFIXES:
        if sid.startswith(pref):
            return 'HEADER_FORBIDDEN_OLD_SESSION:' + sid
    if h.get('new_session_not_resume') is not True:
        return 'HEADER_NOT_CONFIRMED_NEW_SESSION'
    if h.get('model') != MODEL or h.get('reasoning_effort') != EFFORT:
        return 'HEADER_MODEL_EFFORT_MISMATCH:' + str((h.get('model'), h.get('reasoning_effort')))
    if h.get('priority_open') is True:
        return 'HEADER_PRIORITY_OPEN'
    if h.get('ignore_user_config') is not True:
        return 'HEADER_MISSING_IGNORE_USER_CONFIG'
    return None


def is_real_createprocess_rejection(text):
    if not text:
        return False
    if re.search(r'exec_command failed:\s*CreateProcess\s*\{', text) and re.search(r'rejected', text, re.I):
        return True
    if re.search(r'codex_core::tools::router:.*CreateProcess', text) and re.search(r'rejected', text, re.I):
        return True
    if re.search(r'CreateProcess\s*\{[^}]*Rejected\(', text) and re.search(r'rejected:', text, re.I):
        return True
    return False


def real_policy_block():
    hits = []
    if ERR_LOG.exists() and ERR_LOG.stat().st_size > 0:
        err = ERR_LOG.read_text(encoding='utf-8', errors='replace')
        for line in err.splitlines():
            if is_real_createprocess_rejection(line):
                hits.append({'source': str(ERR_LOG), 'line': line})
    if OUT_LOG.exists() and OUT_LOG.stat().st_size > 0:
        for ln in OUT_LOG.read_text(encoding='utf-8', errors='replace').splitlines():
            try:
                d = json.loads(ln)
            except Exception:
                continue
            item = d.get('item') if isinstance(d.get('item'), dict) else None
            if d.get('type') == 'item.completed' and item and item.get('type') == 'command_execution':
                code = item.get('exit_code')
                if code == 0:
                    continue
                blob = json.dumps(item, ensure_ascii=False)
                if is_real_createprocess_rejection(blob):
                    hits.append({'source': str(OUT_LOG), 'item': item})
    return hits


def session_folders():
    root = pathlib.Path.home() / '.codex' / 'sessions'
    folders = []
    seen = set()
    for dt in (datetime.datetime.now(TZ), datetime.datetime.now(datetime.timezone.utc)):
        y, m, d = dt.strftime('%Y'), dt.strftime('%m'), dt.strftime('%d')
        for cand in (root / y / m / d, root / (y + '-' + m + '-' + d)):
            key = normpath(cand)
            if key not in seen:
                seen.add(key)
                folders.append(cand)
    return [f for f in folders if f.is_dir()]


def extract_header():
    sid = None
    if not OUT_LOG.exists():
        return None
    for ln in OUT_LOG.read_text(encoding='utf-8', errors='replace').splitlines():
        try:
            d = json.loads(ln)
        except Exception:
            continue
        if d.get('type') == 'thread.started':
            sid = d.get('thread_id')
            break
        if d.get('type') == 'thread.resumed' or d.get('type') == 'session.resumed':
            raise RuntimeError('HEADER_LOOKS_LIKE_RESUME:' + json.dumps(d, ensure_ascii=False)[:500])
    if not sid:
        return None
    for pref in FORBIDDEN_SESSION_PREFIXES:
        if str(sid).startswith(pref):
            raise RuntimeError('HEADER_FORBIDDEN_OLD_SESSION:' + str(sid))
    rollout_candidates = []
    for folder in session_folders():
        rollout_candidates.extend(folder.glob('*' + sid + '*.jsonl'))
    sessions_root = pathlib.Path.home() / '.codex' / 'sessions'
    if not rollout_candidates and sessions_root.is_dir():
        rollout_candidates.extend(sessions_root.rglob('*' + sid + '*.jsonl'))
    for rp in rollout_candidates:
        meta = tc = ts = None
        for ln in rp.read_text(encoding='utf-8', errors='replace').splitlines():
            try:
                d = json.loads(ln)
            except Exception:
                continue
            if d.get('type') == 'session_meta' and not meta:
                meta = d
            if d.get('type') == 'turn_context' and not tc:
                tc = d
            pl = d.get('payload') if isinstance(d.get('payload'), dict) else {}
            if d.get('type') == 'event_msg' and pl.get('type') == 'thread_settings_applied' and not ts:
                ts = d
        if not tc:
            continue
        payload = tc['payload']
        settings = ((ts or {}).get('payload') or {}).get('thread_settings') or {}
        m = payload.get('model')
        e = payload.get('effort') or payload.get('collaboration_mode', {}).get('settings', {}).get('reasoning_effort')
        if m != MODEL or e != EFFORT:
            raise RuntimeError('HEADER_MODEL_EFFORT_MISMATCH:' + str((m, e)))
        actual_tier = settings.get('service_tier') or payload.get('service_tier')
        if not actual_tier:
            raise RuntimeError('HEADER_TIER_MISSING')
        if actual_tier != TIER or actual_tier == 'priority' or str(actual_tier).lower().startswith('priority'):
            raise RuntimeError('HEADER_TIER_MISMATCH:' + str(actual_tier))
        t = datetime.datetime.now(TZ)
        deadline = t + datetime.timedelta(minutes=90)
        source_ts = (meta or tc).get('timestamp')
        source_sh = datetime.datetime.fromisoformat(source_ts.replace('Z', '+00:00')).astimezone(TZ).isoformat() if source_ts else None
        h = {
            'stage': STAGE,
            'header_ok_time': t.isoformat(timespec='seconds'),
            'deadline_time': deadline.isoformat(timespec='seconds'),
            'timezone': 'Asia/Shanghai',
            'model': m,
            'reasoning_effort': e,
            'service_tier': TIER,
            'service_tier_rollout': actual_tier,
            'service_tier_evidence': 'explicit CLI override service_tier=default; no priority flag; --ignore-user-config because user config.toml has model=gpt-6.2-astra and [windows] sandbox=elevated; authorized CLI windows.sandbox=elevated for writable sandbox; thread_settings_applied.service_tier verified',
            'priority_open': False,
            'session_id': sid,
            'runner_pid': os.getpid(),
            'codex_pid': child.pid,
            'workdir': str(W),
            'machineId': MID,
            'machine': MACHINE,
            'sandbox': payload.get('sandbox_policy'),
            'permission_profile': payload.get('permission_profile') or settings.get('permission_profile'),
            'approval_policy': payload.get('approval_policy') or settings.get('approval_policy'),
            'cli_version': ((meta or {}).get('payload') or {}).get('cli_version'),
            'codex_exe': str(exe),
            'ignore_user_config': True,
            'ignore_user_config_reason': IGNORE_USER_CONFIG_REASON,
            'windows_sandbox_override': 'elevated',
            'sandbox_cli': 'workspace-write',
            'rollout_path': str(rp),
            'session_started_at_shanghai': source_sh,
            'new_session_not_resume': True,
            'not_resume_of': list(FORBIDDEN_SESSION_PREFIXES),
        }
        write(W / 'HEADER_ROLLOUT_SOURCE.json', {'session_meta': meta, 'turn_context': tc, 'thread_settings_applied': ts})
        return h
    return None


def append_brief_deadline(h):
    global brief_deadline_appended
    if brief_deadline_appended:
        return
    raw = BRIEF.read_bytes()
    line = '\n运行截止：' + h['deadline_time'] + '（北京时间，HEADER_OK+90分钟）。\n'
    if ('运行截止：' + h['deadline_time']).encode('utf-8') in raw:
        brief_deadline_appended = True
        return
    if sha(BRIEF) != BRIEF_PRE_DEADLINE_SHA:
        raise RuntimeError('BRIEF_changed_before_deadline_append:' + sha(BRIEF))
    backup = W / 'BRIEF_CODEX_EDITOR_COMPARE.md.pre_deadline_backup'
    backup.write_bytes(raw)
    with BRIEF.open('ab') as f:
        f.write(line.encode('utf-8'))
    brief_deadline_appended = True
    write(W / 'BRIEF_DEADLINE_APPEND.json', {
        'pre_sha256': BRIEF_PRE_DEADLINE_SHA,
        'backup_path': str(backup),
        'backup_sha256': sha(backup),
        'post_sha256': sha(BRIEF),
        'header_ok_time': h['header_ok_time'],
        'deadline_time': h['deadline_time'],
        'appended_line': '运行截止：' + h['deadline_time'] + '（北京时间，HEADER_OK+90分钟）。',
        'newline_policy': 'binary append LF only; body left unchanged',
        'box_original_not_modified': True,
    })


def official_version(path):
    out = subprocess.check_output([str(path), '--version'], text=True).strip()
    return out.splitlines()[0] if out else out


def find_official_exe():
    preferred = pathlib.Path(PREFERRED_OFFICIAL)
    if preferred.is_file():
        return preferred
    return None


def record_models_cache():
    cache = pathlib.Path.home() / '.codex' / 'models_cache.json'
    if not cache.is_file():
        raise RuntimeError('models_cache_json_missing')
    raw = cache.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    data = json.loads(raw)
    models = data.get('models', []) if isinstance(data, dict) else data
    mm = next((m for m in models if (m.get('slug') or m.get('id')) == MODEL), None)
    if not mm:
        raise RuntimeError('model_not_in_available_list_do_not_fallback:' + MODEL)
    efforts = [(x.get('effort') if isinstance(x, dict) else x) for x in mm.get('supported_reasoning_levels', [])]
    if EFFORT not in efforts:
        raise RuntimeError('effort_not_available_do_not_fallback:' + EFFORT + ':have:' + ','.join(map(str, efforts)))
    fetched_at = data.get('fetched_at') if isinstance(data, dict) else None
    rec = {k: mm.get(k) for k in ['slug', 'display_name', 'supported_reasoning_levels', 'service_tiers']}
    rec.update({
        'cache_path': str(cache),
        'cache_sha256': digest,
        'cache_bytes': len(raw),
        'fetched_at': fetched_at,
        'client_version': data.get('client_version') if isinstance(data, dict) else None,
        'has_gpt_6_2_astra': True,
        'has_max': True,
        'efforts': efforts,
    })
    write(W / 'MODEL_AVAILABILITY_EDITOR_COMPARE.json', rec)
    return rec


def evidence_item_error(index, item):
    preview = json.dumps(item, ensure_ascii=False)[:200] if not isinstance(item, bytes) else repr(item)[:200]
    return 'evidence_item_not_object:index=' + str(index) + ':expected_{check,path,sha256}_object:got:' + type(item).__name__ + ':' + preview


def validate_exit(code):
    errors = []
    if not hdr:
        errors.append('HEADER_missing')
    if not EXIT_PATH.is_file():
        errors.append('EXIT_missing')
        return fail_exit('validate_exit:' + ';'.join(errors))
    try:
        d = json.loads(EXIT_PATH.read_text(encoding='utf-8'))
    except Exception as e:
        errors.append('EXIT_unreadable:' + repr(e))
        preserve_session_exit(EXIT_PATH)
        return fail_exit('validate_exit:' + ';'.join(errors))
    if d.get('stage') != STAGE:
        errors.append('wrong_stage')
    if hdr and d.get('session') != hdr['session_id']:
        errors.append('wrong_session')
    if d.get('result') not in ('PASS', 'FAIL'):
        errors.append('bad_result')
    if ASK_PATH.exists() and d.get('result') == 'PASS':
        errors.append('open_ask_cannot_pass')
    ev = d.get('evidence')
    if ev is None:
        errors.append('evidence_missing_field:expected_list_of_{check,path,sha256}_objects')
        ev = []
    elif not isinstance(ev, list):
        errors.append('evidence_not_object_list:expected_list_of_{check,path,sha256}_objects:got:' + type(ev).__name__)
        ev = []
    if d.get('result') == 'PASS' and len(ev) == 0:
        errors.append('empty_evidence_cannot_pass')
    for i, item in enumerate(ev):
        if not isinstance(item, dict):
            errors.append(evidence_item_error(i, item))
            continue
        path = item.get('path')
        want = item.get('sha256')
        check = item.get('check')
        if not path or not want or not check:
            errors.append('evidence_incomplete:index=' + str(i) + ':' + json.dumps(item, ensure_ascii=False)[:200])
            continue
        fp = W / path if not pathlib.Path(path).is_absolute() else pathlib.Path(path)
        if not fp.is_file():
            errors.append('evidence_missing:' + str(path))
            continue
        got = sha(fp)
        if got != want:
            errors.append('evidence_sha_mismatch:' + str(path) + ':' + got)
    for rel_path in [HEADER_PATH, STATUS_PATH]:
        if not rel_path.is_file():
            errors.append('missing_required:' + rel_path.name)
    if STATUS_PATH.is_file():
        raw = STATUS_PATH.read_bytes()
        if raw.startswith(b'\xff\xfe') or raw.startswith(b'\xfe\xff'):
            errors.append('STATUS_not_utf8')
        try:
            st = raw.decode('utf-8')
        except UnicodeDecodeError:
            errors.append('STATUS_not_utf8')
            st = ''
        if st and not re.search(r'[\u4e00-\u9fff]', st):
            errors.append('STATUS_missing_chinese')
    errors.extend(input_sha_ok())
    if errors:
        preserve_session_exit(EXIT_PATH)
        d['result'] = 'FAIL'
        d['runner_validation_errors'] = errors
        write(EXIT_PATH, d)
        return d
    if code not in (0, None) and d.get('result') == 'PASS':
        preserve_session_exit(EXIT_PATH)
        d['result'] = 'FAIL'
        d['runner_validation_errors'] = ['codex_exec_nonzero:' + str(code)]
        write(EXIT_PATH, d)
    return d


def preflight_workdir():
    if normpath(W) != normpath(EXPECTED_WORKDIR):
        raise RuntimeError('unexpected_workdir:' + str(W))
    for d in FORBIDDEN_WRITE_DIRS:
        if normpath(W) == normpath(d) or normpath(W).startswith(normpath(d) + os.sep):
            raise RuntimeError('workdir_inside_forbidden:' + d)


def main():
    global MODEL, EFFORT, TIER, OFFICIAL, exe, hdr, child, done
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', required=True)
    parser.add_argument('--effort', required=True)
    parser.add_argument('--tier', required=True)
    parser.add_argument('--codex-exe', required=True)
    a = parser.parse_args()
    MODEL, EFFORT, TIER = a.model, a.effort, a.tier
    d = None
    code = None
    ver = None
    try:
        preflight_workdir()
        if (MODEL, EFFORT, TIER) != ('gpt-6.2-astra', 'max', 'default'):
            raise RuntimeError('requested_tier_not_authorized:' + str((MODEL, EFFORT, TIER)))
        if TIER == 'priority':
            raise RuntimeError('priority_forbidden')
        if (W / 'RUNNING.lock').exists():
            try:
                lk = json.loads((W / 'RUNNING.lock').read_text(encoding='utf-8'))
                old_pid = lk.get('pid')
            except Exception:
                old_pid = None
            alive = False
            if old_pid:
                tl = subprocess.run(['tasklist', '/FI', 'PID eq ' + str(old_pid)], capture_output=True, text=True).stdout
                alive = ('PID' in tl) and (str(old_pid) in tl) and ('No tasks are running' not in tl)
            if alive:
                raise RuntimeError('existing_same_task_lock_do_not_take_over')
            log('NOTE stale_RUNNING.lock_present_pid_dead_will_overwrite_without_deleting')
        discovered = find_official_exe()
        exe = pathlib.Path(a.codex_exe)
        if not discovered:
            raise RuntimeError('official_windowsapps_codex_not_found:' + PREFERRED_OFFICIAL)
        if normpath(exe) != normpath(discovered):
            raise RuntimeError('codex_exe_not_preferred_official:' + str(exe) + ':expected:' + str(discovered))
        exe_s = str(exe)
        for banned in FORBIDDEN_EXE_PREFIXES:
            if normpath(exe_s).startswith(normpath(banned)):
                raise RuntimeError('codex_exe_is_forbidden_app_binary:' + exe_s)
        if not exe.is_file():
            raise RuntimeError('codex_exact_binary_missing')
        ver = official_version(exe)
        if not ver.startswith(EXPECTED_OFFICIAL_VERSION_PREFIX):
            raise RuntimeError('official_version_mismatch:' + ver + ':expected_prefix:' + EXPECTED_OFFICIAL_VERSION_PREFIX)
        OFFICIAL = str(exe)
        bad = input_sha_ok()
        if bad:
            raise RuntimeError('input_files_invalid:' + ';'.join(bad))
        if not PROMPT.is_file():
            raise RuntimeError('missing_PROMPT')
        if not BRIEF.is_file() or sha(BRIEF) != BRIEF_PRE_DEADLINE_SHA:
            raise RuntimeError('brief_pre_deadline_sha_mismatch:' + (sha(BRIEF) if BRIEF.is_file() else 'missing'))
        record_models_cache()
        lock()
        STATUS_PATH.write_text(
            '# 006 编辑器对照版 / EDITOR_COMPARE\n状态：执行中。这不是效果已收口，也不是已定稿。\n工作区：' + str(W) + '\n执行机：公司 PC BJQJPC-0853\nhop=1\n',
            encoding='utf-8',
        )
        cmd = [
            str(exe), 'exec',
            '--ignore-user-config',
            '--skip-git-repo-check',
            '-s', 'workspace-write',
            '-m', MODEL,
            '-c', 'model_reasoning_effort="' + EFFORT + '"',
            '-c', 'service_tier="' + TIER + '"',
            '-c', 'windows.sandbox="elevated"',
            '-c', 'project_doc_max_bytes=0',
            '-C', str(W),
            '--json',
            '--color', 'never',
            '-o', str(LAST_MSG),
            '-',
        ]
        joined = ' '.join(cmd)
        if re.search(r'(^|[\s=])priority($|[\s"])', joined, re.I) or '--priority' in cmd or 'service_tier="priority"' in cmd:
            raise RuntimeError('priority_flag_slipped_into_command')
        if '--resume' in cmd or 'danger-full-access' in joined or 'bypass' in joined:
            raise RuntimeError('forbidden_flag_in_command')
        if 'windows.sandbox="elevated"' not in cmd:
            raise RuntimeError('windows_sandbox_elevated_required_this_hop')
        if re.search(r'windows\.sandbox="(?!elevated")', joined):
            raise RuntimeError('windows_sandbox_value_not_authorized:' + joined)
        for attempt in range(1, 7):
            write(W / 'LAUNCH_EDITOR_COMPARE.json', {
                'command': cmd,
                'time': now(),
                'attempt': attempt,
                'runner_pid': os.getpid(),
                'codex_exe': str(exe),
                'official_version': ver,
                'official_windowsapps': True,
                'ignore_user_config': True,
                'ignore_user_config_reason': IGNORE_USER_CONFIG_REASON,
                'windows_sandbox_override': 'elevated',
                'sandbox_cli': 'workspace-write',
                'service_tier': TIER,
                'model': MODEL,
                'effort': EFFORT,
                'priority_forbidden': True,
                'stage': STAGE,
                'hop': HOP,
                'try': attempt,
                'prompt_sha256': sha(PROMPT),
                'brief_sha256': sha(BRIEF),
                'not_resume_of': list(FORBIDDEN_SESSION_PREFIXES),
                'machine': MACHINE,
                'machineId': MID,
                'machine_change_reason': None,
            })
            log('START attempt=' + str(attempt) + ' exe=' + str(exe) + ' ver=' + ver)
            if attempt > 1:
                for src_log, kind in ((OUT_LOG, 'out.jsonl'), (ERR_LOG, 'err.log')):
                    if src_log.exists() and src_log.stat().st_size:
                        dest = R / ('codex_editor_compare.attempt_' + str(attempt - 1) + '.' + kind)
                        dest.write_bytes(src_log.read_bytes())
            with PROMPT.open('rb') as inp, OUT_LOG.open('wb') as out, ERR_LOG.open('wb') as err:
                child = subprocess.Popen(cmd, stdin=inp, stdout=out, stderr=err, cwd=str(W))
                lock()
                PID_FILE.write_text(str(child.pid), encoding='utf-8')
                hstart = time.monotonic()
                hb = time.monotonic()
                while child.poll() is None:
                    if not hdr:
                        hdr = extract_header()
                        if hdr:
                            write(HEADER_PATH, hdr)
                            append_brief_deadline(hdr)
                            lock()
                            log('HEADER_OK ' + hdr['header_ok_time'] + ' ' + hdr['session_id'])
                            blocked = header_block_reason(hdr)
                            if blocked:
                                write(W / 'HEADER_EDITOR_COMPARE_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
                                fail_exit(blocked)
                                terminate_own()
                                raise RuntimeError(blocked)
                        elif time.monotonic() - hstart > 300:
                            fail_exit('header_timeout_before_verification')
                            terminate_own()
                            raise RuntimeError('header_timeout')
                    else:
                        hits = real_policy_block()
                        if hits:
                            write(W / 'POLICY_BLOCK_EDITOR_COMPARE.json', {'time': now(), 'hits': hits})
                            fail_exit('EXEC_REAL_POLICY_REJECTION')
                            terminate_own()
                            raise RuntimeError('EXEC_REAL_POLICY_REJECTION')
                        if datetime.datetime.now(TZ) >= datetime.datetime.fromisoformat(hdr['deadline_time']):
                            fail_exit('runner_90min_timeout_before_termination')
                            terminate_own()
                            raise RuntimeError('runner_90min_timeout')
                    if time.monotonic() - hb >= 600:
                        lock()
                        hb = time.monotonic()
                    time.sleep(1)
            code = child.returncode
            if not hdr:
                hdr = extract_header()
            if hdr and not HEADER_PATH.exists():
                write(HEADER_PATH, hdr)
                append_brief_deadline(hdr)
            if hdr:
                blocked = header_block_reason(hdr)
                if blocked:
                    write(W / 'HEADER_EDITOR_COMPARE_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
                    d = fail_exit(blocked)
                    break
            hits = real_policy_block()
            if hits:
                write(W / 'POLICY_BLOCK_EDITOR_COMPARE.json', {'time': now(), 'hits': hits})
                d = fail_exit('EXEC_REAL_POLICY_REJECTION')
                break
            cap_text = ''
            if ERR_LOG.exists():
                cap_text += ERR_LOG.read_text(encoding='utf-8', errors='replace')
            if OUT_LOG.exists():
                for ln in OUT_LOG.read_text(encoding='utf-8', errors='replace').splitlines():
                    if re.search(r'capacity|overloaded|429|rate limit|usage limit', ln, re.I):
                        cap_text += ln + '\n'
            capacity = code != 0 and bool(re.search(r'capacity|overloaded|429|rate limit|usage limit', cap_text, re.I))
            if capacity:
                if attempt == 6:
                    raise RuntimeError('capacity_6_attempts_report_parent_same_machine_same_tier')
                write(W / 'CAPACITY_WAIT_EDITOR_COMPARE.json', {
                    'attempt': attempt,
                    'next_retry_seconds': 600,
                    'tier': TIER,
                    'model': MODEL,
                    'effort': EFFORT,
                    'time': now(),
                })
                time.sleep(600)
                hdr = None
                continue
            break
        else:
            d = fail_exit('no_attempt_completed')
        last = LAST_MSG.read_text(encoding='utf-8', errors='replace') if LAST_MSG.exists() else ''
        ask = re.search(r'```ask\s*(.*?)```', last, re.S)
        if d is None:
            if ask:
                write(ASK_PATH, json.loads(ask.group(1)))
                lock('waiting_ask')
                d = fail_exit('waiting_ask_not_approved')
            else:
                d = validate_exit(code)
        done = True
    except BaseException as e:
        log('ERROR ' + repr(e))
        write(R / 'RUNNER_ERROR_EDITOR_COMPARE.json', {'time': now(), 'exception': repr(e), 'traceback': traceback.format_exc()})
        d = fail_exit(str(e))
        terminate_own()
    finally:
        if not done and d is None:
            d = fail_exit('abnormal_runner_exit')
        result = d.get('result', 'FAIL') if d else 'FAIL'
        write(R / 'EXIT_runner_EDITOR_COMPARE.flag', {
            'result': result,
            'stage': STAGE,
            'session': hdr['session_id'] if hdr else None,
            'time': now(),
            'exit_path': str(EXIT_PATH),
            'exit_sha256': sha(EXIT_PATH) if EXIT_PATH.exists() else None,
        })
        write(W / 'NOTIFICATION_PENDING_EDITOR_COMPARE.json', {
            'result': result,
            'time': now(),
            'exit': str(EXIT_PATH),
            'reason': '未验通webhook，待通知；未发送外部通知；本岗未自建例程，未把 webhook 当成已通',
        })
        (R / 'STATUS_runner_EDITOR_COMPARE.md').write_text(
            '# runner收尾 EDITOR_COMPARE\n结果：' + result + '\n会话：' + str(hdr['session_id'] if hdr else None) + '\nEXIT：' + str(EXIT_PATH) + '\n',
            encoding='utf-8',
        )
        if (W / 'RUNNING.lock').exists():
            try:
                lk = json.loads((W / 'RUNNING.lock').read_text(encoding='utf-8'))
                if lk.get('pid') == os.getpid() and lk.get('stage') == STAGE:
                    if ASK_PATH.exists():
                        lock('waiting_ask')
                    else:
                        write(W / 'RUNNING.lock', dict(lock_payload('exited'), result=result, heartbeat=now()))
            except Exception:
                pass
        log('EXIT ' + result)


if __name__ == '__main__':
    main()
