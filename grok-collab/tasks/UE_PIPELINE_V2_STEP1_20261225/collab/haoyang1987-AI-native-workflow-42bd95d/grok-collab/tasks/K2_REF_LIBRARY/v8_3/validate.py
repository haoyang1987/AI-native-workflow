#!/usr/bin/env python3
from pathlib import Path
from html.parser import HTMLParser
import hashlib, re, collections
p = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3/K2_新包装与新孵化_参考原型库_v8.3_2026-11-20.html")
t = p.read_text(encoding="utf-8")

class V(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.err = []
        self.ids = collections.Counter()
        self.void = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids[d["id"]] += 1
        if tag not in self.void:
            self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in self.void:
            return
        if tag in self.stack:
            while self.stack and self.stack[-1] != tag:
                self.stack.pop()
            if self.stack and self.stack[-1] == tag:
                self.stack.pop()
        else:
            self.err.append("unmatched close " + tag)

v = V()
v.feed(t)
dups = [(i, c) for i, c in v.ids.items() if c > 1]
print("bytes", p.stat().st_size)
print("sha256", hashlib.sha256(t.encode()).hexdigest())
print("parser unmatched-close", len(v.err), "stack leftover", len(v.stack), "dups", len(dups))
if v.err[:8]:
    print("err", v.err[:8])
if dups:
    print("dups", dups[:15])
print("lead v8.3", "当前库（v8.3）" in t)
print("lead leftover v8.2", "当前库（v8.2）：" in t)
print("FFFD", t.count("\ufffd"))
a = len(re.findall(r'id="video-v-w6-[^"]+" data-kind="video" data-evidence="A"', t))
b = len(re.findall(r'id="video-v-w6-[^"]+" data-kind="video" data-evidence="B"', t))
print("w6 video A", a, "B", b, "total", a + b)
print("w6 direction", t.count('class="card direction-card w6-card"'))
print("key", "k2IncubationReferenceVideoMarksV1" in t)
print("已排除", t.count('data-mark="已排除"'))
print("infer punct", "失败。产品尚未初筛" in t)
print("tab58", "新孵化项目（58 + 研究 4）" in t)
# quoted Chinese key
print("quoted 机制分类", t.count('"机制分类"') + t.count("'机制分类'"))
