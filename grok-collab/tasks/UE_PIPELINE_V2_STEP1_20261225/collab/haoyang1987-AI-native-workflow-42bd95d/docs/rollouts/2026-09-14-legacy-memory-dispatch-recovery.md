# 2026-09-14 Taskboard 历史议题认领恢复

生产已切换至 `1.1.22+personal-compat.15-prompt.1`。

本次修复历史议题缺少专属记忆时的认领闭环：只有被明确排入 `todo` 的旧议题会初始化记忆，随后按原串行规则认领；被动查看不会迁移全部历史卡片。Worker 释放或成功交付后会移除已过期 blocker。

生产验收结果：AI-20 保留原结果并进入 `in_review`，没有重跑；AI-4 已自动开始并产生真实 Worker 进展；当前没有遗留 `todo` 议题。原项目、评论、绑定、数据库和当前 Codex 均保留。

完整测试、根因、备份与回退边界见 [`VALIDATION.md`](../../output/20260914-legacy-memory-dispatch-recovery/VALIDATION.md)。
