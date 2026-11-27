# Codex CLI 更新 2026-11-17

时间均为 Asia/Shanghai。目标稳定版经当场查证：GitHub `rust-v0.169.0` 于 2026-11-13 16:37:05（源时间 2026-11-13T08:37:05Z）发布，非 prerelease；npm `@openai/codex` 的 `latest` 为 `0.169.0`。已有更新的 alpha（0.170 / 0.171 及 0.169.0-alpha.11.1）一律不安装、不降级。发布说明中 `codex exec` 在未信任目录即使加 `--sandbox workspace-write` 也会禁用项目配置和 MCP、需显式 `--trust` 才会写入信任：已在 0.169.0 的 `codex exec --help` 看到对应 `--trust` 条目。本轮未加 `--trust`，也未跑会写信任或调用模型的 `exec`。

本轮只做授权范围内的 Codex CLI 更新与验证，未改规则 / skill，未对外发消息，未停桌面 App 或正在跑的任务。

## 机器与在线状态

| 机器 | machineId | 当时状态 |
|---|---|---|
| 公司 PC BJQJPC-0853（hostname `WIN-GBFB1H6D049`） | `d812de87-cbd5-4df2-999c-d02ba6616ca1` | 在线 |
| 用户 Mac HaoyangMacBook-Pro.local | `1c4e281f-300d-4b31-ae1e-6f044a08cd59` | 在线 |

对两台用户机的 Shell 均走原生审批（`authorized_by: pt69u`）。未见审批被拒，也无目标机离线阻塞。

## 1. Mac（先更新）

- 渠道：npm `@openai/codex`，prefix `/Users/zhaohaoyang/.local`，registry `https://registry.npmjs.org/`，入口 `/Users/zhaohaoyang/.local/bin/codex`。
- 更新前：`codex-cli 0.162.1`（包装 `@openai/codex@0.162.1`，2026-10-13）。原生二进制 SHA256 `74c6a6d263f40d65f99c27a815275f5b4ed0bcc2baecc396b4cf3255498bdfc0`。
- 当时没有进程占用该 npm CLI；ChatGPT 桌面 App、`codex-router` / litellm 等在跑，未停止。
- 回退包已先拷到 `/Users/zhaohaoyang/Documents/Codex/_rollback_codex_cli_20261117/`（完整 0.162.1 包 + README：`npm install -g @openai/codex@0.162.1`）。
- 命令：`npm install -g @openai/codex@0.169.0`（保持原 prefix，约 2 分钟，退出码 0）。
- 更新后：`codex-cli 0.169.0` / `@openai/codex@0.169.0`，路径与 prefix 不变。原生二进制 SHA256 `739cda86e15d30a6e2b40cf8dcbbfb988aaf48b305b27065573bb8e9fd41d002`。回退包 SHA 仍为旧值。
- 测试范围：`codex --version`、`codex --help`、`codex exec --help`；按现有 runner `/Users/zhaohaoyang/Documents/Codex/echo_merge/runner` 的预检口径只核可执行文件与版本（该 `run_seg.sh` 会真正 `codex exec` 业务任务，故未执行）。未改冻结配置、未上传、未加 `--trust`。
- 结论：Mac CLI 已到 0.169.0；runner 仅预检，**不是**完整 runner 回归，不能标 runner PASS。

## 2. 公司 PC（Mac 成功后再更新）

PC 上存在多条 Codex 二进制，不能混为一谈：

| 渠道 | 更新前 | 本轮是否改 | 更新后 |
|---|---|---|---|
| runner 历史路径 `C:\Users\Administrator\.codex\.sandbox-bin\codex.exe`（echo_s6a_r2 等 PS1 写死此路径） | `codex-cli 0.166.0-alpha.6`，SHA256 `925C7D0665FFA49B0DCF748E034A805A04DA984164AC92301432073B47789B99`，mtime 2026-11-08 22:34:49 | 是，保持该路径，下载官方 `codex-x86_64-pc-windows-msvc.exe` 校验后替换 | `codex-cli 0.169.0`，SHA256 `CE1945EB440B5481ED1233EBAF32B7056EE7E4E452FA62FFE1CBFB26103CDEE0`（与 GitHub 发布 digest 一致） |
| 桌面 App 使用的 `C:\Users\Administrator\AppData\Local\OpenAI\Codex\bin\9e1da79431da526b\codex.exe`，以及 Store 包 `OpenAI.Codex_26.1106.6628.0` | `codex-cli 0.167.0-alpha.4.1`，当时被 ChatGPT 占用且写锁 | 否（禁止升级桌面 App，且占用中不杀进程） | 仍为 0.167.0-alpha.4.1，SHA256 `83F5C2DD2AC2902E0D96BA5D8CCDD27D513F57DF4A9AB73E06A5A518028E9A2F`，mtime 2026-11-12 10:45:09；ChatGPT pid 43392 仍在 |
| Store 侧包 `OpenAI.Codex_26.1111.2228.0\app\resources\codex.exe` | 机上已有，本轮未装 | 否 | `codex-cli 0.169.0-alpha.11.1`（预发布，不是目标稳定版），SHA256 `094D4DB493DE22025712CC5963854E7654B7C97F4CEE795E3E986270A0F4F6B4` |
| PATH / npm / WSL / `Documents\Codex\bin` | 无 `codex` 命令 | 否，不新开渠道 | 仍无 PATH 中的 `codex` |

- 回退：`C:\Users\Administrator\Documents\Codex\_rollback_codex_cli_20261117\sandbox-bin-codex-0.166.0-alpha.6.exe`，以及 `.sandbox-bin\codex.exe.bak_0.166.0-alpha.6`，SHA 均与旧版一致。把备份复制回 `.sandbox-bin\codex.exe` 即可（先确认无进程占用）。
- 下载曾因脚本里官方 digest 少写一个十六进制位而第一次校验失败；文件本身完整且哈希正确，旧 exe 当时未被替换。第二次用正确 digest 替换成功。
- 测试范围：对新的 sandbox-bin 做 `--version` / `--help` / `exec --help`；用现有 `C:\Users\Administrator\echo_s6a_r2\runner` 的 EXE 路径做预检。未跑 `prestart_s6a_r2.ps1`（会解压、写校验和、跑 chrome/gate 自测）。未启动业务 `exec`，未加 `--trust`。
- 结论：PC 上 **echo_* runner 所用 sandbox-bin 已到稳定 0.169.0**；桌面/Store 渠道未改。当前活着的 greybox runner **不走 sandbox-bin**（见下），故不能把「全 PC runner 已升到 0.169.0 并完成回归」标成 PASS。

## 3. 并发任务（只读记录，未干预）

详见 `notes/pc_live_channels_20261117.txt`。

- 11:13 读到 r9 `RUNNING.lock` 为 `waiting_ask`，对应 PID 已死。本轮未清锁、未重开。
- 11:19 其他脚本 `_tmp_collect_r9_lock.ps1` 收集了该锁（目录里留下 `RUNNING.lock.g1_flail_r9_collected.bak`）。本轮没有删锁。
- 11:24:08 其他进程拉起 `K2_006A01_greybox_g1_flail_r10`，`state=running`。runner 动态选 WindowsApps 下最新 `OpenAI.Codex_*\app\resources\codex.exe`，实际跑的是 `26.1111.2228.0` 的 `codex-cli 0.169.0-alpha.11.1`，并带 Blender MCP。本轮未停止、未重启该会话。
- 因此：本轮对 sandbox-bin 的替换没有打断 r10（r10 不用那条路径）；也没有对正在使用的 Store CLI 做升级。

## 4. 测试总判

- Mac CLI：已更新并完成 version/help + 现有 runner 预检。
- PC sandbox-bin CLI：已更新并完成 version/help + 现有 echo_s6a_r2 预检。
- **未做**会启动模型 / 改项目信任 / 改冻结配置 / 真实上传的 runner 业务 smoke。现有完整 runner 脚本都有副作用，故只跑预检部分。
- 总结果记 **PARTIAL**，不能标 PASS。

## 5. 遗留

- 若希望当前 greybox / k2_replica runner（动态选 WindowsApps 最新包）也改用稳定版 0.169.0，需要另议：那是桌面 Store 渠道，本轮授权禁止升级桌面 App，且 r10 正在用该二进制。
- PC PATH 仍然没有 `codex`；旧 shell runner 若靠 `command -v codex` 仍会找不到，除非继续用写死路径。
- Mac 桌面 ChatGPT.app、codex-router 未改。
- 回退包留在各机 `_rollback_codex_cli_20261117`（大文件未拷进 box，只保留说明和 SHA）。

证据目录：`/workspace/tasks/CODEX_CLI_UPDATE_20261117/`（本 STATUS 与 EXIT、从两机拷回的文本证据）。
