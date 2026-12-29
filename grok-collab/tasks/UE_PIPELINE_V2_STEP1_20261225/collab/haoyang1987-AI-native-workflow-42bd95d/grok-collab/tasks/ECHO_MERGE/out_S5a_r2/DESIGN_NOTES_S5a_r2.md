# Echo Merge S5a r2 设计规范

## 方向：节奏可见

r2 沿用 r1 的「节奏可见」视觉哲学，只把页面结构做成真正会随尺寸变化的画板。浅灰蓝底承载留白，墨蓝负责阅读，靛蓝指向当前路径，珊瑚只用于行动或完成，薄荷表示正确与复习写入，金黄承载输入提示。文字保持必要、短句化，空间、色块和重复节拍负责说明状态。

每个画板都以一个主动作组织视线：首页先把人带入下一步，打字页把句子拆成逐词槽，完成页把成分和语法放在同一条阅读轴上，词卡把释义延后到作答后。卡片的细边和阴影只建立层级，不让装饰夺走内容。图谱使用同一套节点、缩略图、箭头和图例，形成可审阅的设计对象；细节按 8px 节奏反复校准。

## 配色

| Token | 用途 | 值 |
|---|---|---|
| `--ink` | 标题与正文 | `#15233B` |
| `--muted` | 辅助说明 | `#6F7E98` |
| `--canvas` | 页面底色 | `#F5F7FB` |
| `--surface` | 卡片表面 | `#FFFFFF` |
| `--primary` | 当前路径、链接、进度 | `#4B63F6` |
| `--accent` | 主要行动、完成 | `#FF7C5D` |
| `--mint` | 正确、复习写入 | `#2FB995` |
| `--gold` | 输入提示、轻提醒 | `#F1B640` |
| `--line` | 分隔线、卡片边框 | `#DCE4F1` |

浅表面与深文字保持高对比；状态色同时配合文字或图标，不用颜色单独传递信息。hero 的圆形装饰收回卡片内部，避免产生内部横向溢出。

## 字体与层级

- 字体栈继续使用 `PingFang SC`, `Microsoft YaHei`, `Segoe UI`, `system-ui`，不联网加载字体。
- 标题使用 `clamp()` 约束尺寸，手机约 28px，平板约 34px，桌面约 38px；卡片标题 20–25px，正文 14–16px，说明 11–12px。
- 数字、进度和计时打开 `font-variant-numeric: tabular-nums`，保证数字变化不跳动。
- 模块标识保留少量英文小型大写，中文标题使用句首式表达。

## 三档断点与网格

- **`<600px` 手机**：单列，内容区采用 `100% - 28px`；场景图折成约 140px 的可展开缩略；统计卡保持一行节拍；底部 Tab 保留，主内容底部预留 `safe-area` 与底栏高度。
- **`600–1023px` 平板**：首页、词库、复习、进度和练习 hub 使用 `repeat(2,minmax(0,1fr))`；打字页题面约占上方 40%，作答区紧随其后并在首屏出现；词槽用 `clamp(48px,18vw,140px)`，不写死 190px。
- **`≥1024px` 横屏/桌面**：页面内容使用 12 栅格；首页 hero 横跨整行，下一步和快速进入并排；词库三列；复习和进度多列；打字与词卡采用左右两栏。底部 Tab 改为左侧栏，主内容不再受窄栏限制。
- 容器和卡片网格统一使用 `clamp()`、`minmax()` 与 `auto-fit`，避免固定宽度把手机结构直接拉到桌面。

## 间距

> Fin 补文档 2026-11-05：本节数值全部抄自 `mockups/styles.css`（sha256 43365de0fb59bad09061c8a74e009966e46507c2552fc965e538c7734e5c8c0c），未新增数值、未改 css。核对结果：styles.css 的 `:root` 只定义了颜色与阴影 token（`--ink` `--muted` `--muted-2` `--line` `--canvas` `--surface` `--surface-2` `--primary` `--primary-2` `--accent` `--mint` `--gold` `--lavender` `--shadow`），**没有任何间距类自定义属性**。因此下表「token」一栏凡写「css 未定义，gap」的，都表示 css 里没有对应 token，右侧数值是 css 中现有选择器上的字面值（附选择器名），供 S5b 抽 token 时对照，不代表已有 token。

| 项 | token | css 现值（选择器） |
|---|---|---|
| 间距阶梯 | css 未定义，gap（无 `--space-*` 一类阶梯） | 现有 gap 字面值分散为 2/3/4/5/6/7/8/9/10/11/12/13/14/16/24px，未成阶梯；主干：`.page-stack` gap 14px，`.button-row` / `.metric-grid` / `.choice-list` gap 8px，`.action-list` / `.bank-grid` / `.review-list` gap 9px |
| 卡片内边距 | css 未定义，gap | `.card.pad` 18px；`.hero` 20px，≥768px 28px；`.word-card` 20px，≥768px 28px；`.reading-copy` 18px，≥768px 24px；`.completion` 24px 18px；`.metric` 13px 12px；`.prompt` 14px |
| 列表内边距 | css 未定义，gap | `.action` 14px；`.word-row` 13px 14px；`.review-item` 14px；`.focus-item` 12px 13px；`.choice` 0 13px；`.search` 0 13px |
| 栅格 gutter | css 未定义，gap | `.page-stack`（含 ≥1024px 的 `repeat(12,minmax(0,1fr))` 12 栅格与 600–1023px 两列）gap 14px；`.bank-grid` / `.review-list` gap 9px；`.typing-layout` / `.word-layout` / `.reading-layout` gap 14px，600–1023px 16px，≥1024px 24px |
| 页边距 · <600px 手机 | css 未定义，gap | `.mock-screen` padding 18px 14px，padding-bottom `calc(96px + env(safe-area-inset-bottom))`；`.app-shell` 宽 `min(100%, 760px)` |
| 页边距 · 600–1023px 平板 | css 未定义，gap | `.mock-screen` padding `24px 28px calc(112px + env(safe-area-inset-bottom))`；`.app-shell` 宽 `min(100%,1080px)`（注：css 另有更早的 `@media (min-width:768px)` 写 `30px 40px 110px`，被后出现的 600–1023px 规则覆盖） |
| 页边距 · ≥1024px 桌面 | css 未定义，gap | `.mock-screen` padding 38px 48px 48px；`body` padding-left 96px（让出左侧栏）；`.app-shell` 宽 `min(100%,1200px)`（更早的 `(min-width:1024px) and (orientation:landscape)` 规则 `38px 48px 112px` 被后出现的 ≥1024px 规则覆盖） |
| 底栏安全区 | `env(safe-area-inset-bottom)`（CSS 环境变量，非自定义 token）；底栏高度 token：css 未定义，gap | `body` padding-bottom `env(safe-area-inset-bottom)`；`.bottom-nav` padding `8px 7px calc(8px + env(safe-area-inset-bottom))`，≥768px padding-top 10px；主内容预留见上方三档 padding-bottom（96px / 112px + safe-area）；≥1024px 底栏转左侧栏：left 18px、top/bottom 24px、宽 72px、padding 12px 8px、gap 6px |

**gap 汇总**：间距阶梯、卡片内边距、列表内边距、栅格 gutter、三档页边距、底栏高度均无 css token，S5b 落地前需先在 `:root` 补间距 token（本次不补，待拍板）。

## 组件与交互

1. **顶部栏**：品牌、当前模块和轻量元信息；手机隐藏过长日期，避免挤压标题。
2. **主卡片**：白面、细边、柔阴影；主按钮使用珊瑚或靛蓝，次动作使用描边或浅色底。
3. **中译英打字**：题面包含中文提示与真实场景图；作答区使用逐词下划线槽，空格进入下一格，自动判分；工具条保留上一句、朗读、看答案、收藏、下一句，触达区至少 44px。
4. **完成态**：显示主语、谓语、时长、时间成分，附音标、中文和语法提示；`下一句` 回到 `typing_active`，只有课包最后一句显示 `完成课包` 并进入 `pack_complete`。
5. **词卡**：作答前只显示单词、音标、词性、点读和选项；作答后在卡片内展开释义与例句，不提前泄露答案。
6. **导航**：`<1024px` 保留底栏并给主内容留安全区；`≥1024px` 使用左侧栏，当前入口用靛蓝高亮。
7. **反馈**：按钮、词槽、工具和导航都有 hover、pressed、focus-visible 状态；`prefers-reduced-motion` 时缩短动画。

## 配图与内容

场景素材从 `in/old_project/content/scenes/` 复制到 `out_S5a_r2/assets/`，mockup 只引用相对路径；当前页面使用 `scene_study_v3.svg`，保留 `outline`、`interview`、`candidate`、`A Small Habit, a Wider View` 和 `I read for ten minutes every morning.` 等真实内容。词库、句库和复习记录没有改写。

## 图谱与导出

`FLOW_MAP_S5a_r2.html` 使用 viewport meta 与外层 `overflow:auto` 容器，画布宽度由 `clamp()` 控制，不写死旧版固定宽度。11 个节点均展示完整手机与桌面缩略；`typing_active`、`typing_done`、`wordcard_before` 额外展示 iPad 竖屏和横屏。图谱 PNG 从同源 HTML 渲染为 `2400×2300`，底部包含配色、三档断点、网格、侧栏和流程规则摘要。

## S5b 交接

优先复用 `mockups/styles.css` 的 token、断点和布局命名；实现时保持相对资产路径、底栏安全区、桌面侧栏、打字路径和词卡作答前后状态。`flow_map.json` 是 11 节点、28 条按钮级边的路由基线。
