from pathlib import Path
p = Path(r'C:\Users\Admin\Documents\Codex\echo_merge\runner\run_seg_home.sh')
t = p.read_text(encoding='utf-8')
old = 'export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/usr/bin:/bin:/mingw64/bin:$PATH"'
new = 'export PATH="/c/Users/Admin/AppData/Roaming/npm:/c/Program Files/nodejs:/c/Users/Admin/AppData/Local/Programs/Python/Python312:/usr/bin:/bin:/usr/bin/core_perl:/mingw64/bin:$PATH"'
if old not in t:
    raise SystemExit('path line missing')
p.write_text(t.replace(old,new,1), encoding='utf-8', newline='\n')
print('path patched')