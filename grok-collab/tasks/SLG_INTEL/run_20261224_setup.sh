#!/bin/bash
set -euo pipefail
SRC=/workspace/tasks/SLG_INTEL/run_20261223
RD=/workspace/tasks/SLG_INTEL/run_20261224
if [ -e "$RD" ]; then echo 'RD exists'; ls -la "$RD"; exit 0; fi
mkdir -p "$RD/work/sources" "$RD/reports"
cp -a "$SRC/inputs" "$RD/inputs"
cd "$SRC/work/sources"
for f in common.py dispatch.py finalize.py prepare.py public_collect.py refresh_metadata.py run_all.py store_collect.py video_collect.py; do cp -a "$f" "$RD/work/sources/"; done
cp -a /workspace/tasks/SLG_INTEL/reports/slg_intel_20261221.md /workspace/tasks/SLG_INTEL/reports/slg_intel_20261222.md /workspace/tasks/SLG_INTEL/reports/slg_intel_20261223.md /workspace/tasks/SLG_INTEL/reports/slg_intel_20261221_appendix.md /workspace/tasks/SLG_INTEL/reports/slg_intel_20261222_appendix.md /workspace/tasks/SLG_INTEL/reports/slg_intel_20261223_appendix.md "$RD/inputs/prior_reports/"
ls "$RD/inputs/prior_reports" | rg '2026122' || true
python3 - << 'PY'
from pathlib import Path
root = Path('/workspace/tasks/SLG_INTEL/run_20261224/work/sources')
repls = [
    ('20261223', '20261224'),
    ('2026-12-23', '2026-12-24'),
    ('20261222', '20261223'),
    ('2026-12-22', '2026-12-23'),
    ('run_20261222', 'run_20261223'),
    ('07:11:15', '07:05:40'),
    ('2026-09-24T00:00:00+08:00', '2026-09-25T00:00:00+08:00'),
]
for p in root.glob('*.py'):
    t = p.read_text(encoding='utf-8')
    orig = t
    for a,b in repls:
        t = t.replace(a,b)
    if t != orig:
        p.write_text(t, encoding='utf-8')
        print('updated', p.name)
PY
echo '===== verify dates ====='
rg -n '2026122|2026-12-2|run_2026122|CUTOFF|ACTIVE|^DAY' "$RD/work/sources" --glob '*.py' | head -80
python3 - << 'PY'
import json, os, datetime
lock='/workspace/tasks/SLG_INTEL/RUNNING.lock'
if os.path.exists(lock):
    print('LOCK EXISTS', open(lock).read())
else:
    fd=os.open(lock, os.O_CREAT|os.O_EXCL|os.O_WRONLY)
    now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    data={"task":"SLG_INTEL","stage":"daily_20261224","session":"slg20261224_fetch","machine":"box","pid":os.getpid(),"started":now,"heartbeat":now,"state":"running","hop":1}
    os.write(fd, (json.dumps(data, ensure_ascii=False)+'\n').encode())
    os.close(fd)
    print('LOCK CREATED')
PY
cat > "$RD/BRIEF.md" << 'EOF'
# BRIEF · SLG_INTEL 2026-12-24 周四日报（UX 例程，hop=1，新口径试跑）
- 目标：08:45 Asia/Shanghai 前产出两份简体中文 UTF-8：reports/slg_intel_20261224.md 与 _appendix.md。版式见 inputs/FORMAT_v3.md。今日周四，不出周报。
- 执行：box 既有管理脚本（与 11-20 至 12-23 回退路径相同），工作根 /workspace/tasks/SLG_INTEL/run_20261224（下称 RD）。不伪称 Codex EXIT_write。
- 去重窗口：上次成功交件并已推送的是 2026-12-23（reports/ 落盘 07:05:40，Jarvis 已推飞书摘要卡）。今日只收 published_at 晚于 2026-12-23T07:05:40+08:00 的新内容。此前已入报条目一律不要再写入充数。inbox 无 12-21 之后新增转交。
- 输入（只读，在 RD/inputs）：filter_rules.yaml v0.2、sources.yaml v0.4、video_sources_v1.md、video_sources_scan_rules_v1.md、FORMAT_v3.md。
- 交付：文件落盘到 /workspace/tasks/SLG_INTEL/reports/ 即可，09:00 由 Jarvis 推飞书，UX 不推飞书、不发群。
EOF
echo prepared
