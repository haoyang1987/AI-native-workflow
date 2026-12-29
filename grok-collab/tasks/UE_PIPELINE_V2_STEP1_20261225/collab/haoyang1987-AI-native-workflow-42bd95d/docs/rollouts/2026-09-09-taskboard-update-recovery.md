# Taskboard 更新后双实例恢复：AI-14

时间：2026-09-09，Asia/Shanghai。范围：本机运行入口恢复与 AI-14 重新入队，不执行 K1 业务内容。

## 现象与证据

- 用户报告拖入处理中后仍显示暂停处理，并说明今天更新了 Taskboard；随后明确同意修复及恢复 AI-14。
- AI-14（abb6214b-6af5-471a-8c35-f4b9a6eb1d8b）为 in_progress / version 32，但绑定会话空闲；无本轮队列项或执行租约，最新用户评论尚未进入议题记忆来源。
- 同时存在正式版 1.1.22 服务（PID 21121，恢复期间 supervisor 重建为 65775）与个人试用服务（PID 30128）。两者打开同一 taskboard.sqlite。
- 两个已确认监听端口的健康接口分别返回：1.1.22 不带 serialDispatch / issueMemory，1.1.20+model-routing-pilot 两项均开启。仅记录版本和能力开关，未保存认证证明或配置凭据。
- 卡片“暂停处理”由业务状态 in_progress 且没有实际运行会话产生。试用版队列触发器是连接级 TEMP trigger；正式版写入共享数据库并不会触发另一连接的入队逻辑。这解释了仅改变业务状态而没有派发回执的现象。

## 本次恢复

- 在 integrations/taskboard/trial-runtime.mjs 增加显式 recover 模式：要求唯一正式 watcher 与唯一试用 watcher，备份并校验数据库后正常关闭两个服务，再仅把试用服务连接到现有 Codex；不修改签名 App。
- 将退出等待改为真实 45 秒截止时间，避免逐次进程检查开销令原循环显著超时。
- 第一次正式服务正常退出超时，恢复保护重新启用原 supervisor；未强杀数据库。核验新的正式服务和 AI-14 状态未变后重试成功。
- 最终备份：/Users/zhaohaoyang/.local/state/taskboard-trial/backups/2026-09-09T09-12-56-442Z/taskboard.sqlite。保留在仓库外，不复制至 Git。
- 新试用 watcher / server 为 65986 / 65987。原 Codex PID 21125 保持，未重启；7 个项目的 ID、路径及议题数量摘要一致。正式 1.1.22 App 仍保留安装，本次不是把定制补丁迁移到新版。

## AI-14 实际恢复证据

- 保留完整绑定：threadId 01a07190-9f99-7d53-87b0-65b20da49559，project b5a7b0d4-b0ce-442c-86f6-434915f0f401，local / local，工作区 /Users/zhaohaoyang/.codex/worktrees/de7d/AI 工作台。
- 管理恢复评论：9d04581f-54d8-4e94-bc0f-de707bd449fd。
- 用 taskctl、最新 version 32、原完整绑定移至 todo（version 33），由原串行调度启动；未直接给会话发送新任务。
- 真实派发回执：ad4f1529-f00a-43bd-a16a-f504d704b6c6；turnId 01a08573-173f-7063-9977-09c0eb6cda29。原 K1 专用会话返回 active，执行轮 inProgress、error=null。
- 冻结策略仍为 astra-terra-luna-v1，派发请求模型 gpt-6-astra；不把请求模型或回执冒充子 Agent 已执行或业务已完成。
- 本轮依据用户评论 37509314-f30e-4fea-9879-28bec779bfb5 v1：13 个词已在飞书修改，先核对后继续。原历史结果和外部操作边界不变。

## 验证与剩余边界

- 恢复脚本通过 node --check 与 git diff --check；实际双实例恢复路径、单实例健康状态、原 Codex 保留、项目摘要与 AI-14 真实启动已核验。
- 业务产出仍由 K1 专用会话完成；本记录不证明飞书核对、回归报告或人工验收完成。
- 当前生效的仍是 1.1.20 个人定制运行版。新版 App 未来再次启动/更新时可能重新占用入口；本次未修改自动更新配置、未安装常驻恢复进程，也未完成 1.1.22 的补丁迁移。升级兼容需作为后续明确范围处理。
- 无数据库回滚、凭据操作、原生记忆修改或 GitHub 推送。
