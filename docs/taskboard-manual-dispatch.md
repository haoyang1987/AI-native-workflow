# 手动拖动立即派发：实现与启用记录

日期：2026-09-04。状态：**本地实现完成，未启用，真实 Codex 端到端验收待完成**。

## 用户意图与范围

用户明确要求补充：在任务面板手动将议题从“等待认领”拖入“处理中”时，立即派发，无需等待五分钟调度或在项目会话中重复说开始。

本轮没有以“派发任务”开头，未新建生产议题。没有执行任何项目业务任务，没有发送真实 Codex 执行指令，没有修改正式 App、生产数据库、调度频率或项目默认绑定。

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

下一步需要用户选择是否切换到用户目录里的本地试用运行，保留正式 App 和原数据作为回退。不能直接把当前 `origin/main` 的全部变更当成用户已授权升级；优先把此补丁应用到与已安装版对应的源码。

启用后再做一次真实任务闭环验证：拖动 → 完整绑定 → 真实 turn 回执 → 对应 Codex 任务收到议题 → 进展回写。通过前不修改主协议的已生效规则，不向项目任务宣布能力已启用，不停用现有 todo 调度。
