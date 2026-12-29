#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pathlib import Path
root = Path(r'C:/Users/Admin/Documents/Codex/echo_merge')
p = root / 'runner' / 'run_seg_home.sh'
snip_path = root / 'runner' / 'gate_s2.snippet'
snip = snip_path.read_text(encoding='utf-8')
if not snip.endswith('\n'):
    snip += '\n'
text = p.read_text(encoding='utf-8').replace('\r\n', '\n')
text = text.replace('GATE:layout|s1a)', 'GATE:layout|s1a|s1b|s2)', 1)
marker = '[ "$GATE" = s2 ]'
if marker in text:
    print('S2_GATE_ALREADY')
else:
    needle = 'elif [ "$GATE" = s1b ]; then'
    if needle not in text:
        raise SystemExit('s1b needle missing')
    text = text.replace(needle, snip + needle, 1)
    print('S2_GATE_INSERTED')
p.write_bytes(text.encode('utf-8'))
t2 = p.read_text(encoding='utf-8')
assert marker in t2
assert '[ "$GATE" = s1b ]' in t2
assert '[ "$GATE" = layout ]' in t2
assert '"S1a PASS"' in t2
print('VERIFY_OK bytes', p.stat().st_size)
