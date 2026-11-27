# adclaw-cli 公司 PC 核验结果（2026-11-05 01:29 北京时间 收 · 第二轮 PASS）

**结论：能用。** 第二轮（最后一轮）在公司 PC BJQJPC-0853 以 gpt-6.1-sol / max 跑通；满载同档重试至 r16 后 EXIT `PASS`（会话 `01a1a77e-af52-7181-81bd-27e7f02b6dbf`）。第一轮 11-04 17:33 因 `BLOCKED_capacity_36` 未出实测，证据已留 `r1_*`。

## ① 公司 PC 是否装了 adclaw-cli、能否以 haoyang.zhao 调用
- 【事实】已安装并可执行：`adclaw-cli --version` → `0.3.17`（EXIT_CODE=0）；`Get-Command` 找到 `adclaw-cli.ps1`；`where.exe adclaw-cli` 无同名映射（EXIT_CODE=1，不影响调用）。证据：`evidence/adclaw_cli_01_install.txt`（SHA256 `82F24BD5…88A73376`，含完整命令/输出/退出码）。
- 【事实】当前身份为 `haoyang.zhao`（邮箱 `haoyang.zhao@funplus.com`，显示名赵浩洋），`adclaw-cli auth whoami --json` 退出码 0。证据：`evidence/adclaw_cli_02_account.txt`（SHA256 `E664E7C8…6190C98B`）。

## ② Sensor Tower 查询能否给出版本更新 / 商店页变化明细
- 【事实】版本更新明细：**能**。`sensortower call` 工具含 `get_app_update_history` / `get_version_history`；返回 `update_data` 内有 `version.after` / `version.before` / `version_summary`。原文摘录：`"version":{"after":"1.34.16","before":"1.34.16","version_summary":"[New Content]<br>1. New Event: Mergeventure!…"}`（另有 `"after":"1.34.12","before":"1.33.9"` 条目）。证据：`evidence/adclaw_cli_03_st_help.txt`、`evidence/adclaw_cli_04_query_whiteout.txt`（SHA256 `C70BC5BA…E6DD9892`）。
- 【事实】商店页变化明细：**能**。同接口返回 `short_description` / `description` / `screenshot` 等字段的前后值。原文摘录：`"short_description":{"after":"Build &amp; Survive in Winter! Over 400M Players!","before":"Build &amp; Survive in Winter! Over 300M Players!"}`。证据同上。
- 【事实】下载/收入估算：能调通 `get_sales_report_estimates`，样例 `{"aid":"com.gof.global","c":"US","d":"2026-10-01T00:00:00Z","r":686083285,"u":147976}`。竞品身份由返回 `humanized_name=Whiteout Survival` 确认（Android `com.gof.global`，US）。
- 【待验证】`r` / `u` 字段确切含义、单位与币种未在本次原始响应中标注，日报使用前需按数据契约确认。

## 证据（公司 PC BJQJPC-0853，目录 `C:\Users\Administrator\ai_app_landscape_adclaw`）
- EXIT：`EXIT_adclaw_cli_check.txt`（PASS，2026-11-05T01:29:41+08:00，SHA256 `C34C9C09…294087DBF3`）
- RESULT / CODEX_RESULT：`RESULT_adclaw_cli_check.md`、`CODEX_RESULT.txt`（首行 PASS）
- runner 日志：`codex_adclaw_cli_check.runner.log`（r1–r15 满载，r16 exit=0；档位全程 gpt-6.1-sol / max / tier=default）
- adclaw 安装目录 SHA 前后一致：`E783D00C…D5947BD6`（未改安装物）
- 第一轮保留：`r1_EXIT_adclaw_cli_check.txt` 等（FAIL BLOCKED_capacity_36）

## 影响与建议
- P4：公司 PC 已具备可用的 adclaw-cli（haoyang.zhao），Sensor Tower **首选档①**可接；公开页档保留为权限/服务异常时的降级。`agg` / `own_perf` 挂起条件已解除（仍只查公开产品名）。
- 不再开第三轮。

## Jarvis 收口（2026-11-05 01:48 Asia/Shanghai）
- 【拍板】P4：Sensor Tower **首选 adclaw-cli**（公司 PC BJQJPC-0853 / haoyang.zhao / 0.3.17）；公开页档保留降级。不改 CONFIG，属工具路径小项。
- 【不拍】立刻把 `sensortower`① / `agg` / `own_perf` 推进程或开 P1 定时：**仍待浩洋**（`company_block_plan_v2.md`【需浩洋决定】第1条后半 + 第2–4条）。拍板前不开例程、不派抓取。
- `r`/`u` 单位【待验证】：日报/筛选不得当作已确认币种或量纲。
- 不开第三轮；岗位侧删除例程「adclaw-cli 核验第二轮」即可。
