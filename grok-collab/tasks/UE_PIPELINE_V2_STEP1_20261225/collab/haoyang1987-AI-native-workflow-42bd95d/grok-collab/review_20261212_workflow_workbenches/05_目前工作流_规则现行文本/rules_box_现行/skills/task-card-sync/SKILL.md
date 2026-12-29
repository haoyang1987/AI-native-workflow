---
name: task-card-sync
description: 浩洋给了新原话/拍板、或一轮交付有了结论，需要更新 TASK.md、BRIEF、规则层并同步到 GitHub 时用（Jarvis）。
---
# 任务卡更新与同步（草稿 v0，2026-10-30）
> 规则依据：AGENTS §0、§5.3、§6.1「分层规则文件」、§6.3 C8；`_rules/README.md` 写权限表与三层说明；试用补充见 `../../TRIAL_20261118.md`。
> 占位符：`<编号>` `<时间>`（YYYY-MM-DD HH:MM，Asia/Shanghai）`<谁>`。

## 谁做
- Jarvis（TASK、BRIEF、规则层只由 Jarvis 写；TASK 由 Jarvis 维护，见 `_rules/README.md` §4、§9）。

## 步骤
### 1. 先记 TASK（§0：新决定先写进任务卡）
- 输入：浩洋原话（私聊/群/卡片选项）或岗位交付结论。
- 动作：在 `/workspace/tasks/<编号>/TASK.md` 末尾加一节 `## <时间> <谁>｜<一句事由>`；浩洋原话逐字加引号，卡片写「卡片原话：「…」」；只转述的标「卡上为转述」；同步改卡头「状态 / 更新」与「当前版本」（包/SHA 全长/CONFIG SHA，本版改值写 旧→新）；版本历史加一行。
- 通过：原话、时间、版本、SHA 齐；查不到的写「待补」（C8）。
- 失败：原话不全 → 写「原话待补」，不补写想象内容。

### 2. 修 BRIEF（当天）
- 动作：TASK 有变化且影响开工上下文（版本、锁 SHA、冻结项、硬门、仍生效的原话、下一步）→ 当天改 BRIEF（§6.1：冲突以 TASK 为准、Jarvis 当天修 BRIEF）。旧原话失效就从 BRIEF 删、TASK 里保留。
- 通过：BRIEF ≤150 行、≤8KB，栏目齐；第 8 节「需要时查 TASK 的哪一节」指到具体小标题。
- 失败：超 8KB → 把过程性内容留 TASK，BRIEF 只留结论。

### 3. 判断要不要升层 / 降层（§0）
- 升：浩洋说「以后都这样」，或两个任务都用到 → 写进项目规则或 AGENTS，带日期与原话出处。
- 降：规则层出现具体编号、或出处只有一张卡 → 移回任务卡（或 `_rules/archive/<项目>_task_specific.md`）。
- 取代：新规则覆盖旧条 → 旧条原文移 `_rules/archive/SUPERSEDED.md`，写明被哪条、哪天取代。
- 每次动规则层：在 `_rules/CHANGELOG.md` 末尾追加「哪条从哪里移到哪里」。
- 通过：AGENTS ≤约 12KB、项目规则 ≤8KB（超了报出来，不硬删条文）。

### 4. 本地 git 提交（§0：规则层每次改动做一次 git 提交）
- 动作：`cd /workspace/tasks && git add <只加自己改的文件> && git commit -m "<编号>: <一句>"`；不要把别人正在写的文件一并提交。
- 通过：`git log -1` 可见。

### 5. 同步 GitHub
- 动作：先看仓库 `grok-collab/SYNC_BOUNDARY.md`。box 上的 `_rules` 还旧于 GitHub 时不要同步。确认可以同步后，再 `bash /workspace/tasks/_sync_github.sh`（整个 `/workspace/tasks` 镜像到私有仓库 `grok/collab` 分支 `grok-collab/tasks/`；只收文本，>1MB 或二进制只登记在 `LARGE_FILES.md`；自动做密钥扫描）。脚本不认子目录参数，会先删掉仓库里的 `grok-collab/tasks/` 再整份复制。
- 通过：输出「已推送到 origin/grok/collab：<commit>」；用 `git -C /workspace/gh/AI-native-workflow ls-tree -r --name-only origin/grok/collab grok-collab/tasks/<路径>` 核到文件。runner / `inputs/` 里的规则快照不要拷回 `_rules/`。
- 失败：「无法快进」→ 停，人工处理，**不要 force**；密钥扫描阻断 → 先清掉源文件里的密钥。GitHub 上的规则比 box 新时同步会把新规则盖回旧文，也算失败，先停。

### 6. 看板
- 飞书总看板只放卡链接 + 一句结论（§5.3）；派活一对一发卡链接 + 本次改动（§5.1）。
