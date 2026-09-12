# AI-16：Taskboard launcher / injector 兼容性只读审计

审计范围：已安装的 `/Applications/Codex Taskboard.app`（Info.plist 为 1.1.22，打包运行文件）与旧定制源码
`/Users/zhaohaoyang/.local/share/taskboard-trial-1.1.20`。未读取 `launcher-runtime.json`、凭据、完整启动参数或用户 profile；未启动、停止、安装或修改任何 App/进程/共享代码。

## 结论

**不存在已验证的、受支持的“把个人注入/队列代码挂到不变的签名 App 上”的插件或启动根目录覆盖入口。**

1. 1.1.22 的注入脚本根目录由脚本自身的真实位置计算，注入文件固定为该根目录下的 `inject/codex-taskboard.user.js`。可覆盖的是数据目录和运行时描述符路径，不能覆盖注入根或用户脚本。因此 runtime descriptor 不能把正式 App 改为加载旧定制代码。
2. 本地单实例锁是原生 launcher 对其数据目录内 `launcher.lock` 的锁；它能约束同一 launcher 数据根下的第二个原生 App，不是所有独立 injector 的全局互斥锁。injector 自己识别 resident 时又额外要求“同一脚本绝对路径，或相同 projectRoot 下的相对脚本”。不同根目录的旧试用 injector 因此不在已验证的互斥范围内。
3. 要让更新/重开正式 App 不再绕过个人队列，最低可持续方案不是 runtime descriptor，而是二选一：
   - **推荐：正式 App 成为唯一 launcher；把串行队列/议题记忆/模型策略以最小补丁迁入该版本的注入或服务代码，并以每次版本升级的源码/补丁检验维持。**这需要维护自己的已签名发行物或得到上游接受；仅靠正式 App 外部文件无法完成。
   - **保留外置试用 launcher：明确其为唯一入口，并在更新前后人工停止/切换正式 App 的自动启动。**这不是产品支持的硬隔离；正式 App 被系统/用户重新打开仍可能与外置 injector 并存，不能满足“保证不绕过”。

因此，若目标是“正式 App 更新后仍必经个人队列”，必须由用户选择接受维护自有 launcher/发行物，或放弃该硬保证、改为正式 App 的原生行为。没有第三个由当前代码证实的无签名改动扩展点。

## 真实调用链（已验证事实）

### 原生 launcher → bundled injector → Taskboard service → Codex 注入

1. 旧源码的 macOS launcher 在启动时获取用户数据目录的 `launcher.lock`；拿不到锁即退出：[main.rs:2079-2117](../../../../../../.local/share/taskboard-trial-1.1.20/src-tauri/src/main.rs)（本地源码实际行号 2079-2117）。锁实现是非阻塞 `flock(LOCK_EX | LOCK_NB)`：[main.rs:435-452](../../../../../../.local/share/taskboard-trial-1.1.20/src-tauri/src/main.rs)。
2. launcher 以**自身 Resources/app** 计算 `app_root`，再选择 `app_root/scripts/codex-injector.mjs`：[main.rs:1301-1320](../../../../../../.local/share/taskboard-trial-1.1.20/src-tauri/src/main.rs)。其受管 child PID/注入路径被写入该 launcher 的私有记录：[main.rs:1153-1178](../../../../../../.local/share/taskboard-trial-1.1.20/src-tauri/src/main.rs)。
3. launcher 启动 injector 时只把数据目录、runtime descriptor 路径、实例信息和监听配置作为环境传入；工作目录固定为 `app_root`：[main.rs:1399-1435](../../../../../../.local/share/taskboard-trial-1.1.20/src-tauri/src/main.rs)。成功后记录 child，并在 child 异常退出时走恢复路径：[main.rs:1454-1535](../../../../../../.local/share/taskboard-trial-1.1.20/src-tauri/src/main.rs)。
4. 安装包 1.1.22 的 `codex-injector.mjs` 用自身 URL 得出 `projectRoot`，并固定读取 `projectRoot/inject/codex-taskboard.user.js`；仅 `CODEX_TASKBOARD_DATA_DIR` 和 `CODEX_TASKBOARD_RUNTIME_FILE` 是相关路径覆盖：[codex-injector.mjs:42-59](/Applications/Codex%20Taskboard.app/Contents/Resources/app/scripts/codex-injector.mjs)。
5. injector 启动 `projectRoot/server/index.mjs`：[codex-injector.mjs:240-275](/Applications/Codex%20Taskboard.app/Contents/Resources/app/scripts/codex-injector.mjs)，由 supervisor 确保 service 可达并重启自己的 child：[codex-injector.mjs:2995-3016](/Applications/Codex%20Taskboard.app/Contents/Resources/app/scripts/codex-injector.mjs)、[taskboard-supervisor.mjs:39-108](/Applications/Codex%20Taskboard.app/Contents/Resources/app/scripts/taskboard-supervisor.mjs)。
6. service 可达后，injector 才原子发布运行时 descriptor；退出清理时只删除“pid 与 URL 都属于当前 injector”的 descriptor：[codex-injector.mjs:278-302](/Applications/Codex%20Taskboard.app/Contents/Resources/app/scripts/codex-injector.mjs)、[codex-injector.mjs:3233-3235](/Applications/Codex%20Taskboard.app/Contents/Resources/app/scripts/codex-injector.mjs)、[codex-injector.mjs:3146-3210](/Applications/Codex%20Taskboard.app/Contents/Resources/app/scripts/codex-injector.mjs)。
7. 对 Codex renderer，injector 将固定路径用户脚本加上本次 origin/capability/page URL 后注入：[codex-injector.mjs:2711-2779](/Applications/Codex%20Taskboard.app/Contents/Resources/app/scripts/codex-injector.mjs)。这说明 descriptor 是“发现已启动服务”的副产品，不是注入代码的选择器。

### 更新与重开

- 旧原生 launcher 引入 Tauri updater，并在 setup 后启动 launcher、发起启动检查更新：[main.rs:2056-2064](../../../../../../.local/share/taskboard-trial-1.1.20/src-tauri/src/main.rs)、[main.rs:2351-2373](../../../../../../.local/share/taskboard-trial-1.1.20/src-tauri/src/main.rs)。菜单更新安装路径在 [main.rs:1963-2053](../../../../../../.local/share/taskboard-trial-1.1.20/src-tauri/src/main.rs)。
- macOS Reopen 事件调用 `start_launcher` 后 `open_taskboard`：[main.rs:2379-2393](../../../../../../.local/share/taskboard-trial-1.1.20/src-tauri/src/main.rs)。`start_launcher_locked` 若发现普通 Codex，要求用户重启它后才注入：[main.rs:1321-1354](../../../../../../.local/share/taskboard-trial-1.1.20/src-tauri/src/main.rs)。
- 安装 App 明确标为 `com.chuspeeism.codex-taskboard`、版本/构建号 `1.1.22`：[Info.plist:7-22](/Applications/Codex%20Taskboard.app/Contents/Info.plist)。安装包本身不包含 `src-tauri` 或 `package.json` 源码；后续补核取得的官方 v1.1.22 tag `bd264e7ff3402785f1e8b0bb789106358352707b` 源码已覆盖原生 launcher 结论，见下节。

## 已存在扩展点及其边界

| 入口 | 已验证用途 | 不能解决的问题 |
| --- | --- | --- |
| `CODEX_TASKBOARD_DATA_DIR` | 将 injector 的数据文件移到另一路径。 | 不改变 `projectRoot` 或 inject 用户脚本。 |
| `CODEX_TASKBOARD_RUNTIME_FILE` | 将已启动服务的 descriptor 放到另一路径。 | 不指定注入源码，也不实现全局单实例。 |
| `--refresh-if-running` 的 resident 重启逻辑 | 重启**同一 root、同一调试端口**的 resident injector。[codex-injector.mjs:818-916](/Applications/Codex%20Taskboard.app/Contents/Resources/app/scripts/codex-injector.mjs) | 不识别另一个 projectRoot 的旧试用 injector。 |
| `CODEX_TASKBOARD_CODEX_PROFILE` 等 profile 环境项 | 为受管 Codex 指定隔离 profile。 | 不是队列策略/注入扩展 API；本审计未读取任何 profile。 |

在安装包 injector 中，没有发现 `CODEX_TASKBOARD_*ROOT/INJECT/PLUGIN/EXTENSION/SCRIPT` 类型的注入根覆盖变量；这只证明该脚本没有该入口，并非对未随包发布的上游文档或未来版本的否定。

## 防绕过的最小设计与人工选择

**最小可持续设计（推荐）**：把“是否允许开始下一议题”的判断放进由唯一正式 launcher 启动的 Taskboard service/API，而非仅放进 renderer 用户脚本；renderer 只显示和请求该服务判定。这样即使 renderer 被重新注入，服务仍是执行门禁。随后维护一份针对每个正式版本的最小 patch/测试清单，并在更新前先离线审查打包 `scripts` 的入口与 hash/行为差异。

这仍要求一个人工选择：

1. **自维护发行物**：接受签名/更新维护成本，正式 App 始终来自包含该服务门禁的自有构建；这是唯一能把“必经”写成硬约束的路径。
2. **接受上游 App**：不承诺个人队列永远不可绕过；升级后以人工检查/重新注入恢复功能。此路径不应宣称单实例保护已覆盖外置定制根。

仅通过 shell wrapper、runtime descriptor 或 LaunchAgent 企图拦截 `/Applications` 更新后 App 的任意打开，当前代码没有提供受支持 hook；这类拦截还会脱离签名 App 的生命周期，故不建议作为可持续方案。

## 可在不关闭 Codex 下验证的内容

可做（只读/离线）：

- 检查安装包 `Info.plist` 版本、bundle id、打包 `scripts/codex-injector*.mjs` 与旧源码的差异；本报告已完成这些静态证据。
- 在**不读取 descriptor 内容**的前提下检查其文件存在性/权限，或由正式 App 的状态 UI 验证“当前仅一个受管 child”；后者仍需人工观察，不证明另根 injector 不存在。
- 对将来的最小补丁做脚本静态语法/单元测试（使用隔离 fixture），不需要退出当前 Codex。

不能在“不关闭/不重启 Codex”约束下证实：

- 正式 App 的首次启动或 Reopen 是否会触发它要求的 Codex 重启；旧源码明确可能要求重启。
- 更新后真正的唯一入口、外置试用 injector 与正式 injector 的竞争、以及 renderer 实际挂载的是哪一版代码。这些是进程/注入生命周期验证，需单独授权的隔离运行或明确的维护窗口。

## 未知与结论边界

- **未知**：官方发布的扩展文档/插件 API、本机实际正在运行的 injector 归属和 runtime descriptor 内容；本轮范围刻意未读取后两者。
- **推断**：若旧试用根被直接作为 resident injector 运行，而正式 1.1.22 也被打开，二者可能绕过彼此的 resident 检测，因为检测将路径/root 纳入匹配条件。该推断由代码结构支持，尚未做进程级复现。
- **未声称**：未来版本兼容、签名 App 与 1.1.20 在 native lock 代码上完全相同，或本机现在已不存在第二实例。

## 官方 v1.1.22 launcher.lock 补核（事实）

补核源码：`/private/tmp/taskboard-ai16-cnprln`，官方 tag 为
`bd264e7ff3402785f1e8b0bb789106358352707b`；协调方已核对其中 `server/app.mjs` 与签名 App 打包文件的 SHA-256 完全一致。

### 锁路径、取得方式与持有周期

1. macOS 正式版的锁文件是同一 UID 的
`~/Library/Application Support/Codex Taskboard/launcher.lock`：官方源码
`src-tauri/src/main.rs:2482,2507-2513`。`OpenOptions` 以 `create + read + write` 打开，**未**调用 truncate、unlink、rename 或写入；随后为同一 file descriptor 取得非阻塞独占 `flock(LOCK_EX | LOCK_NB)`：`main.rs:431-449`。
2. 成功的 `File` 被保存为 `LauncherState._instance_lock`（`main.rs:142-162,390-428`），所以它在整个 Tauri App 生命周期内保持打开；App 的 `RunEvent::Exit` 才显式 `LOCK_UN`（`main.rs:2818-2825`）。因此普通 launcher 的锁不是“仅启动时”短锁。
3. 正常 stable 1.1.22（Cargo version `1.1.22`）不走 beta bundle migration：`is_beta_release` 仅检查 `-beta.`（`main.rs:101-107`），migration 函数在非 beta 时立刻返回（`main.rs:613-619`）。beta rename 路径例外地会为迁移等待同一把锁最多 36 秒、每 100ms 重试（`main.rs:484-515,648-663`）；这不是 stable 的常规启动路径。

### 对“用户级兼容 launcher 也持有此锁”的准确回答

**可以实现正常、非轮询、非强杀的互斥，但它是 advisory POSIX 锁，且只能隔离官方的 launcher/service 生命周期，不是完整的启动前副作用隔离。**

- 兼容 launcher 若以同一 UID 用 `open(O_RDWR | O_CREAT)`（或等价 API）打开**精确同一路径的现有普通文件**，取得 `flock(LOCK_EX | LOCK_NB)` 后保持该 fd 至其退出，即与官方使用相同协议。创建打开本身不会覆盖已有文件：官方的等价 Rust `OpenOptions` 也没有 truncate；同 UID 在现有目录/文件权限允许时可安全打开。兼容实现不得 chmod、truncate、unlink、rename 或把锁文件换 inode，否则失去该结论。
- 若**官方已持锁**，兼容 launcher 应将 `WouldBlock` 作为“官方在运行”，立即退出/报告占用；不轮询、不停止官方进程。这与官方的常规锁语义对称。
- 若**兼容 launcher 已持锁**，官方在 setup 的 `acquire_instance_lock` 收到 `Ok(None)` 后直接 `app.handle().exit(0)`（`main.rs:2509-2513`）。在此分支中，它没有创建 `LauncherState`，不会调用 `start_launcher`（仅在 `main.rs:2762` 的锁后异步块中调用），也不会进入 `offer_update`（`main.rs:2776-2783`），故不会启动 Taskboard service、不会安装/检查更新、不会关闭或重启已有 Codex。更新安装本身只有在已取得 state 后才先停止 child 再 `app.restart()`（`main.rs:2250-2312`）。
- **重要边界**：官方在取得 launcher.lock **之前**会执行 `reconcile_legacy_skill`，并可能删除及复制 `~/.agents/skills/manage-taskboard`（`main.rs:2470-2480`）。所以该锁不能保证“官方 App 被打开时完全零副作用”；它只阻止官方受管 child/service、更新流程和 Codex lifecycle。若该共享 Skill 写入本身不可接受，不能把 launcher.lock 当作足够门禁，必须另行协调或把兼容入口设计为不依赖该目录。
- `RunEvent::ExitRequested` 会先停止官方受管 child，`RunEvent::Exit` 再解锁（`main.rs:2806-2825`）；兼容 launcher 在取得锁后应同样先自行停止自己的 child，最后关闭/解锁 fd，避免把 service 留在锁外运行。

### 对 AI-16 的设计含义（推断，非运行态验证）

将同一路径 flock 作为兼容 launcher 的**进程生命周期租约**，可阻断“更新后的正式 App 新开一个官方 service 并重开 Codex”的路径，同时不需要篡改签名 App、读取凭据、轮询或杀死官方进程。它不能替代前述队列服务门禁，也不能防止用户/其他程序绕过 advisory 锁直接执行 injector；兼容 launcher 仍应把自身作为唯一受管入口，并将 service 内的队列判定作为最终业务门禁。

## 隔离兼容 supervisor 原型（未接入运行时）

- 原型：[flock_supervisor.py](flock_supervisor.py)。输入为 `<lock-path> -- <executable> [args…]`；它只打开既存、当前 UID 所有的普通文件，拒绝符号链接，不改变锁文件内容、模式或 inode。竞争时返回 3 且不启动 child。
- 正常 SIGINT/SIGTERM 在 supervisor spawn child 前已注册；收到后仅转发给 child 并等待。child 通过 `pass_fds` 继承锁 fd，所以 supervisor 被 SIGKILL 时该锁会保持至 child 退出。
- 隔离测试：[test_flock_supervisor.py](test_flock_supervisor.py)，以 `/usr/bin/python3 -m unittest .../test_flock_supervisor.py` 运行，结果：4/4 通过（真实临时文件 flock 竞争、无双 child、SIGTERM 后释放、supervisor 崩溃后的继承锁、符号链接拒绝）。没有触碰实际 `launcher.lock` 或实际 App/进程。
- 风险边界：这是 Darwin/POSIX advisory-flock 的最小原型，尚未接入真实 launcher；它不处理官方锁前的共享 Skill 同步，也不阻止绕开它直接执行 injector 的其他程序。
