# 议题专属记忆

本契约供已合法派发的议题执行使用。一个议题一份摘要，不新建 Codex 任务、不共享其他议题记忆。旧安装记录不是当前生产状态；仅在安装、工作区迁移或恢复问题时读取 [历史与运维](history/taskboard-issue-memory-operations.md)。

## 身份与来源

档案路径为当前项目工作区的 `runs/issue-memory/<projectId>/<issueId>/`：`memory.md` 是 Agent 维护的摘要，`state.json` 是服务维护的来源、执行身份和回执记录。以项目 ID＋议题 UUID 定位，不用标题或共用的 thread ID。初始化只建骨架和来源引用，不自动导入聊天或附件内容。

项目规则、原正文和当前用户要求高于摘要。决策注明来源与有效/已替代状态，事实、推断和假设分开；旧结果不自动重跑，摘要不扩展授权。不编辑原生 Codex 记忆，不把一次成功晋升全局偏好。

## 开工与更新

1. 读取本议题 memory.md/state.json。桌面用已配置 taskctl 核对当前状态、项目、完整绑定；Worker 用当前派发包及 state 核对，不访问看板凭据。完整来源的指纹与 state.source.fingerprint 一致时复用快照，否则通过当前后端重新取得最新正文、全部用户评论和附件。必要来源缺失时记录缺口，由该通道补齐，不借用另一后端身份；附件内容按需要读取。
2. 只在本议题的记忆文件中用 apply_patch 更新 memory.md，不手改 state.json；这不限制正文已授权的代码、文档或其他产物。首次整理移除 `<!-- uninitialized -->`。
3. 摘要保留当前目标/验收、约束和权威引用、需求修订、带来源的决策、证据与产物、遗留项/下一步。新评论说明改变什么、保留什么；不把“已读”当“已落实”，不复制全部历史和共享规则全文。
4. 开工、重要修正/阻塞、交付时保存。进度只记开工、重要变化/可审查产物和最终结果；不写无变化轮询评论。

## 交付与回执

当前派发的执行后端决定回执通道，不混用身份：

- **桌面执行**：交付前重读最新 state.json；来源指纹未变可复用此前完整来源，变化则重新核对正文、全部用户评论及附件。计算当前 memory.md UTF-8 字节的 SHA-256，通过 `taskctl comment add ISSUE_ID --body-file FILE --thread-id THREAD_ID --json` 保存回执。
- **Worker 20X**：按本次任务包生成 `TASKBOARD_WORKER_CHECKPOINT_V2`，由 Worker 适配器校验和回写；不用桌面 taskctl 或 V1 回执冒充归属。具体字段以当前派发为准。

桌面回执首行为 `TASKBOARD_MEMORY_CHECKPOINT_V1`，后接 JSON，字段为 taskId、projectId、expectedVersion（state.version，数字）、sourceFingerprint（state.source.fingerprint）、memoryHash（实际 SHA-256）、turnId（state.execution.turnId）、handledComments。直接从当前文件序列化，不手抄身份或哈希。每个 handledComments 项使用当前 state.source.comments 的 id/version/digest，加 disposition/note：

- `incorporated`：已实际落实，注明产物或改变。
- `no_change`：无需改动，说明理由。
- `needs_confirmation`：尚待确认，仍属未处理。

只有响应 `memoryCheckpoint=saved` 才证明回执保存。`not_saved` 表示评论保存但处理索引未推进；冲突要重新核对来源和实际落实结果，不盲目重发。正文、用户评论版本、附件、执行轮或摘要变化均可能使旧回执失效。

回执成功且无未落实用户评论后，按 [简洁交付](taskboard-delivery.md) 写独立结果：议题编号、结论、产物入口和必要待办。桌面再读最新议题 version，保留原五字段完整绑定移至 `in_review`；Worker 由适配器校验并完成结果/状态回写，不自行写看板。仅用户验收决定 `done`；机器校验不证明业务正确或用户采纳。

## 文件与恢复边界

档案必须匹配已登记的当前项目工作区和完整绑定；不可用、不匹配或已有执行需迁移时，停止相关派发，按 [运维条件](history/taskboard-issue-memory-operations.md#工作区与迁移条件) 处理，不关闭门禁、不手改状态。同项目 FIFO、同任务互斥和评论归属继续按 [串行队列](taskboard-serial-queue.md) 执行。

落盘不等于 Git 已提交或远端同步，Obsidian 仅单向镜像；跨机器先同步正确分支与档案，不同时运行多台无共享锁的调度器。删除看板议题不自动删除磁盘档案。外部动作按 [工作区授权规则](../AGENTS.md#外部动作授权)；禁止凭据与临时授权链接进入档案、回执或 Git。
