#!/usr/bin/env python3
"""把 data.json 里每张卡的 card_link（tasks/X/TASK.md）渲染成 build/tasks/X/TASK.html，并把链接改成 .html。只读 /workspace/tasks，不写回。"""
import json, sys, os, html, re
build = sys.argv[1]; root = '/workspace'
p = os.path.join(build, 'data.json'); d = json.load(open(p, encoding='utf-8'))
try:
    import markdown
    md = lambda t: markdown.markdown(t, extensions=['tables', 'fenced_code'])
except Exception:
    md = lambda t: '<pre>' + html.escape(t) + '</pre>'
CSS = 'body{background:#0f151a;color:#d8dee4;font:15px/1.65 -apple-system,"PingFang SC","Microsoft YaHei",sans-serif;max-width:960px;margin:0 auto;padding:24px}a{color:#4fd1b5}h1,h2,h3{color:#f0f3f5;border-bottom:1px solid #243039;padding-bottom:4px}code,pre{background:#17212a;border-radius:6px}pre{padding:12px;overflow:auto;white-space:pre-wrap}code{padding:1px 5px}table{border-collapse:collapse}td,th{border:1px solid #2a3640;padding:4px 8px}.top{position:sticky;top:0;background:#0f151a;padding:8px 0;margin-bottom:8px;border-bottom:1px solid #243039}'
done = {}
def fix(o):
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k == 'card_link' and isinstance(v, str) and re.fullmatch(r'tasks/[A-Za-z0-9_\-]+/TASK\.md', v):
                if v not in done:
                    src = os.path.join(root, v); out = v[:-3] + '.html'
                    if os.path.isfile(src):
                        t = open(src, encoding='utf-8', errors='replace').read()
                        name = v.split('/')[1]
                        os.makedirs(os.path.join(build, os.path.dirname(out)), exist_ok=True)
                        open(os.path.join(build, out), 'w', encoding='utf-8').write(
                            f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(name)} · 任务卡</title><style>{CSS}</style></head><body><div class="top"><a href="../../">← 返回工作台</a> · 只读副本 · 源 /workspace/{html.escape(v)}</div>{md(t)}</body></html>')
                        done[v] = out
                    else:
                        done[v] = None
                if done[v]: o[k] = done[v]
            else:
                fix(v)
    elif isinstance(o, list):
        for v in o: fix(v)
fix(d)
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len([v for v in done.values() if v]), 'cards rendered')
