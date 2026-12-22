# 试玩广告参考原型拆解与反推制作工作流 v1.0

## 0. 目标与边界

本工作流用于把一个参考试玩广告从“看起来像”拆成可审计的证据、可执行的规则状态机、可复用的原型制作任务，并在每轮执行后复盘优化。

工作流必须同时回答四个问题：

1. 参考广告由什么组成：引擎、资源、场景节点、相机、输入、UI、音频、状态机。
2. 用户实际体验什么：镜头、动线、距离、单位比例、触发顺序、节奏和反馈。
3. 哪些结论有证据，哪些只是推断：静态解析、实机验证、设计推断必须分层记录。
4. 我们如何用原创资产重建：先规则和空间，后资产和表现，最后投放包装。

不复制竞品代码、模型、贴图、角色、Logo 或 UI。参考包只用于结构、比例、动线、交互和节奏研究，最终素材使用自有或重制资产。

## 1. 总体闭环

```text
参考收集 → 完整归档 → 静态解析 → 资源清单 → 场景/节点拓扑
→ 相机/输入分析 → 规则状态机 → 实机验证 → 参考拆解报告
→ 反推策划案 → 原型灰盒 → 原创资产替换 → 试玩 QA
→ 投放版本 → 执行日志 → 复盘 → 更新规则
```

每一轮只允许一个“基线版本”，所有变体必须继承基线并记录差异。任何未验证推断都不得进入“正式规则”区域。

## 2. 输入与归档

### 2.1 必要输入

- 参考视频、截图、试玩链接或 HTML/ZIP。
- 设备、平台、画幅、浏览器和可用账号状态。
- 用户对玩法节奏的口述或校正。
- 目标广告时长、包体上限、首屏时间和 CTA 约束。

### 2.2 归档规则

1. 原始文件只读保存，不覆盖；记录 SHA256、文件大小、来源、日期和授权范围。
2. HTML、JS、JSON、BIN、贴图、音频和视频分别归档；不把压缩包当成唯一证据。
3. 参考截图按“全局态/近景态/触发态/结果态”命名，保留原始像素尺寸。
4. 每次解析生成 `source_manifest.json`，每次运行生成 `skill_invocation.jsonl`。

### 2.3 归档输出

- `source_manifest.json`
- `reference_frames/`
- `reference_package/`
- `reference_intake.md`
- `access_and_license_notes.md`

## 3. 静态解析层

### 3.1 先识别技术栈

按优先级识别：HTML 外壳、Three.js、Unity WebGL、Cocos Creator、Pixi/Canvas、自研运行时。检查：

- `<script>` 与 `iframe/srcdoc`。
- `window.__INITIAL_STATE__`、JSON script、资源 manifest。
- JS bundle 中的引擎标识、场景名、组件名、类名。
- 网络资源后缀和 MIME：glb/gltf、bin、cconb、json、jpg/png、m4a、wasm。

### 3.2 HTML/JS 解析

1. 解压并生成文件索引。
2. 提取内嵌 JSON、脚本 URL、资源 URL、事件回调、CTA、广告 SDK 配置。
3. 对 bundle 做字符串索引和模块名扫描；不要先格式化整个压缩包。
4. 以关键词和模块锚点定位：`Enemy`、`Wave`、`Coin`、`Barracks`、`Door/Gate`、`Camera`、`Joystick`、`Trap`、`Occupy`、`GameEnd`。
5. 把每个命中保存为“文件、偏移、原文片段、解释、证据级别”。

### 3.3 引擎专用解析

- Cocos：解析 `config.json`、Main.scene、`.json/.cconb`、`.bin`、Prefab、MeshRenderer、SkinnedMeshRenderer、SkeletalAnimation、ParticleSystem。
- Unity WebGL：定位 `data.unityweb`、AssetBundle、wasm、资源 manifest 和序列化对象。
- Three.js：定位 glTF/GLB、BufferGeometry、AnimationClip、Scene、Camera、Orbit/Follow 控制器。

### 3.4 静态输出

- `engine_report.json`
- `asset_inventory.csv`
- `object_name_index.json`
- `code_anchor_index.json`
- `static_rule_candidates.md`

## 4. 资源清单与角色分类

不要用“模型数量”判断价值。每个资源至少记录：

| 字段 | 说明 |
|---|---|
| id/path | 原始标识和路径 |
| type | mesh/prefab/material/texture/animation/audio/particle |
| role | player/enemy/boss/building/obstacle/gate/coin/water/road/UI |
| instances | 被引用次数 |
| bounds | 尺寸、中心、朝向 |
| animation | clip 数量和关键状态 |
| dependencies | 贴图、材质、骨骼、特效依赖 |
| evidence | 静态/实机/推断 |
| reuse | 仅参考/可原创重建/可直接内部资产 |

优先级：主路、桥门、城堡/兵营/矿区、玩家/敌人/Boss、金币、相机、碰撞/导航、状态 UI。低优先级碎片、LOD、重复实例、调试资源最后处理。

## 5. 场景与节点拓扑

### 5.1 建立四层地图

1. **空间层**：地面、水道、城墙、桥门、建筑、障碍、资源点。
2. **动线层**：主路、支路、出生点、目标点、相机锚点。
3. **交互层**：可通行、阻挡、触发圈、金币落点、建造点、占领点。
4. **表现层**：材质、颜色、粒子、动画、音频、HUD、CTA。

任何“看不懂”的灰盒，先检查是否把四层画在同一视觉层，而不是继续加标签。

### 5.2 节点拓扑输出

生成一张可审计拓扑图，至少包含：

- player spawn、enemy spawn、boss spawn。
- main route、branch route、gate/door、castle/house、barracks、mine、bridge、water。
- collision/air wall、nav/path、trigger、camera target、UI joystick。
- 每个节点的世界坐标、屏幕锚点、尺寸、父子关系、证据等级。

## 6. 相机与输入分析

必须区分：全局取景、桥门近景、跟随、缩放、旋转、镜头解锁。记录：

- 投影：正交/透视/伪 3/4。
- 画布与安全区：设计分辨率、手机适配、HUD 锚点。
- 相机参数：位置、Euler、正交高度/FOV、跟随延迟、边界、过渡时长。
- 输入事件：摇杆 touch start/move/end、拖拽、滑动、缩放、按钮点击。
- 控件显示时机：常驻、进入战斗、触发引导、镜头近景。

未实拖前只能标记“候选”，不得写成正式镜头规则。

## 7. 规则状态机

### 7.1 统一状态

建议采用：

```text
INIT
→ OPENING_ENEMY
→ ENEMY_COMBAT
→ COIN_DROP
→ RESOURCE_CHECK
→ BARRACKS_BUILD
→ FRIEND_SPAWN
→ FRIEND_ADVANCE
→ GATE_COMBAT
→ GATE_BREAK
→ ENEMY_WAVE
→ OCCUPY / RESULT
```

实际项目可合并状态，但不能删除“触发条件、反馈、退出条件”。

### 7.2 每个状态必须记录

- 进入条件。
- 出现对象和数量（若有证据）。
- 时间/间隔/门槛。
- 玩家输入。
- 资源变化。
- 视觉、音频、文字反馈。
- 退出条件。
- 静态证据、实机证据或推断。

### 7.3 证据等级

- **O（Observed）**：包内明文、运行时日志、实机可重复看到。
- **H（Hypothesis）**：由命名、结构或截图推断，等待实机验证。
- **I（Inferred）**：为原型体验而做的设计推断，不得冒充原版事实。

报告和原型 UI 必须显式区分 O/H/I。

## 8. 实机验证

### 8.1 验证顺序

1. 在连接的目标电脑打开页面，先确认登录、权限、浏览器和画幅。
2. 记录初始画面截图和 URL/版本号。
3. 按状态机逐阶段操作；每一步只验证一个触发关系。
4. 记录触发前后：对象数量、金币、建筑、门状态、相机、音频、HUD。
5. 同一版本至少重复两次；出现差异则标记为不稳定。

### 8.2 QA 门禁

- 空间门禁：主路、建筑、障碍、金币点一眼可分。
- 规则门禁：前一状态完成后下一状态才触发。
- 节奏门禁：开场、资源、建造、推进、破门、持续波次具有明显阶段差。
- 相机门禁：关键对象不被遮挡，近景/全局切换不跳变。
- 操作门禁：摇杆/拖拽/点击在手机和桌面均可用。
- 性能门禁：首屏可加载、无长时间白屏、无大面积掉帧。
- 投放门禁：CTA、跳转、静音、返回、结束卡符合平台要求。

任一玩法可读性门禁为 0，直接淘汰该版本，不进入美化阶段。

## 9. 反推策划案模板

每个参考拆解必须反推成以下策划案：

1. **一句话核心体验**：玩家在几秒内做什么并看到什么结果。
2. **目标时长**：首屏、核心循环、结束卡的秒数。
3. **空间图**：主路、建筑、障碍、资源、敌我出生点和相机状态。
4. **状态机表**：状态、进入条件、资源、反馈、退出条件。
5. **数值表**：单位 HP/速度/伤害、掉币、建造成本、门 HP、波次间隔；每个数值带 O/H/I。
6. **镜头脚本**：全局、跟随、近景、破门、结果镜头。
7. **美术需求**：原创资产列表、风格、层级、可读性要求。
8. **交互与 UI**：摇杆、点击、拖拽、引导箭头、金币反馈、CTA。
9. **广告包装**：首屏钩子、失败/胜利、静音音效、安装 CTA、平台适配。
10. **验收清单**：逐状态可重复验证的操作步骤。

## 10. 原型制作顺序

```text
规则冻结（只冻结 O）
→ 2.5D/3D 空间灰盒
→ 主路与触发圈
→ 状态机可视化
→ 原创占位单位/建筑
→ 相机和输入
→ 反馈与音效占位
→ 移动端适配
→ 真实浏览器验收
→ 资产替换与表现增强
→ 广告包装/CTA
```

Blender 适合锁定几何、比例、轨迹、镜头和关键动作；Canvas/HTML 适合快速验证状态机和广告交互；Seedance 只用于表现变体，不得改变单位数量、方向、胜负、文字和数字。

## 11. Skill 划分

- `reference_intake`：归档、hash、截图、来源与授权。
- `html_runtime_parser`：HTML/JS/引擎和资源解析。
- `asset_inventory`：分类、依赖、预览和优先级。
- `scene_topology`：节点、比例、动线、碰撞和相机锚点。
- `rule_state_extractor`：状态、触发、数值、证据等级。
- `prototype_builder`：生成灰盒、状态机、输入和 UI。
- `desktop_runtime_qa`：连接目标电脑，按脚本重复验证。
- `blender_blockout`：锁定几何、比例、镜头和轨迹。
- `playable_packaging`：包体、加载、CTA、平台适配。
- `review_optimizer`：读取日志，提出下一轮最多 3 条规则修改。

## 12. 执行日志

每次 Skill 调用写一行 JSONL：

```json
{"ts":"2026-10-26T16:00:00Z","run_id":"rea_001","stage":"static_parse","skill":"html_runtime_parser","input_hash":"sha256:...","evidence":"O","output":"engine_report.json","status":"ok","elapsed_sec":12.4,"token_note":"只扫描锚点，未格式化整包","next_action":"build_asset_inventory"}
```

必填字段：`ts`、`run_id`、`stage`、`skill`、`input_hash`、`evidence`、`output`、`status`、`elapsed_sec`、`token_note`、`next_action`。

失败必须记录：错误、重试次数、是否回退、人工动作和最终结论。

## 13. 复盘与优化

每轮结束生成 `review_report.md` 和 `qa_review.json`，回答：

- 哪些状态通过/失败。
- 哪些推断被证实或推翻。
- 返工次数和主要耗时。
- token 消耗最高的步骤。
- 哪些资产/代码没有产生决策价值。
- 下一轮只改 1–3 条规则，禁止同时改镜头、地编、数值和美术。

优先优化顺序：减少重复解析 → 缩小静态扫描范围 → 复用资源清单 → 只对变化镜头重新验证 → 最后才做美化和变体。

## 14. 本次 REA 参考原型的直接执行清单

1. 以 `rea_input/cocos_extracted` 和 `reference_pkg/extracted` 为原始证据。
2. 输出 Cocos 引擎、Main.scene、GameConfig、Prefab、Mesh、Animation、Camera、UI 节点清单。
3. 把 `bridge_node/door_node/qibingying_node/jinkuang_node/init_enemy_node/friend_soldier_init` 画成拓扑图。
4. 把金币 `[1,2,2]`、掉币间隔 `[1.4,1.3,1.4]`、成本 5/10/15/20/30/40/50、敌屋 HP 600、约 6 秒持续敌波写入“候选参数”，等待实拖。
5. 用 `OPENING_ENEMY → COIN_DROP → BARRACKS_BUILD → FRIEND_ADVANCE → GATE_BREAK → ENEMY_WAVE` 生成可读状态机原型。
6. 在公司 PC 登录后做真实浏览器验证，并逐状态截图。
7. 只在状态机通过后替换原创模型、材质、粒子和广告 CTA。

