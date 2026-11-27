import hashlib, json, os, shutil, sys
from pathlib import Path

SRC = Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall')
DST = Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick')
PAYLOAD = Path(r'C:\Users\Administrator\codex-runs\_staging_v05_brick_payload')
FORBIDDEN = [
    SRC,
    Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale'),
    Path(r'C:\Users\Administrator\codex-runs\board_next'),
    Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2'),
    Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3'),
]
BASELINE = {
    'app/config.json': '3a63348f0f91f6711afbb84f6272ee466ba98b9d49af8d5d81b7cc7e43c72342',
    'app/src/layout.js': '7cda0b2651f8b06755e19b5095d1a79156cd5abb75d6110b3ac5f819a83d802d',
    'app/src/art.js': 'b3078815c2dc2fa54f9a2b3ea9ae6ba859393845ca602d841c19f6fadf8741fe',
    'app/src/sim.js': '68ba969e08278bde2120b40ee4a0c7f4a2015015be541a5f26373d0f2b8400e4',
}
OVERLAY = {
    'BRIEF.md': '12b7d5bec16156544950b800ab0c5f75a547d86fe3a056a68c4042bf1fe0203d',
    'APPROVAL.json': '993f9335ec6dc55d1ac2c4511eeba7db1dc430f77c648e8166420360dbcbb92a',
    'PROMPT.md': 'ec1db4d67327b16b56aaf001bb99ceda6063ff0bec966543ef1ee927184aff9c',
    'inputs/CONFIG_V05.json': '3a63348f0f91f6711afbb84f6272ee466ba98b9d49af8d5d81b7cc7e43c72342',
    'inputs/EXIT_MODIFY_V05.json': 'ae3ffcf6c685365701e21344f763ceba9af6e3f2a063913f593e1cccc372149b',
    'inputs/CONFIG_APPROVED_SNAPSHOT.json': '90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e',
    'inputs/MEASUREMENTS_V05.json': 'f142d521cfa8069380433cad40b9e269259ac2eeaa81c07a496f496c2bd7ff9e',
    'inputs/room_wall_comparison_v05.png': 'aed9aa9a0dd34042f625fddaa2ed1c84a68efa1f26cada4edc1388f41ac36422',
}
MOVE_ROOT = [
    'APPROVAL.json', 'BRIEF.md', 'PROMPT.md', 'BRIEF.md.pre_deadline_backup',
    'BRIEF_DEADLINE_APPEND.json', 'EXIT_MODIFY_V05.json', 'HEADER_MODIFY_V05.json',
    'LAUNCH_MODIFY_V05.json', 'MODEL_AVAILABILITY_MODIFY_V05.json',
    'NOTIFICATION_PENDING_MODIFY_V05.json', 'POLICY_BLOCK_MODIFY_V05.json',
    'SETUP_WORKDIR_V05.json', 'STATUS_MODIFY_V05.md',
    'HEADER_MODIFY_V05_BLOCK.json', 'CAPACITY_WAIT_MODIFY_V05.json',
    'ASK_MODIFY_V05.json', 'RUNNING.lock', 'RUNNING_V05.lock',
]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def check_shas(root, mapping, label):
    errors, got = [], {}
    for rel, want in mapping.items():
        fp = root / rel
        if not fp.is_file():
            errors.append(label + '_missing:' + rel)
            continue
        h = sha(fp)
        got[rel] = h
        if h != want:
            errors.append(label + '_sha_mismatch:' + rel + ':' + h)
    return errors, got


def copy_file(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    data = Path(src).read_bytes()
    Path(dst).write_bytes(data)
    if sha(dst) != sha(src):
        raise SystemExit('copy_sha_mismatch:' + str(src))


def main():
    errors = []
    if DST.exists():
        raise SystemExit('refuse: dest already exists: ' + str(DST))
    if not SRC.is_dir():
        raise SystemExit('refuse: v0.5 wall source missing: ' + str(SRC))
    if not PAYLOAD.is_dir():
        raise SystemExit('refuse: payload missing: ' + str(PAYLOAD))
    for bad in FORBIDDEN:
        if DST.resolve() == bad.resolve():
            raise SystemExit('refuse: dest equals forbidden path ' + str(bad))
    src_err, src_shas = check_shas(SRC, BASELINE, 'src')
    if src_err:
        raise SystemExit('source_baseline_invalid:' + ';'.join(src_err))
    pay_err, pay_shas = check_shas(PAYLOAD, OVERLAY, 'payload')
    runner_py = PAYLOAD / 'runner' / 'run_modify_v05_brick.py'
    start_ps1 = PAYLOAD / 'runner' / 'start_modify_v05_brick.ps1'
    poll_py = PAYLOAD / 'runner' / 'poll_header_v05_brick.py'
    for fp in (runner_py, start_ps1, poll_py):
        if not fp.is_file():
            pay_err.append('payload_missing:' + fp.name)
    if pay_err:
        raise SystemExit('payload_invalid:' + ';'.join(pay_err))

    # Copy tree; never write into SRC.
    shutil.copytree(SRC, DST, copy_function=shutil.copy2)
    src_err2, src_shas2 = check_shas(SRC, BASELINE, 'src_after')
    if src_err2 or src_shas2 != src_shas:
        errors.append('source_changed_during_copy')
        errors.extend(src_err2)

    dst_err, dst_shas = check_shas(DST, BASELINE, 'dst')
    errors.extend(dst_err)

    parked = []
    archive = DST / 'from_v05_readonly'
    archive.mkdir(exist_ok=True)
    for name in MOVE_ROOT:
        srcp = DST / name
        if srcp.exists():
            destp = archive / name
            srcp.replace(destp)
            parked.append(name)
    old_runner = DST / 'runner'
    if old_runner.exists():
        old_runner.replace(archive / 'runner_v05')
        parked.append('runner')
    for evname in ('evidence_v05', 'evidence_v04'):
        ev = DST / evname
        if ev.exists():
            ev.replace(archive / evname)
            parked.append(evname)

    for rel in OVERLAY:
        copy_file(PAYLOAD / rel, DST / rel)
    for rel in ('runner/run_modify_v05_brick.py', 'runner/start_modify_v05_brick.ps1', 'runner/poll_header_v05_brick.py'):
        copy_file(PAYLOAD / rel, DST / rel)

    overlay_err, overlay_shas = check_shas(DST, OVERLAY, 'overlay')
    errors.extend(overlay_err)
    dst_err2, dst_shas2 = check_shas(DST, BASELINE, 'dst_after_overlay')
    errors.extend(dst_err2)

    if (DST / 'RUNNING.lock').exists() or (DST / 'RUNNING_V05.lock').exists() or (DST / 'RUNNING_V05_BRICK.lock').exists():
        errors.append('live_lock_present_after_setup')

    # Confirm wall_height still 2.4 in copied config
    cfg = json.loads((DST / 'app' / 'config.json').read_text(encoding='utf-8'))
    wall_height = cfg.get('wall_height')
    if wall_height != 2.4:
        errors.append('wall_height_not_2.4:' + str(wall_height))

    report = {
        'ok': not errors,
        'src': str(SRC),
        'dst': str(DST),
        'src_unmodified': src_shas2 == src_shas and not src_err2,
        'baseline_shas': dst_shas2,
        'art_js_matches_box_review_copy': dst_shas2.get('app/src/art.js') == 'b3078815c2dc2fa54f9a2b3ea9ae6ba859393845ca602d841c19f6fadf8741fe',
        'config_sha_matches_required': dst_shas2.get('app/config.json') == '3a63348f0f91f6711afbb84f6272ee466ba98b9d49af8d5d81b7cc7e43c72342',
        'wall_height': wall_height,
        'overlay_shas': overlay_shas,
        'parked_into_from_v05_readonly': parked,
        'errors': errors,
        'runner_sha256': sha(DST / 'runner' / 'run_modify_v05_brick.py'),
        'start_ps1_sha256': sha(DST / 'runner' / 'start_modify_v05_brick.ps1'),
        'poll_sha256': sha(DST / 'runner' / 'poll_header_v05_brick.py'),
        'did_not_write_source': True,
        'did_not_copy_v05_exits_as_live': 'EXIT_MODIFY_V05.json' in parked or not (DST / 'EXIT_MODIFY_V05.json').exists(),
        'note': 'Read-only copy of v0.5 wall workdir plus v0.5 brick overlay. Source was not written. Did not unzip v0.3 pack over app/. Did not touch board_next or v0.4 workdir. Parked v0.5 EXIT/STATUS/HEADER/locks/runner so they are not live files for this stage.',
    }
    (DST / 'SETUP_WORKDIR_V05_BRICK.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)

if __name__ == '__main__':
    main()
