# adclaw-cli 公司 PC 核验结果（2026-11-04 17:44 北京时间 收）

**结论：没核成。** Codex 36 轮全部被「Selected model is at capacity」拒掉（gpt-6.1-sol max，10:53 起每 600s 同档重试），runner 于 17:33 写 EXIT `FAIL adclaw_cli_check BLOCKED_capacity_36`。两个问题都没有实测证据，维持【待验证】。

## ① 公司 PC 是否装了 adclaw-cli、能否以 haoyang.zhao 调用
- 【待验证】是否安装：唯一证据 `evidence\adclaw_cli_01_install.txt` 只有一行 `$ Get-Command adclaw-cli`，没有输出和退出码（中途被容量错误打断），不能据此判定装没装。
- 【待验证】账号：未跑到账号检查一步，无证据。

## ② Sensor Tower 查询能否给出版本更新 / 商店页变化明细
- 【待验证】未跑到 help 和实查两步，无证据。
- 【事实，外部】Sensor Tower API 本身有版本历史端点（`apps/version_history`、`app_update/get_app_update_history`，来源见 company_block_plan_v2.md §2 的 Sensor Tower 核实），但 adclaw-cli 是否封装了这些仍未知。

## 证据（公司 PC BJQJPC-0853，目录 C:\Users\Administrator\ai_app_landscape_adclaw）
- EXIT：`EXIT_adclaw_cli_check.txt`（FAIL BLOCKED_capacity_36，17:33:23）
- runner 日志：`codex_adclaw_cli_check.runner.log`（r1–r36 每轮 `cap=True`，最后一轮会话 01a1a5e7-7eda-7cb2-809a-0cd6416ac04b）
- 原样错误：`codex_adclaw_cli_check.log.err`（尾部 `ERROR: Selected model is at capacity. Please try a different model.`）
- `RESULT_adclaw_cli_check.md`、`CODEX_RESULT.txt`：不存在
- adclaw 目录 SHA 前后一致（E783D00C…），未改动任何东西

## 影响与建议
- P4（Sensor Tower 走哪条路）照旧：公司 PC 有可用的 adclaw-cli 前先用公开页档，P0 不受影响。
- 要重跑：这活规则清楚，可按 AGENTS.md §6 换 6.1 terra max 或错峰再跑同一 prompt（`prompt_adclaw_cli_check.md`）；也可等浩洋 Mac 上线直接在 Mac 核（adclaw-cli 已知在 Mac 上）。由 Jarvis 定。
