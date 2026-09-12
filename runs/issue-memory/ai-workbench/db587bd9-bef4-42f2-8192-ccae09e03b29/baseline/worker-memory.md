# 议题记忆：AI-19

项目：`ai-workbench`；议题 ID：`db587bd9-bef4-42f2-8192-ccae09e03b29`；需求修订：1  
来源指纹：`19d3c6a3d1a8d4a4d4e3b7884249537725fe3de9e9293d910a7bba2f23f4a7c535`

## 当前目标与验收

审查并精简共享调度、Skill 路由和直接依赖，降低每轮无条件上下文、重复读取/调用和冗长回传，同时保留项目隔离、串行所有权、完整绑定、议题记忆回执、授权、凭据保护、双账号路由和必要质量检查。验收需区分实测字节/调用与未知 token、费用、耗时。

## 保持不变的约束与来源

- 仅处理 `main` 通用工作流，不运行 K1/K2/neo 业务；不安装上游全部能力、不扫描全仓、不修改托管缓存或 AdClaw release。
- 外部生成、上传、投放、发布、付费、删除、账户变更仍需本次具体授权；本议题不含此类动作。
- 不编辑 `state.json`、Taskboard 状态或评论，不使用 taskctl/看板凭据；本轮唯一写入是本文件的 `apply_patch`。
- 来源：`AGENTS.md`、`/Users/zhaohaoyang/.codex/AGENTS.md`、`docs/task-contract.md`、`docs/taskboard-issue-memory.md`、`docs/taskboard-delivery.md`、`/Users/zhaohaoyang/.codex/skills/ponytail-review/SKILL.md`、`/Users/zhaohaoyang/.codex/skills/writing-for-agents/SKILL.md`。冻结策略 `docs/model-routing-pilot-v1.md` SHA-256：`5c52fec0e28e2c72cd25d7a8c4b4033440b26e5b8151b23af47fcd68785d5969`。

## 已验证事实、推断与假设

1. 交付前读取的 `state.json` 版本为 `3`，execution turn 为 `01a0954b-7e2e-7050-90fb-ab694a98c82e`；评论和附件均为空，无待处理评论。
2. 冻结策略为 2,794 字符/6,270 UTF-8 字节。旧执行投影同时放入 `execution.policy` 与 `rules.frozenPolicy` 为 13,441 字节，去掉重复执行历史/策略投影后为 6,737 字节，差值 6,704 字节。这不是 token、费用或耗时结果。
3. `docs/rollouts/2026-09-12-environment-economy-preview.md` 记录候选任务包模拟对照 7,569→5,448 字节（28.0%），带三条合成历史时 12,422→5,448（56.1%），并记录 30 项相关检查、TypeScript/Vite 构建和浏览器模拟通过；候选补丁 `output/20260912-environment-economy/environment-economy.patch` 未由本轮应用。
4. 直接审查确认旧 `worker-20x.mjs packet()` 同时携带完整 execution、memoryState 和策略副本；候选改为 `executionRef`、来源指纹和外部文件路径，并减少无变化进度提示。候选/安装参考未由本轮写入。
5. `ponytail-review` 建议 `shrink` 删除重复序列化但保留校验、安全、并发、重试和路由；`writing-for-agents` 建议入口保留硬边界，历史细节按需引用。

推断：拆开稳定策略、执行历史和议题来源可降低序列化与理解成本。待验证：真实模型 token、费用、端到端耗时、重复读取次数和业务质量收益均未知。主观反馈：保留指纹复用和最终状态核对比删除校验更稳妥。

## 本轮实际改动、检查与残余

- 实际改动：移除初始化标记，写入目标、约束、来源、事实/推断/假设、候选边界、验证和回退记录。未修改源码、候选包、Taskboard 或 `state.json`。
- 检查：读取项目/用户 `AGENTS.md`、议题契约、交付规则、相关 Skill、最新 `state.json`；检查候选 worker 代码/补丁；用固定 JSON 序列化口径重算 6,704 字节；确认评论/附件为空。未运行模型、未重跑业务、未调用外部服务。
- 回退：恢复本文件上一版本即可；本轮无运行时、服务或数据库写入。
- 残余：实际应用候选补丁需另行授权并运行定向检查，以同一任务包和真实 usage 补基线；不得把模拟字节比例写成 token 节省。用户验收前保持 `in_review` 语义，不声明 done。

## 当前结果与下一步

本轮完成记忆整理和有证据的精简审查记录，未执行源码优化。后续由用户/授权轮决定是否应用候选补丁并补真实基线。当前评论集合为空，handledComments 为空数组。
