from pathlib import Path
src = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_28/build_v8_3_28.py").read_text(encoding="utf-8")
out_dir = Path("/workspace/tasks/K2_REF_LIBRARY/v8_3_29")
out_dir.mkdir(parents=True, exist_ok=True)

note = (
    "今天只收到 4 条，全部是可参考视频原型：视频原型达到至少 3 条，但总数不够 6 条，缺 2 条。"
    "最值得看的是 IGN 发布的《Martian Isolation》9 分钟实玩：说明写这是火星上的单人第一人称生存，要管理氧气、食物、水和电力，维持栖息地，再到地表找资源。"
    "另外有 Nookrium 的《Dwarf Fortress》实玩（在闹鬼苔原开一座小据点）、Wanderbots 的《Against the Storm》（标题强调降价，说明写的是永不停雨世界里的肉鸽城市建造），以及 SayGames 的《Fit to Pop》（按数字线索把格子分成矩形）。"
    "窗口是 12-24 07:04:31 之后。视频主源窗口内保留 8 条；其中 Martian Isolation 在 IGN 和 GameTrailers 各有一条，按同一对象只留 IGN 这条。"
    "Rise of Kingdoms 是冠军访谈，Enlisted 是军事射击的 Frontline 更新预告，Path of Exile 2 是动作角色扮演上手，均不进正文。"
    "综合频道其余窗口内条目是恐怖、GTA、格斗嘉宾或动作肉鸽，说明里没有放置、经营、策略、生存或试玩广告的依据，未补入。quill18 窗口内 1 条已按重复去掉。"
    "试玩广告库仍是缺口：Google Ads Transparency 落地页可开但检索未完成。纯商店变更留给周一周报。"
)

def sub(a, b, expect=1):
    global src
    n = src.count(a)
    if n != expect:
        raise SystemExit(f"snippet count {n} expected {expect}:\n{a}")
    src = src.replace(a, b)

# First retarget the *new* version strings (currently v8.3.28 / 12-24) to v8.3.29 / 12-25.
sub('"""v8.3.28: 把 2026-12-24 灵感日报去重并入本地干净源 v8.3.27，不改孵化事实，不覆盖 v8.3.27 源文件。"""',
    '"""v8.3.29: 把 2026-12-25 灵感日报去重并入本地干净源 v8.3.28，不改孵化事实，不覆盖 v8.3.28 源文件。"""')
sub('OUT = OUT_DIR / "K2_新包装与新孵化_参考原型库_v8.3.28_2026-12-24.html"',
    'OUT = OUT_DIR / "K2_新包装与新孵化_参考原型库_v8.3.29_2026-12-25.html"')
sub('OUT_JSON = OUT_DIR / "daily_items_v8_3_28.json"',
    'OUT_JSON = OUT_DIR / "daily_items_v8_3_29.json"')
sub('"new_today": sum(1 for it in kept if it["date"] == "2026-12-24"),',
    '"new_today": sum(1 for it in kept if it["date"] == "2026-12-25"),')
sub('"# 灵感日报入库日志 · v8.3.28"', '"# 灵感日报入库日志 · v8.3.29"')
sub('f"- 今日（2026-12-24）新入库：{data[\'counts\'][\'new_today\']}",',
    'f"- 今日（2026-12-25）新入库：{data[\'counts\'][\'new_today\']}",')
sub('or data["counts"]["new_today"] != 6', 'or data["counts"]["new_today"] != 4')
sub('        "today_ids_present": all(f\'id="daily-20261224-{n:02d}"\' in html_text for n in range(1, 7)),',
    '        "today_ids_present": all(f\'id="daily-20261225-{n:02d}"\' in html_text for n in range(1, 5)),')
sub('new_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.28 · 2026-12-24</title>"',
    'new_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.29 · 2026-12-25</title>"')
sub('new_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.28</b> · 2026-12-24</span><span>上一版 v8.3.27 · 2026-12-23</span><a href="#changelog">变更日志</a></div>\'',
    'new_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.29</b> · 2026-12-25</span><span>上一版 v8.3.28 · 2026-12-24</span><a href="#changelog">变更日志</a></div>\'')
sub('raw = raw.replace("当前库（v8.3.27）：", "当前库（v8.3.28）：", 1)',
    'raw = raw.replace("当前库（v8.3.28）：", "当前库（v8.3.29）：", 1)')
sub('new_daily = f"灵感日报去重后 {kept} 条（2026-11-16 至 2026-12-24）"',
    'new_daily = f"灵感日报去重后 {kept} 条（2026-11-16 至 2026-12-25）"')
sub('if "changelog-v8-3-28" not in raw:', 'if "changelog-v8-3-29" not in raw:')
sub('    \'<details class="changelog" id="changelog-v8-3-28" open>\'',
    '    \'<details class="changelog" id="changelog-v8-3-29" open>\'')
sub('    "<summary>v8.3.28 变更日志（2026-12-24）</summary><ul>"',
    '    "<summary>v8.3.29 变更日志（2026-12-25）</summary><ul>"')
sub('"<li>把 2026-12-24 灵感日报去重后并入本库，并保留 2026-11-16 至 2026-12-23 已入库条目；',
    '"<li>把 2026-12-25 灵感日报去重后并入本库，并保留 2026-11-16 至 2026-12-24 已入库条目；')
sub('"<li>基底为本地干净源 v8.3.27。入库不等于批准制作，不自动开启生产任务。</li>"',
    '"<li>基底为本地干净源 v8.3.28。入库不等于批准制作，不自动开启生产任务。</li>"')

# Then retarget the *base* strings (currently v8.3.27 / 12-23) to v8.3.28 / 12-24.
sub('BASE = ROOT / "K2_REF_LIBRARY/v8_3_27/K2_新包装与新孵化_参考原型库_v8.3.27_2026-12-23.html"',
    'BASE = ROOT / "K2_REF_LIBRARY/v8_3_28/K2_新包装与新孵化_参考原型库_v8.3.28_2026-12-24.html"')
sub('OUT_DIR = ROOT / "K2_REF_LIBRARY/v8_3_28"', 'OUT_DIR = ROOT / "K2_REF_LIBRARY/v8_3_29"')
sub('"2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24",',
    '"2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-25",')
sub('if sha256_file(BASE) != "3706591bdcf30616ea573e0e9d126aea52e6a9e3eb1d29e66a049a6f2784216d":',
    'if sha256_file(BASE) != "6567366dcc149fc1a2f9faab60a7a8cc6a6fb6bae6468fbea96a2aaa799aabcf":')
sub('raise SystemExit("v8.3.27 base sha mismatch")', 'raise SystemExit("v8.3.28 base sha mismatch")')
sub('old_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.27 · 2026-12-23</title>"',
    'old_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.28 · 2026-12-24</title>"')
sub('raise SystemExit("base title v8.3.27 not found")', 'raise SystemExit("base title v8.3.28 not found")')
sub('old_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.27</b> · 2026-12-23</span><span>上一版 v8.3.26 · 2026-12-22</span><a href="#changelog">变更日志</a></div>\'',
    'old_bar = \'<div class="verbar" id="version-bar"><span>版本 <b>v8.3.28</b> · 2026-12-24</span><span>上一版 v8.3.27 · 2026-12-23</span><a href="#changelog">变更日志</a></div>\'')
sub('raise SystemExit("base verbar v8.3.27 not found")', 'raise SystemExit("base verbar v8.3.28 not found")')
sub('old_daily = "灵感日报去重后 166 条（2026-11-16 至 2026-12-23）"',
    'old_daily = "灵感日报去重后 172 条（2026-11-16 至 2026-12-24）"')
sub('\'<button class="tab" data-project-tab="灵感日报">灵感日报（166）</button>\'',
    '\'<button class="tab" data-project-tab="灵感日报">灵感日报（172）</button>\'')
sub('if \'<details class="changelog" id="changelog-v8-3-27" open>\' not in raw:',
    'if \'<details class="changelog" id="changelog-v8-3-28" open>\' not in raw:')
sub('raise SystemExit("changelog-v8-3-27 not found")', 'raise SystemExit("changelog-v8-3-28 not found")')
sub('\'<details class="changelog" id="changelog-v8-3-27" open>\',\n            CHANGELOG + \'<details class="changelog" id="changelog-v8-3-27">\',',
    '\'<details class="changelog" id="changelog-v8-3-28" open>\',\n            CHANGELOG + \'<details class="changelog" id="changelog-v8-3-28">\',')

marker = '    "2026-12-24": '
idx = src.find(marker)
if idx < 0:
    raise SystemExit("day note marker missing")
end = src.find("\n", idx)
line = src[idx:end]
src = src[:idx] + line + "\n    \"2026-12-25\": " + repr(note) + "," + src[end:]

old_days = """                'id=\"daily-2026-12-23\"',\n                'id=\"daily-history-notes\"',"""
new_days = """                'id=\"daily-2026-12-23\"',\n                'id=\"daily-2026-12-24\"',\n                'id=\"daily-history-notes\"',"""
if old_days not in src:
    raise SystemExit("day id list missing")
src = src.replace(old_days, new_days, 1)

(out_dir / "build_v8_3_29.py").write_text(src, encoding="utf-8")
print("wrote builder", len(src))
