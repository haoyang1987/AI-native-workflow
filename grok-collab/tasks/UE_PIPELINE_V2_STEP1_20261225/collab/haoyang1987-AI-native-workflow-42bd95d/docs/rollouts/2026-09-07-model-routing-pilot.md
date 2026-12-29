# 分层模型试用安装记录 · 2026-09-07

用户已批准试用。范围为本机 `ai-workbench / k1 / k2 / neo` 的后续合法议题派发；没有新建、重排或启动业务议题，没有切换正在执行的模型，没有修改账户、凭据、MCP 或全局模型配置。

## 生效版本与下发

- 策略：[astra-terra-luna-v1](../model-routing-pilot-v1.md)。SHA-256：`5c52fec0e28e2c72cd25d7a8c4b4033440b26e5b8151b23af47fcd68785d5969`。
- 开关：[model-routing-pilot.json](../../integrations/taskboard/model-routing-pilot.json)；`enabled=true`。
- 安装源码：`/Users/zhaohaoyang/.local/share/taskboard-trial-1.1.20`。
- 完整增量补丁：[model-routing-pilot.patch](../../integrations/taskboard/model-routing-pilot.patch)，已含 server helper；在已安装 memory-worktree-routing 版本之上应用。运行入口仍为 [trial-runtime.mjs](../../integrations/taskboard/trial-runtime.mjs)。仓库中的同名 `.mjs` 是可审查源，完整补丁携带相同内容，后续修改须同步。
- 派发在当前宿主的可选择模型目录确认 Astra 后，才占用租约并 `turn/start`；模型不可用或策略哈希不符会留在 `todo` 并显示原因。其他项目不走模型预检、不覆盖模型。
- 策略文本及哈希随派发冻结，目标项目保存到该议题的运行目录；不将 main 其他未提交改动合入项目工作区。

## 已验证

1. 本机 Codex 导出的 `v2/TurnStartParams` 正式支持 `model`，作用于本轮与后续轮次；因此只在下一次合法启动请求中设置，不在 busy 任务上切换。
2. 本机 App Server `model/list` 的 `includeHidden=false` 返回 `gpt-6-astra`、`gpt-5.6-terra`、`gpt-5.6-luna`，三者均 `hidden=false`。查询没有新建任务、生成内容或打印其他配置。
3. 21 项隔离回归通过：7 项模型路由 + 11 项串行派发 + 1 项 API/CLI 入队 + 2 项议题记忆。真实 API/CLI 使用临时数据库，native dispatch 为合成回执；不冒充真实业务端到端。
4. 独立复查后补充完整 helper 与隐藏模型拒绝断言，受影响的 7 项模型检查再次通过。完整补丁反向 `--check` 通过，证明与当前安装一致。
5. Taskboard 类型检查与前端构建通过；保留原有 CSS 兼容性和大包警告，本次未扩展处理。
6. 服务重载成功：`1.1.20+model-routing-pilot`，watcher PID `30127`；`codexRestarted=false`，7 个项目 ID/工作区/议题数量快照一致。第一次旧服务退出超时后保护恢复，确认服务可用，再正常重载成功，未强杀数据库服务。
7. 成功重载前数据库备份：`/Users/zhaohaoyang/.local/state/taskboard-trial/backups/2026-09-07T09-28-09-874Z/taskboard.sqlite`，由启动脚本完成完整性检查及 0600 权限设置；备份不入 Git。

## 本轮真实子 Agent 调用记录

任务标识：`shared-model-pilot-install`，需求版本 `1`。主 Agent 保留原有设置；当前用户默认为 Astra。没有可用的逐角色 token/费用统计，填写 `unknown`，不推算节省比例。

| 子任务 | 请求模型 / effort | 工具返回 Agent 引用 | 结果与主 Agent 复核 |
|---|---|---|---|
| 派发集成检查及后续独立复查 | `gpt-5.6-terra / medium` | `/root/inspect_model_dispatch` | 完成；首次指出模型参数需实证，后续找到补丁缺失 helper 与隐藏模型门禁问题，已修正并验证 |
| 配置字段、角色映射与 SHA-256 提取 | `gpt-5.6-luna / low` | `/root/check_pilot_manifest` | 完成；字段与哈希一致，正确指出该策略不提供额外业务生成/投放授权 |

两者均使用 `fork_turns=none`、显式只读任务包，没有创建下级 Agent 或更新看板。请求已接受并取得独立返回；工具未额外提供响应级实际模型遥测与精确执行起止时间，相关观测字段为 `unknown`。这证明委派通路可运行，不证明节省费用、提升素材质量或改善投放结果。

## 后续验证与回退

当前没有等待认领的议题；下一条符合范围的新派发才验证 Taskboard → Astra → 子 Agent → 议题档案 → 独立交付的真实业务闭环。前三条完成议题用于初次复盘，最多观察五条；业务有效性与用户采纳尚待验证。

停用只需将配置 `enabled=false`，后续派发自动停用试用；原队列、档案和正在执行的固定版本保留。已切换为 Astra 的项目任务不会自动恢复旧模型。未推送远端 GitHub，未更新原生 Codex memory。
