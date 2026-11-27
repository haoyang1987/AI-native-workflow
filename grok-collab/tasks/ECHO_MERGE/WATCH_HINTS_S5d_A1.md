# WATCH · ECHO_MERGE S5d A1（本地·拼写/听写并入，不部署）
写于 2026-11-11 23:02 Asia/Shanghai（Web前端开发岗）。看守只读，不轮询 Codex 会话、不重启、不换档、不降级、不开 priority。本岗本轮只做到 HEADER，未建看守例程。

## 启动事实
- 机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）
- 段目录：`C:\Users\Administrator\echo_s5d_a1\`
- HEADER：`HEADER r1 model=gpt-6-astra reasoning_effort=max session=01a1cb20-f910-7321-9542-e787766effb4 tier=default 2026-11-11T23:01:56+08:00` → PASS
- err.log UTF-8 严格解码：无 U+FFFD；prompt 全文送达（含 A1 全部条目、禁止节、执行节、45/35 分钟、PARTIAL、隐藏漫画、真实作答页、不部署、不读 TASK）
- PID：wrapper powershell **3800**；cmd **24788**；codex.exe **40252**（HEADER 时均 alive）
- ATTEMPT r1：2026-11-11T23:01:37+08:00 Asia/Shanghai
- 硬超时 45 分钟：**2026-11-11T23:46:37+08:00** Asia/Shanghai（满载新轮重计）
- prompt 要求约 35 分钟收尾：**2026-11-11T23:36:37+08:00** Asia/Shanghai 写 PARTIAL
- CLI：`codex-cli 0.166.0-alpha.6`；`-m gpt-6-astra -c model_reasoning_effort=max -c service_tier=default`；priority/fast 未开；新会话，未 resume
- 满载：同档 600s 重试，不降级；满 6 轮报换机

## 拉回（runner 结束后）
1. 只读检查：`powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Administrator\echo_s5d_a1\runner\check_s5d_a1.ps1`
2. 主要产物在 PC：
   - runner EXIT：`C:\Users\Administrator\echo_s5d_a1\runner\EXIT_runner_echo_S5d_A1.flag`（首行 PASS/FAIL；末行 `zip_sha256=`）
   - Codex EXIT：`C:\Users\Administrator\echo_s5d_a1\out_S5d\EXIT_S5d_A1.json`
   - zip：`C:\Users\Administrator\echo_s5d_a1\box_sync_echo_S5d_A1.zip`
   - 日志：`runner\logs\echo_S5d_A1.runner.log`、`codex_echo_S5d_A1.err.log`、`gate_full_echo_S5d_A1.log`
3. 拉回 box：`CopyToBox` 到 `/workspace/tasks/ECHO_MERGE/out_S5d/`（不要覆盖其它 out_*）。若 zip 超过约 40MB，公司 PC CopyToBox 可能 temporarily unreachable，按 S5c 办法切 8MB 分片再拼接，拼后重核 SHA = runner EXIT 末行 `zip_sha256`。
4. 抽 1 项 evidence 核路径+SHA；回读 STATUS 中文 UTF-8。不部署、不推、不发群。不报 Jarvis（由岗位收口报）。
