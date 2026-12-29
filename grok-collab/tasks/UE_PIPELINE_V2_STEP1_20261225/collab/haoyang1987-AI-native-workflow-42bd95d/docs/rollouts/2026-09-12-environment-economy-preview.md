# 执行环境面板与任务资料精简：候选验收

日期：2026-09-12。状态：候选源码、构建、直接路径验证完成，未安装到正式看板，未调用真实模型或重跑业务任务。

> 18:42 续记：用户已确认布局并明确授权切正式看板。已完成数据库/启动配置/维护源码备份，并将候选解包到独立版本目录，通过正式启动器预检；**尚未切换运行服务**。当前 AI-16 正在等待 `item/fileChange/requestApproval`，AI-19 在队列中，仍有 1 条执行租约。保留原服务运行，不丢弃审批，不替用户批准或取消任务。详情见 [生产准备记录](../../output/20260912-environment-economy/production-preparation.json)。

## 本轮结果

- 保留现有看板、串行队列、桌面与 20X 两种执行通道，不新增调度器。
- 看板新增执行环境总览：通道配置、模型配置、连接与核验记录、执行/排队/待确认/待核对数量、原因及下一步。详情折叠显示工作区和时间。
- 正在占用但状态不确定的任务不冒充正在运行，也不被误认为已经释放；同一任务不因 Worker 与租约各有一条记录而重复计数。
- 身份、模型和额度只展示既有检查留下的结果，不在打开面板时额外探测。核验时间是历史观测，不保证当前额度仍可用；不显示账号邮箱、身份摘要或凭据。
- 复用已有 5 秒状态请求，防止请求重叠，页面隐藏时暂停这一条状态轮询，恢复可见时立即读取。它不是模型调用，不把减少这些请求计为 token 节省。

## 任务流精简

Worker 原始议题、全部评论、附件引用、冻结策略及回执身份字段保持完整。执行历史继续保存在数据库，但不再放进每次任务包和 agent 可读的 `state.execution`。派发包不再重复嵌入整份 `memoryState`。

桌面执行保留完整来源快照，先核对议题状态和绑定，再比较来源指纹：相同可复用已完整读取的来源；变化则重新读取正文、全部用户评论和附件。记忆正文只读文件，不再同时嵌入提示词。交付仍核对最新状态、指纹、评论处理和文件哈希。

进度只在开工、重要阻塞/修正/可审查产物、最终交付时记录，不要求写无变化轮询评论。模型策略、权限审批、账号隔离、工作区锁、FIFO 和人工验收均保持。

## 证据与边界

实际路径：`web/src/App.tsx` → `GET /api/serial-dispatch` → `server/project-serial-dispatch.mjs::snapshot()` → `Worker20x.environmentSnapshot()` → 新环境面板。详情仍使用现有 `GET /api/tasks/:id/worker` 及回复/只读核对接口。

- 原有相关检查累计 30 项通过：Worker API 17 项、串行队列 11 项、议题记忆 2 项。初次因沙箱不允许监听回环端口而未能执行的 API 检查，获准后重跑；一处旧测试依赖完整来源快照，调整为保留完整快照后该文件两项均通过。没有以删除检查来宣称通过。
- 最终候选通过 TypeScript、Vite 构建；包校验通过，195 个文件、3 层补丁。
- 本机浏览器直接验证：1 执行 / 1 排队 / 1 待确认；详情显示模型、目录和开始时间；模拟拒绝回复与断线后显示 0 执行 / 1 排队 / 0 待确认 / 1 待核对。只读核对不重复启动或释放执行位。
- 演示程序核对状态接口读取前后的模拟 RPC 数量不变；旧、新任务包中的议题、评论、附件、绑定、规则、回执字段逐项相等。

同一模拟资料使用旧、新打包函数比较（UTF-8 JSON 字节，不是 token）：

| 情境 | 旧打包 | 新打包 | 缩减 |
|---|---:|---:|---:|
| 当前执行记录 | 7,569 | 5,448 | 28.0% |
| 同一执行附三条合成历史 | 12,422 | 5,448 | 56.1% |

比较对象是任务包，不是完整模型请求；未采集真实模型用量和耗时，不能推导相同比例的 token、费用或速度收益。

## 可验收入口

[本机隔离预览](http://127.0.0.1:56746/?project=worker-ui-demo) 使用合成数据和模拟执行器；按钮不会执行真实命令。当前停在待核对演示状态。正式看板不受影响。

预览运行会话：`59187`；浏览器交付页：`1`。仅在本任务不再需要预览时停止该会话，不停止其他看板服务。临时构建目录保留为恢复与验收资料：`/private/tmp/taskboard-environment-20260912-667yyb`。

## 交付与复现

候选版本：`1.1.22+personal-compat.3-preview`。沿用官方 `1.1.22`、固定提交 `bd264e7ff3402785f1e8b0bb789106358352707b`，在原兼容层及 Stage 2 之上增加一个补丁；没有修改已安装维护源码或提交/推送 Git。

持久产物位于 [候选交付目录](../../output/20260912-environment-economy/)：

- `candidate-source.tar.gz`：维护源码、完整补丁链、锁文件、构建/校验脚本及隔离演示程序。
- `runtime-preview.tar.gz`：已构建并校验的候选运行包，不是安装指令。
- `environment-economy.patch`：仅本轮 8 个产品源码文件的修改。

SHA-256：

```text
candidate-source.tar.gz  9910144d456c6611aefac1c820b4d09bb57d1b9cd1927d777fa36c60f1afeda7
runtime-preview.tar.gz   a0ccc46b54b485afa4e2e048f32628eea0c243a68b7c0b41a5674d98dfad57c8
environment-economy.patch ab70b95867eb54a1e48af4ea25d06d48d43d9b568fba8ae1ae33a64e0ae6a9a5
```

在新目录解开维护源码后，可按 `scripts/build-compat.mjs --help` 用固定上游重建；校验入口 `scripts/verify-package.mjs`。本机用已有锁定源码与依赖离线构建，没有安装新依赖。演示入口 `test/environment-economy-demo.mjs`，设置 `TASKBOARD_COMPAT_RUNTIME` 指向候选运行包即可启动；`TASKBOARD_BASELINE_RUNTIME` 仅用于可选的字节对照。

本轮分工：主 Agent 负责后端、指纹复用、审阅和交付；独立 UI 子 Agent `/root/environment_ui` 按已批准试用策略请求 `gpt-5.6-terra / medium`，返回后已结束写入。主 Agent 修正重复计数及历史错误污染当前提示，再完成最终构建和浏览器验证。未使用其他项目事实，未写 Taskboard 或原生长期记忆。

## 待办

1. 用户确认与本次正式切换授权：已取得，无需重复确认。
2. 用户先处理 AI-16 的文件审批，待执行占用及现有队列空闲后继续切换。切换前重新检查实时状态、取得最新备份；不得拿准备阶段的旧备份覆盖后续工作。
3. 用下一条用户已授权的真实任务记录完成时间、重读次数及实际可获取的 token，评估真实收益；不为测量自行重跑业务任务。

已准备候选：`/Users/zhaohaoyang/.local/share/ai-codex-taskboard/releases/1.1.22-personal-compat.3-preview`。隔离维护源码：`/Users/zhaohaoyang/.local/share/ai-codex-taskboard/prepared/environment-economy-20260912`。候选、旧运行包、原维护源码均保留；正式 `launcher.json` 尚未改变。后续只替换必要的维护锁文件/版本校验和本轮补丁，不用全量解包覆盖原维护源码中的其他修改。

有效备份：`/Users/zhaohaoyang/.local/state/ai-codex-taskboard/backups/environment-economy-2026-09-12T10-42-21-332Z`。数据库完整性检查通过。首次备份副本用 macOS SQLite `-readonly` 打开失败，改为仅对已无写入者且无 WAL 的独立备份使用 `immutable=1` 完成校验；未对实时数据库使用该模式。首次副本保留在 `environment-economy-2026-09-12T10-41-49-193Z`，未用于恢复。
