
from pathlib import Path
src = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_27/build_v8_3_27.py").read_text(encoding="utf-8")
out_dir = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_28")
out_dir.mkdir(parents=True, exist_ok=True)

note = (
    "今天收到 6 条，全部是可参考视频原型，达到 6 条和至少 3 条视频原型的要求。"
    "最值得看的是 GameTrailers 发布的《Inkhaven》公布预告：说明写这是画在旧羊皮纸地图上的舒适城市建造，用墨水画出建筑、画出路，看着城市成长。"
    "另外有《Shop Crush》更新玩法预告（店主模拟加视觉小说，进货、讨价还价、管名声）、《Christmas Gingerbread Cookie Shop》合作更新预告（亲手做姜饼、接待顾客、按天结算）、"
    "《Element TD 3》实玩（元素组合塔防，并加入英雄）、Gate Guard Simulator 发售日预告（城堡门卫检查印信、决定谁能进城），以及《Winter Whiskers》评价预告（吸雪、修蒸汽管网、给小镇供能）。"
    "窗口是 12-23 07:05:40 之后。视频主源窗口内保留 14 条；其中 Dig In、Boom Busters: Island Battles 是已报对象的新视频，Indie Loop 里的 Wild Wild Eden 昨天已报，另有长线续集、促销盘点、PocketGamerbiz 背景和若干非目标品类，未拿来凑数。"
    "Shop Crush、姜饼店、门卫模拟和 Winter Whiskers 在阶段 A 被综合频道题材词筛掉，阶段 B 按说明和 Steam 页复核后补入。"
    "试玩广告库仍是缺口：Google Ads Transparency 落地页可开但检索未完成。纯商店变更留给周一周报。"
)

repls = [
(
'''"""v8.3.27: 把 2026-12-23 灵感日报去重并入本地干净源 v8.3.26（含未发布的 12-22 条目），不改孵化事实，不覆盖 v8.3.26 源文件。"""''',
'''"""v8.3.28: 把 2026-12-24 灵感日报去重并入本地干净源 v8.3.27，不改孵化事实，不覆盖 v8.3.27 源文件。"""'''
),
(
'BASE = ROOT / "K2_REF_LIBRARY/v8_3_26/K2_新包装与新孵化_参考原型库_v8.3.26_2026-12-22.html"',
'BASE = ROOT / "K2_REF_LIBRARY/v8_3_27/K2_新包装与新孵化_参考原型库_v8.3.27_2026-12-23.html"',
),
('OUT_DIR = ROOT / "K2_REF_LIBRARY/v8_3_27"', 'OUT_DIR = ROOT / "K2_REF_LIBRARY/v8_3_28"'),
(
'OUT = OUT_DIR / "K2_新包装与新孵化_参考原型库_v8.3.27_2026-12-23.html"',
'OUT = OUT_DIR / "K2_新包装与新孵化_参考原型库_v8.3.28_2026-12-24.html"',
),
('OUT_JSON = OUT_DIR / "daily_items_v8_3_27.json"', 'OUT_JSON = OUT_DIR / "daily_items_v8_3_28.json"'),
(
'"2026-12-21", "2026-12-22", "2026-12-23",',
'"2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24",',
),
(
'            "new_today": sum(1 for it in kept if it["date"] == "2026-12-23"),',
'            "new_today": sum(1 for it in kept if it["date"] == "2026-12-24"),',
),
('"# 灵感日报入库日志 · v8.3.27"', '"# 灵感日报入库日志 · v8.3.28"'),
(
'f"- 今日（2026-12-23）新入库：{data[\'counts\'][\'new_today\']}",',
'f"- 今日（2026-12-24）新入库：{data[\'counts\'][\'new_today\']}",',
),
(
'if sha256_file(BASE) != "0f7765b9145f605b1163c78cda9a0e7218d30812eff0d339e0e9c2483f36f18e":',
'if sha256_file(BASE) != "3706591bdcf30616ea573e0e9d126aea52e6a9e3eb1d29e66a049a6f2784216d":',
),
('raise SystemExit("v8.3.26 base sha mismatch")', 'raise SystemExit("v8.3.27 base sha mismatch")'),
('or data["counts"]["new_today"] != 5', 'or data["counts"]["new_today"] != 6'),
(
'        "today_ids_present": all(f\'id="daily-20261223-{n:02d}"\' in html_text for n in range(1, 6)),',
'        "today_ids_present": all(f\'id="daily-20261224-{n:02d}"\' in html_text for n in range(1, 7)),',
),
]
for a,b in repls:
    if a not in src:
        raise SystemExit("missing snippet:\n" + a)
    src = src.replace(a, b, 1)

# insert day note after 12-23 note line
marker = '    "2026-12-23": '
idx = src.find(marker)
if idx < 0:
    raise SystemExit("day note marker missing")
end = src.find("\n", idx)
line = src[idx:end]
insert = line + "\n    \"2026-12-24\": " + repr(note) + ","
src = src[:idx] + insert + src[end:]

old_changelog = '''CHANGELOG = (
    '<details class="changelog" id="changelog-v8-3-27" open>'
    "<summary>v8.3.27 变更日志（2026-12-23）</summary><ul>"
    "<li>把 2026-12-23 灵感日报去重后并入本库，并保留 2026-11-16 至 2026-12-22 已入库条目（含 12-22 已在本地并入、但 12-22 未发布成功的条目）；不改原有孵化事实（含 W6 84–93、W8 104–113、W9 114–123 产品初筛状态，以及 v8.3.24 并入的 W10 124–133 候选），不编评分，不另建库。W7（94–103）仍未入库。</li>"
    "<li>当前入口沿用 11-27 已核验报告 96329208-b516-4445-82cb-d0f5285c2b0e（当时按浩洋 11-26 选定路径另建）。本版对其执行更新，不重试写入旧报告 7cb15bca / c7ff5ea9 / cd50d25e。</li>"
    "<li>基底为本地干净源 v8.3.26。入库不等于批准制作，不自动开启生产任务。</li>"
    "</ul></details>"
)'''
new_changelog = '''CHANGELOG = (
    '<details class="changelog" id="changelog-v8-3-28" open>'
    "<summary>v8.3.28 变更日志（2026-12-24）</summary><ul>"
    "<li>把 2026-12-24 灵感日报去重后并入本库，并保留 2026-11-16 至 2026-12-23 已入库条目；不改原有孵化事实（含 W6 84–93、W8 104–113、W9 114–123 产品初筛状态，以及 v8.3.24 并入的 W10 124–133 候选），不编评分，不另建库。W7（94–103）仍未入库。</li>"
    "<li>当前入口沿用 11-27 已核验报告 96329208-b516-4445-82cb-d0f5285c2b0e（当时按浩洋 11-26 选定路径另建）。本版对其执行更新，不重试写入旧报告 7cb15bca / c7ff5ea9 / cd50d25e。</li>"
    "<li>基底为本地干净源 v8.3.27。入库不等于批准制作，不自动开启生产任务。</li>"
    "</ul></details>"
)'''
if old_changelog not in src:
    raise SystemExit("changelog block missing")
src = src.replace(old_changelog, new_changelog, 1)

patch_repls = [
('old_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.26 · 2026-12-22</title>"',
 'old_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.27 · 2026-12-23</title>"'),
('new_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.27 · 2026-12-23</title>"',
 'new_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.28 · 2026-12-24</title>"'),
('raise SystemExit("base title v8.3.26 not found")', 'raise SystemExit("base title v8.3.27 not found")'),
(
'old_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.26</b> · 2026-12-22</span><span>上一版 v8.3.25 · 2026-12-21</span><a href="#changelog">变更日志</a></div>\'',
'old_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.27</b> · 2026-12-23</span><span>上一版 v8.3.26 · 2026-12-22</span><a href="#changelog">变更日志</a></div>\'',
),
(
'new_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.27</b> · 2026-12-23</span><span>上一版 v8.3.26 · 2026-12-22</span><a href="#changelog">变更日志</a></div>\'',
'new_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.28</b> · 2026-12-24</span><span>上一版 v8.3.27 · 2026-12-23</span><a href="#changelog">变更日志</a></div>\'',
),
('raise SystemExit("base verbar v8.3.26 not found")', 'raise SystemExit("base verbar v8.3.27 not found")'),
('raw = raw.replace("当前库（v8.3.26）：", "当前库（v8.3.27）：", 1)',
 'raw = raw.replace("当前库（v8.3.27）：", "当前库（v8.3.28）：", 1)'),
('old_daily = "灵感日报去重后 161 条（2026-11-16 至 2026-12-22）"',
 'old_daily = "灵感日报去重后 166 条（2026-11-16 至 2026-12-23）"'),
('new_daily = f"灵感日报去重后 {kept} 条（2026-11-16 至 2026-12-23）"',
 'new_daily = f"灵感日报去重后 {kept} 条（2026-11-16 至 2026-12-24）"'),
(
'\'<button class="tab" data-project-tab="灵感日报">灵感日报（161）</button>\'',
'\'<button class="tab" data-project-tab="灵感日报">灵感日报（166）</button>\'',
),
('if "changelog-v8-3-27" not in raw:', 'if "changelog-v8-3-28" not in raw:'),
(
'if \'<details class="changelog" id="changelog-v8-3-26" open>\' not in raw:',
'if \'<details class="changelog" id="changelog-v8-3-27" open>\' not in raw:',
),
('raise SystemExit("changelog-v8-3-26 not found")', 'raise SystemExit("changelog-v8-3-27 not found")'),
(
'\'<details class="changelog" id="changelog-v8-3-26" open>\',\n            CHANGELOG + \'<details class="changelog" id="changelog-v8-3-26">\',',
'\'<details class="changelog" id="changelog-v8-3-27" open>\',\n            CHANGELOG + \'<details class="changelog" id="changelog-v8-3-27">\',',
),
]
for a,b in patch_repls:
    if a not in src:
        raise SystemExit("missing patch snippet:\n" + a)
    src = src.replace(a, b, 1)

# add 12-23 day id to all_days check
old_days = '''                'id="daily-2026-12-22"',
                'id="daily-history-notes"','''
new_days = '''                'id="daily-2026-12-22"',
                'id="daily-2026-12-23"',
                'id="daily-history-notes"','''
if old_days not in src:
    raise SystemExit("day id list missing")
src = src.replace(old_days, new_days, 1)

(out_dir / "build_v8_3_28.py").write_text(src, encoding="utf-8")
print("wrote", out_dir / "build_v8_3_28.py", len(src))
