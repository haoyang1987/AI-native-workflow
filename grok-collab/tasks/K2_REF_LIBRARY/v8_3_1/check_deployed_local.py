#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import hashlib, re, json, subprocess, sys
from pathlib import Path

src = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_1/k2_ref_library_v8_3_1.html")
dep = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_1/deployed_v3.html")
sb, db = src.read_bytes(), dep.read_bytes()
st, dt = sb.decode("utf-8"), db.decode("utf-8")
print("SRC", len(sb), hashlib.sha256(sb).hexdigest())
print("DEP", len(db), hashlib.sha256(db).hexdigest())
print("EQUAL", sb == db)
print("FFFD_SRC", st.count("\ufffd"), "FFFD_DEP", dt.count("\ufffd"))
print("charset", "charset='utf-8'" in dt or 'charset="utf-8"' in dt or "charset=utf-8" in dt.lower())
print("title", re.search(r"<title>(.*?)</title>", dt).group(1) if re.search(r"<title>", dt) else None)
print("verbar_v831", "v8.3.1" in dt)
print("daily40", "灵感日报（40）" in dt)
print("daily23", 'id="daily-2026-11-23"' in dt)
print("daily_cards", dt.count('class="card daily-card"'))
print("direction", len(re.findall(r'class="card direction-card', dt)))
print("video", dt.count('class="card video-card"'))
print("w6", dt.count('id="dir-inc-w6-84"'), dt.count('id="dir-inc-w6-93"'))
print("storage", "k2IncubationReferenceVideoMarksV1" in dt)
print("quoted", "'机制分类':v.category" in dt and "r['标记状态']" in dt)

# locate FFFD and nearby context
if "\ufffd" in dt:
    idxs = [i for i,ch in enumerate(dt) if ch == "\ufffd"]
    print("FFFD_COUNT_CHARS", len(idxs), "UNIQUE_RUNS")
    # group consecutive
    runs = []
    start = idxs[0]; prev = idxs[0]
    for i in idxs[1:]:
        if i == prev+1:
            prev = i
        else:
            runs.append((start, prev, prev-start+1))
            start = prev = i
    runs.append((start, prev, prev-start+1))
    print("FFFD_RUNS", len(runs), "examples:")
    for a,b,n in runs[:15]:
        ctx = dt[max(0,a-40):b+41].replace("\n"," ")
        print(f"  @{a} n={n} :: {ctx}")

# byte-level diff summary if lengths close
if sb != db:
    # find first difference
    m = min(len(sb), len(db))
    first = next((i for i in range(m) if sb[i]!=db[i]), None)
    print("FIRST_BYTE_DIFF", first, "src_extra", len(sb)-m, "dep_extra", len(db)-m)
    if first is not None:
        print("SRC_AROUND", sb[max(0,first-20):first+30])
        print("DEP_AROUND", db[max(0,first-20):first+30])

# node --check
scripts = re.findall(r"<script>(.*?)</script>", dt, re.S)
tmp = Path("/tmp/_dep_script_check.js")
tmp.write_text("\n".join(scripts), encoding="utf-8")
r = subprocess.run(["node", "--check", str(tmp)], capture_output=True, text=True)
print("NODE_CHECK", "PASS" if r.returncode==0 else "FAIL")
if r.returncode!=0:
    print(r.stderr or r.stdout)
tmp.unlink(missing_ok=True)
