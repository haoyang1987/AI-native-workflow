# 工作台 S2 × dashi-taskboard 对接方案（只读勘察，2026-11-04 23:15 北京时间）

## 1. 数据位置与格式（事实）
- 数据目录：`~/Library/Application Support/Codex Taskboard/`；主库 `taskboard.sqlite`（WAL 模式，-wal 4MB 最近写入 11-04 12:25；`taskboard.db` 为 0 字节空壳）。附件在同目录 `attachments/`。
- 运行信息：`launcher-runtime.json` = `{pid, url}`，url 形如 `http://127.0.0.1:47823/<随机UUID>`（UUID 即访问令牌，不外抄）。47824 为入口重定向（GET / → 302）。另有 cloudflared 隧道 `taskboard` 对外暴露（远程入口，勿用于读数）。
- 本机 API（仅 GET 已验证）：`<base>/api/projects`、`<base>/api/tasks`、`<base>/api/topics` 返回 JSON 200；`/api/health`、`/api/issues` 404。

## 2. 关键表/字段（行数）
| 用途 | 表 | 关键字段 |
|---|---|---|
| 议题 | tasks(52) | identifier(AI-47)、project_id、title、status、priority、labels、thread_id、assignee_*、archived_at、updated_at |
| 回执/评论 | comments(856)、worker_deliveries(20) | comments.body/author_type/created_at；deliveries.intent、phase(全部 released)、comment_id |
| 会话/执行 | worker_executions(15，data 为 JSON)、serial_dispatch_leases(4)、serial_dispatch_queue(2) | data.phase(released/terminal/uncertain)、threadId、turnId、startedAt、lastEventAt；leases.phase(running 1/uncertain 3) |
| 产物链接 | desktop_final_records(1)、attachments(55)、topic_result_versions(39) | artifact_manifest、filename/content_type |
| 课题 | topics(4)、topic_task_links(13) | problem、current_hypothesis、decision、outputs、next_question |
| 活动 | task_activities(868) | changes(JSON)、actor_type |
- tasks.status 枚举（CHECK 约束）：backlog/todo/in_progress/in_review/blocked/done/canceled；当前未归档分布 done29、canceled3、in_review2、todo2、backlog1。

## 3. 四态映射（两路合一，取"最严重"优先：异常>等你拍板>运行中>已完成）
| 工作台 | taskboard | runner（/workspace/tasks/*） |
|---|---|---|
| 运行中 | in_progress；或存在 lease.phase=running 且 lastEventAt 新鲜 | RUNNING.lock status=RUNNING/state=running 且心跳新鲜 |
| 等你拍板 | in_review；todo/backlog（待派） | EXIT_*.flag 首行 PASS 但 TASK.md 未关单 |
| 异常 | blocked；lease/execution phase=uncertain；running 但 lastEventAt 超阈值 | lock 在但心跳超时/PID 不存在；EXIT 含 FAIL |
| 已完成 | done（canceled 默认隐藏） | EXIT PASS 且无 lock |
- 关联键：tasks.identifier/title 与 TASK.md 任务名需人工建一次映射字段（建议 TASK.md 头加 `taskboard: AI-47`），否则两路各自成行。

## 4. 推荐读取与刷新
- 首选：Mac 上 launchd 每 5 分钟跑导出脚本，`sqlite3 -readonly "file:…?mode=ro"`（或 `.backup` 到临时副本再读，避免锁）导出 tasks/leases/executions 精简 JSON（去掉 workspace_path、account 哈希、body 全文），写到 `/workspace/tasks/_feeds/taskboard.json`（经 CopyToBox/同步盘推送）并带 `exported_at`。
- 备选：GET `<base>/api/tasks`（需读 runtime.json 中带令牌 URL，服务重启后 URL 变化；且需服务在线）。
- 降级：Mac 锁屏/休眠/服务未起 → 工作台显示上次快照 + "数据截至 HH:MM（北京时间）"，超 30 分钟标灰；runner 路不依赖 Mac，照常刷新。

## 5. 风险
- 直接读 live 库可能与 WAL 写入冲突（只读一般安全，但 shm 权限/检查点期间可能 SQLITE_BUSY）→ 用备份副本。
- 字段多为个人版 patch 扩展（serial_dispatch_*、topic_*），升级上游可能变 schema → 导出脚本按列存在性容错。
- API URL 含令牌、cloudflared 公网隧道：导出产物严禁带令牌/路径。
- runner 的 RUNNING.lock 字段不统一（有的缺 state/hop/心跳，用 status 或 header 行）→ 解析需宽松。

## 6. 事实 / 假设 / 待验证
- 事实：上述路径、表、行数、枚举、端口、3 个 GET 端点。
- 假设：任务数据仅此一库；in_review 等价"等你拍板"；lastEventAt 可作心跳。
- 待验证：未读 GitHub 仓库源码核对全部只读路由与 phase 全枚举；Mac 休眠时 launchd 补跑行为；RUNNING.lock 心跳字段名（样例未见 heartbeat，或靠 mtime）。

## 证据（摘要）
- `ls ~/Library/Application Support` → 有 `Codex Taskboard`；`ls -la` → taskboard.sqlite 6.0MB/-wal 4.1MB/launcher-runtime.json。
- `lsof -iTCP -sTCP:LISTEN -p <taskboard node>` → 127.0.0.1:47823、47824。
- `sqlite3 -readonly .schema` + 逐表 count → 见第 2 节；`select status,count(*) from tasks` → done29/canceled3/in_review2/todo2/backlog1。
- `select phase,count(*) from serial_dispatch_leases` → running1/uncertain3；worker_executions data.phase → released11/terminal1/uncertain3（最近 lastEventAt 2026-10-08 20:43 北京时间）。
- `curl GET <base>/api/tasks|topics|projects` → 200 JSON；`/api/health` → 404 `API route not found`。
- box `/workspace/tasks/*/RUNNING.lock` 为 key=value 文本（task/status/state/hop/wrapper_pid/codex_pid/host/session…）；`EXIT_*.flag` 首行 `Sx PASS` + 逐项 `=PASS 证据路径`。

## S2 BRIEF 开工前必核（Jarvis 11-04 23:11 定）
- 对照 dashi-taskboard v1.1.22 源码 + AI-codex-taskboard patches 核全：本机接口路由列表、tasks.phase 全部取值及含义；未核全前不按本页映射落代码。
- 任务卡头部加 `taskboard: <议题id>`（Jarvis 落笔卡格式与 AGENTS.md）。
- 心跳：不改规则（§6 PID+心跳），codex-dispatch 新开锁必须带心跳；旧锁 S2 先用 mtime 兜底。
- Mac 导出定时任务、cloudflared 入口上 Access：待浩洋飞书拍板，批前不建、不动。
