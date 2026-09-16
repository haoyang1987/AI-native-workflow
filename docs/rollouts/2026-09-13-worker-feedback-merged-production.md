# 按钮反馈修复已合入新版并上线

2026-09-13 15:12（Asia/Shanghai），正式看板已从 `1.1.22+personal-compat.5-prompt.1` 切换到 `1.1.22+personal-compat.6-prompt.1`。本轮授权为用户明确要求“合入新版直接切换”。

## 结果

- 保留 AI-19 已上线的评论发送副本精简，合入“授权继续”错误提示、“只读核对”成功反馈及待审核使用说明。没有更改后台执行、账号、回执或队列规则。
- 无冲突应用当前完整补丁链，再追加已验证的 `worker-action-feedback.patch`。后台运行文件与原 `compat.5-prompt.1` 的哈希全部一致。
- 切换前无执行租约、无活跃 Worker，AI-20 仅排队。复用当前已验证的保留 FIFO 切换流程，不取消排队、不另行派发、不要求排队项清空。原项目、任务、评论、附件、项目说明及其附件、FIFO 队列、账号执行选择共八类数据切换前后指纹一致。
- 健康版本匹配，串行调度与议题记忆启用；数据库写进程仅一个。Codex 原进程保留。旧服务正常退出，本轮没有执行 `finish-stop` 或强制结束进程。
- 临时自动检查 `automation` 已核对仍为 PAUSED，不会再尝试旧 compat.6 切换。没有恢复旧数据库、修改业务任务状态、推送 GitHub或触发真实任务测试。

## 验证与边界

- TypeScript 与正式前端构建通过。
- 2 项按钮反馈组件测试通过：拒绝原因持续显示、成功替换旧提示、只读核对状态不变时仍有明确反馈。
- 10 项包校验、4 项评论精简与双执行入口检查通过，合计 16 项针对性检查。
- 基于固定官方源码和完整补丁锁干净构建，198 个运行文件完整性核验通过；只变更网页构建文件及补丁锁，评论精简后台模块完整保留。
- 已安装网页 bundle 确含本次两类新提示。交互效果沿用本次修复此前的隔离真实网页验证；正式页面点击验收未完成。浏览器打开正式环回入口被客户端阻止，原生 Codex 控制也被工具限制拒绝。普通根 URL 的只读请求返回 404；服务代码要求实例路由前缀，未读取或重建带凭据入口，不将该请求冒充正式页面验收。用户刷新正式看板后可确认按钮交互效果。

## 证据与恢复

操作与机器记录：[合并版切换目录](../../output/20260913-worker-feedback-merged-production/)。`preparation.json`、`stop-request.json`、`stopped.json`、`production.json` 记录准备、停机前后数据指纹和上线验收。

- 运行目录：`/Users/zhaohaoyang/.local/share/ai-codex-taskboard/releases/1.1.22-personal-compat.6-prompt.1`
- 私有备份：`/Users/zhaohaoyang/.local/state/ai-codex-taskboard/backups/worker-feedback-merged-2026-09-13T07-11-44-969Z`
- 运行清单 SHA-256：`d412f439a76349bba611e1d4577c1049d10663e927ac9e6e1530c3ae05513823`
- 运行包 SHA-256：`8427243ffe70b36705ffada63ccd5441a4c2edbb1d4869eefc5e18530b778164`
- 维护源码归档 SHA-256：`c881ab1ccdad6729ef115c94c44125a43806e809b89a98d6ccce475132ebe74f`
- 隔离源码：`/private/tmp/taskboard-feedback-merged-20260913-jaBdn5/code`，分支 `codex/merge-worker-feedback`；维护层及完整运行包在同父目录。原工作区和他人改动未覆盖。

只安装准备记录中六个变化的维护文件，每个文件均校验旧、新哈希。原生账号凭据未读取或复制，备份保持本机私有。

需要回退时先核对当前授权、版本、源码和实际执行占用；保留升级后业务数据，按本次备份定点恢复六个维护文件及原启动配置，使用保留的 `compat.5-prompt.1`，不要退回会丢失评论精简的原 compat.5，也不要用旧数据库覆盖新任务。先前 `output/20260913-worker-feedback-production/` 的未合并候选与切换步骤仅供历史追溯，不再执行。

本轮按 manage-taskboard 保留现有任务及绑定，未将软件维护转成业务议题；按 writing-for-agents 更新上线与历史边界，没有修改共享任务规则。
