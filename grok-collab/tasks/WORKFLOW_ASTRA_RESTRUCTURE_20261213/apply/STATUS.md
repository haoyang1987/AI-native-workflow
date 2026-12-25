# Astra 工作流本地实施记录

2026-12-13 · Codex 主导 · restructure_apply · **PASS（本地修改和离线验收）**

规则、执行工具和旧看板退役范围已按[全文复核版](deliverables/workflow_astra_restructure_20261213.md)落实到两处本地工作副本。Codex 在既有授权内可连续定位、修改和验证。Jarvis 维护目标、任务主本和跨机协调，Gemini 提供创意与独立审美。完成依靠通知。

**未提交、未推送、未部署。** 仓库在 main 检出目录内有未提交改动，分支指针仍为 `b5015be44d693f981dae133d677fcdf3520fcba0`，无暂存文件。没有改其他分支或 GitHub 远端。实际盒子尚未切换。

| 本次写区 | 修改 | 新增 | 移出原路径 |
|---|---:|---:|---:|
| `apply_src/rules_box/` 盒子工作副本 | 16 | 5 | 0 |
| `D:/orca/AI-native-workflow/` 本地工作树 | 57 | 13 | 41 |

共 **132 个路径**。仓库移出的 41 个路径中，29 个是报告清单中的专属文件，11 个是原有集成中的看板专属依赖，另 1 个是改放到历史目录的型号试点说明。后者的新路径计入新增。

## 交付与校验

- [变更包](deliverables/workflow_astra_changes_20261213.zip) 只含新增、修改后的 91 个文件、清单、校验摘要与说明。移出项单列，直接解压不会自动移除任何文件。SHA256 为 `3c4d9a2879f8ff425684a5802480f5b7892e63c241a613b908502cf0ed047dbc`。
- [逐文件清单](deliverables/workflow_astra_changes_20261213.json) 列出写区、相对路径、动作、推荐位置、前后 SHA256 和移出件恢复位置。SHA256 为 `29daf5c8172511eb6e27a9084a81a1449537a872d6f3b8cc1095255267a2a1cf`。
- [验收摘要](evidence/apply/checks.json) · [备份清单](evidence/apply/before.json) · [原始基线](evidence/apply/before.zip) · [执行回执](EXIT.json)。

## 实施结果

1. 盒子 AGENTS.md 由 34,458 字节减至 5,190 字节。四层规则按需读取，五层能力按任务选取。唯一运行配置为 [runtime.json](apply_src/rules_box/skills/codex-dispatch/runtime.json)，指定 gpt-6.3-astra / ultra / default，公司 PC 主力、Mac 热备。禁止静默降档。
2. 主卡、摘要和锁各有唯一维护方。暂停立即生效。相同输入和范围下的旧证据要重新核哈希，待答不释放锁。常规试玩可在一条工程线内完成，独立对照仅在明确需要时引入。
3. 本仓旧口令和看板派发入口撤出。通用镜像、脱敏、执行器和 Git 同步保留。status 与 artifacts 不再自动恢复，Git 状态不 fetch。外调另核对象、费用和一次性预留，切换测试库不能重用生产授权。
4. 实验从假设关联到正式素材、投放实例和同源队列。分发文件不重复计费。试玩与媒体共用基础规格，支持代表样和选集。已明确全量的任务仍保持 48 件。

## 离线验收

| 范围 | 结果与证据 |
|---|---|
| 盒子 | [46 项](evidence/apply/box/verification.json)通过。含 HEADER、模型降档、PASS、FAIL、ASK、待答保护、通知去重、旧证据复核与篡改。78 个本地链接有效，17 份保护文件未改。 |
| 集成 | [31 项](evidence/apply/integrations/tests.json)通过。使用本地 Git 样本、测试目录和合成数据，覆盖执行隔离、规则暂存、脱敏、发布边界和只读状态。 |
| 单次测量 | [18 种场景](evidence/apply/integrations/benchmark-tests.json)通过。临时 SQLite 含活跃 WAL、审批间隔、失败、取消和未完成状态。 |
| 执行控制 | [14 项](evidence/apply/execution/verification.json)通过。含 Windows 中文 JSON、本地 SQLite 复核、状态只读、重复授权、过期计价、未知受理和相同大小及时间下的内容替换。 |
| 实验与生产 | [14 项](evidence/apply/workflow-tools/tests.json)通过。合成样本消耗 30，D3 ROI 1.5，D30/D3 为 2。验证单源、截断、冲突、未成熟与跨项目拦截。计划为 12 个代表样、选 2 个母版扩 8 件、全量 48 件。实际渲染 0 件。 |
| 文件与版本 | 以上合计 123 项。另核对仓库 31 份入口和依赖文档中的 64 个相对链接与锚点，未发现断链。git diff --check 通过。恢复件、变更包和文件哈希逐项比对通过。 |

## 按推荐保留

- 保留 2026-12-13 全文复核版 HTML、Markdown 及 materials/ 评审快照。报告中“未改仓库”描述上次评审，当前实施以本记录为准。用户全局规则、个人项目与原生记忆不在本次写区。
- 保留现有 TASK、BRIEF、只读 taskboard: 汇总字段、飞书总看板、指挥台、owner 与通知机制。未改现有 notify_exit.py、Grok daemon、任务目录、定时例程或在线 runner，未新建 Bot。
- 保留授权、项目和账号隔离、同任务防重、同写区互斥、冻结值、素材权利、SHA 复核、人工终验和审批。现有指定双路任务与明确的交付范围不变。
- 保留共享技能、通用执行器和隔离测试、脱敏发布、Git 同步及历史状态排除。原有共享素材学习 Skill 已允许按获准阶段交付，不复制或改写该 Skill。未改 playable_reference_workflow/。
- 保留 docs/rollouts/、output/ 各 6 个看板历史文件、既有 docs/history/、旧交接与基线、Git 历史、议题记忆、批准及 runs/。未卸载 App 或本机 Skill，未清理 SQLite、附件、日志、机器配置或服务。

## 另核与未执行事项

- 独立私有仓 haoyang1987/AI-codex-taskboard 另核。未访问、归档或删除。先核实调用方、部署、分支与发行版、未结任务和唯一证据，再决定是否只读归档。永久删库或清数据不在此变更中。
- 本地移出依据为本仓调用关系、前置解耦和已核副本。未接触真实任务及机器服务，不能由本地无引用推断线上已停。切换前仍须检查 Mac 旧启动项、投影、外部调用方、在途和待答项，逐项明确接手人、原编号和证据，不重放旧任务。
- 只改盒子工作副本和本地仓库工作树。未改 /workspace/tasks/_rules、grok-collab/ 镜像、项目分支或远端。没有执行同步、部署、审批、跨机切换或项目分发。只有接入实际 runner 并核实运行头、锁、一次通知与异常恢复后，才可认定生产生效。
- 外调校验依赖受信通道提供真实授权、有效单次计价上界及账单。未读取线上凭据，未查询真实业务数据，未调用 Gemini、Ignis 或付费服务。预留金额不等于实付，未核账不自动重投。recover JOB_ID 可能唤醒整个本地队列，不能用于查看状态。
- PC 已验证纯 JSON 汇总和复核。完整调度仍依赖 POSIX，现有媒体链仍依赖 Mac。未做真实打包、重播、全片渲染、设备验收、实拖、审美签发、真实交易或跨机恢复。本轮只验计划、调用边界和合成回执。现有 K2 故事模板只接受兼容规格，自动使用调色板，动作、事件和接管仍需对照审阅。
- 未执行 10 项历史任务配对或按业务类别取真实样本，也未证明节省金额、工时和业务收益。测量字段与单次读取工具已就绪。是否切换须依赖同输入、同质量和预算下的实测。

## 实施顺序与恢复

先建立基线，再修改规则和任务契约、拆除投影及旧策略依赖，核对清单后移出专属文件。最后验证局部恢复、实验核对及选集边界并打包。回退时按清单核对当前哈希，按需取回本次文件和相应引用，保留期间的新工作。不要整仓重置、覆盖活动数据库或恢复双重派发。

基线覆盖 227 个候选路径，含本轮开始前的 STATUS 和 EXIT。两份含模拟凭据模式的测试文件仅记哈希，原版本可在本地 b5015be 找回。40 个移出原件另有逐字节副本，存放于 [专属文件](evidence/apply/retired/) 和 [集成依赖](evidence/apply/retired-integrations/)。

## 逐文件对应

以下编号均对应[评审 HTML](deliverables/workflow_astra_restructure_20261213.html)。原报告 SHA256 为 `480d55b9865536bda642e26f5ccd1f2d9df5e820fefc8d61dd48a98dc4c880f2`。原 Markdown SHA256 为 `10c7a11d41ba211005bea539fca53b4e46c2501b1ef55c75db73b45fe4a364ab`。两者保持原样。

### 入口与分工 · §01、§02 第 01–03、08–09、11–15、17 条

盒子入口按四层资料导航。授权内允许同一 Codex 连续交付，Jarvis 管主本，按任务选能力，owner 跟进结果。

| 盒子 `apply_src/rules_box/` 下的路径 | 处理 |
|---|---|
| `AGENTS.md` | 修改 |
| `CHANGELOG.md` | 修改 |
| `README.md` | 修改 |
| `START.md` | 修改 |

### 制作与专业判断 · §02 第 04–07、14、17 条、§03

抽出共用制作要求，按意图加载。常规由 Codex 冻结、实现、验证，指定对照才双路。首版布局、逐帧、实拖与人工终验保留。

| 盒子 `apply_src/rules_box/` 下的路径 | 处理 |
|---|---|
| `K2.md` | 修改 |
| `NEO.md` | 修改 |
| `PLAYABLE_COMMON_RULES_v1.1.html` | 修改 |
| `PLAYABLE_DEMO_WORKFLOW.md` | 修改 |
| `PRODUCTION.md` | 新增 |
| `skills/blender-greybox-delivery/SKILL.md` | 修改 |
| `skills/layout-first/SKILL.md` | 修改 |
| `skills/phaser-playable-release/SKILL.md` | 修改 |
| `skills/video-gate-review/SKILL.md` | 修改 |

### 执行与回执 · §02 第 01–03、08–11、14–15 条、§03

只维护一份模型和设备配置。增加离线校验、同版复用、待答锁与通知防重判定。区分会话整理、运行锁和截止。

| 盒子 `apply_src/rules_box/` 下的路径 | 处理 |
|---|---|
| `skills/codex-dispatch/SKILL.md` | 修改 |
| `skills/codex-dispatch/handoff.py` | 新增 |
| `skills/codex-dispatch/runtime.json` | 新增 |
| `skills/codex-dispatch/verify_receipt.py` | 新增 |

### 主卡与拍板 · §02 第 08–09、13–15、17 条

执行者只交变化与证据，Jarvis 写 TASK 和 BRIEF。汇总字段不再触发派发。

| 盒子 `apply_src/rules_box/` 下的路径 | 处理 |
|---|---|
| `skills/haoyang-decision-card/SKILL.md` | 修改 |
| `skills/task-card-sync/SKILL.md` | 修改 |

### 试行文本 · §02 第 12 条

已采纳内容归入对应正文，原文件改为历史指针，完整试行记录逐字节归档。

| 盒子 `apply_src/rules_box/` 下的路径 | 处理 |
|---|---|
| `TRIAL_20261118.md` | 修改 |
| `archive/TRIAL_20261118.md` | 新增 |

### 共享入口与授权 · §01、§02 第 01–04、08–09、13–17 条、§04

移除口令、自动领题、旧型号注入、强制议题记忆及固定并发。保留隔离、审批、分工和十条发行先验。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `AGENTS.md` | 修改 |
| `README.md` | 修改 |
| `docs/architecture.md` | 修改 |
| `docs/architecture/tri-engine-grokbot-gemini-codex.md` | 修改 |
| `docs/collaboration-pilot.md` | 修改 |
| `docs/publishing-principles.md` | 新增 |

### 按阶段交付与版本范围 · §02 第 08、14–17 条、§03–04

版本只下发到获准目标，项目事实不跨项目。协作、能力查验和周报改用当前主本与已验证增量。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `docs/ai-initiative-weekly-review.md` | 修改 |
| `docs/capability-inventory.md` | 修改 |
| `docs/github-sync.md` | 修改 |
| `docs/operations.md` | 修改 |
| `docs/sozai-integration.md` | 修改 |
| `docs/task-contract.md` | 修改 |
| `templates/account-handoff.md` | 修改 |
| `templates/collaboration-intake.md` | 修改 |
| `templates/collaboration-review.md` | 修改 |
| `templates/collaboration-status-update.md` | 修改 |
| `templates/sozai-agent-intake.md` | 修改 |

### 实验与复盘 · §02 第 07、14、17 条、§03、§05 阶段 2

从假设追到变体、投放、观察、决策和候选经验。离线核对同口径数据，分开失败、未成熟与冲突。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `docs/experiment-evidence.md` | 新增 |
| `packages/workflow-tools/experiment.py` | 新增 |
| `packages/workflow-tools/tests/synthetic.json` | 新增 |
| `templates/run/insight.md` | 修改 |
| `templates/run/results.md` | 修改 |
| `templates/run/run.md` | 修改 |
| `templates/run/test-plan.md` | 修改 |

### 看板专属文件 · §02 第 01、13 条、§04

报告逐项列出的 20 个集成文件、5 份说明、4 份绑定移出活动目录，逐字节副本在 evidence/apply/retired/。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `docs/taskboard-delivery.md` | 移出 |
| `docs/taskboard-issue-memory.md` | 移出 |
| `docs/taskboard-manual-dispatch.md` | 移出 |
| `docs/taskboard-projects/k1.md` | 移出 |
| `docs/taskboard-projects/k2.md` | 移出 |
| `docs/taskboard-projects/neo.md` | 移出 |
| `docs/taskboard-projects/shared.md` | 移出 |
| `docs/taskboard-serial-queue.md` | 移出 |
| `docs/taskboard-workflow.md` | 移出 |
| `integrations/taskboard/build-compat.mjs` | 移出 |
| `integrations/taskboard/compat-1.1.22.patch` | 移出 |
| `integrations/taskboard/flock_supervisor.py` | 移出 |
| `integrations/taskboard/issue-memory-worktree-routing.patch` | 移出 |
| `integrations/taskboard/issue-memory.patch` | 移出 |
| `integrations/taskboard/manual-immediate-dispatch.patch` | 移出 |
| `integrations/taskboard/model-routing-pilot.json` | 移出 |
| `integrations/taskboard/model-routing-pilot.mjs` | 移出 |
| `integrations/taskboard/model-routing-pilot.patch` | 移出 |
| `integrations/taskboard/model-routing-pilot.test.mjs` | 移出 |
| `integrations/taskboard/project-serial-queue.patch` | 移出 |
| `integrations/taskboard/prompt-comments.mjs` | 移出 |
| `integrations/taskboard/prompt-comments.test.mjs` | 移出 |
| `integrations/taskboard/test_flock_supervisor.py` | 移出 |
| `integrations/taskboard/trial-runtime.mjs` | 移出 |
| `integrations/taskboard/upgrade-compat.test.mjs` | 移出 |
| `integrations/taskboard/verify-compat.mjs` | 移出 |
| `integrations/taskboard/verify-compat.test.mjs` | 移出 |
| `integrations/taskboard/启动试用版.command` | 移出 |
| `integrations/taskboard/恢复正式版.command` | 移出 |

### 旧模型策略归档 · §02 第 01、12–13 条、§04

撤出默认读取，完整保留原文，归档页增加历史说明。单列，不计入 29 项。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `docs/history/model-routing-pilot-v1.md` | 新增 |
| `docs/model-routing-pilot-v1.md` | 移出 |

### 清理看板专属依赖 · §04 依赖 ③④

移出 8 个旧启停、试用与监控文件及 3 个采集文件。原件在 evidence/apply/retired-integrations/。仅处理本地源码。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `integrations/executor-20x/activate-production.mjs` | 移出 |
| `integrations/executor-20x/finish-production-activation.mjs` | 移出 |
| `integrations/executor-20x/finish-service-restore.mjs` | 移出 |
| `integrations/executor-20x/restore-production.mjs` | 移出 |
| `integrations/executor-20x/stage2-develop.mjs` | 移出 |
| `integrations/executor-20x/stage2-monitored.mjs` | 移出 |
| `integrations/executor-20x/stage2-protocol-check.mjs` | 移出 |
| `integrations/executor-20x/verify-candidate-session.mjs` | 移出 |
| `integrations/obsidian-sync/README.md` | 移出 |
| `integrations/obsidian-sync/obsidian-sync.mjs` | 移出 |
| `integrations/obsidian-sync/test/obsidian-sync.test.mjs` | 移出 |

### 保留通用集成 · §02 第 01、13–15 条、§04 依赖 ①③④

规则镜像改用当前七份仓内文件，保留独立脱敏。通用执行器解除旧路径依赖，独立冒烟检查显式核对型号和强度。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `integrations/executor-20x/README.md` | 修改 |
| `integrations/executor-20x/run-monitor.mjs` | 修改 |
| `integrations/executor-20x/run-monitor.test.mjs` | 修改 |
| `integrations/executor-20x/smoke.mjs` | 修改 |
| `integrations/executor-20x/smoke.test.mjs` | 新增 |
| `integrations/executor-20x/worker.mjs` | 修改 |
| `integrations/executor-20x/worker.test.mjs` | 修改 |
| `integrations/obsidian-publish/README.md` | 修改 |
| `integrations/obsidian-publish/publish.mjs` | 修改 |
| `integrations/obsidian-publish/publish.test.mjs` | 修改 |
| `integrations/obsidian-publish/redact.mjs` | 新增 |
| `integrations/obsidian-publish/stage-rules.mjs` | 修改 |
| `integrations/obsidian-publish/stage-rules.test.mjs` | 新增 |

### 只读 Git 查询 · §03、§04、§05 阶段 0

status 只读本地跟踪快照，不发起 fetch。保留同步工具和历史状态排除测试。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `integrations/github-sync/sync.mjs` | 修改 |
| `integrations/github-sync/sync.test.mjs` | 修改 |

### 作业身份、预检与恢复 · §02 第 09–11、14–15 条、§03、§05 阶段 0–1

拆开查询和恢复。按作业选依赖，以内容、代码、规格和工具标识执行。增加 PC 纯本地汇总，强化暂存验收。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `packages/factoryctl/README.md` | 修改 |
| `packages/factoryctl/admission.py` | 修改 |
| `packages/factoryctl/control.py` | 修改 |
| `packages/factoryctl/drill.py` | 修改 |
| `packages/factoryctl/factoryctl` | 修改 |
| `packages/factoryctl/lanes.py` | 修改 |
| `packages/factoryctl/test_execution.py` | 新增 |
| `packages/factoryctl/validation.py` | 修改 |
| `packages/preflight/README.md` | 新增 |
| `packages/preflight/measure.py` | 修改 |
| `packages/preflight/preflight-check` | 修改 |

### 外调与账本 · §02 第 10、14、17 条、§03、§05 阶段 0–1

默认本地，按动作检查项目、对象、计价上限和批准范围。固定生产账本，受理不明先对账。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `packages/factoryctl/identity.py` | 新增 |
| `packages/factoryctl/nodes/aesthetic_gate.py` | 修改 |
| `packages/factoryctl/nodes/agy_node.py` | 修改 |
| `packages/factoryctl/nodes/creative_architect.py` | 修改 |
| `packages/factoryctl/pipelines/ignis_hooks.py` | 修改 |
| `packages/factoryctl/pipelines/run.py` | 修改 |
| `packages/factoryctl/pipelines/test_ignis_hooks.py` | 修改 |
| `packages/factoryctl/task_contract.schema.json` | 修改 |

### 规格、分批生产与复核 · §02 第 04–07、10、14、17 条、§03、§05 阶段 2–3

支持显式项目和基础规格，分开预览、入选母版和全量。标出机器消费与需人工审阅的字段，按范围检查证据。含入口、使用说明和合成测试。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `packages/workflow-tools/README.md` | 修改 |
| `packages/workflow-tools/media/bodies.mjs` | 修改 |
| `packages/workflow-tools/media/matrix.py` | 修改 |
| `packages/workflow-tools/media/plan.py` | 新增 |
| `packages/workflow-tools/media/qa.py` | 修改 |
| `packages/workflow-tools/media/repair.py` | 修改 |
| `packages/workflow-tools/media/verify_matrix.py` | 修改 |
| `packages/workflow-tools/tests/test_local.py` | 新增 |
| `packages/workflow-tools/variant.mjs` | 修改 |
| `packages/workflow-tools/workflow` | 修改 |

### 完成后单次测量 · §02 第 15 条、§03、§05 阶段 4

收到已有作业通知后一次读取持久事件，分开排队和审批间隔。测量不提交作业、不轮询。

| 仓库 `AI-native-workflow/` 下的路径 | 处理 |
|---|---|
| `packages/workflow-tools/benchmark.py` | 修改 |

