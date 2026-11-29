#!/usr/bin/env python3
# IMPLEMENT_v1_3_EFFECT_3 runner. NEVER delete any file or directory.
# No rm, rmdir, del, Remove-Item, os.remove, Path.unlink, shutil.rmtree,
# directory emptying, or truncating a file to fake a cleanup.
# Caches and temp dirs stay in the workdir. FAIL/ASK do not auto-reopen.
# Evidence must be a list of {check,path,sha256} objects; empty list cannot be PASS.
# Do not require evidence mtime later than HEADER. Never rewrite FAIL into PASS.
# Do not overwrite frozen TECH_PLAN.md / TECH_PLAN_v1_3.md / FREEZE_TECH_PLAN.md / CONFIG.
# Do not overwrite readonly 006_v1.2_playable.zip or official 006_v1.3_playable.zip (fedc7782).
# Do not rewrite old locks. Do not change CONFIG. Do not resume old sessions.
# Mac HaoyangMacBook Pro background Codex; keep screen locked; do not steal foreground or unlock.
# Do not pass windows.sandbox. Do not use ~/.local/bin/codex. Do not start on home PC or company PC.
# Do not resume 01a224bc or earlier. Do not kill ChatGPT app-server/exec-server or 007.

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
MID = '1c4e281f-300d-4b31-ae1e-6f044a08cd59'
MACHINE = 'HaoyangMacBook Pro'
MACHINE_CHANGE_REASON = '本趟按裁定只在 Mac HaoyangMacBook Pro 启动 IMPLEMENT_v1_3_EFFECT_3。公司 PC BJQJPC-0853 正在跑 007 SEAM_R1，不抢、不开本趟实现、不杀其进程。家里电脑不用于本轮 Codex 实现，不用同一套 Windows flags 开 exec，不改家里沙箱。Mac 可保持锁屏后台 CLI；不解锁、不抢前台。起点为 EFFECT_2 工程只读瘦包拷贝，不 resume 01a224bc 及更早会话。'
PREFERRED_OFFICIAL = '/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex'
FORBIDDEN_EXE_PREFIXES = (
    '/Users/zhaohaoyang/.local/bin',
    r'C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin',
    r'C:\Users\Administrator\.local\bin',
)
EXPECTED_OFFICIAL_VERSION_PREFIX = 'codex-cli 0.171.0-alpha.13.2'
STAGE = 'IMPLEMENT_v1_3_EFFECT_3'
LOCK_NAME = 'RUNNING_IMPLEMENT_v1_3_EFFECT_3.lock'
FORBIDDEN_SESSION_PREFIXES = (
    '01a224bc-c8ad-7000-8dbf-78571eb83b57',
    '01a223d1-aed0-7513-91b5-546f0debecf0',
    '01a2249e-bf2e-72e3-8c8f-584f184344f7',
    '01a224ac-913e-7951-9501-b0e2e0e0e2a3',
    '01a2227d-aab6-7941-bb08-7178642656ec',
    '01a22267-cf2f-7252-b9ba-0b8edfdecee5',
    '01a221c5-9595-71e1-b190-5009f74b976e',
    '01a2216d-67d5-7c13-bd82-b6d3cc0b4ac2',
    '01a22165-c96f-7f11-9b74-861a4ab83c47',
    '01a220d8-cf51-7a03-a371-b4e88fa2a182',
    '01a21e20-c5bf-7972-a599-7a834fc17977',
    '01a21fac-eb81-7940-a2a7-f73e088eb90b',
    '01a21db6-078a-7231-a7a1-d6140ac3fc99',
    '01a21d0f-b664-7963-98d9-84c35a422a37',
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
FROZEN_STATIC = {
    'EFFECT_GOALS_v1_3.md': '248ebff00c7a10c21a321661983550609eb8454a44ef2e1f004e6e300b2901d7',
    'EFFECT_GOALS_v1_3_DECISIONS.md': '0ccf6fd5ec3105e2736a828d624127498d6aee2d424abe0d0603fc59039f3c14',
    'TECH_PLAN.md': 'c4b227eefd02d6edbedea0f1ce759f104f90d4aa326e464c39e06d1ac8e0cb49',
    'TECH_PLAN_v1_3.md': '4743f1c87c51a93178c316c3ce5b1e979da99671e8bdd01fc72b5952a342d4fa',
    'FREEZE_TECH_PLAN.md': 'c142afd1551d05e0c9b1fd62517705a1ae47f44bdd0f39e475eecc83e89389c6',
    'FREEZE_TECH_PLAN.md.bak_v1.2': '7cdde285fe341846e270a74371e7382751961e697be8895812d786c7999ab5c9',
    'K2_ASSETS_RAW_INVENTORY_v1_3.md': '9d7199aa53e141bf6a2a09bc05529b96beed60f0f73ae2a870ed62fbedd316bf',
    'CREATIVE_PLAN.md': '931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f',
    'APPROVED_RUNTIME_KEYS.md': '619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71',
    'BRIEF_K2_SKIN_v02.md': '0be379b187ad2446e8ae6105e58f185b6ee83e45ab8f01874a6186c934ae2e72',
    'K2_ASSET_INTAKE.md': '363029ce4ac15a8bc3de0c9e231b74b059a52cacf9339a0cf7153e9f74d4ec6b',
    'START_K2_SKIN.md': '377ffb84c34ad4113e73aee478e0941dca3dc7356658df865a380738b8f39cca',
    'TECH_PLAN.md.bak_freeze_v1_1': 'e52e57141e1eb6443c59570c30ded83ef1861624f612b7ba4348500df3d17646',
    'TECH_PLAN.md.bak_freeze_v1': 'dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630',
    'rules/AGENTS_SECTION6.md': 'ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54',
    'rules/PLAYABLE_DEMO_WORKFLOW.md': 'dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a',
    'inputs/CONFIG_APPROVED_SNAPSHOT.json': '90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e',
    'inputs/APPROVED_RUNTIME_KEYS_37_SUBSET.json': '6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096',
    'inputs/MEASUREMENTS_V05_BRICK.md': '2326b6a1993baebc29da49469aaae4f493c58bd6a65ee9c1633a9cc16a9f9186',
    'readonly_packages/006_v1.2_playable.zip': 'c538492f862a4a5e336450fd7de43bc33054ed93c0f5cbf0fe2a0a02e350eb05',
    'readonly_packages/006_v1.3_playable.zip': 'fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712',
    'r8_stills/05b_walk4_after.png': 'ae92cfeee17139760f14958a85883f212ff018c6deaa5fb8647150b591c0b4b1',
    'r8_stills/08c_nudge_east_after.png': '23e829edfaa5601d0b7db3b16dfcb2a0c98ff589a4c35571d5b81b01421f8f63',
    'r8_stills/09d_smash4_inner_wall_after.png': '730ea8ccad4c0c11c39d6a18d2f26e02de4904091a738995957bc999d0704366',
    'r8_stills/12_final.png': 'fc22439a50f2663746047c73961d05c321eba4b9183f67b4f6994ff4a519b010',
    'readonly_packages/006_v1.3_effect_2_playable.zip': 'de60ea68c820eba1404a0dad21148c20979ac4838a5e70259f85f277d1a6cc7f',
    'r10_stills/07_spin_mid.png': '7a8026f050ff58d195c17e9777b7b34745f3765793cbfa1aafccfbd3219a0ec3',
    'r10_stills/sheet_joy_spin.jpg': 'b553faa14fb035c64ef44419b689f27a7f0847756da2def1f33a079dd7c628cf',
    'r10_stills/12_chain_arc_mid.png': 'e5fe7190f9a27df9d88aa857dcca1f820c2cf560a82576b9e999402b2f5da48b',
    'r10_stills/sheet_chain_arc.jpg': '207d2e43b7fa05c8cc7703832d6a7f15a136ed939a060710230e15749f0d504e',
    'r10_stills/09_smash1_inner_wall_mid.png': '0d4a89cf01b49fc77b6e92e2b6eb927b503837bc8c3f0f0ee828f2ef0a991d97',
    'r10_stills/10_breach_walk_after.png': 'cc71d46c6be019ab36b1b3c75cff1a5e0a39c04bd8349513aa944b6d57f6b6b9',
    'r10_stills/sheet_smash1.jpg': '6ed5dcc5c9438d6f8a4e0f1e587f351e1f9a347f09691597238ce18fe8bab6ce',
    'r10_stills/sheet_enter.jpg': 'a6019e989999d38f4cf9c39212dbfd4ee3548718ae5d5cf51cb02a236dd35029',
}

PREPLACED_INPUT_RELPATHS = set(FROZEN_STATIC.keys()) | {
    'BRIEF_IMPLEMENT_v1_3_EFFECT_3.md',
    'BRIEF_IMPLEMENT_v1_3_EFFECT_3.md.pre_deadline_backup',
    'PROMPT_IMPLEMENT_v1_3_EFFECT_3.md',
    'SHA_MANIFEST.json',
    'READ_ONLY_DO_NOT_OVERWRITE.txt',
    'inputs/APPROVED_RUNTIME_KEYS_37_SUBSET.NOTE.json',
    'runner/run_implement_v1_3_effect_3.py',
    'runner/start_implement_v1_3_effect_3.sh',
    'runner/start_implement_v1_3_effect_3.sh',
}
BRIEF_PRE_DEADLINE_SHA = 'bc0fbe6df1beb012a0125eb2363c8c41078dd0b156fb914bbb44690eceb1fb78'
EXPECTED_WORKDIR = '/Users/zhaohaoyang/Documents/Codex/2026-11-29/006_workflow_v2_impl_v1_3_effect_3'
FORBIDDEN_WRITE_DIRS = [
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_impl',
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_2',
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_impl_v1_3',
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_revise_techplan',
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan',
    r'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan_v1_3',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale',
    r'C:\Users\Administrator\codex-runs\board_next',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2',
    r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3',
    r'C:\Users\Administrator\codex-runs\006_gemini_codex_trial',
    r'C:\Users\Administrator\k2_replica',
    r'C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify',
    r'C:\Users\Administrator\Documents\Codex\2026-11-26\board_next',
    r'C:\Users\Administrator\Documents\Codex\2026-11-29\006_workflow_v2_impl_v1_3_effect',
    r'C:\Users\Administrator\Documents\Codex\2026-11-29\006_exec_probe_cryptunprotect',
    '/Users/zhaohaoyang/Documents/Codex/2026-11-29/006_exec_probe_mac',
    '/Users/zhaohaoyang/Documents/Codex/2026-11-29/006_workflow_v2_impl_v1_3_effect_2',
    '/Users/zhaohaoyang/Documents/Codex/2026-11-29/K2_007A01_seam_r1',
]

OUT_LOG = R / 'codex_implement_v1_3_effect_3.out.jsonl'
ERR_LOG = R / 'codex_implement_v1_3_effect_3.err.log'
PID_FILE = R / 'codex_implement_v1_3_effect_3.pid'
LAST_MSG = R / 'last_message_implement_v1_3_effect_3.md'
RUN_LOG = R / 'runner_implement_v1_3_effect_3.log'
PROMPT = W / 'PROMPT_IMPLEMENT_v1_3_EFFECT_3.md'
BRIEF = W / 'BRIEF_IMPLEMENT_v1_3_EFFECT_3.md'
CHAPTER9_MARKERS = (
    '檐顶造型余量',
    '梁下净空需留',
    '轻薄脊瓦',
    '拖尾厚重感',
    '落地微震',
    '0.25–0.35',
    '0.25-0.35',
)
brief_deadline_appended = False
OFFICIAL = None
IGNORE_USER_CONFIG_REASON = (
    'Mac /Users/zhaohaoyang/.codex/config.toml exists and must not be modified; '
    '--ignore-user-config is required to pin gpt-6.2-sol / reasoning max / service_tier default and to avoid inheriting any user-config model or sandbox settings. '
    'This hop is on Mac, so windows.sandbox is not passed. '
    'Global config.toml was not modified. danger-full-access / bypass were not passed.'
)
exe = None
actual_official_version = None
official_path_changed = False


def now():
    return datetime.datetime.now(TZ).isoformat(timespec='seconds')


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def write(p, d):
    p = pathlib.Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    q = p.with_name(p.name + '.tmpwrite')
    q.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(q, p)


def log(t):
    with RUN_LOG.open('a', encoding='utf-8') as f:
        f.write(now() + ' ' + t + '\n')


def normpath(p):
    return os.path.normcase(os.path.normpath(str(p)))


def lock_path():
    return W / LOCK_NAME


def lock_payload(state='running'):
    return {
        'state': state,
        'pid': os.getpid(),
        'codex_pid': child.pid if child else None,
        'session': hdr['session_id'] if hdr else None,
        'started': started_iso,
        'heartbeat': now(),
        'hop': 1,
        'stage': STAGE,
        'machine': MACHINE,
        'machineId': MID,
        'workdir': str(W),
        'model': MODEL,
        'effort': EFFORT,
        'tier': TIER,
        'header_ok': hdr['header_ok_time'] if hdr else None,
        'deadline': hdr['deadline_time'] if hdr else None,
        'machine_change_reason': MACHINE_CHANGE_REASON,
        'note': 'IMPLEMENT_v1_3_EFFECT_3 Mac workdir new lock only. Never delete any file or directory. Must not touch or rewrite old RUNNING_IMPLEMENT_v1_3_EFFECT_2.lock (or .mac_live / header snapshots), EXIT_IMPLEMENT_v1_3_EFFECT_2.json, RUNNING_IMPLEMENT_v1_3_EFFECT.lock (or .home_live / header snapshots), EXIT_IMPLEMENT_v1_3_EFFECT.json, RUNNING.lock / RUNNING_IMPLEMENT.lock / RUNNING_IMPLEMENT_v1_1.lock / RUNNING_IMPLEMENT_v1_2.lock / RUNNING_IMPLEMENT_v1_3.lock / RUNNING_REVISE_TECH_PLAN.lock / RUNNING_REVISE_TECH_PLAN_v1_2.lock / RUNNING_WRITE_TECH_PLAN_v1_3.lock, 007 locks, RUNNING_V05_BRICK.lock, or other task locks.',
    }


def lock(state='running'):
    write(lock_path(), lock_payload(state))


def terminate_own():
    # Only the Codex child started by this runner. Never touch ChatGPT resident app-server / exec-server or 007.
    # Never pkill/killall by name. Only terminate this runner's child PID.
    if child and child.poll() is None:
        try:
            child.terminate()
            try:
                child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                child.kill()
        except Exception:
            pass


def preserve_session_exit(exit_path):
    exit_path = pathlib.Path(exit_path)
    if not exit_path.is_file():
        return None
    dest = W / 'EXIT_IMPLEMENT_v1_3_EFFECT_3.json.session_written'
    raw = exit_path.read_bytes()
    if dest.exists():
        stamp = datetime.datetime.now(TZ).strftime('%Y%m%d_%H%M%S')
        dest = W / ('EXIT_IMPLEMENT_v1_3_EFFECT_3.json.session_written_' + stamp)
    dest.write_bytes(raw)
    return dest


def fail_exit(reason):
    exit_path = W / 'EXIT_IMPLEMENT_v1_3_EFFECT_3.json'
    preserved = preserve_session_exit(exit_path)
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
    write(exit_path, d)
    return d


def frozen_static_ok():
    errors = []
    for name, want in FROZEN_STATIC.items():
        fp = W / name
        if not fp.is_file():
            errors.append('frozen_missing:' + name)
            continue
        got = sha(fp)
        if got != want:
            errors.append('frozen_sha_changed:' + name + ':' + got)
    return errors


def evidence_relpath(path):
    fp = pathlib.Path(path)
    if not fp.is_absolute():
        fp = W / path
    try:
        rel = fp.resolve().relative_to(W.resolve())
        return str(rel).replace('\\', '/')
    except Exception:
        return str(path).replace('\\', '/')


def workspace_has_write(profile, workdir):
    if not isinstance(profile, dict):
        return False
    entries = ((profile.get('file_system') or {}).get('entries') or [])
    work = normpath(workdir).rstrip('\\/')
    for ent in entries:
        if ent.get('access') != 'write':
            continue
        path = ent.get('path') or {}
        if path.get('type') == 'path':
            p = normpath(path.get('path') or '').rstrip('\\/')
            if p == work or work.startswith(p + os.sep) or p.startswith(work + os.sep):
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
            'service_tier_evidence': 'explicit CLI override service_tier=default; no priority flag; --ignore-user-config so Mac user config.toml is not inherited and is not modified; pin gpt-6.2-sol / reasoning max; windows.sandbox not passed (Mac); thread_settings_applied.service_tier verified',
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
            'official_version': actual_official_version,
            'official_path_changed': official_path_changed,
            'ignore_user_config': True,
            'ignore_user_config_reason': IGNORE_USER_CONFIG_REASON,
            'windows_sandbox_passed': False,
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
    backup = W / 'BRIEF_IMPLEMENT_v1_3_EFFECT_3.md.pre_deadline_backup'
    if not backup.exists():
        backup.write_bytes(raw)
    elif sha(backup) != BRIEF_PRE_DEADLINE_SHA:
        raise RuntimeError('BRIEF_pre_deadline_backup_sha_mismatch:' + sha(backup))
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


def chapter9_hits(text):
    return [m for m in CHAPTER9_MARKERS if m in text]


def scan_chapter9_produced():
    errors = []
    targets = [W / 'STATUS_IMPLEMENT_v1_3_EFFECT_3.md', W / 'PACKAGE_GAPS_IMPLEMENT_v1_3_EFFECT_3.md']
    data_dir = W / 'src' / 'data'
    if data_dir.is_dir():
        for fp in data_dir.rglob('*'):
            if fp.is_file() and fp.suffix.lower() in ('.js', '.mjs', '.json', '.md', '.txt'):
                targets.append(fp)
    skip = set(PREPLACED_INPUT_RELPATHS) | set(FROZEN_STATIC.keys())
    for fp in targets:
        try:
            rel = evidence_relpath(fp)
        except Exception:
            rel = str(fp)
        if rel in skip:
            continue
        if not fp.is_file():
            continue
        body = fp.read_text(encoding='utf-8', errors='replace')
        hits = chapter9_hits(body)
        if hits:
            errors.append('chapter9_markers_in_produced:' + rel + ':' + ','.join(hits))
    return errors


V12_ZIP_SHA = 'c538492f862a4a5e336450fd7de43bc33054ed93c0f5cbf0fe2a0a02e350eb05'
V13_OFFICIAL_ZIP_SHA = 'fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712'
V13_EFFECT2_ZIP_SHA = 'de60ea68c820eba1404a0dad21148c20979ac4838a5e70259f85f277d1a6cc7f'


def zip_has_launcher(fp):
    import zipfile
    try:
        with zipfile.ZipFile(fp) as z:
            names = [n.replace('\\', '/') for n in z.namelist()]
        has_start = any(n.lower().endswith('start.cmd') or n.lower().endswith('start.bat') for n in names)
        has_index = any(n.lower().endswith('index.html') for n in names)
        return has_start, has_index
    except Exception:
        return False, False


def find_new_playable_zips():
    cands = []
    seen = set()
    roots = [W, W / 'packages', W / 'dist', W / 'out']
    files = []
    for root in roots:
        if not root.is_dir():
            continue
        files.extend(root.glob('*.zip'))
        files.extend(root.glob('*playable*.zip'))
    for fp in files:
        key = normpath(fp)
        if key in seen or not fp.is_file():
            continue
        seen.add(key)
        rel = evidence_relpath(fp)
        if rel.startswith('readonly_packages/'):
            continue
        digest = sha(fp)
        if digest == V12_ZIP_SHA or digest == V13_OFFICIAL_ZIP_SHA or digest == V13_EFFECT2_ZIP_SHA:
            continue
        cands.append((fp, digest, rel))
    return cands


def playable_package_errors(require_pass):
    errors = []
    ro = W / 'readonly_packages' / '006_v1.2_playable.zip'
    if ro.is_file() and sha(ro) != V12_ZIP_SHA:
        errors.append('readonly_v1_2_playable_zip_sha_changed:' + sha(ro))
    ro13 = W / 'readonly_packages' / '006_v1.3_playable.zip'
    if ro13.is_file() and sha(ro13) != V13_OFFICIAL_ZIP_SHA:
        errors.append('readonly_v1_3_official_zip_sha_changed:' + sha(ro13))
    ro_e2 = W / 'readonly_packages' / '006_v1.3_effect_2_playable.zip'
    if ro_e2.is_file() and sha(ro_e2) != V13_EFFECT2_ZIP_SHA:
        errors.append('readonly_v1_3_effect_2_official_zip_sha_changed:' + sha(ro_e2))
    if not require_pass:
        return errors
    cands = find_new_playable_zips()
    if not cands:
        errors.append('PASS_but_no_new_playable_zip')
    else:
        ok = False
        details = []
        for fp, digest, rel in cands:
            has_start, has_index = zip_has_launcher(fp)
            details.append(rel + ':start=' + str(has_start) + ':index=' + str(has_index))
            if has_start and has_index:
                ok = True
        if not ok:
            errors.append('playable_zip_missing_start_cmd_or_index:' + ';'.join(details))
    gaps = W / 'PACKAGE_GAPS_IMPLEMENT_v1_3_EFFECT_3.md'
    if not gaps.is_file():
        errors.append('missing_required:PACKAGE_GAPS_IMPLEMENT_v1_3_EFFECT_3.md')
    else:
        raw = gaps.read_bytes()
        if raw.startswith(b'\xff\xfe') or raw.startswith(b'\xfe\xff'):
            errors.append('PACKAGE_GAPS_not_utf8')
        try:
            st = raw.decode('utf-8')
        except UnicodeDecodeError:
            errors.append('PACKAGE_GAPS_not_utf8')
            st = ''
        if st and not re.search(r'[\u4e00-\u9fff]', st):
            errors.append('PACKAGE_GAPS_missing_chinese')
    return errors


def official_version(path):
    out = subprocess.check_output([str(path), '--version'], text=True).strip()
    return out.splitlines()[0] if out else out


def find_official_exe():
    preferred = pathlib.Path(PREFERRED_OFFICIAL)
    if preferred.is_file():
        return preferred, False
    return None, True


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
    if EFFORT != 'max':
        raise RuntimeError('effort_below_authorized_max_forbidden:' + EFFORT)
    fetched_at = data.get('fetched_at') if isinstance(data, dict) else None
    rec = {k: mm.get(k) for k in ['slug', 'display_name', 'supported_reasoning_levels', 'service_tiers']}
    rec.update({
        'cache_path': str(cache),
        'cache_sha256': digest,
        'cache_bytes': len(raw),
        'fetched_at': fetched_at,
        'client_version': data.get('client_version') if isinstance(data, dict) else None,
        'requested_effort': EFFORT,
        'has_gpt_6_2_sol': True,
        'has_max': 'max' in efforts,
        'efforts': efforts,
    })
    write(W / 'MODEL_AVAILABILITY_IMPLEMENT_v1_3_EFFECT_3.json', rec)
    write(W / 'MODELS_CACHE_CHECK.json', {
        'path': str(cache),
        'sha256': digest,
        'bytes': len(raw),
        'fetched_at': fetched_at,
        'fetched_at_shanghai': (
            datetime.datetime.fromisoformat(fetched_at.replace('Z', '+00:00')).astimezone(TZ).isoformat()
            if fetched_at else None
        ),
        'client_version': data.get('client_version') if isinstance(data, dict) else None,
        'requested_effort': EFFORT,
        'has_gpt_6_2_sol': True,
        'has_max': 'max' in efforts,
        'efforts': efforts,
    })
    return rec


def evidence_item_error(index, item):
    preview = json.dumps(item, ensure_ascii=False)[:200] if not isinstance(item, bytes) else repr(item)[:200]
    return 'evidence_item_not_object:index=' + str(index) + ':expected_{check,path,sha256}_object:got:' + type(item).__name__ + ':' + preview


def validate_exit(code):
    errors = []
    if not hdr:
        errors.append('HEADER_missing')
    exit_path = W / 'EXIT_IMPLEMENT_v1_3_EFFECT_3.json'
    if not exit_path.is_file():
        errors.append('EXIT_missing')
        return fail_exit('validate_exit:' + ';'.join(errors))
    try:
        d = json.loads(exit_path.read_text(encoding='utf-8'))
    except Exception as e:
        errors.append('EXIT_unreadable:' + repr(e))
        preserve_session_exit(exit_path)
        return fail_exit('validate_exit:' + ';'.join(errors))
    if d.get('stage') != STAGE:
        errors.append('wrong_stage:expected=' + STAGE + ':got=' + str(d.get('stage')))
    if hdr and d.get('session') != hdr['session_id']:
        errors.append('wrong_session')
    if d.get('result') not in ('PASS', 'FAIL'):
        errors.append('bad_result')
    if (W / 'ASK_IMPLEMENT_v1_3_EFFECT_3.json').exists() and d.get('result') == 'PASS':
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
        # Evidence files do not require mtime later than HEADER. SHA is still recomputed.
    for rel in ['HEADER_IMPLEMENT_v1_3_EFFECT_3.json', 'STATUS_IMPLEMENT_v1_3_EFFECT_3.md']:
        if not (W / rel).is_file():
            errors.append('missing_required:' + rel)
    if (W / 'STATUS_IMPLEMENT_v1_3_EFFECT_3.md').is_file():
        raw = (W / 'STATUS_IMPLEMENT_v1_3_EFFECT_3.md').read_bytes()
        if raw.startswith(b'\xff\xfe') or raw.startswith(b'\xfe\xff'):
            errors.append('STATUS_not_utf8')
        try:
            st = raw.decode('utf-8')
        except UnicodeDecodeError:
            errors.append('STATUS_not_utf8')
            st = ''
        if st and not re.search(r'[\u4e00-\u9fff]', st):
            errors.append('STATUS_missing_chinese')
    frozen = frozen_static_ok()
    if frozen:
        errors.extend(frozen)
    errors.extend(scan_chapter9_produced())
    errors.extend(playable_package_errors(d.get('result') == 'PASS'))
    if errors:
        preserve_session_exit(exit_path)
        # Never rewrite a FAIL into PASS to satisfy the gate.
        d['result'] = 'FAIL'
        d['runner_validation_errors'] = errors
        write(exit_path, d)
        return d
    if code not in (0, None) and d.get('result') == 'PASS':
        preserve_session_exit(exit_path)
        d['result'] = 'FAIL'
        d['runner_validation_errors'] = ['codex_exec_nonzero:' + str(code)]
        write(exit_path, d)
    return d


def preflight_workdir():
    if normpath(W) != normpath(EXPECTED_WORKDIR):
        raise RuntimeError('unexpected_workdir:' + str(W))
    for d in FORBIDDEN_WRITE_DIRS:
        if normpath(W) == normpath(d) or normpath(W).startswith(normpath(d) + os.sep):
            raise RuntimeError('workdir_inside_forbidden:' + d)


def pid_alive(pid):
    if not pid:
        return False
    try:
        os.kill(int(pid), 0)
        return True
    except OSError:
        return False


def main():
    global MODEL, EFFORT, TIER, OFFICIAL, exe, hdr, child, done, OUT_LOG, ERR_LOG
    global actual_official_version, official_path_changed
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
        if MODEL != 'gpt-6.2-sol':
            raise RuntimeError('requested_model_not_authorized:' + MODEL)
        if EFFORT != 'max':
            raise RuntimeError('requested_effort_not_authorized_must_be_max:' + EFFORT)
        if TIER != 'default' or TIER == 'priority':
            raise RuntimeError('priority_or_non_default_tier_forbidden:' + TIER)
        if lock_path().exists():
            try:
                lk = json.loads(lock_path().read_text(encoding='utf-8'))
                old_pid = lk.get('pid')
            except Exception:
                old_pid = None
            if pid_alive(old_pid):
                raise RuntimeError('existing_same_task_lock_do_not_take_over')
            log('NOTE stale_RUNNING_IMPLEMENT_v1_3_EFFECT_3.lock_present_pid_dead_will_overwrite_without_deleting')
        discovered, official_path_changed = find_official_exe()
        exe = pathlib.Path(a.codex_exe)
        if not discovered:
            raise RuntimeError('official_chatgpt_app_codex_not_found')
        if normpath(exe) != normpath(discovered):
            # Allow only if the passed exe is the discovered official WindowsApps resources\codex.exe
            raise RuntimeError('codex_exe_not_official_discovered:' + str(exe) + ':expected:' + str(discovered))
        exe_s = str(exe)
        for banned in FORBIDDEN_EXE_PREFIXES:
            if normpath(exe_s).startswith(normpath(banned)):
                raise RuntimeError('codex_exe_is_forbidden_app_binary:' + exe_s)
        if not exe.is_file():
            raise RuntimeError('codex_exact_binary_missing')
        ver = official_version(exe)
        actual_official_version = ver
        if not ver.startswith(EXPECTED_OFFICIAL_VERSION_PREFIX):
            log('NOTE official_version_changed_using_site_official:' + ver + ':previous_prefix:' + EXPECTED_OFFICIAL_VERSION_PREFIX)
            official_path_changed = True
        OFFICIAL = str(exe)
        frozen = frozen_static_ok()
        if frozen:
            raise RuntimeError('frozen_files_invalid:' + ';'.join(frozen))
        if not PROMPT.is_file():
            raise RuntimeError('missing_PROMPT')
        if not BRIEF.is_file() or sha(BRIEF) != BRIEF_PRE_DEADLINE_SHA:
            raise RuntimeError('brief_pre_deadline_sha_mismatch:' + (sha(BRIEF) if BRIEF.is_file() else 'missing'))
        backup = W / 'BRIEF_IMPLEMENT_v1_3_EFFECT_3.md.pre_deadline_backup'
        if not backup.is_file() or sha(backup) != BRIEF_PRE_DEADLINE_SHA:
            raise RuntimeError('brief_pre_deadline_backup_sha_mismatch')
        record_models_cache()
        lock()
        (W / 'STATUS_IMPLEMENT_v1_3_EFFECT_3.md').write_text(
            '# 006 工作流 v2 试跑 / IMPLEMENT_v1_3_EFFECT_3\n状态：执行中，正在按已冻 v1.3 只收口第 1 点完整链弧、不回退第 2/3/4 点并准备新包；这不是能玩结论，也不是已交实拖。\n工作区：' + str(W) + '\n执行机：Mac HaoyangMacBook Pro（公司 PC 跑 007 SEAM_R1 不抢；家里电脑不开本轮实现；保持锁屏、不抢前台）\nhop=1\n',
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
        if any('windows.sandbox' in str(x) for x in cmd) or 'windows.sandbox' in joined:
            raise RuntimeError('windows_sandbox_must_not_be_passed_on_mac')
        for attempt in range(1, 7):
            if attempt > 1:
                OUT_LOG = R / ('codex_implement_v1_3_effect_3.attempt_' + str(attempt) + '.out.jsonl')
                ERR_LOG = R / ('codex_implement_v1_3_effect_3.attempt_' + str(attempt) + '.err.log')
            write(W / 'LAUNCH_IMPLEMENT_v1_3_EFFECT_3.json', {
                'command': cmd,
                'time': now(),
                'attempt': attempt,
                'runner_pid': os.getpid(),
                'codex_exe': str(exe),
                'official_version': ver,
                'official_chatgpt_app': True,
                'windows_sandbox_passed': False,
                'official_path_changed': official_path_changed,
                'ignore_user_config': True,
                'ignore_user_config_reason': IGNORE_USER_CONFIG_REASON,
                'windows_sandbox_passed': False,
                'sandbox_cli': 'workspace-write',
                'service_tier': TIER,
                'model': MODEL,
                'effort': EFFORT,
                'priority_forbidden': True,
                'stage': STAGE,
                'hop': 1,
                'prompt_sha256': sha(PROMPT),
                'brief_sha256': sha(BRIEF),
                'not_resume_of': list(FORBIDDEN_SESSION_PREFIXES),
                'machine': MACHINE,
                'machineId': MID,
                'machine_change_reason': MACHINE_CHANGE_REASON,
            })
            log('START attempt=' + str(attempt) + ' exe=' + str(exe) + ' ver=' + ver)
            with PROMPT.open('rb') as inp, OUT_LOG.open('wb') as out, ERR_LOG.open('wb') as err:
                child = subprocess.Popen(cmd, stdin=inp, stdout=out, stderr=err, cwd=str(W), start_new_session=True)
                lock()
                PID_FILE.write_text(str(child.pid), encoding='utf-8')
                hstart = time.monotonic()
                hb = time.monotonic()
                while child.poll() is None:
                    if not hdr:
                        hdr = extract_header()
                        if hdr:
                            write(W / 'HEADER_IMPLEMENT_v1_3_EFFECT_3.json', hdr)
                            append_brief_deadline(hdr)
                            lock()
                            log('HEADER_OK ' + hdr['header_ok_time'] + ' ' + hdr['session_id'])
                            blocked = header_block_reason(hdr)
                            if blocked:
                                write(W / 'HEADER_IMPLEMENT_v1_3_EFFECT_3_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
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
                            write(W / 'POLICY_BLOCK_IMPLEMENT_v1_3_EFFECT_3.json', {'time': now(), 'hits': hits})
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
            if hdr and not (W / 'HEADER_IMPLEMENT_v1_3_EFFECT_3.json').exists():
                write(W / 'HEADER_IMPLEMENT_v1_3_EFFECT_3.json', hdr)
                append_brief_deadline(hdr)
            if hdr:
                blocked = header_block_reason(hdr)
                if blocked:
                    write(W / 'HEADER_IMPLEMENT_v1_3_EFFECT_3_BLOCK.json', {'reason': blocked, 'header': hdr, 'time': now()})
                    d = fail_exit(blocked)
                    break
            hits = real_policy_block()
            if hits:
                write(W / 'POLICY_BLOCK_IMPLEMENT_v1_3_EFFECT_3.json', {'time': now(), 'hits': hits})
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
                write(W / 'CAPACITY_WAIT_IMPLEMENT_v1_3_EFFECT_3.json', {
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
                write(W / 'ASK_IMPLEMENT_v1_3_EFFECT_3.json', json.loads(ask.group(1)))
                lock('waiting_ask')
                d = fail_exit('waiting_ask_not_approved')
            else:
                d = validate_exit(code)
        done = True
    except BaseException as e:
        log('ERROR ' + repr(e))
        write(R / 'RUNNER_ERROR_IMPLEMENT_v1_3_EFFECT_3.json', {'time': now(), 'exception': repr(e), 'traceback': traceback.format_exc()})
        d = fail_exit(str(e))
        terminate_own()
    finally:
        if not done and d is None:
            d = fail_exit('abnormal_runner_exit')
        result = d.get('result', 'FAIL') if d else 'FAIL'
        write(R / 'EXIT_runner_IMPLEMENT_v1_3_EFFECT_3.flag', {
            'result': result,
            'stage': STAGE,
            'session': hdr['session_id'] if hdr else None,
            'time': now(),
            'exit_path': str(W / 'EXIT_IMPLEMENT_v1_3_EFFECT_3.json'),
            'exit_sha256': sha(W / 'EXIT_IMPLEMENT_v1_3_EFFECT_3.json') if (W / 'EXIT_IMPLEMENT_v1_3_EFFECT_3.json').exists() else None,
            'frozen_after': frozen_static_ok(),
        })
        write(W / 'NOTIFICATION_PENDING_IMPLEMENT_v1_3_EFFECT_3.json', {
            'result': result,
            'time': now(),
            'exit': str(W / 'EXIT_IMPLEMENT_v1_3_EFFECT_3.json'),
            'reason': '未验通webhook，待通知；未发送外部通知；本岗未自建例程，未把 webhook 当成已通',
        })
        (R / 'STATUS_runner_IMPLEMENT_v1_3_EFFECT_3.md').write_text(
            '# runner收尾 IMPLEMENT_v1_3_EFFECT_3\n结果：' + result + '\n会话：' + str(hdr['session_id'] if hdr else None) + '\nEXIT：' + str(W / 'EXIT_IMPLEMENT_v1_3_EFFECT_3.json') + '\n',
            encoding='utf-8',
        )
        if lock_path().exists():
            try:
                lk = json.loads(lock_path().read_text(encoding='utf-8'))
                if lk.get('pid') == os.getpid() and lk.get('stage') == STAGE:
                    if (W / 'ASK_IMPLEMENT_v1_3_EFFECT_3.json').exists():
                        lock('waiting_ask')
                    else:
                        write(lock_path(), dict(lock_payload('exited'), result=result, heartbeat=now()))
            except Exception:
                pass
        log('EXIT ' + result)


if __name__ == '__main__':
    main()
