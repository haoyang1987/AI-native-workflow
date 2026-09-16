# AI-20 单次占位释放

## 结论

用户本轮明确要求“就先释放占位吧”。2026-09-15 22:13:49 北京时间重新核验原 20X 执行为 failed、没有活动 turn 后，仅删除 AI-20 的一条过期串行占位。未修改生产代码、配置、AI-20 状态或 Worker 失败记录，未重启服务、未重跑 AI-20。

原队列于 22:13:57 自动认领 AI-24；核对时 AI-24 为 in_progress v5，Worker 为 running，收到实际 turnId。该结果仅证明排队障碍解除和派发成功，不代表 AI-24 业务已完成。

## 精确范围和保护

- AI-20：`9cfe81e9-6c5e-46f9-ae2c-2a9b48b04a1f`；保持 in_review v76 与原五字段绑定。
- 已结束 turn：`01a0a471-6ff9-7031-811a-362eb7bc7a0f`；Worker 原生返回 `failed`，账号身份和工作区匹配，latest=true，无 inProgress turn。上一轮诊断的错误为 serverOverloaded。
- 旧 leaseId：`f81c2439-c4ee-4032-9f36-009c69e79113`。
- AI-24：`a05c0526-c9ad-4e82-9fe3-acf3472778e8`；原 FIFO sequence 166 未改动，接续 turn `01a0a56a-d615-7ce1-8ab2-b7f09cbcc2b0`。
- 正式版本仍为 `1.1.22-personal-compat.18-prompt.1`。

现有恢复 API 只有检查/继续，继续会重新入队，不能用于本次“仅释放”请求。因此使用本轮一次性运维脚本 `output/20260915-ai20-lease-release/release.mjs`，不是修改服务代码或新增通用接口。在线备份后，以事务校验议题原始行、版本、完整绑定、Worker 原记录、具体占位、FIFO 和核验时间，精确删除旧占位；不匹配则回滚。删除过程中确认其他占位、队列、AI-20/AI-24 正文状态和 Worker 记录未改变。之后的 AI-24 状态变更来自原调度器。

备份：`/Users/zhaohaoyang/.local/state/ai-codex-taskboard/backups/ai20-lease-release-3LFJyo/taskboard.sqlite`（目录 0700，文件 0600，quick_check=ok）。没有删除议题、原始评论、附件或业务产物；旧占位及关联调度记账可从备份审查。不得把备份直接覆盖现库或在 AI-24 执行中恢复旧占位。

## 保留的问题

此次没有修复终态收尾逻辑。其他失败执行仍可能出现同类占位；本轮未处理 neo 或 AI-22，也未变更模型或账号。AI-20 原失败提示保留，不作为任务完成证据。
