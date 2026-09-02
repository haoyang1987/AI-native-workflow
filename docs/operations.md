# 日常操作

## 更新共享能力

由总控任务在 `main` 更新 Skill、模板、策略或任务契约，完成验证后提交；再分别把 `main` 合并到三个项目分支，并向三个项目任务发送包含共享基线提交号的同步消息。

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

- 有唯一 `run_id`、目标、项目、`business_scope`、数据路由和版本快照。
- 市场结论可追溯到证据；推断与假设单独标记。
- 方向拆到四维标签及权重，并写明成熟/拓荒/空白分类。
- 素材有输入、生成 ID、权利状态与人工 QC。
- 编号前素材使用 `asset_id`；获得自动叫号后记录 `material_id`，不回填或猜测尚不存在的编号。
- 测试有渠道角色、预算/止损、成功指标和后端承接指标。
- 结果使用同源成熟队列；失败同样落盘。
- 形成下一轮动作和一条可被证伪的学习候选。

## 运行协作试点

跨系统收件、任务分流、状态映射和每周复盘按 `docs/collaboration-pilot.md` 执行。使用 `templates/collaboration-intake.md` 冻结进入 Codex 的原因、目标任务、派发回执与人工门禁；使用 `templates/collaboration-status-update.md` 记录经核对的状态变化；使用 `templates/collaboration-review.md` 做第 7 天和第 14 天复盘。试点只同步摘要、状态和来源身份，不同步原文或正式业务事实。

Codex 任务当前不使用猜测的深链。Obsidian 中保存任务名、`thread_id` 和 `task_open_phrase`；用户在 Codex 里说“打开 K1 任务”等口令后，由 Codex 核对目标并使用应用内导航。Obsidian 页面通过 vault 内 Wikilink 或 Obsidian CLI 打开，本机 GitHub 文件通过当前 checkout 打开。
