import json, hashlib, os, zipfile, pathlib, sys, shutil

EXPECTED = pathlib.Path(r'C:\Users\Administrator\codex-runs\006_workflow_v2_revise_techplan')
STAGING_ZIP = pathlib.Path(r'C:\Users\Administrator\codex-runs\_staging_006_revise_techplan\payload_revise_tech_plan.zip')
FORBIDDEN = [
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_workflow_v2_impl'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\board_next'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_gemini_codex_trial'),
]
MANIFEST_NAME = 'SHA_MANIFEST.json'
FROZEN_V1_TECH_PLAN_SHA = 'dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630'
BAK_NAME = 'TECH_PLAN.md.bak_freeze_v1'
FORBIDDEN_NAME_MARKERS = (
    'whitebox_editor',
    '006_gemini_codex_trial',
    'b6fada8f626b187667ef34942ff3f3649bfec31d5f60d2f4858071567d29b301',
    'b679f2c77383cd52faa5cb99de487a945aa89129effe979e930c20d4c4aa3e85',
)


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def main():
    if EXPECTED in FORBIDDEN or any(str(EXPECTED).lower().startswith(str(d).lower() + os.sep) or str(EXPECTED).lower() == str(d).lower() for d in FORBIDDEN):
        raise SystemExit('refusing forbidden workdir')
    if not STAGING_ZIP.is_file():
        raise SystemExit('payload zip missing: ' + str(STAGING_ZIP))
    if EXPECTED.exists():
        lock = EXPECTED / 'RUNNING.lock'
        if lock.is_file():
            raise SystemExit('RUNNING.lock already exists in revise_techplan workdir; refuse second start')
        leftovers = [p for p in EXPECTED.rglob('*') if p.is_file()]
        if leftovers:
            raise SystemExit('revise_techplan workdir already has files; refuse to mix: ' + str(len(leftovers)))
    EXPECTED.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(STAGING_ZIP, 'r') as z:
        names = z.namelist()
        if MANIFEST_NAME not in names:
            raise SystemExit('manifest missing in zip')
        if BAK_NAME not in names:
            raise SystemExit('bak_freeze_v1 missing in zip')
        for n in names:
            low = n.replace('\\', '/').lower()
            if n.startswith('/') or n.startswith('\\') or '..' in pathlib.PurePosixPath(n).parts or ':' in n:
                raise SystemExit('unsafe zip entry: ' + n)
            if any(m in low for m in FORBIDDEN_NAME_MARKERS):
                raise SystemExit('forbidden payload entry: ' + n)
        z.extractall(EXPECTED)
    bak = EXPECTED / BAK_NAME
    tech = EXPECTED / 'TECH_PLAN.md'
    if not bak.is_file():
        raise SystemExit('bak missing after extract')
    if sha(bak) != FROZEN_V1_TECH_PLAN_SHA:
        raise SystemExit('bak sha mismatch after extract: ' + sha(bak))
    if not tech.is_file() or sha(tech) != FROZEN_V1_TECH_PLAN_SHA:
        raise SystemExit('initial TECH_PLAN.md sha mismatch: ' + (sha(tech) if tech.is_file() else 'missing'))
    man = json.loads((EXPECTED / MANIFEST_NAME).read_text(encoding='utf-8'))
    errors = []
    copied = {}
    for rel, want in man['files'].items():
        fp = EXPECTED / rel
        if not fp.is_file():
            errors.append('missing:' + rel)
            continue
        got = sha(fp)
        copied[rel] = got
        if got != want:
            errors.append('sha_mismatch:' + rel + ':' + got)
    out = {
        'ok': not errors,
        'workdir': str(EXPECTED),
        'zip': str(STAGING_ZIP),
        'copied_sha256': copied,
        'errors': errors,
        'bak_freeze_v1_sha256': sha(bak),
        'initial_tech_plan_sha256': sha(tech),
        'did_not_overwrite_existing_matching_bak': True,
        'did_not_write_other_task_dirs': True,
        'did_not_copy_editor_html_or_prior_trial_or_v05_app_tree': True,
        'did_not_touch_box_frozen_tech_plan': True,
    }
    (EXPECTED / 'SETUP_WORKDIR_REVISE_TECH_PLAN.json').write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit('setup sha failed')


if __name__ == '__main__':
    main()
