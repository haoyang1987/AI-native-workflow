# Taskboard 展示与账号选择候选版

本地实现与验证已完成，尚未替换生产看板。

状态更新：用户随后批准切换，2026-09-12 已安装到生产。切换证据与仍待真实使用验证的范围见 `docs/rollouts/2026-09-12-taskboard-compat5-production.md`；以下归档仍保留为候选构建时的原始交付。

完整说明见 `docs/rollouts/2026-09-12-taskboard-display-account-skills.md`。

交付物：

- `maintenance-source.tar.gz`：固定来源、原补丁链、新增展示补丁、构建校验与测试。排除 Git 元数据，不包含真实账号配置或业务数据库。
- `runtime-personal-compat.5.tar.gz`：待受控切换的完整候选运行包。
- `display-account-skills.patch`：本轮相对 compat.4 的独立差异。
- `validation.txt`：最终候选运行包上的 HTTP 接口测试输出。
- `routing.json`、`policy.md`：本轮模型分工及规则快照；费用、实际 token 不可观测，未作节省声明。

安装前必须保留生产数据库、完整绑定与当前 Codex；切换需单独确认。本目录不是新的业务数据源，不启动真实任务。
