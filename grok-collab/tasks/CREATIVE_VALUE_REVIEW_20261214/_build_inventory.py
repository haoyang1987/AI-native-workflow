import json, re, hashlib, shutil, csv
from pathlib import Path
from collections import Counter
ROOT = Path('/workspace/tasks/CREATIVE_VALUE_REVIEW_20261214')
IN = ROOT / 'inputs'
def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        while True:
            chunk = f.read(1048576)
            if not chunk: break
            h.update(chunk)
    return h.hexdigest()
def copy_hash(src, dst_rel):
    dst = IN / dst_rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return {'name': Path(src).name, 'src': str(src), 'dst': str(dst), 'sha256': sha256(dst), 'bytes': dst.stat().st_size}
copies = []
filespec = [
 ('/workspace/tasks/SLG_INTEL/config/sources.yaml', 'sources/sources.yaml'),
 ('/workspace/tasks/SLG_INTEL/config/filter_rules.yaml', 'rules/filter_rules.yaml'),
 ('/workspace/tasks/SLG_INTEL/config/video_sources_v1.md', 'sources/video_sources_v1.md'),
 ('/workspace/tasks/SLG_INTEL/config/video_sources_scan_rules_v1.md', 'sources/video_sources_scan_rules_v1.md'),
 ('/workspace/tasks/SLG_INTEL/FORMAT_v3.md', 'rules/FORMAT_v3.md'),
 ('/workspace/tasks/SLG_INTEL/POSITIONING_v1.1.md', 'rules/POSITIONING_v1.1.md'),
 ('/workspace/tasks/SLG_INTEL/TASK.md', 'rules/SLG_INTEL_TASK.md'),
 ('/workspace/tasks/K2_REF_LIBRARY/TASK.md', 'rules/K2_REF_LIBRARY_TASK.md'),
 ('/workspace/tasks/K2_REF_LIBRARY/PLAN_v8_scope_20261111.md', 'rules/PLAN_v8_scope_20261111.md'),
 ('/workspace/tasks/AI_APP_LANDSCAPE/competitor_watchlist_v1.csv', 'sources/competitor_watchlist_v1.csv'),
 ('/workspace/tasks/AI_APP_LANDSCAPE/competitor_watchlist_v1.md', 'sources/competitor_watchlist_v1.md'),
 ('/workspace/tasks/AI_APP_LANDSCAPE/creator_sources_v1.csv', 'sources/creator_sources_v1.csv'),
 ('/workspace/tasks/AI_APP_LANDSCAPE/creator_sources_v1.md', 'sources/creator_sources_v1.md'),
 ('/workspace/tasks/K2_REF_LIBRARY/v8_3_19/PUBLISH_STATUS.md', 'creatives/PUBLISH_STATUS_v8_3_19.md'),
 ('/workspace/tasks/K2_REF_LIBRARY/v8_3_19/INGEST_LOG.md', 'creatives/INGEST_LOG_v8_3_19.md'),
 ('/workspace/tasks/K2_REF_LIBRARY/v8_3_19/k2_ref_library_v8_3_19.html', 'creatives/k2_ref_library_v8_3_19.html'),
 ('/workspace/tasks/K2_REF_LIBRARY/v8_3_19/deployed_v14_hit_1280.json', 'creatives/deployed_v14_hit_1280.json'),
]
for src, dst_rel in filespec:
    if Path(src).exists(): copies.append(copy_hash(src, dst_rel))
    else: print('MISSING', src)
text = Path('/workspace/tasks/SLG_INTEL/config/sources.yaml').read_text(encoding='utf-8')
source_entries = []
source_entries += [
 {'name':'video_sources pointer','type':'清单指针','status':'在用','用途':'日报主扫清单指向 video_sources_v1.md','出处':'SLG_INTEL/config/sources.yaml','enabled_raw':'pointer'},
 {'name':'competitor_watchlist_v1','type':'竞品观察名单','status':'在用','用途':'竞品/对照名单','出处':'AI_APP_LANDSCAPE/competitor_watchlist_v1.csv','enabled_raw':'pointer'},
 {'name':'creator_sources_v1','type':'创作者清单','status':'在用(P0免登录档)','用途':'创作者频道；采集优先视频','出处':'AI_APP_LANDSCAPE/creator_sources_v1.csv','enabled_raw':'pointer'},
]
in_sources = False
in_disabled = False
for line in text.splitlines():
    if line.startswith('sources:'):
        in_sources, in_disabled = True, False; continue
    if line.startswith('creators_disabled:'):
        in_sources, in_disabled = False, True; continue
    if in_sources:
        m = re.match(r'^  ([a-z_]+):\s*\{([^}]+)\}', line)
        if m:
            key, body = m.group(1), m.group(2)
            en = re.search(r'enabled:\s*([^,\s]+)', body)
            note = re.search(r'note:\s*"(.*?)"', body)
            enabled = en.group(1) if en else '?'
            status = {'true':'在用','trial':'试用','false':'停用'}.get(enabled, enabled)
            source_entries.append({'name':key,'type':'采集源类','status':status,'用途':(note.group(1) if note else ''),'出处':'SLG_INTEL/config/sources.yaml','enabled_raw':enabled})
    if in_disabled and line.strip().startswith('-'):
        m = re.search(r'-\s*"(.*?)"\s*(?:#\s*(.*))?', line)
        if m:
            source_entries.append({'name':m.group(1),'type':'创作者(disabled)','status':'停用','用途':(m.group(2) or 'creators_disabled'),'出处':'SLG_INTEL/config/sources.yaml#creators_disabled','enabled_raw':'false'})
for name, note in [('adclaw-cli sensortower','P1 未开；付费 Sensor Tower'),('小红书','P1 未开'),('UX Insights','P1 未开'),('agg / AppGrowing AGG CLI','P1 未开；须浩洋同意后访问 Mac'),('own_perf','P1 未开；自有投放表现')]:
    source_entries.append({'name':name,'type':'采集源类(P1)','status':'未开/停用','用途':note,'出处':'SLG_INTEL/config/sources.yaml 注释','enabled_raw':'false'})
vs = Path('/workspace/tasks/SLG_INTEL/config/video_sources_v1.md').read_text(encoding='utf-8')
section = None
video_channels = []
for line in vs.splitlines():
    if line.startswith('## '): section = line[3:].strip()
    if line.startswith('|') and 'http' in line and '名称' not in line and not line.startswith('|---'):
        cols = [c.strip() for c in line.strip('|').split('|')]
        if len(cols) >= 3 and cols[0] and cols[0] != '名称':
            video_channels.append({'name':cols[0],'type':cols[1],'url':cols[2],'section':section or '','status':'已核验(在清单)','出处':'SLG_INTEL/config/video_sources_v1.md'})
with open('/workspace/tasks/AI_APP_LANDSCAPE/creator_sources_v1.csv', encoding='utf-8-sig') as f: creators = list(csv.DictReader(f))
with open('/workspace/tasks/AI_APP_LANDSCAPE/competitor_watchlist_v1.csv', encoding='utf-8-sig') as f: watch = list(csv.DictReader(f))
print('COUNTS', len(source_entries), len(video_channels), len(creators), len(watch), len(source_entries)+len(video_channels)+len(creators)+len(watch))
def esc(x): return str(x or '').replace('|', '/')
L = []
L.append('# 信息源完整清单 · CREATIVE_VALUE_REVIEW_20261214')
L.append('')
L.append('生成：2026-12-14 Asia/Shanghai（Jarvis 打包给 Codex 评审用）')
L.append('范围：FunPlus 业务侧（K1/K2/孵化）；不含个人选题台/副业。')
L.append('')
L.append('## 计数摘要')
L.append('')
L.append('- 采集源类：**%d**' % len(source_entries))
L.append('- 视频原型频道/公开页：**%d**' % len(video_channels))
L.append('- 创作者清单：**%d**' % len(creators))
L.append('- 竞品观察名单：**%d**' % len(watch))
L.append('- 说明：创作者与视频源有重叠；按出处文件分别列出。')
L.append('')
L.append('## A. 采集源类')
L.append('')
L.append('| 名称 | 类型 | 状态 | 用途 | 出处 |')
L.append('|---|---|---|---|---|')
for e in source_entries:
    L.append('| %s | %s | %s | %s | %s |' % (e['name'], e['type'], e['status'], esc(e.get('用途')), e['出处']))
L.append('')
L.append('## B. 视频原型清单')
L.append('')
L.append('| 名称 | 类型 | 状态 | 分区 | URL | 出处 |')
L.append('|---|---|---|---|---|---|')
for v in video_channels:
    L.append('| %s | %s | %s | %s | %s | %s |' % (v['name'], v['type'], v['status'], esc(v['section'])[:40], v['url'], v['出处']))
L.append('')
L.append('## C. 创作者清单')
L.append('')
L.append('| 平台 | 名称 | 优先级 | 核验状态 | 覆盖内容 | URL | 出处 |')
L.append('|---|---|---|---|---|---|---|')
for c in creators:
    L.append('| %s | %s | %s | %s | %s | %s | AI_APP_LANDSCAPE/creator_sources_v1.csv |' % (c.get('平台',''), c.get('频道/账号名',''), c.get('优先级',''), c.get('核验状态',''), esc(c.get('覆盖内容'))[:60], c.get('URL','')))
L.append('')
L.append('## D. 竞品观察名单')
L.append('')
L.append('| 分区 | 产品名 | SLG判定 | 入选理由 | 出处 |')
L.append('|---|---|---|---|---|')
for w in watch:
    L.append('| %s | %s | %s | %s | AI_APP_LANDSCAPE/competitor_watchlist_v1.csv |' % (w.get('分区',''), w.get('产品名',''), w.get('SLG 判定',''), esc(w.get('入选理由'))[:80]))
L.append('')
L.append('## E. 状态口径')
L.append('')
L.append('- 在用：当前日报/周报实际依赖。')
L.append('- 试用(trial)：sources.yaml enabled: trial。')
L.append('- 停用/未开：enabled false、creators_disabled、或 P1。')
L.append('- 已核验(在清单)：video_sources_v1.md 主表；日扫规则见 video_sources_scan_rules_v1.md。')
L.append('')
L.append('## F. 原文副本')
L.append('')
for c in copies:
    L.append('- path=%s sha256=%s bytes=%s from=%s' % (c['dst'], c['sha256'], c['bytes'], c['src']))
inv_path = IN / 'sources' / 'SOURCE_INVENTORY.md'
inv_path.write_text(chr(10).join(L) + chr(10), encoding='utf-8')
counts = {'source_classes': len(source_entries), 'video_channels': len(video_channels), 'creators': len(creators), 'watchlist': len(watch), 'listed_rows_sum': len(source_entries)+len(video_channels)+len(creators)+len(watch)}
jp = IN / 'sources' / 'SOURCE_INVENTORY.json'
jp.write_text(json.dumps({'source_classes': source_entries, 'video_channels': video_channels, 'creators': creators, 'watchlist': watch, 'counts': counts}, ensure_ascii=False, indent=2), encoding='utf-8')
reports_dir = Path('/workspace/tasks/SLG_INTEL/reports')
md_reports = sorted(reports_dir.glob('slg_intel_*.md'))
weekly = sorted(reports_dir.glob('slg_weekly_*.md'))
for p in list(md_reports)[-3:]: copies.append(copy_hash(str(p), 'reports_sample/' + p.name))
if weekly: copies.append(copy_hash(str(weekly[-1]), 'reports_sample/' + weekly[-1].name))
(IN / 'reports_sample' / 'REPORTS_INDEX.txt').write_text(chr(10).join([p.name for p in md_reports] + [p.name for p in weekly]) + chr(10), encoding='utf-8')
for rel in ['creatives/workbench.sqlite','creatives/workbench_items.json','creatives/daily_items_v8_3_19.json','creatives/workbench_aihot_20261210_data.json','creatives/UNION_SUMMARY.json']:
    p = IN / rel
    if p.exists(): copies.append({'name': p.name, 'src': 'earlier', 'dst': str(p), 'sha256': sha256(p), 'bytes': p.stat().st_size})
copies.append({'name':'SOURCE_INVENTORY.md','src':'generated','dst':str(inv_path),'sha256':sha256(inv_path),'bytes':inv_path.stat().st_size})
copies.append({'name':'SOURCE_INVENTORY.json','src':'generated','dst':str(jp),'sha256':sha256(jp),'bytes':jp.stat().st_size})
(IN / 'COPY_MANIFEST.json').write_text(json.dumps(copies, ensure_ascii=False, indent=2), encoding='utf-8')
print('OK', counts)
html = Path('/workspace/tasks/K2_REF_LIBRARY/v8_3_19/k2_ref_library_v8_3_19.html').read_text(encoding='utf-8', errors='replace')
for pat in [r'data-board="([^"]+)"', r'data-lane="([^"]+)"', r'data-section="([^"]+)"']:
    ms = re.findall(pat, html)
    if ms: print(pat, len(ms), dict(Counter(ms)))
hit = Path('/workspace/tasks/K2_REF_LIBRARY/v8_3_19/deployed_v14_hit_1280.json')
if hit.exists():
    hj = json.loads(hit.read_text(encoding='utf-8'))
    print('hit', type(hj).__name__, list(hj.keys())[:40] if isinstance(hj, dict) else len(hj))
