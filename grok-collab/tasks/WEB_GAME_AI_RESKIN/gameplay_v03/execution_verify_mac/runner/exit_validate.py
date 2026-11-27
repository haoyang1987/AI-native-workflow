#!/usr/bin/env python3
import json, sys, hashlib, pathlib
ej, sesf, root = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
d = json.load(open(ej, encoding="utf-8"))
errs = []
for k in ("result", "session", "stage"):
    if k not in d:
        errs.append("missing_" + k)
if d.get("stage") != "VERIFY_MAC":
    errs.append("stage=" + str(d.get("stage")))
want = sesf.read_text().strip() if sesf.exists() else ""
if want and d.get("session") and d.get("session") != want:
    errs.append("session_mismatch")
ev = d.get("evidence") or []
if not ev:
    errs.append("no_evidence")

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

for item in ev:
    if not isinstance(item, dict):
        errs.append("evidence_not_obj")
        continue
    p = item.get("path") or item.get("file")
    s = item.get("sha256") or item.get("sha")
    if not p or not s:
        errs.append("evidence_missing_path_or_sha")
        continue
    fp = pathlib.Path(p)
    if not fp.is_absolute():
        fp = root / p
    if not fp.exists():
        errs.append("missing_file:" + str(p))
        continue
    got = sha(fp)
    if got.lower() != s.lower():
        errs.append("sha_mismatch:" + str(p))

st = root / "STATUS_VERIFY_MAC.md"
if st.exists():
    raw = st.read_bytes()
    try:
        t = raw.decode("utf-8")
        if t.startswith("\ufeff"):
            errs.append("status_bom")
    except Exception:
        errs.append("status_not_utf8")
else:
    errs.append("missing_STATUS_VERIFY_MAC.md")

if d.get("result") == "PASS" and d.get("ask"):
    errs.append("open_ask_with_pass")
if str(ej).endswith("EXIT_VERIFY.json") or str(ej).endswith("EXIT_MODIFY.json"):
    errs.append("wrong_exit_filename")

if errs:
    print("FAIL " + ",".join(errs))
    sys.exit(1)
print("OK result=" + str(d.get("result")))
