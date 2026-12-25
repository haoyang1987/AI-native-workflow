# Task board 定位结果（派活前核对，2026-12-13）

## 在 haoyang1987/AI-native-workflow（当前公司 PC 克隆 D:\\orca\\AI-native-workflow，main @ b5015be）

### 代码 / 集成
- `integrations/taskboard/` — 兼容层、model-routing-pilot、serial-queue patches、flock_supervisor、trial-runtime、启动试用版/恢复正式版 scripts 等

### 文档
- `docs/taskboard-workflow.md` — 推荐工作流（项目/议题/Codex 任务/worktree）
- `docs/taskboard-delivery.md`
- `docs/taskboard-issue-memory.md`
- `docs/taskboard-manual-dispatch.md`
- `docs/taskboard-serial-queue.md`
- `docs/taskboard-projects/{k1,k2,neo,shared}.md`
- 根 `README.md` 多处引用 Taskboard 为任务入口与进度视图
- 另有 `docs/rollouts/*taskboard*`、`output/*taskboard*` 历史交付

### packages
- 本仓 `packages/` 下未发现独立 taskboard 包名（检索为空）

## 独立软件仓
- `https://github.com/haoyang1987/AI-codex-taskboard` — README 写明：独立私有看板软件仓库；候选分支和预览不等于已上线版本。本机本次未克隆该仓，评估删除范围时请标注「需另核该仓」与「本仓 integrations/docs 引用」。

## 与现行协作层的关系
- 现行协作规则/任务卡在盒子 `/workspace/tasks` 与 `grok/collab` 的 `grok-collab/`，**不是** Taskboard 那套面板工作流。
- 12-12 评审资料包：`grok-collab/review_20261212_workflow_workbenches/`（本工作区 materials/05_* 已拷入）。
- 2026-12-08 三引擎：Jarvis 总控 / Gemini 创意审美 / Codex 工程；默认公司 PC Codex，Mac 热备。盒子 `AGENTS.md` §2.3 仍写 12-01 v3 双路，落后于该决定。
- 2026-12-12 起新任务尝试 6.3 Astra ultra。
- Codex 12-13《AI 工作系统深度体检》审的是 main，不是 grok/collab 现行协作层。
