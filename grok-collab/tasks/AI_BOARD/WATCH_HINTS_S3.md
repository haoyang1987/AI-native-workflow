# AI_BOARD S3 看守提示（2026-11-05 11:54 Asia/Shanghai）

## 路径
- PC 段目录：`C:\Users\Admin\Documents\Codex\ai_board_s3\`
- 执行副本：`C:\Users\Admin\Documents\Codex\_runner_exec\ai_board_S3\`
- box 锁：`/workspace/tasks/AI_BOARD/RUNNING_AI_BOARD_S3.lock`
- PC 锁：`C:\Users\Admin\Documents\Codex\ai_board_s3\RUNNING_AI_BOARD_S3.lock`
- runner 日志：`…\ai_board_s3\runner\logs\ai_board_s3.runner.log`
- Codex err：`…\ai_board_s3\runner\logs\codex_ai_board_s3.err.log`
- STATUS（runner）：`…\ai_board_s3\runner\STATUS_runner_ai_board_s3.md`
- **不准碰**：`echo_merge\RUNNING_S4c.lock`、`echo_s5a_design\RUNNING_S5a_r2.lock` 及两目录进程/文件

## 会话
- session：`01a1a9d7-71ad-7e30-a636-540871738730`
- 档位：gpt-6-astra / reasoning max / service_tier=default（未开 priority）
- wrapper PID 4832（win 36680）；codex PID 4876
- 硬超时：**170 分钟**（自 started 起）
- 满载：同档每 600s 重试，最多 36 轮；满载重开且 out 已有产物则跳过早杀

## EXIT 格式
- Codex：`out_S3/EXIT_AI_BOARD_S3.flag` 首行严格 `S3 PASS` 或 `S3 FAIL`，其后 `evidence=<相对路径> sha256=<64位>`
- Runner：`runner/EXIT_runner_ai_board_s3.flag` 首行 `PASS|FAIL ai_board_s3 …`（**Codex 不得写此文件**，冒写→FAIL `runner_exit_written_by_codex`）
- 收尾 zip：`box_sync_ai_board_s3.zip`（runner 写；不含 in/）

## 异常门（runner 会改写 FAIL）
- HEADER model/effort 不符；gate_selftest / EXPECTED SHA 不符
- render_cards 后门：card_link 非 `tasks/<ID>/TASK.html` 或缺 html
- data.json 含 `taskboard`；schema≠3；反例 1–10 未全 PASS
- 证据 SHA 重算不一致或 mtime 早于会话开始；未结 ASK
- wrapper 异常退出→`FAIL … wrapper_aborted`

## 心跳判活
1. 读 PC/box 锁：`state=running` 且 `heartbeat_epoch` 距今 <5400s（90min）
2. `kill -0 <wrapper_pid>`（Git Bash）或 tasklist 查 `wrapper_winpid`/`codex_winpid`
3. 锁在但进程死且心跳>90min → 记 STATUS 后可清锁重开；`waiting_ask` 不算残留

## 收尾拉回 box
产物目标：`/workspace/tasks/AI_BOARD/out_S3/`
建议步骤（EXIT 后）：
1. 核双 EXIT 首行与 evidence SHA（runner 已重算）
2. 将 `box_sync_ai_board_s3.zip` 拷回 box，解压/归档到 `out_S3/`（含 `data.json` `index.html` `STATUS_*` `EXIT_*` `gen_board.py` 等）
3. 抽查 1 项 evidence；回读 STATUS 中文 UTF-8
4. 清 PC+box `RUNNING_AI_BOARD_S3.lock`
5. **不部署**；不改 `/workspace/side-tools/ai-board/s2/` 与 `refresh.sh`（Jarvis 核后再议上线）
