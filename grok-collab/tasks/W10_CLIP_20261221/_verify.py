import hashlib, os, json
os.chdir(r'C:\Users\Administrator\Documents\Codex\W10_CLIP_20261221\raw')
exp = {}
for line in open('SHA256SUMS_box.txt', encoding='utf-8'):
    h, f = line.strip().split('  ', 1)
    exp[f] = h
got = sorted(f for f in os.listdir('.') if f.endswith('.mp4'))
bad = []
for f, h in exp.items():
    d = hashlib.sha256(open(f, 'rb').read()).hexdigest()
    if d != h:
        bad.append(f)
print(json.dumps({'expected': len(exp), 'mp4_on_pc': len(got), 'mismatch': bad, 'extra': [f for f in got if f not in exp], 'bytes': sum(os.path.getsize(f) for f in got)}))
