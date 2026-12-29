from pathlib import Path
import re

src = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_29/build_v8_3_29.py").read_text(encoding="utf-8")
out_dir = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_31")
out_dir.mkdir(parents=True, exist_ok=True)

md = Path("/workspace/tasks/SLG_INTEL/reports/slg_intel_20261228.md").read_text(encoding="utf-8")
first = re.search(r"^##\s+\d+", md, re.M)
lead = re.sub(r"\s+", " ", md[: first.start()].strip())
note = re.sub(r"^# SLG_INTEL 日报 · 2026-12-28\s*", "", lead)

def sub(a, b, expect=1):
    global src
    n = src.count(a)
    if n != expect:
        raise SystemExit(f"snippet count {n} expected {expect}:\n{a}")
    src = src.replace(a, b)

# New version strings: v8.3.29 / 12-25 -> v8.3.31 / 12-28
sub('"""v8.3.29: 把 2026-12-25 灵感日报去重并入本地干净源 v8.3.28，不改孵化事实，不覆盖 v8.3.28 源文件。"""',
    '"""v8.3.31: 把 2026-12-28 灵感日报去重并入本地干净源 v8.3.30（含 W11 134–143 候选，尚未单独发布），不改孵化事实，不覆盖 v8.3.30 源文件。"""')
sub('OUT = OUT_DIR / "K2_新包装与新孵化_参考原型库_v8.3.29_2026-12-25.html"',
    'OUT = OUT_DIR / "K2_新包装与新孵化_参考原型库_v8.3.31_2026-12-28.html"')
sub('OUT_JSON = OUT_DIR / "daily_items_v8_3_29.json"',
    'OUT_JSON = OUT_DIR / "daily_items_v8_3_31.json"')
sub('"new_today": sum(1 for it in kept if it["date"] == "2026-12-25"),',
    '"new_today": sum(1 for it in kept if it["date"] == "2026-12-28"),')
sub('"# 灵感日报入库日志 · v8.3.29"', '"# 灵感日报入库日志 · v8.3.31"')
sub('f"- 今日（2026-12-25）新入库：{data[\'counts\'][\'new_today\']}",',
    'f"- 今日（2026-12-28）新入库：{data[\'counts\'][\'new_today\']}",')
sub('or data["counts"]["new_today"] != 4', 'or data["counts"]["new_today"] != 7')
sub('        "today_ids_present": all(f\'id="daily-20261225-{n:02d}"\' in html_text for n in range(1, 5)),',
    '        "today_ids_present": all(f\'id="daily-20261228-{n:02d}"\' in html_text for n in range(1, 8)),')
sub('new_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.29 · 2026-12-25</title>"',
    'new_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.31 · 2026-12-28</title>"')
sub('new_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.29</b> · 2026-12-25</span><span>上一版 v8.3.28 · 2026-12-24</span><a href="#changelog">变更日志</a></div>\'',
    'new_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.31</b> · 2026-12-28</span><span>上一版 v8.3.30 · 2026-12-25</span><a href="#changelog">变更日志</a></div>\'')
sub('raw = raw.replace("当前库（v8.3.28）：", "当前库（v8.3.29）：", 1)',
    'raw = raw.replace("当前库（v8.3.30）：", "当前库（v8.3.31）：", 1)')
sub('new_daily = f"灵感日报去重后 {kept} 条（2026-11-16 至 2026-12-25）"',
    'new_daily = f"灵感日报去重后 {kept} 条（2026-11-16 至 2026-12-28）"')
sub('if "changelog-v8-3-29" not in raw:', 'if "changelog-v8-3-31" not in raw:')
sub('    \'<details class="changelog" id="changelog-v8-3-29" open>\'',
    '    \'<details class="changelog" id="changelog-v8-3-31" open>\'')
sub('    "<summary>v8.3.29 变更日志（2026-12-25）</summary><ul>"',
    '    "<summary>v8.3.31 变更日志（2026-12-28）</summary><ul>"')
sub('"<li>把 2026-12-25 灵感日报去重后并入本库，并保留 2026-11-16 至 2026-12-24 已入库条目；不改原有孵化事实（含 W6 84–93、W8 104–113、W9 114–123 产品初筛状态，以及 v8.3.24 并入的 W10 124–133 候选）',
    '"<li>把 2026-12-28 灵感日报去重后并入本库，并保留 2026-11-16 至 2026-12-25 已入库条目；不改原有孵化事实（含 W6 84–93、W8 104–113、W9 114–123 产品初筛状态、v8.3.24 并入的 W10 124–133 候选，以及 v8.3.30 并入的 W11 134–143 候选）')
sub('"<li>基底为本地干净源 v8.3.28。入库不等于批准制作，不自动开启生产任务。</li>"',
    '"<li>基底为本地干净源 v8.3.30（在 v8.3.29 上并入 W11 134–143 候选；v8.3.30 此前未单独发布，随本版一并更新到当前入口）。入库不等于批准制作，不自动开启生产任务。</li>"')

# Base strings: v8.3.28 / 12-24 -> v8.3.30 / 12-25
sub('BASE = ROOT / "K2_REF_LIBRARY/v8_3_28/K2_新包装与新孵化_参考原型库_v8.3.28_2026-12-24.html"',
    'BASE = ROOT / "K2_REF_LIBRARY/v8_3_30/K2_新包装与新孵化_参考原型库_v8.3.30_2026-12-25.html"')
sub('OUT_DIR = ROOT / "K2_REF_LIBRARY/v8_3_29"', 'OUT_DIR = ROOT / "K2_REF_LIBRARY/v8_3_31"')
sub('"2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-25",',
    '"2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-25", "2026-12-28",')
sub('if sha256_file(BASE) != "6567366dcc149fc1a2f9faab60a7a8cc6a6fb6bae6468fbea96a2aaa799aabcf":',
    'if sha256_file(BASE) != "a28fdb2716dc087a25bc2affda239f50ff1b7244b47b010b0f620297c6fa3511":')
sub('raise SystemExit("v8.3.28 base sha mismatch")', 'raise SystemExit("v8.3.30 base sha mismatch")')
sub('old_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.28 · 2026-12-24</title>"',
    'old_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.30 · 2026-12-25</title>"')
sub('raise SystemExit("base title v8.3.28 not found")', 'raise SystemExit("base title v8.3.30 not found")')
sub('old_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.28</b> · 2026-12-24</span><span>上一版 v8.3.27 · 2026-12-23</span><a href="#changelog">变更日志</a></div>\'',
    'old_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.30</b> · 2026-12-25</span><span>上一版 v8.3.29 · 2026-12-25</span><a href="#changelog">变更日志</a></div>\'')
sub('raise SystemExit("base verbar v8.3.28 not found")', 'raise SystemExit("base verbar v8.3.30 not found")')
sub('old_daily = "灵感日报去重后 172 条（2026-11-16 至 2026-12-24）"',
    'old_daily = "灵感日报去重后 176 条（2026-11-16 至 2026-12-25）"')
sub('\'<button class="tab" data-project-tab="灵感日报">灵感日报（172）</button>\'',
    '\'<button class="tab" data-project-tab="灵感日报">灵感日报（176）</button>\'')
sub('if \'<details class="changelog" id="changelog-v8-3-28" open>\' not in raw:',
    'if \'<details class="changelog" id="changelog-v8-3-30" open>\' not in raw:')
sub('raise SystemExit("changelog-v8-3-28 not found")', 'raise SystemExit("changelog-v8-3-30 not found")')
sub('\'<details class="changelog" id="changelog-v8-3-28" open>\',\n            CHANGELOG + \'<details class="changelog" id="changelog-v8-3-28">\',',
    '\'<details class="changelog" id="changelog-v8-3-30" open>\',\n            CHANGELOG + \'<details class="changelog" id="changelog-v8-3-30">\',')

# W11 counts
sub('"inc_tab_78": "新孵化项目（88 + 研究 4）" in html_text,',
    '"inc_tab_78": "新孵化项目（98 + 研究 4）" in html_text,')
sub('or report["direction_cards"] != 93', 'or report["direction_cards"] != 103')
sub('or report["video_cards"] != 294', 'or report["video_cards"] != 324')
sub('out.count(\'id="dir-inc-w10-124"\') == 1 and out.count(\'id="dir-inc-w10-133"\') == 1)',
    'out.count(\'id="dir-inc-w10-124"\') == 1 and out.count(\'id="dir-inc-w10-133"\') == 1 and out.count(\'id="dir-inc-w11-134"\') == 1 and out.count(\'id="dir-inc-w11-143"\') == 1)')

marker = '    "2026-12-25": '
idx = src.find(marker)
if idx < 0:
    raise SystemExit("day note marker missing")
end = src.find("\n", idx)
line = src[idx:end]
src = src[:idx] + line + "\n    \"2026-12-28\": " + repr(note) + "," + src[end:]

old_days = """                'id=\"daily-2026-12-23\"',\n                'id=\"daily-2026-12-24\"',\n                'id=\"daily-history-notes\"',"""
new_days = """                'id=\"daily-2026-12-23\"',\n                'id=\"daily-2026-12-24\"',\n                'id=\"daily-2026-12-25\"',\n                'id=\"daily-history-notes\"',"""
if old_days not in src:
    raise SystemExit("day id list missing")
src = src.replace(old_days, new_days, 1)

old_hist = '    {"date": "2026-12-20", "status": "无本地日报", "reason": "周日，例程仅工作日跑，reports/ 下没有当日日报文件。"},\n]'
new_hist = ('    {"date": "2026-12-20", "status": "无本地日报", "reason": "周日，例程仅工作日跑，reports/ 下没有当日日报文件。"},\n'
            '    {"date": "2026-12-26", "status": "无本地日报", "reason": "周六，例程仅工作日跑，reports/ 下没有当日日报文件。"},\n'
            '    {"date": "2026-12-27", "status": "无本地日报", "reason": "周日，例程仅工作日跑，reports/ 下没有当日日报文件。"},\n]')
if src.count(old_hist) != 1:
    raise SystemExit("history tail missing")
src = src.replace(old_hist, new_hist, 1)

(out_dir / "build_v8_3_31.py").write_text(src, encoding="utf-8")
print("wrote builder", len(src))
