import json
from pathlib import Path
base = Path("/workspace/tasks/K2_006A01/_review_r18_20261125_0054")
exitj = json.loads((base / "official/EXIT_G1_FLAIL_r18.json").read_text(encoding="utf-8"))
val = json.loads((base / "official/EXIT_G1_FLAIL_r18.validation.json").read_text(encoding="utf-8"))
print("=== VALIDATION DETAILS ===")
for k in ["verdict","validated_at","session_start","mother_assembled","mother_modules","g1_phys_blend","g1_phys_film","script_before","script_after","fails","checked"]:
    v = val.get(k)
    s = json.dumps(v, ensure_ascii=False)
    print(k + ":")
    print(s[:4000])
    print("---")
ev = exitj["evidence"]
nl = chr(13) + chr(10)
lines = ["@echo off", "setlocal", "echo HASHCHECK_START"]
for i, e in enumerate(ev, 1):
    p = e["path"]
    lines.append("echo EVIDENCE_%d CHECK=%s" % (i, e["check"]))
    lines.append("echo EXPECTED=%s" % e["sha256"])
    lines.append('certutil -hashfile "%s" SHA256' % p)
lines.append("echo HASHCHECK_END")
cmdp = base / "hashcheck_r18.cmd"
cmdp.write_text(nl.join(lines) + nl, encoding="utf-8")
print("wrote", cmdp, "bytes", cmdp.stat().st_size, "evidence", len(ev))
