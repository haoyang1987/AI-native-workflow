# -*- coding: utf-8 -*-
import pathlib
d = pathlib.Path(r"C:\Users\Administrator\k2_ref_library\v8_3_32_20261229")
b = (d / "deployed_v25.html").read_text(encoding="utf-8")
a = (d / "k2_ref_library_v8_3_32.html").read_text(encoding="utf-8")
pos = []
i = 0
while True:
    j = b.find("\ufffd", i)
    if j < 0:
        break
    pos.append(j)
    i = j + 1
print("fffd positions", pos)
for j in pos:
    print("DEP", repr(b[max(0, j-90):j+90]))
print("today ids", [b.count('id="daily-20261229-%02d"' % n) for n in range(1, 9)])
print("tab191", "灵感日报（191）" in b, "ver", "v8.3.32" in b)

def card(s, n):
    key = 'id="daily-20261229-%02d"' % n
    k = s.find(key)
    st = s.rfind("<article", 0, k)
    en = s.find("</article>", k)
    return s[st:en]

for n in range(1, 9):
    ca, cb = card(a, n), card(b, n)
    print("today", n, "equal", ca == cb, "fffd", cb.count("\ufffd"))

# nearest card id before each fffd
import re
for j in pos:
    ids = list(re.finditer(r'id="([^"]+)"', b[:j]))
    print("near id", ids[-1].group(1) if ids else None)
