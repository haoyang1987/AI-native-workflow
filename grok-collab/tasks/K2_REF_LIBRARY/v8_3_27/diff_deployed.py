from pathlib import Path
import difflib, re, subprocess
a = Path("k2_ref_library_v8_3_27.html").read_text(encoding="utf-8")
b = Path("deployed_v21.html").read_text(encoding="utf-8")
print(len(a.encode()), len(b.encode()), b.count("\ufffd"))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        print(tag, repr(a[max(0,i1-60):i2+60]), "\n   ->", repr(b[max(0,j1-60):j2+60]))
scripts = re.findall(r"<script>(.*?)</script>", b, re.S)
Path("_dep.js").write_text("\n".join(scripts), encoding="utf-8")
p = subprocess.run(["node","--check","_dep.js"], capture_output=True, text=True)
print("scripts", len(scripts), "node", p.returncode, p.stderr[:300])
Path("_dep.js").unlink()
m = re.search(r"<meta[^>]*charset[^>]*>", b, re.I)
print("charset", m.group(0) if m else None)
