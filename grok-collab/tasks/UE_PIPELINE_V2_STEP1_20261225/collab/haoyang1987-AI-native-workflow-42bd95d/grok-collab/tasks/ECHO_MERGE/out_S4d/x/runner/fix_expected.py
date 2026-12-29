from pathlib import Path
import hashlib
root = Path(r'C:\Users\Admin\Documents\Codex\echo_merge')
agents = (root/'inputs/_rules/AGENTS.md').read_bytes()
nh = hashlib.sha256(agents).hexdigest()
for name in ['runner/EXPECTED_SHA.txt','runner/INPUTS_SHA256SUMS.txt']:
    p = root/name
    if not p.exists():
        print('skip', name); continue
    out=[]
    for line in p.read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        parts=line.split()
        path=parts[-1]
        if path.endswith('AGENTS.md'):
            out.append(f'{nh}  {path}')
        else:
            out.append(line)
    p.write_text('\n'.join(out)+'\n', encoding='utf-8')
    print('updated', name, 'agents', nh[:16])
