# 按钮反馈修复旧切换记录：已被合并上线版替代

**当前结果：** 用户随后明确要求“合入新版直接切换”。2026-09-13 15:12 已上线 `1.1.22+personal-compat.6-prompt.1`，保留评论精简和原排队项，验证通过。完整记录见[合并版上线结果](2026-09-13-worker-feedback-merged-production.md)。临时自动化仍为 PAUSED；下文是旧候选准备和暂停记录，原切换脚本不得再执行。

用户在本轮明确要求“切”，授权将[已验证的 compat.6 按钮反馈修复](2026-09-13-worker-action-feedback.md)更新至正式看板。

随后用户明确要求“自动切换”。已创建当前对话的临时 heartbeat：`看板按钮修复 · 空闲后自动切换`，自动化 ID `automation`，每 5 分钟检查，状态 ACTIVE。等待正常执行释放期间不重复通知；完成验证后停用并报告一次结果。出现需要用户处理的异常时暂停并报告。该自动化不替代原任务调度，也不归档当前对话。

## 当前进度

### 2026-09-13 13:05 检查结果

- 正式运行目录已变为 `/Users/zhaohaoyang/.local/share/ai-codex-taskboard/releases/1.1.22-personal-compat.5-prompt.1`，健康接口也返回 `1.1.22+personal-compat.5-prompt.1`，串行派发与议题记忆正常。
- 执行租约为空、没有未释放 Worker，但 AI-20 仍在队列及 `todo` 中。
- 现行版本不再是准备记录中的原始 compat.5，属于明确的准备依据冲突。本轮没有执行 stop / activate / start，也没有更改服务、任务、队列或数据库。
- 按用户授权的异常处理规则，已将临时自动化 `automation` 暂停，保留原提示词、频率、通知设置及对话绑定。不会继续用基于旧 compat.5 的候选包覆盖当前版本。
- 下一步需要确认将按钮反馈修复整合到当前 `compat.5-prompt.1`，保留新增改动，重新验证并更新切换依据。旧 `preparation.json` 和候选包仅供追溯，不可直接继续执行原切换脚本。

### 以下为 12:36 的准备记录（不是当前版本）

- 当前正式服务仍是 `1.1.22+personal-compat.5`，健康、串行派发和议题记忆均正常。
- 2026-09-13 12:36（Asia/Shanghai）准备检查时，有 1 个执行租约和 1 条排队记录：AI-19 的桌面执行轮仍为 `inProgress`，AI-20 在 `todo` 队列。没有未释放 Worker 执行。
- 没有停止服务，没有激活新配置，没有更改任务、评论、账号、队列或执行状态。
- 两个候选归档 SHA-256、路径/文件类型、官方 App 指纹、完整运行包及维护差异已重新核验。197 个运行文件验证通过，后台与 compat.5 完全一致；只准备四个维护层变化文件。
- 已完成在线 SQLite 备份及完整性检查，原控制配置/运行配置/维护源码也保存在本机私有备份目录。未读取或复制原生登录凭据。

备份：`/Users/zhaohaoyang/.local/state/ai-codex-taskboard/backups/worker-feedback-compat6-2026-09-13T04-36-29-154Z`。

候选运行包：`/Users/zhaohaoyang/.local/share/ai-codex-taskboard/releases/1.1.22-personal-compat.6`。

候选维护源码：`/Users/zhaohaoyang/.local/share/ai-codex-taskboard/prepared/worker-feedback-compat6-20260913`。

## 切换接续

操作及证据：[本次切换目录](../../output/20260913-worker-feedback-production/)。`prepare.mjs` 已完成，`preparation.json` 已记录，不重复准备。`switch.mjs` 已做语法检查，尚未执行任何模式。

1. 重新核对正式版本、完整源文件哈希、活跃执行、队列及旧 Codex 进程；已有批准只涵盖本次 compat.5 → compat.6，不允许中断业务、恢复旧数据库或强制清租约。
2. 所有执行/排队均释放后运行 `switch.mjs stop`。它再次校验空闲、记录业务数据哈希、停止受控 watcher 并保留 Codex，完成停机数据库快照后仅安装本次四个维护文件。若停止未正常回传，先独立检查实际进程与数据库占用；不要直接重试或执行 `finish-stop`。
3. 停机状态确认后运行 `switch.mjs activate`，只原子更新运行目录和已批准清单哈希，再运行 `switch.mjs start`。不手工复制/覆盖任务数据库。
4. 验证新版健康、单实例、原六类业务数据一致、正式网页加载新提示。不点击真实任务的续跑按钮，不发起真实模型测试。

若当前配置、进程或维护源码已由其他任务改变，应重新评估变更并更新准备依据，不绕过检查。回退保留新增业务数据：恢复本机私有备份中的原启动配置及四个维护层变化，使用保留的 compat.5 运行包；不恢复旧数据库覆盖新任务。
