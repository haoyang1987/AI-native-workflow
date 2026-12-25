# 手动拖动立即派发：实现与启用记录

本页保留 2026-09-04 的历史实现记录。2026-09-05 已由 [项目串行队列](taskboard-serial-queue.md) 替代直接派发；下文的直发入口、当前版本和恢复旧调度描述不再作为现行操作指引。

## 用户意图与范围

用户明确要求补充：在任务面板手动将议题从“等待认领”拖入“处理中”时，立即派发，无需等待五分钟调度或在项目会话中重复说开始。

实现和切换消息没有以“派发任务”开头，未新建生产议题。没有执行任何项目业务任务，没有发送真实 Codex 执行指令，没有修改正式 App、业务记录、调度频率或项目默认绑定。

## 实现

- 入口：`web/src/App.tsx` 的 `finishTaskDrop → moveTask`，只在 `useDropPosition && todo → in_progress` 调用 `moveAndDispatchTask`。详情页改状态、CLI 更新、同列排序和其他状态变更不触发。
- 协调：`web/src/manualTaskDispatch.ts` 读取最新议题、全部评论与附件。优先使用议题完整五字段绑定；没有绑定时读取所属项目 README 的默认绑定。不替换旧的残缺绑定，不创建新任务。
- 认领：使用读取版本做比较更新，成功保存 `in_progress` 和完整绑定后才发送。版本冲突停止，不重读版本抢占。
- 执行：`inject/codex-taskboard.user.js` 在现有已校验来源、capability 与 challenge 的面板消息入口接收请求，通过现有 App Server 桥接协议读取绑定任务、核对工作区及忙碌状态，恢复既有任务并发起新 turn。不覆盖模型、审批策略或沙箱设置。
- 回执：取得 `turnId` 才写成功评论。明确失败按自己持有的版本退回 `todo`；发送结果不确定则尝试转为 `blocked`，要求人工核对后再重试。若状态已变化，不覆盖新版本。
- 权限：拖动只授权议题明确范围，生成、上传、投放、发布、付费、删除及账户变更仍需人工确认。由执行任务维护进展和结果，用户验收前不进入 `done`。

## 已验证与未验证

已验证：

1. `node --check inject/codex-taskboard.user.js`、`npm run typecheck`、`npm run build:web` 成功。构建存在项目已有的 CSS 伪元素和 chunk 大小警告。
2. 隔离真实 Taskboard API + 模拟 Codex 桥：项目 README 默认绑定解析、版本认领、仅一次 `turn/start`、成功回执评论均通过。
3. 同一隔离环境中的忙碌目标：不发送第二次 turn，状态退回 `todo`，写出原因。
4. 内置浏览器打开隔离网页、真实拖动等待认领卡片到处理中：新入口触发；因没有 Codex 面板宿主，显示明确提示，卡片仍在等待认领。
5. 在原 `1.1.20` 源码目录执行 `git apply --check` 成功，只检查补丁兼容性，没有实际改动该目录。

未验证：正式 Codex 宿主中的真实 `thread/resume → turn/start`、真实任务结果回写。模拟回执不是启动成功证据；没有执行广泛回归、打包、签名、发布或 Pro 复核。

## 代码与可移交补丁

- 来源仓库：`https://github.com/chuspeeism/dashi-taskboard.git`。
- 起点：`8eff36f54a9dc5728da085d7a0aca690a7fcf91d`（读取时的 `origin/main`）。
- 本地分支：`codex/manual-immediate-dispatch`。
- 本地提交：功能 `1f7a37709e200f30b14f4893927e03deea763289`，超时修复 `2a9997d172c17f227b94a277618073ced948ae02`。
- 源码工作区：`/Users/zhaohaoyang/.local/share/taskboard-manual-dispatch`。
- 个人仓库内补丁：`integrations/taskboard/manual-immediate-dispatch.patch`。
- 未向原作者仓库或个人 GitHub 推送，也未创建 PR。

## 启用门槛与回退

已安装的是 `/Applications/Codex Taskboard.app` 正式版，其网页与注入代码来自签名 App 的资源目录；改动源码工作区不会改变正式 App。源项目规则禁止覆盖 `/Applications` 中的 App，验证也不应接管现有共享进程。

用户已回复“允许切换”。试用源码基于与正式版对应的 `5b43434d7ab7430dcc15751e832239c0d307c134`，只移植立即派发补丁，没有升级到上游新版本。试用分支为 `codex/manual-dispatch-trial-1.1.20`，提交为 `e18deb0977d8cc86a616191075e3bd731b201880`，目录为 `/Users/zhaohaoyang/.local/share/taskboard-trial-1.1.20`。

切换由个人仓库内 `integrations/taskboard/trial-runtime.mjs` 管理：

- `start` 先通过已安装 App 的准确 `taskctl` 核对项目快照，再备份 SQLite 并验证完整性，停止精确识别的旧面板进程，启动用户目录中的源码服务。
- `restart` 只接受一个精确识别的已有试用服务，重新备份并安全重载该服务；不会创建第二个服务或重启 Codex。当前试用标识为 `1.1.20+manual-dispatch-metadata-fix`。
- 上游 watcher 的普通退出会连带关闭其管理的 Codex，因此切换时暂停面板 watcher、正常关闭数据库服务，再终止精确识别的面板 watcher 和启动器；不向 Codex 进程发送退出信号。
- 新服务继续使用 `/Users/zhaohaoyang/Library/Application Support/Codex Taskboard`，由启动器正常重新发布运行描述符；现有 packaged `taskctl` 自动跟随。不复制登录文件、浏览器配置或密钥，不记录带身份信息的面板 URL。
- 启动输出被丢弃，切换脚本只记录白名单状态。未修改开机自启动设置；重新打开正式 App 会恢复正式运行。不要同时运行两个启动器。
- 源码依赖暂复用原试用源码的 `node_modules` 链接；删除原源码依赖会使试用运行失效。

2026-09-04 切换验证：健康检查返回 `1.1.20+manual-dispatch-trial`，试用 watcher PID `42887`，原 Codex PID `19127` 保持不变；7 个项目的 ID、工作区与各项目议题数量摘要前后一致，CLI 仍准确识别 `ai-workbench`。正式 App 的 `codesign --verify --deep --strict` 通过。重复运行 `start` 正确返回“已在运行”，没有启动第二个服务。

数据库备份：`/Users/zhaohaoyang/.local/state/taskboard-trial/backups/2026-09-04T07-18-32-425Z/taskboard.sqlite`，权限 `0600`，`PRAGMA integrity_check` 返回 `ok`。原数据库和附件保留在原位置，备份不进入 Git。

本次发现并修复两个切换脚本问题：SQLite 多条点命令的参数格式导致首次未创建备份（没有停止任何进程）；旧服务的正常退出超过最初四秒等待窗口，恢复 supervisor 后服务自动恢复。已改用单独的 `-cmd` 超时参数，并将正常退出等待上限调整至十五秒，之后切换成功。

本机入口：

- 启动试用：`integrations/taskboard/启动试用版.command`。
- 回到正式版：`integrations/taskboard/恢复正式版.command`。只停止本试用服务并打开保留的正式 App，继续使用最新数据库，不自动恢复旧备份，避免丢失试用期间新增工作。该回退入口已静态核对，但本次没有再执行一次往返切换。

待验收：用户在 Codex 左侧任务面板拖动一条需要执行的 `todo` 到 `in_progress`，然后核对完整绑定、真实 turn 回执、对应 Codex 任务收到议题及进展回写。当前 Computer Use 工具明确不允许操作 Codex 主窗口，因此没有绕过限制用其他手段代替真实拖动。通过前不将此能力标为端到端已验证，不停用现有 todo 调度，也不把模拟回执作为验收证据。

## 2026-09-04 手动派发超时诊断

已验证事实：AI-13 的失败评论记录 `Codex request timed out`，约 30 秒后退回等待认领，没有成功 turn 回执。随后人工再次变更为 `in_progress`；诊断和安装修复后仍为 version 8，未改状态、绑定或评论，未重发业务指令。K1 当时有另一轮执行，当前查询为 idle；卡片位置不能证明 AI-13 已开始。

确认的代码缺陷：直接监听 `mcp-response` 的桥接未处理 Codex 的大响应分块协议。旧代码请求 `thread/read includeTurns:true`，且 `thread/resume` 默认返回历史；读取长历史时可能只收到 `codex-host-chunked-message-v1` 包并超时。证据来自本机安装的 Codex 静态 preload/主进程代码与本机 CLI 生成的参数 schema，没有读取用户完整历史、配置或凭据。

归因边界：分块传输是可复现的缺陷，也是这次真实失败的高概率原因；没有捕获本次真实 RPC 回执，因此不能排除同通道不可达等其他原因。目标忙碌本应返回明确提示，不应表现为超时。

修复：只读取派发所需元数据，`thread/read includeTurns:false` 与 `thread/resume excludeTurns:true`；保留工作区校验、忙碌保护、完整绑定和不确定回执保护。超时错误追加具体 RPC 阶段，便于区分未发送与回执未知。没有延长派发超时，也没有默认重试 `turn/start`。

验证：`node --test test/manual-dispatch-transport.test.mjs` 在旧代码下复现 3 个失败，修改后 6/6 通过；覆盖长历史读取、长历史恢复、忙碌目标、不可达主机、启动回执丢失及工作区不匹配。注入与宿主相关既有测试 43/43 通过，语法检查、类型检查、网页构建和补丁兼容检查通过。测试使用合成分块协议数据，不等于真实宿主端到端验收。

安装：试用分支已移植修复为 `8e3cf6e`。首次重载因旧服务正常退出超过 15 秒而被保护逻辑中止，原 supervisor 自动恢复了服务；改为最多等待 45 秒后重载成功，不强杀数据库服务。当前 watcher PID `53578`，Codex PID `19127` 保持不变；7 个项目快照一致。新备份为 `/Users/zhaohaoyang/.local/state/taskboard-trial/backups/2026-09-04T08-38-19-333Z/taskboard.sqlite`，未提交 Git。重载工具的服务失败输出亦改为隐藏端点详情。

下一步只需一次受控真实拖动验证：在 K1 空闲、议题没有新执行或新评论时，把待执行议题从 `todo` 拖到 `in_progress`，以真实 turn 回执和项目任务收到指令为准；若失败，读取新增错误阶段，不盲目循环重试。
