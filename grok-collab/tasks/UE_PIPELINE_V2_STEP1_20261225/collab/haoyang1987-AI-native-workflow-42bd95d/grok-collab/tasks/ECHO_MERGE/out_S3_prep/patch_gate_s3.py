#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pathlib import Path
root = Path(r'C:/Users/Admin/Documents/Codex/echo_merge')
p = root / 'runner' / 'run_seg_home.sh'
snip_path = root / 'runner' / 'gate_s3.snippet'
snip = snip_path.read_text(encoding='utf-8')
if not snip.endswith('\n'):
    snip += '\n'
text = p.read_text(encoding='utf-8').replace('\r\n', '\n')
# comment line may already be stale; best-effort extend GATE list
text = text.replace('GATE:layout|s1a|s1b|s2)', 'GATE:layout|s1a|s1b|s2|s3)', 1)
text = text.replace('GATE:layout|s1a)', 'GATE:layout|s1a|s1b|s2|s3)', 1)
marker = '[ "$GATE" = s3 ]'
if marker in text:
    print('S3_GATE_ALREADY')
else:
    needle = 'elif [ "$GATE" = s2 ]; then'
    if needle not in text:
        raise SystemExit('s2 needle missing')
    text = text.replace(needle, snip + needle, 1)
    print('S3_GATE_INSERTED')
p.write_bytes(text.encode('utf-8'))
t2 = p.read_text(encoding='utf-8')
assert marker in t2
assert '[ "$GATE" = s2 ]' in t2
assert '[ "$GATE" = s1b ]' in t2
assert '"S2 PASS"' in t2
assert '"S3 PASS"' in t2
print('VERIFY_OK bytes', p.stat().st_size)
