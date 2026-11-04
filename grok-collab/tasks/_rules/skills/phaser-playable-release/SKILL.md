---
name: phaser-playable-release
description: 网页试玩（Phaser）每出一个新包时用：从锁 CONFIG 到交浩洋实拖的固定流水线。完成与否只认 EXIT 机器门（证据路径+SHA、runner 校验、父端抽查）；展示截图不作 acc 硬门，runner 连拍候选帧由创意挑。
metadata:
  risk: high
  pilot: "2026-10-30"
  owner: Jarvis
---
# Phaser 试玩出包（试点 v0.1，2026-10-30 落笔）
> 规则依据：AGENTS §6.1、§6.2、§6.3 C4/C5/C8/C9/C10/C11/C15/C19、§2.1、§5.2；`PLAYABLE_COMMON_RULES_v1.1.html` §4/§6/§7。
> 试点补充：计划→任务模板（浩洋 10-30 22:33 试点）；原「两阶段审查」与「新鲜证据 checklist」已合并为步骤 6b 的 EXIT 机器门（2026-11-04 23:19｜浩洋批门禁精简②）。
> 占位符：`<编号>` `<版本>` `<上一版>` `<CONFIG_SHA>` `<包SHA>` `<N局>`，一律从 BRIEF 取，不写死。

## 谁做哪段
- 步骤 1–6：公司 PC Codex（Web 岗派活，见 skill `codex-dispatch`）。
- 步骤 0：执行岗自填。步骤 6b EXIT 机器门：Codex 写证据路径+SHA，runner 校验，父端（Web 收口或 Jarvis）只抽查，不以 agent「success」当 PASS（2026-11-04 23:19｜浩洋批门禁精简②）。
- 步骤 7：Web 岗一对一交创意；创意策划判静音门。
- 步骤 8：Jarvis 抽查后发卡；浩洋实拖。

## 0. 计划→任务模板（可挂 BRIEF / 本 skill 步骤）
本版同时动多文件、或跨「改包→构建→bot」多阶段时启用；纯显示层小修可缩短，但停止条件与验证命令仍须写清。
每个可独立验收的子任务写清：
- **文件/产物**：如 `src/config.ts`、构建输出 `<编号>_v<版本>.html`、`EXIT_*.flag`、`bot_runs.json`、候选帧目录与 `shots_log`。
- **owner**：Codex 父会话 / runner / Web / 创意 / Jarvis。
- **输入**：BRIEF「当前版本 / CONFIG 锁 / 冻结与禁改 / 本版只改哪一类」；`<上一版>` 基线。
- **输出**：本步产物路径与 STATUS 拟写字段。
- **通过条件**：对齐下列步骤「通过」。
- **失败/停止条件**：SHA 不对、未批改值、EXIT FAIL、超档未标注 → 停并报 Jarvis；不得自行解冻（C15）。
- **验证命令/动作**：`npm test`/acc、runner 局数（或胜率抽查）、外链扫描、包 SHA；输出路径+SHA 写进 `EXIT_*.flag`（步骤 6b）。

## 步骤
### 1. 开工锁
- 输入：BRIEF「当前版本 / CONFIG 锁 / 冻结与禁改 / 本版只改哪一类」。
- 动作：查 `RUNNING.lock`（§6.1 第 4 条）；从 `<上一版>` 复制工程到新目录；构建脚本改输出名为 `<编号>_v<版本>.html`（C3）；算 `src/config.ts` SHA256；与基线做 CONFIG diff；同名预构建包挪走。
- 通过：CONFIG SHA == `<CONFIG_SHA>`（或 == 浩洋已批改值后的新 SHA，旧→新已写卡，C10/C15）；本版只动一类变量（C4）；若动布局，布局示意图已经浩洋看过（C11，见 skill `layout-first`）。
- 失败：SHA 对不上或要改未批的数值 → 停，报 Jarvis；不得自行解冻。

### 2. 改包（一个会话只做这一阶段，§6.1 第 2 条）
- 输入：BRIEF 改动清单。
- 动作：只改清单内容；数值全进 CONFIG（C5）；显示常量写代码、不进 CONFIG（美术版 CONFIG 整表冻，v1.1 §7）。
- 通过：改动与清单一一对应；CONFIG SHA 未变（除非本版就是浩洋批的改值版）。
- 失败：发现需改数值才能达成 → 停，写进 STATUS「待浩洋批」，不偷改。

### 3. 构建 + acc 自测
- 动作：`npm test` / 构建；跑 acc/selftest（脚本名从 BRIEF 或上一版 STATUS 取）。
- acc 只断言玩法、CONFIG、版本串、控制台报错；展示截图（某一时刻取帧、画面构图）不写成 acc 断言，已有的截图类断言移出 acc，不随 BRIEF 逐版手改（2026-11-04 23:19｜浩洋批门禁精简①）。
- 通过：acc 全 PASS；版本串含 `<编号> v<版本>` 与 CONFIG SHA 前 8 位，旧版本串计数为 0；控制台 0 报错。
- 失败：FAIL 项写清根因；属回归的修回 PASS；与本轮无关的锁定项照实标注，不改成 PASS（C9）。

### 4. bot 跑局（EXIT 硬门）
- 动作：由 runner 一次跑完 `<N局>` 局并写 `EXIT_*.flag` 与 `bot_runs.json`（§6.1 第 1 条，不在会话里轮询）。
- 只改显示层的小版（CONFIG SHA 未变、未动玩法代码）：不跑 `<N局>` bot 局，runner 改跑胜率回归抽查（局数从 BRIEF 取；逐局与上一版一致，allSame=true），结果同样写 `EXIT_*.flag`（2026-11-04 23:19｜浩洋批门禁精简①）。
- 通过：EXIT = PASS；局数、到 CTA 时长、胜率表齐（显示层小版为胜率抽查结果齐）。
- 失败：EXIT FAIL → **不交创意**；按诊断修后重启 runner；不得偷偷重启或换 bot 口径凑 PASS。

### 5. 外链与大小
- 动作：扫外部请求；记字节数与包 SHA256 全长。
- 通过：外链 0；大小落在 v1.1 §6.1 对应档，STATUS 写明档位；`<包SHA>` ≠ 上一版、≠ 预构建包；旧包未被覆盖（C10）。
- 失败：超档 → 压资源且不糊（v1.1 §6.2）；仍超则 STATUS 写「未进渠道档」+ 字节数，报 Jarvis。

### 6. 候选帧 + STATUS
- 动作：runner 从本包 `file://` 按 BRIEF 给的时间窗连拍候选帧（每个镜头/时刻 N 张，N 从 BRIEF 取），写 `shots_log`（帧时刻、文件名、包 SHA）；展示图由创意在步骤 7 从候选帧里挑，不由 acc 判（2026-11-04 23:19｜浩洋批门禁精简①）。写 `STATUS_<编号>_v<版本>.md`（简体中文、UTF-8，C19）：包路径/SHA/字节、CONFIG SHA、自测与 bot 结果、`shots_log` 路径、gap 栏、已知问题（事实/假设/待验证，C8）；更新 BRIEF「当前一步/下一步/软注」，删 `RUNNING.lock`。
- 通过：候选帧来自本包 SHA；STATUS 每个 PASS 都有证据文件。
- 缺图：某时刻没拍到可用帧 → 写进 STATUS「gap」栏，**不判 FAIL、不整包重跑**；创意挑帧时觉得必须补拍，再按「只改显示层小版」补一轮（2026-11-04 23:19｜浩洋批门禁精简①）。
- 失败：候选帧与包 SHA 对不上 → 重采。

### 6b. EXIT 机器门（交创意 / 宣称完成前）
- 动作：Codex 在 `EXIT_*.flag` 写 `result`、`session`、包路径与 `<包SHA>` 全长、CONFIG SHA，以及 `evidence` 列表（每项 `{"check","path","sha256"}`）：acc 日志、`bot_runs.json`（或胜率抽查结果）、外链扫描、`shots_log`、STATUS；每个 PASS 都要有一项（C9）。截图 gap 不算 FAIL。
- runner 校验：文件都在、SHA256 重算一致、修改时间晚于本会话开始、包 SHA 与 STATUS 和 `shots_log` 一致（防旧快照包）；任一不符 → EXIT 改写为 FAIL 并写明哪项。
- 父端（Web 收口或 Jarvis）只抽查：读 EXIT，任抽 1 项证据核路径与 SHA；不做规格/质量两轮审查，不逐条勾选（2026-11-04 23:19｜浩洋批门禁精简②）。
- 通过：EXIT = PASS 且抽查无误 → 步骤 7。
- 失败：EXIT FAIL 或抽查对不上 → **不交创意、不得声明完成**；按 FAIL 项开下一会话修。

### 7. 创意静音门
- 输入：包、候选帧目录与 `shots_log`、STATUS（含 gap 栏）。Web 一对一交创意（§5.1 派活一对一）；创意从候选帧挑展示图（2026-11-04 23:19｜浩洋批门禁精简①）。
- 通过：创意判过（含 v1.1 §6 适用项：英雄 ≥96px、关键物 ≥48px、建筑 on/off、img_101 色板）。
- 失败：按创意清单开下一小版（只改显示层、CONFIG 不动；步骤 4 走胜率抽查），回步骤 1；不发浩洋。

### 8. 发卡实拖
- 动作：Jarvis 抽查 SHA、大小（§6.1 第 6 条）→ 私聊或群 @浩洋 发包路径（纯实拖可不带选项卡，§5.2）；同一包只由 Web 发一次。
- 通过：浩洋实拖整局并给结论；记原话进 TASK（skill `task-card-sync`）。定稿只认浩洋实拖（§2.1）。
- 失败：按原话开下一版，回步骤 1。

## 常见坑（来自 STATUS）
- runner 用了旧快照包而非终版 → 步骤 5 记终版 SHA，步骤 6b runner 校验包 SHA。
- 体积超渠道档未写明 → 步骤 5 必写档位。
- 总览图清楚 ≠ 局内不糊 → 步骤 6 候选帧时间窗含局内特写。
