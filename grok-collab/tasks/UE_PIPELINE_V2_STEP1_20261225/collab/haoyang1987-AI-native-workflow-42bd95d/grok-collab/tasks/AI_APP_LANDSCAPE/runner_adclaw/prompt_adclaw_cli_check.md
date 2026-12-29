# AI_APP_LANDSCAPE · 阶段 adclaw_cli_check（单阶段、只读核验）

你在公司 PC BJQJPC-0853 上，工作目录 = `C:\Users\Administrator\ai_app_landscape_adclaw`。全部产出用简体中文 UTF-8；事实 / 假设 / 待验证分开写；不编数据。

## 目标（只核两点）
① 本机是否装了 adclaw-cli，能否以浩洋工作账号 haoyang.zhao 正常调用。
② adclaw-cli 的 Sensor Tower 相关查询能否返回「应用版本更新 / 商店页变化明细」，还是只有下载 / 收入。拿 1 款公开 SLG 竞品试一次（首选 Whiteout Survival；若查不到再试 Last War: Survival），原样存输出。

## 硬性禁令（C14，违反即 FAIL）
- 禁止登录 / 登出 / 刷新授权 / 改任何配置（不得写 `C:\Users\Administrator\.adclaw\` 或任何配置文件，不得跑 login、logout、config set、init 之类命令）。
- 禁止上传、提交、发布、创建报告、写入任何远端（如 report upload、publish、create、delete 一律不跑）。
- 只允许跑：`where`/`Get-Command`、`--version`、`--help`/`help <子命令>`、查看当前账号/状态类只读命令（如 whoami / status / auth status，若存在）、以及 Sensor Tower 查询类只读命令。拿不准是否只读的命令，先看它的 `--help`；仍拿不准就不跑，写进「待验证」。
- 不在会话里 sleep / wait / 轮询；不读本目录以外的任务历史；不开 priority。
- 不要打印或保存任何 token / cookie / 密钥原文；若输出里含此类字段，存证时把值替换为 `***`，并注明已脱敏。

## 步骤
1. 安装检查：`Get-Command adclaw-cli`（以及 `where.exe adclaw-cli`）、`adclaw-cli --version`、`adclaw-cli --help`。全部原样存 `evidence\adclaw_cli_01_install.txt`（每条命令前写一行 `$ <命令>`，后接原样输出与退出码）。
   - 未装 → `CODEX_RESULT.txt` 首行写 `NOT_INSTALLED`，写 RESULT 后直接结束。
2. 账号检查：从 help 找只读的账号/状态命令并运行，确认当前登录账号是否为 haoyang.zhao。原样存 `evidence\adclaw_cli_02_account.txt`。
   - 未登录 / 授权失效 → 首行写 `NOT_LOGGED_IN`，写 RESULT 后结束（不得尝试登录）。
   - 登录的不是 haoyang.zhao → 首行写 `FAIL wrong_account`，结束。
3. Sensor Tower 能力面：找出与 Sensor Tower / ST / 竞品 / app intel 相关的子命令，逐个跑 `--help`，原样存 `evidence\adclaw_cli_03_st_help.txt`。列出每个子命令支持的数据类型（下载、收入、版本更新/version history、商店页/metadata/截图/描述变化、评分评论、排行等）——只按 help 原文与实际返回判断。
4. 实查一次：对 Whiteout Survival（必要时 Last War）各跑能拿到的只读查询，优先顺序：版本更新/版本历史 → 商店页元数据/变化 → 下载/收入。每条原样输出存 `evidence\adclaw_cli_04_query_<简称>.txt`（含命令行、退出码、完整输出；过长可截前 300 行并注明总行数）。查询次数 ≤ 10 次。
5. 写 `RESULT_adclaw_cli_check.md`（中文，≤ 50 行）：
   - ① 结论：已装？版本？账号=？——每条标【事实】并附证据文件名。
   - ② 结论：版本更新明细 能/不能/部分；商店页变化明细 能/不能/部分；下载/收入 能/不能——每条标【事实】或【待验证】，附证据文件名和关键原文一句。
   - 【假设】/【待验证】单独成节。
   - 「对日报 Sensor Tower 源的建议」一句：首选 adclaw-cli / 自有 ST 账号 / 公开页降级，并说原因。
6. 写 `CODEX_RESULT.txt`：首行只能是 `PASS`（①②都已有实测证据，不论 ② 结论能或不能）、`FAIL <原因>`、`NOT_INSTALLED`、`NOT_LOGGED_IN` 之一；其后每行 `项=结论 证据路径`。

完成即退出。runner 会根据 `CODEX_RESULT.txt` 写 EXIT 文件。

每个 evidence 文件必须包含完整命令、命令输出和退出码，只写命令行的判 FAIL。
