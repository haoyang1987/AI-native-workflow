# 日常操作

## 更新共享能力

在 `main` 局部修改和验证后可交付工作区差异。只有用户明确授权的发布目标才按[下发契约](task-contract.md#下发契约)交接，工作区忙则记录待分发。日常修改不触发跨项目合并或发送消息。

项目任务不直接编辑共享文件。它在对应 `runs/<run-id>/personal-feedback.md` 提交证据、适用范围、失效条件和建议调度变化；总控任务审核后登记到 `personal/LEARNING-CANDIDATES.md`。用户接受后才晋升到共享基线。不要反向把项目 `runs/` 整体合入 `main`。

## 更新 AdClaw

使用公司正式源升级 CLI，再执行 Skill 同步。验收至少包括：CLI 版本、登录状态、账号已发布数量、受管当前数量、每个 `SKILL.md` 的 frontmatter 名称、Codex/Claude 受管链接目标。

受管 AdClaw Skills 不复制进本仓库：它们由 AdClaw 账号发布态和本机受管链接维护。仓库只记录已验证清单与工作流对这些能力的调用约束，避免出现不可更新的私有副本。

## 更新 Ignis

仓库内 `.agents/skills/ignis-cli/SKILL.md` 是经校验的 Skill 文档副本。正文保持来源文档内容，frontmatter 只做 Codex 兼容化处理，原文 SHA-256 记录在 `metadata.source_sha256`。CLI 登录配置只保存在用户目录，权限应保持为仅本人可读写。更新后检查 `whoami`、`doctor` 与 `skills`，但不输出身份值、Token 或配置内容。

## 更新 DataLens

只按 DataLens 官方 Skill 文档安装或升级 CLI，并使用一次性 Config URL 登录；不把 URL、Token、身份值或配置文件写入命令记录、聊天或 Git。当前环境只配置 DataLens CLI，不写 Codex MCP 配置。验收只记录 CLI 版本、`auth whoami` 成功状态和配置模式。

数据分析前先读取 `docs/project-routing.md`，冻结 `business_scope` 与数据路由。DataLens 和 AdClaw 都可用时独立查询并记录各自证据；K2 在 AdClaw 独立注册前只能把已授权的 DataLens 结果标记为单源。

## 一次运行的最小完成条件

按本轮阶段裁剪，生成和发布分开判断。一次性问答或局部修复不建全套运行档案。

| 已授权阶段 | 交付内容 |
|---|---|
| 研究 | 当前范围、证据、假设和建议。涉及发行时应用[发行先验](publishing-principles.md)。 |
| 生产 | 输入规格、版本、权利与核验记录。文件生成后标明实际 QC 状态，不虚构编号。 |
| 测试设计 | 对照、变化项、渠道角色、预算与止损、前后端指标。测试计划不触发投放。 |
| 复盘 | 核对同源成熟队列和承接证据，记录未胜、无效、未成熟及待补项，形成下一次决策依据。 |
| 共享维护 | 交变更、验证结果、未覆盖边界和恢复方法。不要求项目业务产物。 |

## 运行协作

按[协作职责](collaboration-pilot.md)分工。设备按[能力清单](capability-inventory.md)选择。检查、受理和恢复分开。只读诊断不启动工作，遇到进程已停但锁未释放、回执缺失、输入版本错位或受理不明，先核记录再决定恢复。禁止盲目重提。执行证据、验收、费用、授权各自记录，禁止把未得到的数据写成零。

确定性批处理与[实验对账](experiment-evidence.md)使用[本地工具](../packages/workflow-tools/README.md)。需要队列时见[任务内作业](../packages/factoryctl/README.md)。
