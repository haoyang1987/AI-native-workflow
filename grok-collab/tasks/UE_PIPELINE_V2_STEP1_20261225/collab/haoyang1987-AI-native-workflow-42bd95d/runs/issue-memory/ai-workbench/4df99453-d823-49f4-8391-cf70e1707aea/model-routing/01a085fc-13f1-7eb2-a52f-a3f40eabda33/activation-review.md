# AI-16 启停安全静态复核

范围：`ca8fd879..38f8469` 的 launcher、compat patch，与已重建候选 injector；未启动/停止应用，既有 39 项测试未重跑。

## 已验证事实

- `runtime.mjs:137-165` 先验健康、端口和 SQLite 打开状态，失败不启动第二服务；`flock_supervisor.py:34-99` 对现有、本人所有的普通锁取非阻塞 flock。`start` 的重复健康实例直接返回（138-142），`stop` 仅按 `process.json` 和 watcher 身份 SIGTERM（124-133）。
- patch 的 injector 清理（`scripts/codex-injector.mjs:3178-3213`）在 `PRESERVE_CODEX_ON_STOP=1` 时不结束 Codex；入口设置该变量（`runtime.mjs:32-48`）。这是对旧恢复脚本 `trial-runtime.mjs:64-77`「先停 server 再杀 watcher」风险的改进。
- 首次迁移本身未由候选入口实现：`start` 发现旧服务/端口/数据库即拒绝（137-145）；文档仅要求维护流程另行备份、保存 PID/turn、停确切旧服务（`upgrade-and-activation.md:19-27`）。候选没有对应的受控迁移脚本或迁移后 PID/active-turn/绑定核验。
- `start` 固定传 `--launch --watch --attach-existing`（`runtime.mjs:146`）。`--attach-existing` 只是注入重协调（injector 2614-2661），不是「不得启动 Codex」：无 Codex 时仍走 `startManagedCodex` 并启动受管 Codex（3028-3100）。所以冷启动理论上可工作，但文档的「附着已有用户 Codex」表述不完整。

## 判断与最低修正

**阻断首次安全迁移。** 当前 AI-16 活动 turn 下不能只执行日常 `start`；它会拒绝，外部人工停旧服务又缺少同一受控工具的快照/恢复门禁。最低修正：将旧服务的精确身份核验、SQLite 备份完整性、当前 Codex PID 与 active turn/绑定只读快照、受控停旧服务、启动后单服务及快照不变校验，做成一次性迁移命令；任一步不符即不继续，不重发 turn。

**非阻断但须明确产品语义。** 若日常图标应「Codex 未开则打开」，保留 `--launch` 并在文档写明会启动新 Codex、停止不关闭它；若必须仅附着，入口应先检测无 Codex 后拒绝且不先启动服务。两者不能以 `--attach-existing` 区分。

## 未知

真实图标重复点击、锁与官方启动器竞争、首次迁移期间 active turn 保留、以及冷启动后的 UI/绑定尚未实机验收；本静态复核不证明部署安全。

## 新增迁移器复核（revision 5）

新增实现确实把 flock 从 `run` 覆盖至候选 watcher 退出（`migrate-legacy.mjs:79-86,128`），暂停旧 watcher 后只 SIGTERM 其精确 server，再 SIGKILL 已暂停 watcher（102-108）；不会执行旧 injector 的 Codex 关闭清理。重复日常 `start` 只对同一已验证 watcher 发上游 SIGUSR2（`runtime.mjs:137-145`），不另起 writer。

**阻断：迁移后的 lease 未被核验。** `after=issueAndProjects()` 仅返回 issue/version/project hash（45-51,119），`intact` 也只检查 state 的旧 `leaseTurnId`（121-125）；没有复查 SQLite 的 `serial_dispatch_leases.phase/turn_id`。因此新服务若在启动时改写/丢失旧 running lease，仍可能报告 `verified`，随后造成重复派发或丢失原队列占用。最低修正：候选健康后只读重查该 lease，要求仍为 `running` 且 turn_id 仍为 `01a085fc-...`；它不得与当前原生 active turn `01a086da-...` 混写或替换。

**阻断：候选 Node 身份依赖调用者。** 新 watcher 用 `process.execPath` 启动（79,108），但后验 server 与日常 stop 都限定 `appRoot/Contents/MacOS/node`（123；`runtime.mjs:89-95`）。若图标/维护命令由系统 Node 运行，候选虽可能写库，却永远无法被认作唯一 server/watcher，迁移报 `needs-inspection` 且后续 stop/start 失控。最低修正：迁移器及候选 watcher 明确使用已指纹核验的 app Node，或全链路以同一受验证解释器身份匹配。

**高风险恢复缺口：** 旧 server 已停后，105-108 的异常（残留 writer、SIGKILL/等待、Codex 身份变化或 spawn 失败）没有恢复旧 watcher；SIGTERM 转发也在 110 之后才注册。不会直接删库或关闭 Codex，但可留下无服务/冻结旧 watcher。最低修正：从 SIGSTOP 起建立 finally/recovery；候选健康前任一异常均 SIGCONT 旧 watcher（若 server 已退出则明确恢复其监督路径），并把信号处理提前。

## 修正复核结论

原两项阻断的设计修正已落实：`leaseSnapshot` 在迁移前验证 phase/turn/binding（54-68），候选健康后以完整快照比对（134-138）；迁移器与候选均显式使用已核验 App Node（81,88,121）。旧 server 停止后的剩余 writer/Codex 身份检查现位于 SIGCONT 恢复分支（111-118）。因此原报告的 lease 漏验、解释器身份不一致和该段恢复缺口均解除；当前 native active turn `01a086da-...` 未被当作或写入旧 lease `01a085fc-...`。

### 更正

上一条关于 `stage` 未声明的判断不成立。当前候选 `acc7289` 的 `migrate-legacy.mjs:14-16` 已有 `MigrationError` 与 `let stage = 'arguments';`；主 Agent 的现场只读 `check` 已返回 `ready=true`。撤回该阻断。上节关于完整 lease 后验、App Node 统一及停旧 server 阶段恢复的有效结论保持不变；本次未操作真实服务。

## 生命周期差异复核（29d02f31）

已核对候选与安装副本的迁移器、supervisor 一致。静态上没有证据表明 shell 退出会主动杀新 watcher：`launch` 的 Python 是 detached（`migrate-legacy.mjs:93-96`）；Python 等待其 migration child（`flock_supervisor.py:102-108`）；migration 又等待候选 injector child 的 `exit`（`migrate-legacy.mjs:128-148`）。因此观察到 supervisor/migration/watcher 同时消失，直接链路是 **watcher 已退出 → migration 的 `await exited` 返回 → Python 退出并释放锁**，而非该三层各自独立退出。

但退出的实际原因仍是**未知**：候选 watcher 的 `stdio:'ignore'`（128）丢弃 stderr，且 `await exited` 未读取 `[exitCode, signal]`、未更新 `migration-result.json`。前台同环境 30 秒存活及 120 秒 detached probe 排除了「普遍 detached/shell 清理」这一类解释，却不能区分 watcher 的晚发运行错误、外部信号或迁移上下文特有事件。

最小改动：对 watcher `exit` 保存退出码/信号、时间和当时 health 到私有 `migration-result.json`（可选追加权限 0600 的受限 stderr）；非零/信号退出把结果标记为 `candidate-exited`。这不会重启、停止 Codex 或覆盖数据库，却能使下一次诊断可归因。
