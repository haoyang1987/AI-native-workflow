#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pathlib import Path

src = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_3/build_v8_3_3.py")
dst = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_4/build_v8_3_4.py")
t = src.read_text(encoding="utf-8")

t = t.replace(
    '"""v8.3.3: 把 2026-11-24 灵感日报去重并入 v8.3.2，不改孵化事实，不覆盖 v8.3.2 源文件。"""',
    '"""v8.3.4: 把 2026-11-25 灵感日报去重并入 v8.3.3，不改孵化事实，不覆盖 v8.3.3 源文件。"""',
)
t = t.replace(
    'BASE = ROOT / "K2_REF_LIBRARY/v8_3_2_ux1/pc_result/output/k2_ref_library_v8_3_2.html"',
    'BASE = ROOT / "K2_REF_LIBRARY/v8_3_3/K2_新包装与新孵化_参考原型库_v8.3.3_2026-11-24.html"',
)
t = t.replace('OUT_DIR = ROOT / "K2_REF_LIBRARY/v8_3_3"', 'OUT_DIR = ROOT / "K2_REF_LIBRARY/v8_3_4"')
t = t.replace(
    'OUT = OUT_DIR / "K2_新包装与新孵化_参考原型库_v8.3.3_2026-11-24.html"',
    'OUT = OUT_DIR / "K2_新包装与新孵化_参考原型库_v8.3.4_2026-11-25.html"',
)
t = t.replace("daily_items_v8_3_3.json", "daily_items_v8_3_4.json")
t = t.replace(
    '"2026-11-16", "2026-11-17", "2026-11-18", "2026-11-19", "2026-11-20", "2026-11-23", "2026-11-24",',
    '"2026-11-16", "2026-11-17", "2026-11-18", "2026-11-19", "2026-11-20", "2026-11-23", "2026-11-24", "2026-11-25",',
)

old_note = '    "2026-11-24": "正文 8 条，均为已核 YouTube oEmbed 的视频原型；条数与视频原型数已达标，无需写缺口。",\n}'
new_note = (
    '    "2026-11-24": "正文 8 条，均为已核 YouTube oEmbed 的视频原型；条数与视频原型数已达标，无需写缺口。",\n'
    '    "2026-11-25": "正文 6 条，均为可参考视频原型；窗口内新视频 8 条，去重后正文 6 条，条数与视频原型数已达标。Call of Dragons 1.0.55 更新预告与 11-24 已报同属一次更新，按 7 天同对象合并不进正文；IGN 与 GameTrailers 的 Stylia 预告为同一官方片，只保留 IGN 链接。",\n'
    "}"
)
if old_note not in t:
    raise SystemExit("day note block not found")
t = t.replace(old_note, new_note)

t = t.replace('if it["date"] == "2026-11-23"', 'if it["date"] == "2026-11-25"')
t = t.replace("# 灵感日报入库日志 · v8.3.3", "# 灵感日报入库日志 · v8.3.4")
t = t.replace("- 今日（2026-11-24）新入库：", "- 今日（2026-11-25）新入库：")

CHANGELOG_OLD = (
    "CHANGELOG = (\n"
    "    '<details class=\"changelog\" id=\"changelog-v8-3-3\" open>'\n"
    '    "<summary>v8.3.3 变更日志（2026-11-24）</summary><ul>"\n'
    '    "<li>把 2026-11-24 灵感日报去重后并入本库，并保留 2026-11-16 至 2026-11-23 已入库条目；不改原有孵化事实（含 v8.3 的 W6 84–93 候选，以及 v8.3.2 的剪法补全与 86 规则更正），不编评分，不另建库。</li>"\n'
    '    "<li>当前入口仍为报告 c7ff5ea9-1201-4c52-b8e1-de30127ee996，用 report update 出新版本路径；旧报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90 只保留历史，不再写入。</li>"\n'
    '    "<li>基底为尚未上线的 v8.3.2，因此本版同时准备发布此前未上线的剪法补全与 86 规则更正。入库不等于批准制作，不自动开启生产任务。</li>"\n'
    '    "</ul></details>"\n'
    ")"
)
CHANGELOG_NEW = (
    "CHANGELOG = (\n"
    "    '<details class=\"changelog\" id=\"changelog-v8-3-4\" open>'\n"
    '    "<summary>v8.3.4 变更日志（2026-11-25）</summary><ul>"\n'
    '    "<li>把 2026-11-25 灵感日报去重后并入本库，并保留 2026-11-16 至 2026-11-24 已入库条目；不改原有孵化事实（含 v8.3 的 W6 84–93 候选，以及 v8.3.2 的剪法补全与 86 规则更正），不编评分，不另建库。</li>"\n'
    '    "<li>当前入口仍为报告 c7ff5ea9-1201-4c52-b8e1-de30127ee996，用 report update 出新版本路径；旧报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90 只保留历史，不再写入。</li>"\n'
    '    "<li>基底为尚未上线的 v8.3.3（11-24 日报 8 条已本地入库但因公司 PC 离线未发布）。本版同时准备发布此前未上线的 v8.3.3 内容（含 v8.3.2 的剪法补全与 86 规则更正，以及 11-24 日报）。入库不等于批准制作，不自动开启生产任务。</li>"\n'
    '    "</ul></details>"\n'
    ")"
)
if CHANGELOG_OLD not in t:
    raise SystemExit("CHANGELOG block not found")
t = t.replace(CHANGELOG_OLD, CHANGELOG_NEW)

t = t.replace(
    '"<title>K2 新包装与新孵化参考原型库 · v8.3.2 · 2026-11-23</title>",\n        "<title>K2 新包装与新孵化参考原型库 · v8.3.3 · 2026-11-24</title>",',
    '"<title>K2 新包装与新孵化参考原型库 · v8.3.3 · 2026-11-24</title>",\n        "<title>K2 新包装与新孵化参考原型库 · v8.3.4 · 2026-11-25</title>",',
)
t = t.replace(
    """'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.2</b> · 2026-11-23</span><span>上一版 v8.3.1 · 2026-11-23</span><a href="#changelog">变更日志</a></div>',
        '<div class="verbar" id="version-bar"><span>版本 <b>v8.3.3</b> · 2026-11-24</span><span>上一版 v8.3.2 · 2026-11-23</span><a href="#changelog">变更日志</a></div>',""",
    """'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.3</b> · 2026-11-24</span><span>上一版 v8.3.2 · 2026-11-23</span><a href="#changelog">变更日志</a></div>',
        '<div class="verbar" id="version-bar"><span>版本 <b>v8.3.4</b> · 2026-11-25</span><span>上一版 v8.3.3 · 2026-11-24</span><a href="#changelog">变更日志</a></div>',""",
)
t = t.replace(
    'raw = raw.replace("当前库（v8.3.2）：", "当前库（v8.3.3）：", 1)',
    'raw = raw.replace("当前库（v8.3.3）：", "当前库（v8.3.4）：", 1)',
)
t = t.replace(
    'old_daily = "灵感日报去重后 40 条（2026-11-16 至 2026-11-23）"\n    new_daily = f"灵感日报去重后 {kept} 条（2026-11-16 至 2026-11-24）"',
    'old_daily = "灵感日报去重后 48 条（2026-11-16 至 2026-11-24）"\n    new_daily = f"灵感日报去重后 {kept} 条（2026-11-16 至 2026-11-25）"',
)
t = t.replace(
    """raw = raw.replace(
        '<button class="tab" data-project-tab="灵感日报">灵感日报（40）</button>',
        f'<button class="tab" data-project-tab="灵感日报">灵感日报（{kept}）</button>',
        1,
    )""",
    """raw = raw.replace(
        '<button class="tab" data-project-tab="灵感日报">灵感日报（48）</button>',
        f'<button class="tab" data-project-tab="灵感日报">灵感日报（{kept}）</button>',
        1,
    )""",
)
t = t.replace(
    """        if '<details class="changelog" id="changelog-v8-3-2" open>' not in raw:
            raise SystemExit("changelog-v8-3-2 not found")
        raw = raw.replace(
            '<details class="changelog" id="changelog-v8-3-2" open>',
            CHANGELOG + '<details class="changelog" id="changelog-v8-3-2">',
            1,
        )""",
    """        if '<details class="changelog" id="changelog-v8-3-3" open>' not in raw:
            raise SystemExit("changelog-v8-3-3 not found")
        raw = raw.replace(
            '<details class="changelog" id="changelog-v8-3-3" open>',
            CHANGELOG + '<details class="changelog" id="changelog-v8-3-3">',
            1,
        )""",
)

old_days = '''                'id="daily-2026-11-23"',
                'id="daily-2026-11-24"',
                'id="daily-history-notes"','''
new_days = '''                'id="daily-2026-11-23"',
                'id="daily-2026-11-24"',
                'id="daily-2026-11-25"',
                'id="daily-history-notes"','''
if old_days not in t:
    raise SystemExit("all_days block not found")
t = t.replace(old_days, new_days)

t = t.replace(
    '''"today_ids_present": all(f'id="daily-20261124-{n:02d}"' in html_text for n in range(1, 9)),''',
    '''"today_ids_present": all(f'id="daily-20261125-{n:02d}"' in html_text for n in range(1, 7)),''',
)
t = t.replace(
    'if sha256_file(BASE) != "bc8db484cd9b79c08cfc4263a3864aa28600052ed5fb47e457ff81b8912113d7":\n        raise SystemExit("v8.3.2 base sha mismatch")',
    'if sha256_file(BASE) != "661f0da184451bf8662810eb42d261ee4b714800863b68c10ed72e3f5f183fc4":\n        raise SystemExit("v8.3.3 base sha mismatch")',
)
t = t.replace('or data["counts"]["new_today"] != 8', 'or data["counts"]["new_today"] != 6')

# leftover safety
leftovers = []
for needle, label in [
    ("v8.3.2 base sha mismatch", "old base sha check"),
    ("changelog-v8-3-2 not found", "old changelog check"),
    ("灵感日报去重后 40 条", "old count text"),
    ('id="daily-20261124-{n:02d}"', "old today ids"),
    ('if it["date"] == "2026-11-23"', "old new_today date"),
    ('new_today"] != 8', "old new_today count"),
]:
    if needle in t:
        leftovers.append(label)

dst.write_text(t, encoding="utf-8")
print("WROTE", dst, "bytes", dst.stat().st_size)
print("LEFTOVERS", leftovers or "none")
