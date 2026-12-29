# -*- coding: utf-8 -*-
import pathlib
d = pathlib.Path(r"C:\Users\Administrator\k2_ref_library\v8_3_32_20261229")
b = (d / "deployed_v25.html").read_text(encoding="utf-8")
a = (d / "k2_ref_library_v8_3_32.html").read_text(encoding="utf-8")
j = b.find("\ufffd")
print("context deployed:")
print(b[j-400:j+250])
print("--- local same area ---")
k = a.find("可参考轻操作战斗如何给基地成长提供明确目的")
print("local idx", k)
print(a[k-400:k+250])
print("local count phrase", a.count("轻操作战斗"))
print("dep count good", b.count("轻操作战斗"), "dep count bad", b.count("轻操作战\ufffd"))
