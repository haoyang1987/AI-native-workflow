# T-3 006 v0.3 MODIFY FAIL 只读根因诊断（独立诊断文件）

- **诊断时间**：2026-11-25T19:53:14+08:00（Asia/Shanghai，UTC+8）
- **跟踪任务**：T-3（`006_gameplay_v03_T3` / `MODIFY` 阶段，仅诊断，不新开模型会话、不修改原 FAIL 或批准快照、不当作实现）
- **原 FAIL 会话**：`01a21281-d565-7a30-9b68-c65aeff9f961`（`codex_pid=5188`，`runner_pid=25448`）
- **原产物冻结声明**：`EXIT_MODIFY_PC.json`、`DISPATCH_RECEIPT.json`、`HEADER_PC.json`、`STATUS.md`、`CONFIG_APPROVED_SNAPSHOT.json`、`APPROVAL.json` 均保持原样未改动。

---

## 1. 结论摘要与精确拒绝层

1. **精确拒绝层（已核实）**：**公司 PC 本地 `codex.exe`（`codex-cli 0.171.0-alpha.13`）内部工具策略/进程创建闸门（`codex_core::tools::router` / `CreateProcess` `Rejected("... rejected: blocked by policy")`）**。
   - **非** Grok Bot `Auto-review` 拦截（本轮及原派发中所有 Grok Bot 工具调用均正常通过）。
   - **非** Windows Defender / AppLocker / 组策略报错（报错字符串 `` ` rejected: blocked by policy `` 在 `codex.exe` 二进制偏移 `319696688–319696780` 处原样存在，属 Codex Rust 运行时 `default.rules` / `exec_policy` / 沙箱策略拒绝格式，并非 Win32 `ERROR_ACCESS_DISABLED_BY_POLICY`）。
   - **非** 组织策略全面禁止本机跑 Codex（同机同账号 `ux1_v8_3_2_20261123` 使用同版本 `0.171.0-alpha.13` 且 `-s workspace-write` 成功运行 29 条 `exec_command`；`K2_006A01_greybox_g1_flail_r19` 使用 `0.171.0-alpha.13.2` 亦成功运行 43 条命令）。
2. **对先前提法的纠正**：
   - 先前若仅凭 `HEADER.json` 中 `"sandbox": {"type": "read-only"}` 推断根因，**并不充分**。`read-only` 沙箱本身只解释"不能写文件"，**不能单独解释**为何连纯读取命令（`Get-Content BRIEF.md`、`cmd.exe /c type BRIEF.md`、`rg`）都在 `0.0 s` 内被 `CreateProcess { message: "Rejected(... rejected: blocked by policy)" }` 拒绝。
3. **两个已实证异常叠加上下文与未定（未实测验证）边界**：
   - **已实证异常 A（沙箱降级）**：`LAUNCH.json` 传入了 `-s workspace-write`，但同时传入了 `--ignore-user-config` 且未传入 `-c windows.sandbox="elevated"`（跳过了 `C:\Users\Administrator\.codex\config.toml` 第 93–94 行的 `[windows] sandbox = "elevated"`）；同时调用的二进制 `AppData\Local\OpenAI\Codex\bin\31fb36cfc4b38f05\codex.exe` 所在目录缺少 `codex-windows-sandbox-service.exe`（`WindowsApps` 目录版本则包含该文件）。最终 `turn_context` 中 `sandbox_policy` 解析为 `{"type": "read-only"}`，`permission_profile` 解析为 `{"type": "managed", "file_system": {"type": "restricted", "entries": [{"path": {"type": "special", "value": {"kind": "root"}}, "access": "read"}]}, "network": "restricted"}`，无工作区可写条目。
   - **已实证异常 B（所有 shell 读命令均被策略拒绝）**：在上述 `read-only` + `approval_policy="never"` + `managed(root read)` 状态中，`exec_command` 下全部 7 条读取命令（`powershell.exe` 读 `BRIEF.md`/`inputs/`/`SKILL.md`/`rg`，及 `cmd.exe /c type BRIEF.md`）均在 `0.0 s` 触发 `blocked by policy`。与此同时，不走 `CreateProcess` 的 `tools.list_mcp_resources` / `tools.list_mcp_resource_templates` 正常完成。
   - **标为"未定"的内部机理（因严禁新开模型会话做 A/B 实测）**：
     - （1）`-s workspace-write` 被降级为 `read-only` 具体是由 `--ignore-user-config` 跳过 `[windows] sandbox = "elevated"` 主导，还是 `AppData\...\31fb36cfc4b38f05` 缺失 `codex-windows-sandbox-service.exe`、`-c sandbox_workspace_write.network_access=true` 或云端 `managed` `permission_profile` 与 `approval_policy="never"` 交互导致，**未定**。
     - （2）在 `read-only` + `approval_policy="never"` 下，为何连只读 `powershell.exe`/`cmd.exe` 也全部被 `codex_core::tools::router` 报 `CreateProcess { message: "Rejected(... rejected: blocked by policy)" }`（例如无 `elevated` Windows 沙箱时对 `CreateProcess` 的拒绝，或 `managed` profile / 内置规则在 `read-only`+`never` 下禁止拉起外部 shell），**未定**（同月全量会话中仅 `01a21198` 与本会话为 `read-only`，而 `01a21198` 未调用任何 `exec_command`）。

---

## 2. 原始证据与路径/行号/字段清单

### 2.1 Runner 启动命令与 CLI 参数
- **文件**：`C:\Users\Administrator\codex-runs\006_gameplay_v03_T3\LAUNCH.json`（及 box 侧 `/workspace/tasks/WEB_GAME_AI_RESKIN/gameplay_v03/execution/runner/run_modify.py` 第 126 行）
- **原文命令**：
  ```text
  C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\31fb36cfc4b38f05\codex.exe exec --ignore-user-config --skip-git-repo-check -s workspace-write -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -c sandbox_workspace_write.network_access=true -c project_doc_max_bytes=0 -C C:\Users\Administrator\codex-runs\006_gameplay_v03_T3 --json --color never -o C:\Users\Administrator\codex-runs\006_gameplay_v03_T3\runner\last_message.md -
  ```
- **CLI 版本与 `--help` 参数核对**：
  - `codex.exe --version`：`codex-cli 0.171.0-alpha.13`
  - `codex.exe exec --help` 支持：
    - `-s, --sandbox <SANDBOX_MODE>` `[possible values: read-only, workspace-write, danger-full-access]`
    - `--approve-for-me`（"Route approval requests through automatic review using the workspace-write sandbox"）
    - `--ignore-user-config`（"Do not load `$CODEX_HOME/config.toml`; auth still uses `CODEX_HOME`"）
    - `--ignore-rules`（"Do not load user or project execpolicy `.rules` files"）
    - `--dangerously-bypass-approvals-and-sandbox`
  - 顶层 `codex.exe --help` 另有 `-a, --ask-for-approval <APPROVAL_POLICY>`（`on-request`, `never`）；`codex exec --help` 无 `-a`，默认 `approval_policy="never"`。

### 2.2 本次会话头与策略上下文
- **文件**：`C:\Users\Administrator\.codex\sessions\2026\11\25\rollout-2026-11-25T19-40-28-01a21281-d565-7a30-9b68-c65aeff9f961.jsonl`
- **第 1 行（`session_meta`）关键字段**：
  `"session_id": "01a21281-d565-7a30-9b68-c65aeff9f961"`, `"originator": "codex_exec"`, `"cli_version": "0.171.0-alpha.13"`, `"source": "exec"`, `"cwd": "C:\\Users\\Administrator\\codex-runs\\006_gameplay_v03_T3"`
- **第 10 行（`turn_context`）关键字段**：
  - `"approval_policy": "never"`, `"approvals_reviewer": "user"`
  - `"permission_profile": {"type": "managed", "file_system": {"type": "restricted", "entries": [{"path": {"type": "special", "value": {"kind": "root"}}, "access": "read"}]}, "network": "restricted"}`
  - `"sandbox_policy": {"type": "read-only"}`（注：缺失 `file_system_sandbox_policy` 字段）
- **第 11 行（`event_msg / thread_settings_applied`）**：与第 10 行一致，确认 `service_tier: "default"`、`approval_policy: "never"` 及仅 `root: read` 的 `permission_profile`。

### 2.3 完整原始策略拒绝原文
- **文件 1**：`C:\Users\Administrator\codex-runs\006_gameplay_v03_T3\runner\codex.err.log`（第 1–7 行）
  - 第 1 行：
    `2026-11-25T11:40:43.286289Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected("`\"C:\\\\Windows\\\\System32\\\\WindowsPowerShell\\\\v1.0\\\\powershell.exe\" -Command 'Get-Content -Raw -Encoding UTF8 -LiteralPath BRIEF.md'` rejected: blocked by policy")" }`
  - 第 7 行：
    `2026-11-25T11:40:47.783056Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected("`\"C:\\\\Windows\\\\system32\\\\cmd.exe\" /c 'type BRIEF.md'` rejected: blocked by policy")" }`
- **文件 2**：`C:\Users\Administrator\.codex\sessions\2026\11\25\rollout-2026-11-25T19-40-28-01a21281-d565-7a30-9b68-c65aeff9f961.jsonl`（第 18、22 行 `custom_tool_call_output`）
  - 第 18 行包含上述 4 条并行读取调用（`BRIEF.md`、`inputs/AGENTS_SECTION6.md,inputs/K2.md,inputs/ROLE.md`、`rg` `inputs/TRIAL_20261118.md`、`SKILL.md`+`workflow-sop.md`）的完整 JSON 拒绝返回，耗时均为 `Wall time 0.0 seconds`。
  - 第 22 行包含第 2 轮重试 3 条命令（`Get-Content BRIEF.md`、`cmd.exe /c 'type BRIEF.md'`、`rg --files inputs`）的同款拒绝返回，以及 `ALL_TOOLS` 过滤结果 `[]`（无独立 `read_file` 工具）。

### 2.4 PC 本机非秘密配置与沙箱目录核对
- `C:\Users\Administrator\.codex\config.toml`（仅核对非秘密键，不读凭据/认证）：
  - 第 93–94 行：`[windows]` -> `sandbox = "elevated"`
  - 顶层键：`model = "gpt-6.2-astra"`, `model_reasoning_effort = "max"`, `service_tier = "default"`, `features.memories = true`
  - `T3` 目录未在 `[projects]` 中注册。
- 本机无自定义策略文件：`Test-Path C:\Users\Administrator\.codex\rules` 为 `False`，`Test-Path C:\Users\Administrator\.codex\requirements.toml` 为 `False`，`Test-Path C:\ProgramData\Codex` 为 `False`。
- `codex.exe` 安装对比：
  - `C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\31fb36cfc4b38f05\`（T-3 使用，4 项）：`codex.exe`、`codex-command-runner.exe`、`codex-windows-sandbox-setup.exe`、`codex-code-mode-host.exe`（**无 `codex-windows-sandbox-service.exe`**）。
  - `C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.5083.0_x64__2p2nqsd0c76g0\app\resources\`（6 项）：含 `codex-windows-sandbox-service.exe`（`62,988,592` bytes）、`codex-windows-sandbox-setup.exe`、`codex-command-runner.exe` 等。

---

## 3. 与既有成功 Runner 公开配置对比

| 案例 / Session | 机器 & 二进制 | `--ignore-user-config` | `-s` 参数 & 额外 `-c` | 实效 `sandbox_policy` & `permission_profile` | `exec_command` 结果 |
| --- | --- | --- | --- | --- | --- |
| **T-3 (`01a21281`) [FAIL]** | PC `AppData\...\31fb36cfc4b38f05\codex.exe` (`0.171.0-alpha.13`) | **有**（跳过 `config.toml` `[windows] sandbox="elevated"`） | `-s workspace-write` + `network_access=true` + `service_tier="default"` | `sandbox_policy: read-only`；`permission_profile: managed(root read)` | `ok=0, blocked=10`（读命令全拒） |
| **策略复核 (`01a21198`) [未调用exec]** | PC `AppData\...\31fb36cfc4b38f05\codex.exe` (`0.171.0-alpha.13`) | **有** | `-s read-only` + `service_tier="default"` | `sandbox_policy: read-only`；`permission_profile: managed(root read)` | 未发起任何 `exec_command`（仅读 MCP 资源列表） |
| **UX1 (`01a2068f`) [PASS]** | PC `WindowsApps\...26.1117...\codex.exe` (`0.171.0-alpha.13`) | **无**（加载 `config.toml` `[windows] sandbox="elevated"`） | `-s workspace-write`（无 `network_access=true`） | `sandbox_policy: workspace-write`；`permission_profile: managed(root read + workdir write + tmp write)` | **`ok=29, blocked=0`** |
| **SLG (`01a2054a`) [PASS]** | PC `.sandbox-bin\codex.exe` (`0.169.0`) | **无** | `-s workspace-write` + `network_access=true` | `sandbox_policy: workspace-write` | **`fc_ok=7, fc_err=0`** |
| **R16/R19 (`01a20d1f`/`01a20e9e`) [PASS]** | PC `WindowsApps\...26.1120...\codex.exe` (`0.171.0-alpha.13.2`) | **无** | `-s danger-full-access` | `sandbox_policy: danger-full-access`；`permission_profile: disabled` | `01a20e9e: ok=43, blk=0`；`01a20d1f: ok=41, blk=1`（仅 `Remove-Item` 被内置规则拒） |
| **Mac 短 skill 试跑 (`01a211ab`) [PASS]** | Mac (`1c4e281f...`, macOS Seatbelt 非 Windows) | —（非 Windows 沙箱） | `workspace-write`（`network_access: false`） | `sandbox_policy: workspace-write` | **`PASS`**（`cat`/`awk`/`python3`/`apply_patch` 均成功） |

---

## 4. 最小正常修复提案与授权评估

1. **最小正常修复提案（不改全局 `config.toml` 权限、不用 `danger-full-access`、不用 `--dangerously-bypass-approvals-and-sandbox`、不换机）**：
   - **修复 1（消除 `--ignore-user-config` 导致的 `[windows] sandbox = "elevated"` 丢失）**：
     - 方案 1A（优先对齐已成功的 `ux1` `01a2068f` 与 `slg_intel`）：在 `runner/run_modify.py` 第 126 行移除 `--ignore-user-config`，继续保留显式 `-m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default"` 及 `HEADER.json` / `turn_context` `service_tier` 强校验（防止继承用户默认配置中的其他档位）。同时若本阶段无需沙箱外联网，去掉 `-c sandbox_workspace_write.network_access=true`（与 `ux1` 一致）。
     - 方案 1B（若坚持隔离用户 `config.toml`）：保留 `--ignore-user-config` 时，显式补传 `-c windows.sandbox="elevated"`（与 `config.toml` 第 93–94 行一致）。
   - **修复 2（对齐 `WindowsApps` 完整二进制目录）**：
     - 将 runner 传入的 `--codex-exe` 从 `AppData\Local\OpenAI\Codex\bin\31fb36cfc4b38f05\codex.exe` 切换为 `C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.5083.0_x64__2p2nqsd0c76g0\app\resources\codex.exe`（目录内具备完整的 `codex-windows-sandbox-service.exe` 与 `codex-windows-sandbox-setup.exe`），该路径也是 `ux1` 与 `r19` 的已成功二进制来源。
   - **若上述两项调整后仍出现 `managed` `read-only`**：再由浩洋在 Windows 本机 Codex Desktop/账户设置中确认账号级/组织级 `managed` 权限或沙箱设置，不尝试命令行绕过。
2. **是否需要浩洋原生授权**：
   - **本诊断轮**：无需额外授权，已完成只读取证与独立诊断入库。
   - **后续执行修复**：若按上述最小提案修改 `runner/run_modify.py`、通过原生 `CopyFromBox` 更新公司 PC 派工脚本并重跑 T-3 `MODIFY`（仅更新 runner 参数与二进制路径，不改已批准的 `CONFIG_APPROVED_SNAPSHOT.json` 或 `astra/ultra/default` 档位），**建议由父端向浩洋确认后再执行更新与重跑**（避免擅自重跑失败任务或覆盖公司 PC 既有 `runner` 状态）；`CopyFromBox` 本身使用原生受控传输。
