#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Align deployed copy against source; list each replaced source character and its location."""
import json, re, sys
from collections import Counter
SRC = sys.argv[1]
DEP = sys.argv[2]
src = open(SRC, encoding="utf-8").read()
dep = open(DEP, encoding="utf-8", errors="replace").read()
LOOK = 60

def find_resync(s, i, d, j):
    # find smallest k (chars skipped in src) and m (chars skipped in dep) so that s[i+k:i+k+LOOK]==d[j+m:j+m+LOOK]
    for total in range(1, 40):
        for k in range(0, total + 1):
            m = total - k
            if s[i+k:i+k+LOOK] == d[j+m:j+m+LOOK]:
                return k, m
    return None

events = []
i = j = 0
n, m = len(src), len(dep)
while i < n and j < m:
    if src[i] == dep[j]:
        i += 1; j += 1
        continue
    r = find_resync(src, i, dep, j)
    if r is None:
        events.append({"src_pos": i, "dep_pos": j, "src": src[i:i+10], "dep": dep[j:j+10], "resync": False})
        break
    k, mm = r
    events.append({"src_pos": i, "dep_pos": j, "src": src[i:i+k], "dep": dep[j:j+mm]})
    i += k; j += mm
if i < n or j < m:
    events.append({"tail_src": n - i, "tail_dep": m - j})

# context classification
script_spans = [(mm.start(), mm.end()) for mm in re.finditer(r"<script\b.*?</script>", src, re.S)]
def in_script(p):
    return any(a <= p < b for a, b in script_spans)
def attr_at(p):
    # find last '<' before p, then see attribute name before p within tag
    lt = src.rfind("<", 0, p)
    gt = src.rfind(">", 0, p)
    if lt > gt:
        seg = src[lt:p]
        am = list(re.finditer(r'\s([a-zA-Z:-]+)=("[^"]*|\'[^\']*)$', seg))
        if am:
            return am[-1].group(1)
        return "tag"
    return None
def card_at(p):
    # nearest preceding article id
    a = src.rfind("<article", 0, p)
    if a < 0:
        return None
    end = src.find("</article>", a)
    if end < p:
        return None
    mm = re.search(r'id="([^"]+)"', src[a:a+400])
    return mm.group(1) if mm else None

rows = []
for e in events:
    if "src_pos" not in e:
        rows.append(e); continue
    p = e["src_pos"]
    loc = "script" if in_script(p) else (attr_at(p) or "text")
    e["loc"] = loc
    e["card"] = card_at(p)
    e["ctx"] = src[max(0, p-25):p] + "【" + e["src"] + "】" + src[p+len(e["src"]):p+len(e["src"])+25]
    rows.append(e)

out = {
    "src": SRC, "dep": DEP,
    "src_fffd": src.count("\ufffd"), "dep_fffd": dep.count("\ufffd"),
    "events": len(events),
    "dep_fffd_in_events": sum(e.get("dep", "").count("\ufffd") for e in events),
    "by_loc": Counter(e.get("loc") for e in events if "loc" in e),
    "by_src_char": Counter(e.get("src") for e in events if "src" in e),
    "rows": rows,
}
json.dump(out, sys.stdout, ensure_ascii=False, indent=1, default=dict)
