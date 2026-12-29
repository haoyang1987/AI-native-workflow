import hashlib, json, os, shutil, sys
from pathlib import Path

SRC = Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale')
DST = Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall')
PAYLOAD = Path(r'C:\Users\Administrator\codex-runs\_staging_v05_payload')
FORBIDDEN = [
    SRC,
    Path(r'C:\Users\Administrator\codex-runs\board_next'),
    Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2'),
    Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3'),
]
BASELINE = {
    'app/config.json': '9e049b67073ae10849943f6ebe5340948a79127bbb07cb03ff0e764844b524d3',
    'app/src/layout.js': '7cda0b2651f8b06755e19b5095d1a79156cd5abb75d6110b3ac5f819a83d802d',
    'app/src/art.js': '2a8eb85c3e5cd4f083a261c83f7b8a2536e85e275f4de651aea0d410314a92d4',
    'app/src/sim.js': '68ba969e08278bde2120b40ee4a0c7f4a2015015be541a5f26373d0f2b8400e4',
}
OVERLAY = {
    'BRIEF.md': '62039eb95117461b2fbbf5cc3b075b7b1f7241013cc0ec5dcc242fd3547cc110',
    'APPROVAL.json': '39484f6f6808ebece59b71294427aad84e60114da4ed47f91dac78bd161e137c',
    'PROMPT.md': '0d4a18cda391bcb6de09bc36db246b67038776747c917a6f378abc4f4b3b53de',
    'inputs/CONFIG_V04.json': '9e049b67073ae10849943f6ebe5340948a79127bbb07cb03ff0e764844b524d3',
    'inputs/EXIT_MODIFY_V04.json': '4d948e8140e43af989c744a0c23d402bece7b47b00173be218d145dd376b40f0',
    'inputs/CONFIG_APPROVED_SNAPSHOT.json': '90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e',
    'inputs/MEASUREMENTS_V04.json': 'c4aa27206a008918811bf04836f88461c3a3a8f5b47a1748f90b85a5cf69141a',
    'inputs/room_wall_comparison.png': 'efd29d17353dde2c7178d1d7147d9d08ab04ee3eac485c5bda7c9d23e66a9f5e',
}
MOVE_ROOT = [
    'APPROVAL.json', 'BRIEF.md', 'PROMPT.md', 'BRIEF_DEADLINE_APPEND.json',
    'EXIT_MODIFY_V04.json', 'HEADER_MODIFY_V04.json', 'LAUNCH_MODIFY_V04.json',
    'MODEL_AVAILABILITY_MODIFY_V04.json', 'NOTIFICATION_PENDING_MODIFY_V04.json',
    'SETUP_WORKDIR.json', 'STATUS_MODIFY_V04.md',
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
    # verbatim bytes; do not alter newlines
    data = Path(src).read_bytes()
    Path(dst).write_bytes(data)
    if sha(dst) != sha(src):
        raise SystemExit('copy_sha_mismatch:' + str(src))


def main():
    errors = []
    if DST.exists():
        raise SystemExit('refuse: dest already exists: ' + str(DST))
    if not SRC.is_dir():
        raise SystemExit('refuse: v0.4 source missing: ' + str(SRC))
    if not PAYLOAD.is_dir():
        raise SystemExit('refuse: payload missing: ' + str(PAYLOAD))
    for bad in FORBIDDEN:
        if DST.resolve() == bad.resolve():
            raise SystemExit('refuse: dest equals forbidden path ' + str(bad))
    src_err, src_shas = check_shas(SRC, BASELINE, 'src')
    if src_err:
        raise SystemExit('source_baseline_invalid:' + ';'.join(src_err))
    pay_err, pay_shas = check_shas(PAYLOAD, OVERLAY, 'payload')
    runner_py = PAYLOAD / 'runner' / 'run_modify_v05.py'
    start_ps1 = PAYLOAD / 'runner' / 'start_modify_v05.ps1'
    poll_py = PAYLOAD / 'runner' / 'poll_header_v05.py'
    for fp in (runner_py, start_ps1, poll_py):
        if not fp.is_file():
            pay_err.append('payload_missing:' + fp.name)
    if pay_err:
        raise SystemExit('payload_invalid:' + ';'.join(pay_err))

    # Copy tree; never write into SRC.
    shutil.copytree(SRC, DST, copy_function=shutil.copy2)
    # Confirm source unchanged
    src_err2, src_shas2 = check_shas(SRC, BASELINE, 'src_after')
    if src_err2 or src_shas2 != src_shas:
        errors.append('source_changed_during_copy')
        errors.extend(src_err2)

    dst_err, dst_shas = check_shas(DST, BASELINE, 'dst')
    errors.extend(dst_err)

    # In dest only: park v0.4 execution artifacts so the new session is not confused
    parked = []
    archive = DST / 'from_v04_readonly'
    archive.mkdir(exist_ok=True)
    for name in MOVE_ROOT:
        srcp = DST / name
        if srcp.exists():
            destp = archive / name
            srcp.replace(destp)
            parked.append(name)
    old_runner = DST / 'runner'
    if old_runner.exists():
        old_runner.replace(archive / 'runner_v04')
        parked.append('runner')

    # Overlay v0.5 brief/prompt/approval/inputs/runner (verbatim bytes)
    for rel in OVERLAY:
        copy_file(PAYLOAD / rel, DST / rel)
    for rel in ('runner/run_modify_v05.py', 'runner/start_modify_v05.ps1', 'runner/poll_header_v05.py'):
        copy_file(PAYLOAD / rel, DST / rel)

    overlay_err, overlay_shas = check_shas(DST, OVERLAY, 'overlay')
    errors.extend(overlay_err)
    # Re-check baseline after overlay (must still match; overlay must not touch app/)
    dst_err2, dst_shas2 = check_shas(DST, BASELINE, 'dst_after_overlay')
    errors.extend(dst_err2)

    report = {
        'ok': not errors,
        'src': str(SRC),
        'dst': str(DST),
        'src_unmodified': src_shas2 == src_shas and not src_err2,
        'baseline_shas': dst_shas2,
        'overlay_shas': overlay_shas,
        'parked_into_from_v04_readonly': parked,
        'errors': errors,
        'runner_sha256': sha(DST / 'runner' / 'run_modify_v05.py'),
        'start_ps1_sha256': sha(DST / 'runner' / 'start_modify_v05.ps1'),
        'poll_sha256': sha(DST / 'runner' / 'poll_header_v05.py'),
        'note': 'Read-only copy of v0.4 workdir plus v0.5 overlay. Source was not written. Did not unzip v0.3 pack over app/. Did not touch board_next.',
    }
    (DST / 'SETUP_WORKDIR_V05.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)

if __name__ == '__main__':
    main()
