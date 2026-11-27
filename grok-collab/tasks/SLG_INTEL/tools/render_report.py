#!/usr/bin/env python3
# 用法: render_report.py slg_intel_YYYYMMDD.md  -> 同目录生成 .html 和 .pdf
import sys,os,re,subprocess,markdown
src=sys.argv[1]; base=os.path.splitext(src)[0]
md=open(src,encoding='utf-8').read()
title=(re.search(r'^#\s+(.+)$',md,re.M) or [None,'SLG 信息日报'])[1]
body=markdown.markdown(md,extensions=['tables','fenced_code','sane_lists','toc'])
css="""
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
html=f"<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{title}</title><style>{css}</style></head><body>{body}</body></html>"
open(base+'.html','w',encoding='utf-8').write(html)
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={base}.pdf','file://'+os.path.abspath(base+'.html')],check=True,capture_output=True,timeout=120)
print(base+'.html');print(base+'.pdf')
