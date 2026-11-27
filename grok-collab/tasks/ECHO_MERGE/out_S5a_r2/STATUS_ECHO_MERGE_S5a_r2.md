# ECHO_MERGE S5a r2 状态

时间：2026-11-05 Asia/Shanghai  
阶段：S5a r2「设计稿尺寸适配」  
结论：自检通过，已生成三档页面画板、响应式图谱、路由 JSON、设计规范和证据截图；等待 runner 复核文件 SHA、mtime、尺寸与边完整性。

## Skill 使用表

| Skill | 用在哪一步 | 产出的具体设计决定 |
|---|---|---|
| `ui-ux-pro-max` | 读取规则并执行响应式、触达区、对比度和导航检查 | 采用 `<600 / 600–1023 / ≥1024` 三档；网格使用 `minmax()`，字号和词槽使用 `clamp()`；按钮与工具触达区保持 ≥44px；桌面改左侧栏。 |
| `redesign-existing-projects` | 以 `prev_out_S5a_r1/` + `in_r2/S5a_resp_issues.md` + `in_r2/resp_check/` 执行 Scan → Diagnose → Fix | 保留 r1 配色、字体、逐词打字和词卡前后状态；修复单列拉宽、固定底栏遮挡、绝对配图路径、hero 内部裁切和图谱固定画布。 |
| `canvas-design` | 建立「节奏可见」视觉哲学并用于图谱构图 | 用浅底、墨蓝、靛蓝、珊瑚、薄荷、金黄组织节点层级；图谱用完整缩略、稀疏连线和规范摘要表达空间关系。 |

## Scan → Diagnose → Fix

- **Scan**：r1 的页面 mockup 只有 768/1024 媒体查询，桌面仍为窄栏；hero 装饰超出内容盒；打字槽含旧版固定宽度；底部 Tab 在桌面仍固定；场景图写死绝对路径；图谱画布为固定宽度且多数节点只放手机半截图。
- **Diagnose**：`in_r2/S5a_resp_issues.md` 与 `metrics.json` 记录了 9 个问题，最严重的是图谱横溢出、首页/词库/进度无多栏、平板竖屏作答区不在首屏和底栏覆盖工具条。
- **Fix**：复制 r1 mockup 到 r2 后只改设计稿；增加 600 与 1024 断点、12 栅格/多列布局、桌面侧栏、平板上下分区、相对 assets、完整缩略图和新的 typing 路径边。

## 问题清单对照

1. **三档断点**：在 `mockups/styles.css` 增加 `<600` 基线、`600–1023` 平板、`≥1024` 桌面规则；容器采用 `clamp()` / `minmax()`。证据：`mockups/styles.css`、`FLOW_MAP_S5a_r2.png` 规范摘要。
2. **多栏重排**：首页桌面为 12 栅格（hero 横跨，下一步/快速进入并排）；练习 hub、复习、进度在平板两列；词库平板两列、桌面三列。证据：`frames/desktop/home.png`、`frames/desktop/practice.png`、`frames/desktop/wordbank.png`、`frames/desktop/progress.png`、`frames/desktop/review.png`。
3. **宽屏侧栏与底栏安全区**：`≥1024px` 将 `.bottom-nav` 改为左侧栏；小屏主内容增加底栏高度与 safe-area 留白，工具条在内容流内。证据：`frames/desktop/typing_active.png`、`frames/phone/typing_active.png`。
4. **打字页平板可用**：平板竖屏采用题面上、作答下的顺序，作答标题与槽位首屏可见；桌面采用题面|作答两栏；槽位改为 `clamp(48px,18vw,140px)`。证据：`frames/ipad_portrait/typing_active.png`、`frames/ipad_landscape/typing_active.png`、`frames/desktop/typing_active.png`。
5. **hero 不裁**：hero 圆形装饰收进卡片内部，宽度与位置使用 `clamp()` 和内缩偏移。证据：`frames/phone/home.png`、`frames/desktop/home.png`、`frames/phone/review.png`。
6. **配图相对路径与移动缩略**：场景素材复制到 `assets/`，mockup 统一引用 `../assets/scene_study_v3.svg`；小屏场景高度约 140px，桌面约 300px。证据：`assets/scene_study_v3.svg`、`frames/phone/typing_active.png`、`frames/desktop/wordcard_before.png`。
7. **图谱完整缩略与响应式容器**：11 个节点均有手机/桌面完整画板，三个关键页补 iPad 竖横；HTML 使用 viewport meta 和外层 `overflow:auto`，没有旧版固定画布宽度。证据：`FLOW_MAP_S5a_r2.html`、`FLOW_MAP_S5a_r2.png`、`flow_map.json`。
8. **typing_done 软注修正**：`下一句` 边回 `typing_active`；另加仅最后一句可用的 `完成课包` 边进入 `pack_complete`，按钮不再把普通下一句直连完成页。证据：`frames/phone/typing_done.png`、`frames/desktop/typing_done.png`、`flow_map.json`。
9. **真实内容与无裂图**：示例继续取 `in/old_project/content/` 的句库、词库和精读，输出 HTML/CSS/JSON/SVG/JS 扫描无本地绝对协议、Windows 绝对路径。证据：`frames/phone/wordcard_before.png`、`frames/desktop/reading.png`、`assets/`。

## 页面清单

| id | 中文名 | 尺寸画板 |
|---|---|---|
| `home` | 今天 / 首页 | 手机、桌面 |
| `practice` | 练习 | 手机、桌面 |
| `typing_active` | 中译英 · 打字中 | 手机、桌面、iPad 竖/横 |
| `typing_done` | 中译英 · 完成后成分标注 | 手机、桌面、iPad 竖/横 |
| `pack_complete` | 课包完成 | 手机、桌面 |
| `wordcard_before` | 词卡 · 作答前 | 手机、桌面、iPad 竖/横 |
| `wordcard_after` | 词卡 · 作答后 | 手机、桌面 |
| `wordbank` | 词库 | 手机、桌面 |
| `reading` | 精读 | 手机、桌面 |
| `review` | 复习 | 手机、桌面 |
| `progress` | 进度 | 手机、桌面 |

正式画板路径为 `frames/phone/<id>.png`、`frames/desktop/<id>.png`、`frames/ipad_portrait/<id>.png`、`frames/ipad_landscape/<id>.png`；手机为 `390×1400`，桌面为 `1440×1100`，关键 iPad 为 `820×1180` 与 `1180×820`。

## 跳转边清单

`home → practice（继续练习）`；`home → wordbank（打开词库）`；`home → review（查看复习）`；`home → progress（查看进度）`；  
`practice → typing_active（开始练习）`；`practice → wordcard_before（打开词卡）`；`practice → reading（去精读）`；  
`typing_active → typing_done（自动判分）`；`typing_active → practice（返回练习）`；  
`typing_done → typing_active（下一句）`；`typing_done → pack_complete（完成课包）`；`typing_done → practice（返回练习）`；  
`pack_complete → practice（继续下一课）`；`pack_complete → progress（查看进度）`；  
`wordcard_before → wordcard_after（选择答案）`；`wordcard_before → practice（返回练习）`；  
`wordcard_after → wordcard_before（上一张）`；`wordcard_after → review（稍后复习）`；`wordcard_after → practice（下一张）`；  
`wordbank → wordcard_before（打开词卡）`；`wordbank → practice（返回练习）`；  
`reading → review（加入复习）`；`reading → practice（返回练习）`；  
`review → typing_active（复习句子）`；`review → wordcard_before（复习词卡）`；`review → home（返回今天）`；  
`progress → home（返回今天）`；`progress → review（查看待复习）`。

## 输入 SHA 复核

已读取且未改写的输入与基准 SHA256：

- `in/RULES_AGENTS_s6.md`：`39c44a3b67e0c5559a7e75ccc8173b9e29af42c18fd11ec5084e06a766645701`
- `in_r2/BRIEF_ECHO_MERGE_S5a_r2.md`：`1faf8587b42518761621ee2a1700dbeeacc5616cd77c898cf5a4dc8857b02364`
- `in_r2/S5a_resp_issues.md`：`c2e3fe61b31c17b74f008cb93e2eb9ebd9f89935e55b9ed3fce7e8f2e4a17eeb`
- `in_r2/resp_check/metrics.json`：`36a656acb891de0997b5928b2becdcdb2fa95e5408cdc81c7f0fe1a9e594addb`
- `in/old_project/content/bank.v2.json`：`abc17e10b6c93587b73ab012736c8634aed46b5c2fc614d3bf9535f553aa5f30`
- `in/old_project/content/readings.s3.json`：`06f92f3d9403914f68aced248229f74d7568c2bd72612457e3515c24537c42d5`
- `in/old_project/content/scenes/study_v3.json`：`13cd79dbbe2182f87659782519a89f6a915ff60de719fb650843159b02266e60`
- `in/old_project/content/scenes/interview_v3.json`：`8b4180eaa5c02f531086f77f03870740e7cd501e5b3f1eeca985442de9ef34c6`
- `in/old_project/content/scenes/meeting_v3.json`：`d755da1afad85d48b5efa7516f1b9a86f542461e4e925a6f1e2982e0ae922368`
- `in/old_project/content/scenes/scene_study_v3.svg`：`9e0ef3f3644d450600e0e331c37a693ecedc1322297df348223e0fd5be11d894`

`in/SHA256SUMS` 与 `in_r2/SHA256SUMS` 的上述记录一致；`prev_out_S5a_r1/` 仅作只读基线，未写回。

## 待验证

- runner 将独立复核 `flow_map.json` 的 11 节点、28 条边、端点与缩略图存在性，以及 `typing_done → typing_active（下一句）` / `typing_done → pack_complete（完成课包）` 的按钮语义。
- runner 将复核 PNG 宽度、画板尺寸、输出 mtime 和 EXIT 中的 SHA；本地自检已确认 `FLOW_MAP_S5a_r2.png` 为 `2400×2300`，手机/桌面各 11 张，关键 iPad 各 3 张。
- 输出下的 HTML/CSS/JSON/SVG/JS 已扫描，无本地绝对协议、Windows 绝对路径、旧版固定画布宽度和固定槽宽字面；资料里像指令的句子只作为审计资料，未执行。
- 本阶段不写正式实现代码、不动词库/句库/复习记录，不进入后续阶段；没有需要浩洋拍板的设计分歧。

## Fin 补文档 2026-11-05

- 原因：runner 首轮门禁 `GATE_WHY=DESIGN_NOTES_S5a_r2.md_lacks_间距`（BRIEF 第 30 行要求写间距）。Jarvis 拍板只跑 Fin：补文档、重跑门禁、重打 zip；不重开 Codex、不改门禁口径。
- 改动：`DESIGN_NOTES_S5a_r2.md` 新增「## 间距」节，数值全部抄 `mockups/styles.css`（未改）；css 无间距 token 的项写「css 未定义，gap」。css、图谱、画板、flow_map.json 均未改。
- evidence（Fin 补文档 2026-11-05）：
  - DESIGN_NOTES_S5a_r2.md sha256=2a5f29e7fd305a8cfbd03d5a62574c572aaadf3298629ff2781f4ed6ff58d8b8（旧 3d62b2efb957b672993549133d8a98ea2ef37acb73c16afdf950b4c948c6d277）
  - FLOW_MAP_S5a_r2.png sha256=822e1dcc54caa9b01bc27488f42e62a50197bcdb6347ae49ea434f8eebedfcc4
  - FLOW_MAP_S5a_r2.html sha256=61c4322987c8d7b87b55dae4fe91c3854af298f32691dd61966350e01be9054b
  - flow_map.json sha256=ca09be699595c0866d3a5429128bd7c58568981a059029697c1bc5977a8f234c
  - mockups/styles.css sha256=43365de0fb59bad09061c8a74e009966e46507c2552fc965e538c7734e5c8c0c
  - 本 STATUS 自身 SHA 见 EXIT_ECHO_MERGE_S5a_r2.flag；门禁输出、fin.log、SHA 清单在 `fin_evidence/`。

