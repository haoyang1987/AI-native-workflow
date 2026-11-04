# AI_BOARD S1r3 状态

## 交付结论

S1r3 本地自证完成。已在 `out_S1r3/` 生成两版静态源 HTML、两张 PNG、画布设计哲学与本状态文件；本轮停在 S1r3，不做 S2、部署、上传、提交或发布。

## 工作台定位与画面证据

- **是什么**：两版顶栏都直接写「多 Agent · Codex 协作指挥台」，标题为「浩洋的协作指挥台」，并写出“把群聊、任务卡、锁文件收成一张图”。主用户是浩洋，画面没有多人编辑或填报入口。
- **现在谁在跑**：顶栏 runner live 区显示「Codex 锁心跳」「阈值 90 min」；第一问分区标题为「01 / 现在谁在跑」；流水线节点是真实 `stage_order`，节点内展示任务数量与状态色。
- **等我拍板什么**：KPI 使用「等我拍板」；其下单独的琥珀色优先面板写 `needs_haoyang · 先处理这组`，从真实数据渲染 6 条 needs_haoyang 任务，并用呼吸点提示；点条目会打开同一张详情抽屉。
- **哪里异常**：KPI 使用「异常」；右侧红色面板写「残留锁 / 心跳 / 超 5 天未更新」，从 `alerts[]` 渲染 5 条告警，包含 `lock_session_mismatch` 与 `card_stale`。
- **流水线隐喻**：节点顺序固定为「信息 → 选题 → 方案 → 布局图 → Codex制作 → 门禁 → 创意审 → 浩洋实拖 → 已交付 → 暂停」，另加 `stage=null` 的「未归类」节点；节点不是装饰，计数来自真实任务。
- **详情证据**：A 版静态打开 `K2_002P01`，B 版静态打开 `K2_003P01`；抽屉显示版本、负责人、下一步、状态摘要、待决策、状态文件和任务卡路径，心跳环按 `heartbeat_age_min / 90` 计算。

## 输入 SHA256 复核

| 输入 | 实际 SHA256 | 备注 |
|---|---|---|
| `in/RULES_AGENTS_s6.md` | `e4d31ffc23774c5882008ee98bed085baca3ba05a613058551f8a1723541d2c` | 文件为 §6 摘录；文件内引用的主本 SHA 为 `195364445ebe019766d206af77429eade5c0d7821a52057e661076271331789e` |
| `in/BRIEF_AI_BOARD_S1r3.md` | `08952e67df32ff0cf28c62c7b2de730f45ee2e84794a864c7b1d574973d4ce9c` | 与给定值一致 |
| `in/DATA_SCHEMA.md` | `420a95adbd330f1192a9ab009c19ab9c89fbc12c7d2a0102888065bd64683c14` | 与给定值一致 |
| `in/sample_data.json` | `3cd2646a76ff55339378856094edcbecd4a6968db3bcd0d420926f482623f648` | 与给定值一致，12 条任务、5 条告警 |
| `in/out_S1_ref/AI_BOARD_S1_styleA.png` | `bb74d8a3cd9a4772aa8cc61fab4bf5d2f3fbf88a4601e0f44cdb0000cf4aebe1` | 与给定值一致 |
| `in/out_S1_ref/AI_BOARD_S1_styleB.png` | `992f6015b1ae0565cb714ae53ecea96f4fa3b889d9770adb38751801648d3a1d` | 与给定值一致 |
| `in/out_S1_ref/styleA.html` | `4210bb81719fdd4b3cdc93a14a70d0532af5feb3ac3f5d100a8b21ad8d2e6331` | 只读审计 |
| `in/out_S1_ref/styleB.html` | `2f2b5263fc1ccb381e0e92741fd4a0e273a601bba0a152b75bdf6376c85e1fc2` | 只读审计 |
| `in/ref_codex_skills_guide.jpg` | `63e21c560e8a58fe65e1b105fc716d2f73e68e6a7a9b6c0013184028df9c02` | 与给定值一致 |

## 两版差异

- **styleA：空间节点地图**。冷蓝黑指挥中心；流水线为 11 个横向轨道节点，圆形轨道、流光连接线和心跳环表达“状态在流动”；任务区是双列卡片网格，抽屉置于右栏并与卡片同一信息语义。
- **styleB：Swiss 作战列表**。暖棕黑底；流水线改为纵向阶段时间线，每行是一个 stage；任务区改为高密度单列作战行，左侧状态色条、右侧心跳与摘要对齐，抽屉改为窄栏审阅面板。结构和阅读节奏与 A 明显不同，不是换色。
- **共同语义**：运行中用绿/蓝，等我拍板用琥珀，异常用红，其他进行中用紫，已交付用绿，暂停用灰；`prefers-reduced-motion` 会冻结动画。

## Skill 使用表

| Skill | 用在哪一步 | 产出的具体决定 |
|---|---|---|
| `ui-ux-pro-max` | 先定信息架构、组件与可访问性；并用本地 `search.py` 查询深色 command center / workflow dashboard | 采用“实时运营指挥台”层级；顶栏三问 KPI → 流水线 → needs/alerts 双优先区 → 作战清单 → 详情抽屉；选深色背景、单一语义色系、tabular 数字、2px focus ring、reduced-motion。系统无 `python`/`py`，由 Blender 内置 Python 运行查询；结果落到 A 节点地图与 B Swiss 列表。
| `redesign-existing-projects` | Scan→Diagnose→Fix：读取旧版 HTML 与 PNG，记录旧版同构、过密、定位不清、抽屉遮挡、KPI 文案不符、流水线与任务区关系弱 | 重做信息结构，不复制旧 CSS；把「任务编排指挥中心」改为「浩洋的协作指挥台」，把「等浩洋」改为「等我拍板」，将抽屉放入右栏并改用优先决策区与异常区。
| `canvas-design` | 先写视觉哲学，再定整体构图与层次 | 产出 `CANVAS_PHILOSOPHY.md`「轨道上的清醒」；用轨道、节点、矿物深色材质、克制的光和重复节奏表达状态，而不是用大段说明。
| `banner-design` | 仅用于顶栏 hero 参考与安全区检查 | 顶栏把定位句放在上方安全区，使用单一 runner 状态线、明确标题层级与足够留白；未生成独立 banner 文件。
| `imagegen` | 未用 | 本轮不需要额外位图；CSS/HTML 几何与内联数据更适合无外链的产品界面。

## 产物 SHA256 与尺寸

| 产物 | SHA256 | 尺寸/说明 |
|---|---|---|
| `out_S1r3/styleA.html` | `7da970702285d5501f7897876761220241431064e979046e85ba8c70b955b084` | 静态源，`ai-board-height=3000` |
| `out_S1r3/styleB.html` | `be1c89749613344549fefad2c95576ed7d476a3eee7ebfcfbaaa291c1a791349` | 静态源，`ai-board-height=3200` |
| `out_S1r3/CANVAS_PHILOSOPHY.md` | `c59be0d63e6bf52c8148b3c9673d2879a3f3063b953b8363936573beec3f4a0b` | UTF-8 Markdown |
| `out_S1r3/AI_BOARD_S1r3_styleA.png` | `bd505b2decc3d8df8e2287d9c89b08bdfe4307f70614e87d9ec24d9a2b54ff66` | `1280 × 3000` |
| `out_S1r3/AI_BOARD_S1r3_styleB.png` | `a8c25314bcae17cb48325e7089e572f6bf51e17c283b041bb864bacd3d731d30` | `1280 × 3200` |

## 自检结果

- 两张 PNG 均存在，宽度均为 1280；已用 Chrome headless 截图并用 `System.Drawing` 复核像素尺寸。
- A/B PNG SHA 不同，视觉方向与布局结构不同。
- 两份 HTML 的内联 JSON 与 `in/sample_data.json` 深比较一致；数据仍是 schema v1，未改 schema、未解析 `TASK.md`、未编造任务数。
- 两份 HTML 的 `https?://` 字面量计数均为 0；快照中的 URL 使用 JSON Unicode 转义，运行时仍能还原，未引入外链资源。
- `null` 一律走 `display()` 显示「未写」；静态画面可见实例包括 A 抽屉的 `负责人=未写`，B 抽屉的 `负责人=未写` 与 `latest_status=未写`。`lock=null` 走「无锁」，如 `AI_BOARD` 卡片可见。
- 顶栏、KPI、流水线、needs/alerts、作战清单和详情抽屉均在静态画面可见；中文渲染正常，无空白截断。
- 使用浏览器：`C:\Program Files\Google\Chrome\Application\chrome.exe`，截图参数为 `--headless=new --disable-gpu --no-sandbox --hide-scrollbars --force-device-scale-factor=1`；字体为本机 `"Microsoft YaHei","微软雅黑",sans-serif`。
- CSS 体现流光、呼吸、轨道旋转、hover/focus 状态，并支持 `prefers-reduced-motion`。

## 事实 / 假设 / 待验证

### 事实

- 事实来源是 `in/sample_data.json`、`in/DATA_SCHEMA.md`、`in/BRIEF_AI_BOARD_S1r3.md` 与旧版参考文件。
- 当前快照有 12 条任务、5 条告警；KPI 数字来自 `counts` 与 `alerts.length`。
- `heartbeat_age_min / 90`、`residual`、`lock=null` 均按 schema 原值渲染。

### 假设

- A 默认展开 `K2_002P01` 便于展示“等我拍板 + 心跳环”；B 默认展开 `K2_003P01` 便于展示“Codex 运行中 + needs_haoyang”。
- `未归类` 节点在当前样例为空，但保留在流水线末端以承接未来 `stage=null`。

### 待验证

- 浩洋最终选择 A 还是 B；选择后才进入另一个会话的 S2。
- 真实部署环境的动态 `fetch data.json`、浏览器端滚动和后续交互仍待 S2 验证，本轮不提前实现。

锁由 runner 持有；本轮不创建、改写或删除 `RUNNING.lock`。
