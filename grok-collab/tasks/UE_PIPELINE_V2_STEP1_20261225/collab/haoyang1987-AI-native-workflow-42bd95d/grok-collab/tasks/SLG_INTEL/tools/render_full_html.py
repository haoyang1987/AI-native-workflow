#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把日报/周报正文 md 与附录渲成完整 HTML（同名）。只出 HTML，不出 PDF。"""
from __future__ import annotations
import argparse, hashlib, re
from pathlib import Path
import markdown

CSS = """
@page{size:A4;margin:14mm 12mm}
body{font-family:'Noto Sans CJK SC','Noto Serif CJK SC',sans-serif;color:#1f2329;line-height:1.65;font-size:14px;max-width:880px;margin:0 auto;padding:24px}
h1{font-size:24px;border-bottom:3px solid #3370ff;padding-bottom:8px}
h2{font-size:19px;color:#3370ff;margin-top:28px;border-left:4px solid #3370ff;padding-left:8px}
h3{font-size:16px;margin-top:18px}
table{border-collapse:collapse;width:100%;margin:10px 0;font-size:12.5px;page-break-inside:auto}
th,td{border:1px solid #dee0e3;padding:6px 8px;vertical-align:top;word-break:break-word}
th{background:#f0f4ff}tr:nth-child(even) td{background:#fafbfc}
a{color:#3370ff;word-break:break-all}code{background:#f2f3f5;padding:1px 4px;border-radius:3px}
blockquote{border-left:3px solid #c9cdd4;margin:8px 0;padding:2px 12px;color:#646a73}
"""

def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--title", required=True)
    ap.add_argument("--body", required=True)
    ap.add_argument("--appendix", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    body = Path(a.body).read_text(encoding="utf-8").strip()
    appendix = Path(a.appendix).read_text(encoding="utf-8").strip()
    parts = ["# " + a.title, "", body, ""]
    if not re.match(r"^#\s+", appendix):
        parts += ["# 附录", ""]
    parts.append(appendix)
    md = "\n".join(parts) + "\n"
    html_body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists", "toc"])
    title_esc = a.title.replace("<", "&lt;").replace(">", "&gt;")
    html = (
        "<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        "<title>" + title_esc + "</title><style>" + CSS + "</style></head><body>" + html_body + "</body></html>"
    )
    out = Path(a.out)
    out.write_text(html, encoding="utf-8")
    raw = out.read_bytes()
    print("OUT=" + str(out))
    print("BYTES=" + str(len(raw)))
    print("SHA256=" + hashlib.sha256(raw).hexdigest())
    print("BODY_SHA=" + sha256(Path(a.body)))
    print("APPENDIX_SHA=" + sha256(Path(a.appendix)))

if __name__ == "__main__":
    main()
