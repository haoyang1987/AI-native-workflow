import json, hashlib, os, zipfile, pathlib, sys

TZ_NOTE = 'Asia/Shanghai'
EXPECTED = pathlib.Path(r'C:\Users\Administrator\codex-runs\006_workflow_v2_techplan')
STAGING_ZIP = pathlib.Path(r'C:\Users\Administrator\codex-runs\_staging_006_techplan\payload_techplan.zip')
FORBIDDEN = [
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v05_brick'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v05_wall'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\board_next'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2'),
    pathlib.Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3'),
]
MANIFEST_NAME = 'SHA_MANIFEST.json'


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def main():
    if EXPECTED in FORBIDDEN or any(str(EXPECTED).lower().startswith(str(d).lower()) for d in FORBIDDEN):
        raise SystemExit('refusing forbidden workdir')
    if not STAGING_ZIP.is_file():
        raise SystemExit('payload zip missing: ' + str(STAGING_ZIP))
    EXPECTED.mkdir(parents=True, exist_ok=True)
    lock = EXPECTED / 'RUNNING.lock'
    if lock.is_file():
        raise SystemExit('RUNNING.lock already exists in new workdir; refuse second start')
    # extract
    with zipfile.ZipFile(STAGING_ZIP, 'r') as z:
        names = z.namelist()
        if MANIFEST_NAME not in names:
            raise SystemExit('manifest missing in zip')
        # prevent path escape
        for n in names:
            if n.startswith('/') or n.startswith('\\') or '..' in pathlib.PurePosixPath(n).parts or ':' in n:
                raise SystemExit('unsafe zip entry: ' + n)
        z.extractall(EXPECTED)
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
        'did_not_write_other_task_dirs': True,
        'did_not_copy_editor_html_or_prior_trial_or_v05_app_tree': True,
    }
    (EXPECTED / 'SETUP_WORKDIR_TECH_PLAN.json').write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit('setup sha failed')


if __name__ == '__main__':
    main()
