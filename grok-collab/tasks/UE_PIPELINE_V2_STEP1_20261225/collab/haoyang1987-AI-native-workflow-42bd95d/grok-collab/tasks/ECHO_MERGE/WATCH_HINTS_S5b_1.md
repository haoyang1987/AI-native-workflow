# WATCH · ECHO_MERGE S5b-1（间距 token 归并）
- 起跑 2026-11-05 14:06:17 Asia/Shanghai｜家里 PC `C:\Users\Admin\Documents\Codex\echo_s5b\`｜gpt-6.1-sol max default｜硬超时 60min（约 15:07 前必出 EXIT）
- session 01a1aa50-b715-73f0-bb0a-f0e263ddc169｜wrapper 8672｜codex 8729｜执行副本 `_runner_exec/echo_S5b_1/`
- BRIEF af0e6280…｜底座 zip f4a8ff02…（prestart 已核 OK，base 57 文件）｜EXPECTED 9 项 OK｜gate 自检 14 例 PASS

## 判活（只读，在 PC Git Bash）
1. `cat echo_s5b/RUNNING_S5b.lock`：看 state/phase、`heartbeat_epoch`（runner 每 600s 刷）；`$(date +%s) - heartbeat_epoch` < 900 视为活。
2. `kill -0 8672 && kill -0 8729`（或 `ps -ef | grep -E 'run_seg_home_s5b|codex.js exec'`）。
3. `tail runner/logs/echo_S5b_1.runner.log`：HEARTBEAT 行、SKILLS_LOADED、RETRYABLE capacity、TIMEOUT、EXIT。
4. 会话 jsonl：`~/.codex/sessions/2026/11/05/*01a1aa50-b715-73f0-bb0a-f0e263ddc169*.jsonl` mtime 在增长。

## 盯点
- 25 分钟内（≈14:31）应出现 `SKILLS_LOADED`；否则 runner 杀会话 FAIL。
- 满载：`RETRYABLE capacity #n/36` 后同档 600s 重试；补开且 out 已有产物（styles.css≠base 或已有 DESIGN_NOTES_S5b_1.md）跳过早门。
- 出口：runner EXIT `runner/EXIT_runner_echo_S5b_1.flag`｜Codex flag `out_S5b_1/EXIT_ECHO_MERGE_S5b_1.flag`｜STATUS `out_S5b_1/STATUS_ECHO_MERGE_S5b_1.md`｜zip `box_sync_echo_S5b_1.zip`｜门禁 `runner/logs/gate_full_echo_S5b_1.log`。三者对齐才 PASS。
- 若启动脚本自身问题误判：修后同档重开，失败产物加 prev_ 留证。
- 禁碰：echo_merge\（S4d 8022/8044 在跑）、echo_s5a_design\、ai_board_s3\、其它 _runner_exec 副本；不部署不 push 不发消息。
