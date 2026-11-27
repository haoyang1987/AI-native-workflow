# WATCH · ECHO_MERGE S5d A2 r3（只收窄 gate + 重跑，不重做产品）
写于 2026-11-12T02:45:28+08:00 Asia/Shanghai（Web前端开发岗）。看守只读，不轮询 Codex 会话、不重启、不换档、不降级、不开 priority。本岗本轮只做到 HEADER，未建看守例程。不要为等 EXIT 干等轮询。

## 启动事实
- 机：公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）
- 段目录：`C:\Users\Administrator\echo_s5d_a2_r2\`（沿用 r2 工程，未新开一棵、未重解 zip、未重建 dist、未重出截图）
- 执行副本：`C:\Users\Administrator\_runner_exec\echo_S5d_A2_r3`
- HEADER：`HEADER r1 model=gpt-6.1-sol reasoning_effort=max session=01a1cbec-48c4-7830-b1b8-a436dc31a901 tier=default 2026-11-12T02:44:00+08:00` → PASS
- err.log UTF-8 严格解码：无 U+FFFD（共享读，ERR_BYTES=7867）；prompt 全文送达（err.log 回显完整 user prompt，含三份 BRIEF SHA、「只收窄 gate + 重跑、不重做产品」、不 resume `01a1cbab…`/`01a1cb6c…`、25 分钟收尾、不部署、不开块 B、禁止抢 MCP/杀 G2；prompt sha256=`de633fbb9c7802788adf4dbbf95cbcff6a2d024dbbf9cfeef9793cf978b92656`，7137 字节）
- PID（HEADER 时与 02:44:10 复查均存活）：wrapper powershell **39532**；cmd **33828**；codex.exe **18628**
- ATTEMPT r1：2026-11-12T02:43:42+08:00 Asia/Shanghai
- 硬超时 45 分钟：**2026-11-12T03:28:42+08:00** Asia/Shanghai（满载新轮重计）
- prompt 要求约 25 分钟收尾：**2026-11-12T03:08:42+08:00** Asia/Shanghai 写 PARTIAL
- CLI：`codex-cli 0.166.0-alpha.6`；启动命令为 `exec --disable memories --disable hooks -m gpt-6.1-sol -c model_reasoning_effort=max -c service_tier=default`；无 priority/fast；新会话，未 resume `01a1cbab…` 或 `01a1cb6c…`
- 满载：同档 600s 重试，不降级；满 6 轮报换机
- 锁：同一把 `RUNNING_S5d.lock`（box `/workspace/tasks/ECHO_MERGE/RUNNING_S5d.lock` 与 PC 段目录 `C:\Users\Administrator\echo_s5d_a2_r2\RUNNING_S5d.lock`），stage=A2_r3，hop=1。A1 锁仍为 `C:\Users\Administrator\echo_s5d_a1\RUNNING_S5d.lock.bak_fin_20261112_000804`。box 侧已有 `.bak_*` 未删（含 `RUNNING_S5d.lock.bak_a2_r2_fail_20261112_0230`）。
- BRIEF SHA（已核）：原 A2 `cd4fe06beb083a9787c60d6c77cb3268e0b41c89df57753b84c5b4479e9d0123`；r2 `dc5f309eb3203fe3dcef2c952393e9f7ffafcce09f7b93128ba30e2449195496`；r3 `bfe1ee76e7c7b439487dda77687ca064bac0c28ad3b13e5939d30747d7577a1e`
- 起跑前 gate selftest：`SELFTEST_RESULT=PASS cases_ok=22 cases_fail=0`（含新增「未 git push」通过、以及「请运行 wrangler deploy」仍失败）

## 备份与冻结（HEADER 时复查仍一致）
- r2 FAIL 已 copy 备份（未移动原件）：`out_S5d\EXIT_S5d_A2.json.bak_a2_r2_fail_20261112_r3start` sha256=`6ab12f113183d61416e9115d2419d0fb2c76513a75f89957d47654c2a9452b8b`；`STATUS_ECHO_MERGE_S5d_A2.md.bak_a2_r2_fail_20261112_r3start` sha256=`dbb72c8502b5ae038ce7e315dc772e4a47368ee988e3515d8e844c71c46d8b15`；`runner\EXIT_runner_echo_S5d_A2_r2.flag.bak_a2_r2_fail_20261112_r3start` 与原旗均 `63b30627a1dc45afac80a10ee381a8a4b051169cb2b4b166a53f33a4b57d7a8f`；`runner\logs\gate_full_echo_S5d_A2_r2.log.bak_a2_r2_fail_20261112_r3start` sha256=`920d5592e0b1f8c039d4f2f02d90cb28021d57f0f07b77b6e5d80a904b77a921`
- A1 / r2 zip / r1 残包未被覆盖：A1 zip `186efab85d714e49d7365257c6853fb61140115293d1d80fc63a5a127c5e3d76`；r2 zip `6ec5fa3cac5996c88679d38c2e58ee69e17f69905edd99388802378de3099d09`；r1 残包 `1b62accf254f643660b8fb328805f0a3b516fedaffe44f69fb640bc2bc9a945a`；A1 EXIT `c0222b87ac9bfff2931c07953faad02b1c923bc65256c980cf179304e225fe62`；A1 STATUS `7a04219eff2dbb2ac9df7e226b6f801d4891f70f4c7971eaaa2e4f571b05d33c`
- 未抢 MCP（起跑前 127.0.0.1:9876 无监听），未动 G2 / Blender / 其 runner。Echo 不需要 Blender。

## 拉回（runner 结束后；本轮 HEADER 时 r3 EXIT 尚未写出，不要为等 EXIT 干等）
1. 只读检查：`powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Administrator\echo_s5d_a2_r2\runner\check_s5d_a2_r3.ps1`
2. 主要产物在 PC：
   - runner EXIT：`C:\Users\Administrator\echo_s5d_a2_r2\runner\EXIT_runner_echo_S5d_A2_r3.flag`（首行 PASS/FAIL；本轮 runner 不打会覆盖 r2 的同名 zip，末行可能是 `zip_sha256=SKIPPED_TO_PROTECT_R2_ZIP`）
   - Codex EXIT：`C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\EXIT_S5d_A2.json`（先已 bak r2 FAIL 版；旗名按原 BRIEF，不是 A2_r3.json）
   - STATUS：`C:\Users\Administrator\echo_s5d_a2_r2\out_S5d\STATUS_ECHO_MERGE_S5d_A2.md`
   - gate 脚本：`C:\Users\Administrator\echo_s5d_a2_r2\runner\gate_s5d_a2_r3.py`（以实际跑的那份为准）
   - gate 日志：`runner\logs\gate_full_echo_S5d_A2_r3.log`、`gate_selftest_echo_S5d_A2_r3.log`、`echo_S5d_A2_r3.runner.log`、`codex_echo_S5d_A2_r3.err.log`
   - r2 zip 不得覆盖：`C:\Users\Administrator\echo_s5d_a2_r2\box_sync_echo_S5d_A2_r2.zip`
3. 拉回 box：`CopyToBox` 到 `/workspace/tasks/ECHO_MERGE/out_S5d/`（不要覆盖 A1 的 EXIT/STATUS/zip，不要覆盖 r2 zip `box_sync_echo_S5d_A2_r2.zip` 与其它 out_*）。新文件用 r3 名，或先 bak 再写。份盘重算 SHA，抽 1 项 evidence，回读 STATUS 中文 UTF-8。
4. 不部署、不推、不发群、不开块 B、不抢 MCP、不杀 G2。不报 Jarvis（由岗位收口报）。不把 r2 改口为 PASS，不开 Fin-only。
