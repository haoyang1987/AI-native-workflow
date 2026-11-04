---
name: blender-greybox-delivery
description: Blender 灰模（场景母版、视频灰模、复刻还原）每次交付给 Jarvis 前用：逐项核对，止于 G5。完成与否只认 EXIT 机器门（证据路径+SHA、runner 校验、父端抽查）。
metadata:
  risk: high
  pilot: "2026-10-30"
  owner: Jarvis
---
# Blender 灰模交付核对（试点 v0.1，2026-10-30 落笔）
> 规则依据：AGENTS §6.3 C4/C7/C8/C9/C12/C13/C16/C19、§6.1；K2.md「灰模口径」；GitHub 视频复刻流程 G4/G5。
> 任务级来源：穿插=0 + 俯视动线图硬门；镜头对照参考。10-30 已升为所有灰模通用硬门。
> 试点补充：计划→任务模板（浩洋 10-30 22:33 试点）；原「两阶段审查」与「新鲜证据 checklist」已合并为步骤 8 的 EXIT 机器门（2026-11-04 23:19｜浩洋批门禁精简②）。
> 占位符：`<参考SHA>` `<底座SHA>` `<时长s>` `<帧数>` `<fps>` `<接缝s>` `<分辨率>`，从 BRIEF 取。

## 谁做
- 步骤 1–8：公司 PC Codex（Blender 后台，C16；Grok 侧不跑 Blender）。素材制作派活、收结果。
- 步骤 0：执行岗自填。步骤 8 EXIT 机器门：Codex 写证据路径+SHA，runner 校验，父端（Jarvis 或素材制作收口）只抽查，不以 agent「success」当 PASS（2026-11-04 23:19｜浩洋批门禁精简②）。
- 步骤 9：Jarvis 抽查后发卡。

## 0. 计划→任务模板（可挂 BRIEF / 本 skill 步骤）
多文件或本轮同时动底座复制场景、动线、镜头时启用；小修可省略长表，但仍须写清停止条件。
每个可独立验收的子任务写清（可嵌 BRIEF「当前一步」或 STATUS 开头）：
- **文件/产物**：将读改的路径与预期产出（如 `qa/*_collision_summary.json`、俯视图、并排图）。
- **owner**：Codex 父会话 / 子代理步骤名 / 素材制作 / Jarvis。
- **输入**：BRIEF 占位符与冻结项；上一步证据路径。
- **输出**：本步产物路径与拟写 STATUS 字段。
- **通过条件**：与下列步骤 1–7「通过」对齐的可核对条目。
- **失败/停止条件**：何种结果必须停、报 Jarvis、不得自行解冻或改 BRIEF 口径。
- **验证命令/动作**：本步自证用的命令或检查（如 ffprobe、BVH 摘要、SHA 比对）；输出路径+SHA 写进 EXIT（步骤 8）。

## 步骤
### 1. 底座 / 片源 SHA
- 动作：开工前、出片后各算一次参考片与底座（母版 .blend）SHA，写 `qa/base_sha_before.json` / `after.json`。
- 通过：参考 == `<参考SHA>`，底座前后都 == `<底座SHA>`（母版不回写，改动只在复制场景里）。
- 失败：底座被改 → 作废本轮产物，恢复母版，报 Jarvis。

### 2. 灰模口径
- 通过：无贴图灰阶材质（K2.md：灰模 ≠ 贴图去色，禁 ImageTexture）；无彩色占位；UI/FX 只留锚点，彩色与 UI 在 Seedance 之后合成。
- 失败：列出带贴图对象名，换灰阶材质后重渲。

### 3. 时长 / 帧数 / 规格
- 动作：ffprobe 读时长、帧数、fps、分辨率；拼接片读接缝时刻。
- 通过：== `<时长s>` / `<帧数>` / `<fps>` / `<分辨率>`；接缝在 `<接缝s>`。
- 失败：写差值进 STATUS，不改 BRIEF 口径；需改时长报 Jarvis 定。

### 4. 穿插 = 0
- 动作：逐帧用角色碰撞体（胶囊）对墙/门/家具网格做 BVH 最近距离检查，输出 `*_collision_summary.json` + 逐帧 CSV。
- 通过：hits = 0；报最小余量与对应 actor→obstacle、帧号；隐藏/切掉的墙列出对象名。
- 失败：列穿墙帧清单 → 按墙体重画动线 → 重渲 → 重查。修穿墙属「要重新设计」，用 astra ultra（§6.1 第 3 条）。

### 5. 俯视动线叠加图
- 动作：每段一张俯视图：路径 + 墙体 + 门洞，标起止点。
- 通过：路径不穿实体障碍；BRIEF 若有位移要求一并核并写数。
- 失败：同步骤 4。

### 6. 镜头对照参考
- 动作：每个镜头出「参考帧 vs 灰模帧」并排图 + 镜头参数表。
- 通过：每镜都有并排图；偏差逐项写明。
- 失败：与穿插冲突时穿插 = 0 优先，冲突项列出报 Jarvis。

### 7. 止于 G5
- 动作：生成 `qa/greybox_review.json`（静音、小屏、关键帧联系表三项）。
- 通过：G5 三项过；**不调用 Seedance**，除非 BRIEF 明写可进下一阶段。
- 失败：回步骤 4–6。细节不在此阶段返工（C13）。

### 8. STATUS + EXIT 机器门
- 动作：写 STATUS（简体中文 UTF-8，C19；写完回读确认中文没变成 `?`）：产物路径与 SHA 全长、规格、各门数值、已知问题（事实/假设/待验证，C8）、failures 计数；更新 BRIEF 三栏；删 `RUNNING.lock`。
- EXIT：Codex 写 `result`、`session`、底座/片源 SHA，以及 `evidence` 列表（每项 `{"check","path","sha256"}`）：`qa/base_sha_before.json` / `after.json`、ffprobe 结果、`*_collision_summary.json`、俯视图、并排图、`qa/greybox_review.json`、STATUS；每个 PASS 都要有一项（C9）。
- runner 校验：文件都在、SHA256 重算一致、修改时间晚于本会话开始、底座前后 SHA == `<底座SHA>`、collision hits=0；任一不符 → EXIT 改写为 FAIL 并写明哪项。
- 父端只抽查：读 EXIT，任抽 1 项证据核路径与 SHA；不做规格/质量两轮审查，不逐条勾选（2026-11-04 23:19｜浩洋批门禁精简②）。
- 通过：EXIT = PASS 且抽查无误。
- 失败：EXIT FAIL 或抽查对不上 → **不得声明完成**；补跑后重写 STATUS 与 EXIT。

### 9. 交 Jarvis → 浩洋
- 动作：素材制作一次报 Jarvis（§6.1 第 5 条）；Jarvis 抽查 SHA、抽帧、穿墙、对照参考（§6.1 第 6 条）→ 发卡浩洋连看（视频类一人发，§5.2）。
- 失败：Jarvis 漏核项写进 TASK，下一轮把该项加进本清单。
