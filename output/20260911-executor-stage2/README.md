# 阶段二候选交接（已验收，未启用生产）

后续状态：用户已于 2026-09-11 明确授权并完成生产切换；见 [生产切换记录](../../docs/rollouts/2026-09-11-executor-production-activation.md)。下文“未切生产”是阶段二交付时点的历史状态。

2026-09-11。用户批准当前账号完成本次搭建后，阶段二候选已通过 55 项 Node、4 项 Python、离线构建/验包和实际浏览器检查。第二账号新会话只读测试成功，未重新登录。日常生产看板还没有切换；完整真实业务回执在阶段三验证。

## 最新交付：优先使用这组文件

| 文件 | 用途 | SHA-256 |
| --- | --- | --- |
| `candidate-source-final.tar.gz` | 包含二层补丁、锁、构建/校验、UI 演示及最终测试记录的软件源码 | `c8b6361f10aea1a6b65b0aa7c7ffffafb8bb3a74491d4bd2dcf41bb7c9a9aad4` |
| `upstream-source-final.tar.gz` | 固定上游基线上的完整已修改源码，不含依赖与构建目录 | `648fcf48fa3f2caba23b6f28bd734631258712424e76f1412f15f6b43d9f94ab` |
| `runtime-final.tar.gz` | 已构建 `1.1.22+personal-compat.2` 运行包；worker 默认禁用 | `0a703a850029e336333ef2ae00d8432196183e22062f0bb2c15b11efbd540d58` |

`candidate-source-final` 内 `validation/final3-node.tap`、`final3-python.tap` 与 `final3-build.log` 为实际证据；55 项中包含 17 组 worker API 测试，不重复计算其内部断言。网络 npm ci / GitHub CI 本轮未运行；使用显式本地依赖目录完成离线重建。

另外保存 `ui-verification.md`、`current-account-routing.json`，以及 `attempts/2026-09-11T04-18-28-438Z-candidate-readonly/result.json`。只读真实测试走候选 App Server，仅回复 READY，没有工具请求，两账号身份未变。它不替代真实议题的记忆/产物回执验收。

当前可检查源码目录：`/private/tmp/taskboard-worker-stage2-JTqYQo/candidate` 和同级 `upstream`；最终构建：`/private/tmp/taskboard-stage2-runtime-final3-JTqYQo`。目录若不再存在，可用原 `source-baseline.bundle` 恢复软件 Git 基线，再覆盖本次最终源码包；禁止用旧 draft 覆盖最终源码。保留原 Git 历史，本轮没有提交或推送。

下一步：用户批准阶段三后，再核对目标项目空闲和配置，备份、启用候选，用一个新议题验证 20X 实际执行及独立结果回板。不重放旧议题，不自动切换账号或回退当前账号，不新增 Codex 定时提醒。

## 历史材料（保留追溯，不代表当前未完成）

## 文件与用途

- `candidate-source-draft.tar.gz`：独立软件候选仓库文件（不含 `.git`）。保留原有软件基线和首版草稿。
- `upstream-source-draft.tar.gz`：包含实际新增 worker 源码的完整临时上游工作副本（不含 `.git` / `node_modules`）。首版生成的补丁遗漏未跟踪文件，不能只依赖候选补丁恢复；此包保留这些源码。
- `source-baseline.bundle`：原有软件基线 Git 历史，候选分支仍基于 `5b492be97af72465d43ce1318456bbb5ef57e2df`；本轮未提交或推送。
- `stage2-task.md`：首轮任务包；`stage2-review-fixes.md`：根任务审阅后明确的未完成项和修正任务包。它们记录本轮上下文，不是全局规则。
- `protocol-result.json`：本机第二账号空线程协议核验通过，无模型执行。
- `worker-review-result.json` / `worker-review-retry-result.json`：两次失败执行的脱敏记录。用量工具未返回，记 `unknown`；未转用当前账号或 API。
- `candidate-source-sanitized-retry-draft.tar.gz` / `upstream-source-sanitized-retry-draft.tar.gz`：容量失败阶段的历史恢复源码，已由最终源码包取代，不可用于覆盖当前候选。
- `worker-readonly-sanitized-result.json` / `worker-review-sanitized-result.json`：本次只读成功及修正中断的脱敏证据。后者保留供应方明确容量不足报错；两个 worker 模块仅语法检查通过，完整测试仍待完成。
- `stage2-terra-continuation.md`：用户批准 Terra 实现后新增的任务包，软件要求不变，增加只读状态跟踪。用户后来取消 Codex 定时提醒；包内相关 root 计划已被阶段二记录中的最新选择替代。
- `attempts/2026-09-11T03-49-53-526Z-terra/`：Terra 也容量不足的 status.json / result.json。前后账号身份一致，6 次读取、无文件修改事件；开发状态采集成功变为 failed。完整看板状态 API/UI 仍待完成。

## 先前恢复说明（已被最新交付取代）

先读[阶段二记录](../../docs/rollouts/2026-09-11-executor-stage2.md)，重查第二账号身份、额度和可用性。在本次原临时目录仍存在时可直接接续：`/private/tmp/taskboard-worker-stage2-JTqYQo/`。若不存在，先以 bundle 恢复基线，解开两份最新 `sanitized-retry-draft` 源码包到新的隔离目录，再核对所有权和本机路径，不能把旧执行引用当作新租约。现有驱动拒绝重复写入已存在的结果文件；再次执行需新的明确授权和独立尝试记录，不能删除旧记录绕过。

继续实施 `stage2-review-fixes.md` 所列具体缺口：协议、人工确认 UI、构建与校验、真实 API 回归、完整记忆回执、异常恢复及冻结模型策略。首版仅通过一个环境白名单测试，不能声称八组必要回归已通过。完成阶段二候选验收前，不安装、不启用真实项目、不重跑历史议题。

当前账号只接回范围核对、审阅与保存结果。若要由当前账号代替第二账号完成剩余开发，需要用户明确同意这次例外；不要从工具失败推断该授权。
