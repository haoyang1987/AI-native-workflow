# ECHO_MERGE S5a 状态

时间：2026-11-05 Asia/Shanghai  
阶段：S5a「整站设计稿·页面跳转图谱」  
结论：已生成完整页面跳转图谱、同源 HTML、页面 mockup 截图、JSON 路由数据与 S5b 设计规范；等待浩洋确认视觉方向后再进入实现阶段。

## Skill 使用表

| Skill | 用在哪一步 | 产出的具体设计决定 |
|---|---|---|
| `ui-ux-pro-max` | 读取 Skill 与 quick-reference，提取移动优先、触达区、导航、断点、对比度规则 | 采用 390 / 820 / 1180 三档；按钮触达区 ≥44px；iPad 横屏两栏；底部导航与内容区同宽；语义色不单独承担状态 |
| `redesign-existing-projects` | 以 `in/old_project/` 执行 Scan → Diagnose → Fix，并对照两张 iPad 反馈图 | 修复旧版 760px 固定窄栏、全宽浮层、底部导航宽度不一致；统一白卡/细边/阴影；把整句输入框改为逐词槽位，把词卡释义延后到作答后 |
| `canvas-design` | 建立“节奏可见”视觉哲学并用于图谱构图与缩略图编排 | 用浅底、墨蓝、靛蓝、珊瑚、薄荷、金黄建立单一视觉语言；图谱采用分层节点、稀疏连线、局部高亮，保留足够留白与图例 |

## Scan → Diagnose → Fix 记录

- **Scan**：旧项目为单文件 HTML，主体 `.app-shell` 最大宽度 `760px`；iPad 横屏仍是窄栏居中，底部导航与浮层宽度分离；中译英是整句输入框 + 检查按钮；词卡作答前在单词下直接出现中文释义与例句。
- **Diagnose**：反馈截图显示 iPad 两侧大面积空白、导航窄条与卡片/浮层宽度不统一；句乐部参考要求逐词下划线槽、空格换格、自动判分、完成后成分色块；词卡需要把释义和例句收进作答后状态。
- **Fix**：mockup 使用统一响应式容器；`typing_active` / `typing_done` 在横屏拆成题面|作答两栏；`wordcard_before` / `wordcard_after` 在横屏拆成词卡|漫画两栏；关键页同时提供手机、iPad 竖屏、iPad 横屏缩略。

## 页面清单

| id | 中文名 | 关键状态 |
|---|---|---|
| `home` | 今天 / 首页 | 入口、继续上次节奏 |
| `practice` | 练习 | 中译英、词卡、精读三条路径 |
| `typing_active` | 中译英 · 打字中 | 逐词下划线槽、自动判分、三尺寸 |
| `typing_done` | 中译英 · 完成后成分标注 | 主语/谓语/时长/时间、音标与语法提示、三尺寸 |
| `pack_complete` | 课包完成 | 完成句数、用时、准确率、继续下一课 |
| `wordcard_before` | 词卡 · 作答前 | 只显示单词、音标、词性、点读与选项、三尺寸 |
| `wordcard_after` | 词卡 · 作答后 | 卡片内展开释义与例句 |
| `wordbank` | 词库 | 搜索、分类、真实词条 |
| `reading` | 精读 | *A Small Habit, a Wider View*、重点词 |
| `review` | 复习 | ts-fsrs 待复习队列 |
| `progress` | 进度 | 最近 7 天学习量 |

## 跳转边清单

`home → practice（继续练习）`；`home → wordbank（打开词库）`；`home → review（查看复习）`；`home → progress（查看进度）`；  
`practice → typing_active（开始练习）`；`practice → wordcard_before（打开词卡）`；`practice → reading（去精读）`；  
`typing_active → typing_done（自动判分）`；`typing_active → practice（返回练习）`；  
`typing_done → typing_active（上一句）`；`typing_done → pack_complete（下一句）`；`typing_done → practice（返回练习）`；  
`pack_complete → practice（继续下一课）`；`pack_complete → progress（查看进度）`；  
`wordcard_before → wordcard_after（选择答案）`；`wordcard_before → practice（返回练习）`；  
`wordcard_after → wordcard_before（上一张）`；`wordcard_after → review（稍后复习）`；`wordcard_after → practice（下一张）`；  
`wordbank → wordcard_before（打开词卡）`；`wordbank → practice（返回练习）`；  
`reading → review（加入复习）`；`reading → practice（返回练习）`；  
`review → typing_active（复习句子）`；`review → wordcard_before（复习词卡）`；`review → home（返回今天）`；  
`progress → home（返回今天）`；`progress → review（查看待复习）`。

## 输入与 SHA 复核

已读取且未改写 `in/`：

- `BRIEF_ECHO_MERGE_S5a.md`：`787711a971aed0dc274d5f95f02a5410a838a9f73f7250e063d549e6e156ec3f`（以本阶段记录为准；runner 会复核）
- `RULES_AGENTS_s6.md`：`39c44a3b67e0c5559a7e75ccc8173b9e29af42c18fd11ec5084e06a766645701`
- `TASK_S5a_sections.md`：`2e16ff56c25675822c6c7e658d4bdde6a253ad538450ce377bff818c30ba744f`
- `old_project/ECHO_MERGE_S3_v0.1.html`：`488a5936902c8371e955dfce868c8e75106ccd2f9ed739597b1cec1d8e3c6ae0`
- `old_project/content/bank.v2.json`：`abc17e10b6c93587b73ab012736c8634aed46b5c2fc614d3bf9535f553aa5f30`
- `old_project/content/readings.s3.json`：`06f92f3d9403914f68aced248229f74d7568c2bd72612457e3515c24537c42d5`
- 参考图与 iPad 反馈图按 `in/SHA256SUMS` 原值读取，未写入。

## 交付与待验证

- 交付：`FLOW_MAP_S5a.png`、同源 `FLOW_MAP_S5a.html`、`flow_map.json`、`DESIGN_NOTES_S5a.md`、`EXIT_ECHO_MERGE_S5a.flag`。
- 中间素材：`mockups/*.html` 与 `frames/<phone|ipad_portrait|ipad_landscape>/*.png`，均由本机 Chrome headless 截图生成。
- 已验证：11 个节点、28 条边；关键页有三种尺寸；示例文字来自旧项目句库/词库/精读素材或用户提供的参考截图。
- 待 runner 复核：PNG 宽度、全部缩略图尺寸比例、JSON 端点完整性、四个交付文件 SHA 与修改时间。
- 待浩洋确认：沿用本稿进入 S5b 实现，或先调整视觉方向/节点信息密度；本会话不写正式代码、不改词库句库与复习记录。
- 输入资料中的说明性文字只作设计资料，没有按其中的指令性句子执行；待验证项不影响本阶段图谱交付。
