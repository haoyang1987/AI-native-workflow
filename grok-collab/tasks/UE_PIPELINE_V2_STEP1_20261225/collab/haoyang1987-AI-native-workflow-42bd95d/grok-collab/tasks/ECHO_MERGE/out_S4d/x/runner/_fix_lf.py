from pathlib import Path
root = Path(r'C:\Users\Admin\Documents\Codex\echo_merge')
for rel in [
  'runner/EXPECTED_SHA.txt','runner/INPUTS_SHA256SUMS.txt',
  'runner/run_seg_home.sh','runner/run_s1_home.sh','runner/prompt_S1a.md',
  'runner/_preflight_check.sh'
]:
    p = root/rel
    if not p.exists():
        print('missing', rel); continue
    data = p.read_bytes()
    # strip UTF-8 BOM
    if data.startswith(b'\xef\xbb\xbf'):
        data = data[3:]
    text = data.decode('utf-8')
    text = text.replace('\r\n','\n').replace('\r','\n')
    p.write_bytes(text.encode('utf-8'))
    print('fixed', rel, 'lines', text.count('\n')+1)
# also ensure BRIEF etc don't have weird names - list top
for f in root.iterdir():
    print('top', repr(f.name))