# 手动拖动立即派发：实现与启用记录

日期：2026-09-04。状态：**用户已允许切换，本机试用服务已启用；真实 Codex 端到端验收待完成**。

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
- 本地提交：`1f7a37709e200f30b14f4893927e03deea763289`。
- 源码工作区：`/Users/zhaohaoyang/.local/share/taskboard-manual-dispatch`。
- 个人仓库内补丁：`integrations/taskboard/manual-immediate-dispatch.patch`。
- 未向原作者仓库或个人 GitHub 推送，也未创建 PR。

## 启用门槛与回退

已安装的是 `/Applications/Codex Taskboard.app` 正式版，其网页与注入代码来自签名 App 的资源目录；改动源码工作区不会改变正式 App。源项目规则禁止覆盖 `/Applications` 中的 App，验证也不应接管现有共享进程。

用户已回复“允许切换”。试用源码基于与正式版对应的 `5b43434d7ab7430dcc15751e832239c0d307c134`，只移植立即派发补丁，没有升级到上游新版本。试用分支为 `codex/manual-dispatch-trial-1.1.20`，提交为 `e18deb0977d8cc86a616191075e3bd731b201880`，目录为 `/Users/zhaohaoyang/.local/share/taskboard-trial-1.1.20`。

切换由个人仓库内 `integrations/taskboard/trial-runtime.mjs` 管理：

- `start` 先通过已安装 App 的准确 `taskctl` 核对项目快照，再备份 SQLite 并验证完整性，停止精确识别的旧面板进程，启动用户目录中的源码服务。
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
