# S5a 尺寸适配诊断（只诊断，未改产物）· 2026-11-05 Asia/Shanghai
浩洋原话：「这个看上去页面里的模块没有做页面尺寸适配」
方法：从 box_sync_echo_S5a.zip 解出 mockups/*.html + styles.css（解到 /tmp/s5a），连同 FLOW_MAP_S5a.html，用 Playwright Chromium 按 390×844 / 768×1024 / 1440×900 截图并量 scrollWidth、元素出界、内部裁切。数据：out_S5a/resp_check/metrics.json。

## 总体结论
- 单页 mockup：有 viewport meta，有 2 个媒体查询（≥768、≥1024 且横屏），**无横向溢出**；但「适配」只做了「把手机单列拉宽 + 限最大宽」，模块本身没有按尺寸重排。
- 图谱 FLOW_MAP：画布写死 width:3300px，节点固定 480/500/630px，0 个媒体查询；且大部分节点只露出手机图上半截，看起来就是「一种尺寸」。这是浩洋直观感受的主要来源。

## 问题清单（共 9 条）
| # | 模块/页面 | 尺寸 | 现象 | 证据 |
|---|---|---|---|---|
|1|图谱节点（今天/练习/词卡后/词库/精读/复习/进度/课程完成）|图谱本身|仅关键页 typing_active/typing_done/wordcard_before 放了手机+iPad 三档缩略；其余 8 页节点只放手机图且被裁成上半截（json 里虽登记三档 thumbs，图上不展示）→ 看不出任何尺寸适配|out_S5a/FLOW_MAP_S5a.png、out_S5a/resp_check/FLOW_MAP_S5a_d1440.png|
|2|图谱整体（.canvas 3300px、节点固定 px）|390/768/1440|scrollWidth=3300，所有档横向溢出，节点 24–40 个出视口；无媒体查询|out_S5a/resp_check/FLOW_MAP_S5a_m390.png、metrics.json|
|3|首页 hero/下一步/快速进入|768、1440|仍是手机单列竖排，平板只是放大字号；1440 下整列卡在 1140px 内，三张卡上下堆叠，右侧/下方大片空白，未做两栏/网格|out_S5a/resp_check/_combo_home.png|
|4|词库/进度/复习/练习 hub|768、1440|同上：列表与统计卡始终单列，无多列网格；统计 3 宫格在桌面也没扩展|out_S5a/resp_check/_combo_wordbank.png、progress_d1440.png|
|5|打字页 题面+作答|768（平板竖屏）|两栏只在 ≥1024 横屏生效；768/820 竖屏仍是手机上下堆叠，作答区被推到首屏以下|out_S5a/resp_check/_combo_typing_active.png、typing_active_t768.png|
|6|底部导航 .bottom-nav（fixed）|390、768|固定底栏压住内容：打字页工具栏「上一句/朗读/看答案/收藏/下一句」被底栏盖住（页面 sh 972>844）；桌面仍用手机底部 Tab，未改侧栏/顶栏|out_S5a/resp_check/typing_active_m390.png|
|7|逐词输入格 .slot.wide|390|min-width:190px 固定，手机上 6 格折成 3 行，第 5/6 格换行孤立，节奏断|out_S5a/resp_check/typing_active_m390.png|
|8|hero 卡（首页、复习）|全部三档|内部裁切：scrollWidth>clientWidth（装饰圆/大字溢出被 overflow:hidden 截掉）|metrics.json（home/review 各档）|
|9|场景配图 .scene img|全部|src 写死 file:///C:/Users/Admin/... Windows 路径，box/线上全部裂图，只剩 alt 文字，min-height 固定 205/300px 撑出空框|out_S5a/resp_check/typing_active_d1440.png|

## 最严重 3 条
1. #1 图谱里多数页面只展示手机半截图 → 看起来「没做适配」。
2. #3/#4 模块无响应式重排：平板/桌面只是拉宽的手机单列。
3. #5+#6 打字关键页：平板竖屏不分栏 + 固定底栏遮工具栏。

## 建议改法（给 S5a r2 BRIEF 用，未改任何 CONFIG）
- 断点：<600 手机单列；600–1023 平板：首页/词库/进度改 2 列 grid，打字/词卡竖屏改「题面上 40%+作答下」固定分区且作答首屏可见；≥1024 横屏/桌面：左右两栏（题面|作答），首页 12 栅格（hero 横跨，下一步+快速进入并排），词库 3 列卡片。
- 流式：容器用 clamp()/minmax(): grid-template-columns:repeat(auto-fit,minmax(280px,1fr))；slot 用 min-width:clamp(48px,18vw,140px)；字号 clamp。
- 导航：≥1024 底部 Tab 改左侧栏；<1024 保留底栏但 main 加 padding-bottom = 底栏高 + safe-area。
- 折叠/堆叠：手机端 scene 配图折成可展开缩略（≤140px），统计 3 宫格→横滑；桌面端把「提示/note」并入侧栏。
- 配图改相对路径（content/scenes/*.svg）。
- 图谱：节点内展示该页「手机 + 桌面(1440)」两档完整缩略（非裁切），关键页再加 iPad 竖/横；图谱本身是 PNG 交付，HTML 可保持固定画布但加 overflow:auto 容器。
- **是否需要 r2 补每页手机/桌面两档画板：需要**（11 页 × 手机 390 + 桌面 1440，关键 3 页另加 iPad 竖/横）。
