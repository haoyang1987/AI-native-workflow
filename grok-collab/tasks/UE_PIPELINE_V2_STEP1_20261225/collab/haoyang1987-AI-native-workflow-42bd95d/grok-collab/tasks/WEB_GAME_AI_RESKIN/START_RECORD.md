# WEB_GAME_AI_RESKIN / DEMO 启动记录

- 启动时间：2026-11-25 12:29:55+08:00（Asia/Shanghai）
- HEADER_OK 精确时刻：`2026-11-25T12:29:58+08:00`（Asia/Shanghai）
- 截止时刻（HEADER_OK + 90 分钟）：`2026-11-25T13:59:58+08:00`（Asia/Shanghai）
- 执行机：`HaoyangMacBook-Pro.local`（machineId `1c4e281f-300d-4b31-ae1e-6f044a08cd59`）
- 独立执行目录（W）：`/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo`
- 模型与推理（HEADER 实核）：`gpt-6.2-astra` / `ultra` / `service_tier=default`（已核禁 priority/fast；`codex-cli 0.169.0`）
- 会话：`01a210f7-a921-7253-ba6d-bf0ba56ae125`（全新独立会话，未 resume 旧会话，未 queue 旧 thread；CLI 传入 `--thread-source vscode`，本机 `state_5.sqlite` 实记 `source=exec`）
- 沙盒：`workspace-write [workdir, /tmp, $TMPDIR] (network access enabled)`
- 进程与锁：
  - runner PID：`67130`（`bash runner/run_demo.sh`）
  - codex PID：`67158`
  - Mac 锁路径：`/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo/RUNNING.lock`
  - 箱内镜像锁：`/workspace/tasks/WEB_GAME_AI_RESKIN/RUNNING.lock`
- Mac 侧关键状态与输出路径：
  - STATUS（Codex 主状态）：`/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo/STATUS.md`
  - STATUS（runner 状态）：`/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo/runner/STATUS_runner_DEMO.md`
  - EXIT（Codex 机器门）：`/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo/EXIT_DEMO.json`
  - EXIT（runner 校验旗）：`/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo/runner/EXIT_runner_DEMO.flag`
  - HEADER 回执：`/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo/HEADER.json`（SHA-256 `a1656bd4d6f63b53e816a3d5cd3d11b59fd862847843f9000ec38156c9610657`）

## 已下发并 preflight 核验通过的文件 SHA-256（10 项全 OK）
- `BRIEF.md`: `a24ec48b415fd6f4ff4dae6165c6ec6827846d9f075c8d4e7e892edaeddcbc59`
- `PROMPT.md`: `b031112329e39f024d281eae1f455decbcaaeabef8b1ba5e63c1e1960acbd804`
- `EXPECTED.sha256`（Mac 侧清单）: `9c80f220f2308af40b7784be3331879b90451a7853b10c79e09d504b7fef0b1c`
- `rules/AGENTS_s6.md`: `ac7c36606c686e387781e4172856a05ae994f8951ba5cc0839d444365c8a196b`
- `rules/K2.md`: `6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505`
- `rules/TRIAL_excerpt.md`: `d90bbcf06a28c00da8c920dd154b94435c7838f80a9de480a90e2df382cc962a`
- `rules/codex-dispatch.md`: `bc55aa87a2de7cccb840165f002cc3d5ac76e53f219069322bd1c700b23d1729`
- `runner/run_demo.sh`: `3ee14df4ab26ffab4f0ff2006a3d957eafce4f2e996c9924e782084da447745a`
- `raw/gemini_playable_revision.md`: `80a3ec8a1a8feab9350e03ef1d2a654088353dc6dff82f69708bdf0a9cf00813`
- `raw/example_b679f2c7.html`: `b679f2c77383cd52faa5cb99de487a945aa89129effe979e930c20d4c4aa3e85`
- `raw/ref_006_original.mp4`: `42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671`
