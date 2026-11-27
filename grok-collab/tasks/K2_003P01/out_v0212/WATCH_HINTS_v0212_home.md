# K2B v0.2.12 家里 PC 看守提示（Web，2026-11-05 00:41 Asia/Shanghai）
- 机器：Haoyang（machineId bf0da956-5960-4ecc-9262-e5ad29506691）；wrapper PID 9628，Codex cmd PID 40000
- session 01a1a76e-9ac8-7ef3-a0eb-a16f4f3e420f｜gpt-6-astra｜reasoning effort max｜tier default
- 工程：C:\Users\Admin\playable_k2\k2b_v0_2_12\　runner：C:\Users\Admin\Documents\Codex\k2b_v0_2_12- **EXIT 文件**：C:\Users\Admin\Documents\Codex\k2b_v0_2_12\EXIT_k2b0212.flag（首行 EXIT PASS|DONE|FAIL）；证据：同目录 EXIT_evidence_k2b0212.json（runner 现场重算 SHA）
- 进度/日志：codex_k2b0212.runner.log（只看 GATE/HEADER/CANDGATE/WATCHDOG 行）；Codex 自写 PROGRESS_v0212.md（ALL_DONE）
- 锁：PC 两把 RUNNING.lock（runner 目录+工程目录，runner 每 600s 刷 heartbeat，EXIT 时删除）；box /workspace/tasks/K2_003P01/RUNNING.lock（收口时改 state 并备份）

## 拉回步骤（EXIT 出现后）
1. 读 EXIT_k2b0212.flag 首行；DONE 的 gaps 预期含 readability_by_creative，可能含 cta_slow_gt180s、cand05c_lt2（都不挡）。
2. 若 PASS/DONE：CopyToBox runner\box_sync\xfer_k2b0212.zip → /workspace/tasks/K2_003P01/out_v0212/home/；对 box_sync_manifest.json 逐项重算 sha256；抽 1 项与 EXIT_evidence 对照。
3. 抽查：dist SHA ≠ 616A943D…（版本预构建）且 ≠ 45F0F863…（v0.2.11）；CONFIG 仍 1C83BC65…；看 CANDGATE 行数 ≥2；05c 主帧+候选 PNG 给创意静音挑。
4. 改 box 锁 state=finished_*，报 Jarvis 一次（挂 EXIT 路径）。不 push、不部署、不上传。

## 异常门
- HEADER_MISMATCH / MODEL_UNAVAILABLE → FAIL，不降档，报 Jarvis。
- 满载：同档每 600s 重试，最多 36 轮（runner 日志 "capacity retry #N"）；按 §6.2 满 6 轮（约 1 小时）未起报 Jarvis 定是否换机。
- WATCHDOG（受保护文件 SHA 变，含 config.ts、logic.ts、acc_*、tools\*、v0.2.11 工程）→ runner 杀进程写 FAIL。
- 88 分钟超时 → 杀 Codex，仍走 gate。
- wrapper PID 9628 不在且无 EXIT 且锁心跳 >90 分钟 → 判残留，记 STATUS 后报 Jarvis，不偷偷重启。
- 不碰 echo_merge / echo_s5a_design / ai_board_s2 的进程和目录（其他 codex.exe 进程是它们的）。
