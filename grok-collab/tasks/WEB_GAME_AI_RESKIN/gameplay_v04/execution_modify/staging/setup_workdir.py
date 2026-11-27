import hashlib, json, os, sys, zipfile
from pathlib import Path

W = Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v04_scale')
FORBIDDEN = [
    Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2'),
    Path(r'C:\Users\Administrator\codex-runs\006_gameplay_v03_T3'),
]
EXPECT = {
    'BRIEF.md': 'b0df5b30e3776ecf2f580dff503bccf0a0fd61350afeba9ca60f4fff406cdb24',
    'APPROVAL.json': 'c02eaa5e30f12f7e01aafccda3fa068e0e7a0320831e17441bbbdf273045c191',
    'PROMPT.md': '4b1d7a7b65a85a203b5b102314027ac105c5871145504a5d8c4fc3a808527089',
    'inputs/CONFIG_APPROVED_SNAPSHOT.json': '90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e',
    'inputs/PROPORTION_REPORT.md': '8e1661b7934c1ee307b9502d5071e4a371c1c43b2f7ba920450faa24e6b82877',
    'inputs/MEASUREMENTS.json': '28dcc98fb125f1b4fab8737e58dfeaa5beeeffb3010162f1a9537e5a6587048d',
    'WEB_GAME_AI_RESKIN_006_v0.3_app.zip': 'd848109d5b2b28067ea2520df80f72c63ac13071991c24f7e93381405f38b899',
}
CONFIG_SHA = '82b5c6442a70a293a0fcddb06b057b99671802dfb9bf43f2ea4fd404e9c5d4ed'

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def main():
    for bad in FORBIDDEN:
        if W.resolve() == bad.resolve():
            raise SystemExit('refuse: workdir equals forbidden v0.3 path')
        if bad.exists() and W.exists() and W.resolve() in (bad / 'x').parents:
            raise SystemExit('refuse: workdir inside forbidden v0.3 path')
    W.mkdir(parents=True, exist_ok=True)
    if (W / 'RUNNING.lock').exists() or (W / 'RUNNING_V04.lock').exists():
        raise SystemExit('refuse: v0.4 lock already present')
    errors = []
    shas = {}
    for rel, want in EXPECT.items():
        fp = W / rel
        if not fp.is_file():
            errors.append('missing:' + rel)
            continue
        got = sha(fp)
        shas[rel] = got
        if got != want:
            errors.append('sha_mismatch:' + rel + ':' + got)
    zpath = W / 'WEB_GAME_AI_RESKIN_006_v0.3_app.zip'
    if zpath.is_file() and shas.get('WEB_GAME_AI_RESKIN_006_v0.3_app.zip') == EXPECT['WEB_GAME_AI_RESKIN_006_v0.3_app.zip']:
        cfg = W / 'app' / 'config.json'
        if not cfg.is_file():
            with zipfile.ZipFile(zpath) as z:
                # safety: only extract app/ entries
                for info in z.infolist():
                    name = info.filename.replace('\\', '/')
                    if name.startswith('app/') and '..' not in name.split('/'):
                        z.extract(info, W)
        if not (W / 'app' / 'config.json').is_file():
            errors.append('unzip_failed_missing_app_config')
        else:
            got = sha(W / 'app' / 'config.json')
            shas['app/config.json'] = got
            if got != CONFIG_SHA:
                errors.append('config_sha_mismatch_before_modify:' + got)
    report = {
        'workdir': str(W),
        'ok': not errors,
        'errors': errors,
        'shas': shas,
    }
    (W / 'SETUP_WORKDIR.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit(1)

if __name__ == '__main__':
    main()
