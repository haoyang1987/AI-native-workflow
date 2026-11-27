# T-3 006 v0.3 VERIFY_MAC 启动收据（入队，非核验完成）

本文件是 HEADER 实核后的启动收据，不是能玩结论，不是出包或录屏完成。本执行端未等完整核验，未自建例程，未轮询收口，未启 T-2，未改已批数值，未重开制作，未换回公司 PC，未改写正式 EXIT_MODIFY.json / EXIT_VERIFY.json。父端须按下列唯一截止建立回退并交 Jarvis。

- 机器：HaoyangMacBook Pro / `1c4e281f-300d-4b31-ae1e-6f044a08cd59`（connected）
- 可写工作目录：`/Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03/verify_mac/`
- 包（只读）：`/Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03/app/`，BUILD `006-v0.3-5e9a02611304cdf9`
- 会话：`01a21712-3dba-7711-8144-63918b931be0`（新会话，非 resume；不是 01a2132e / 01a21690 / 01a21183）
- Codex 路径：`/Users/zhaohaoyang/.local/bin/codex`
- 版本：`codex-cli 0.169.0`（HEADER `OpenAI Codex v0.169.0` 一致）
- 启动参数：`exec -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -s workspace-write --skip-git-repo-check`；无 windows.sandbox，无 danger-full-access，无 bypass，无 priority，未改全局 config.toml
- runner PID：41881（收据时存活，PPID=1）
- Codex PID：41946（收据时存活）
- HEADER_OK：2026-11-26T16:56:46+08:00（Asia/Shanghai）
- 唯一 90 分钟截止：2026-11-26T18:26:46+08:00（Asia/Shanghai，自 HEADER_OK 起）
- 实核档位：gpt-6.2-astra / ultra / default（service_tier 来自 rollout）
- sandbox：`workspace-write [workdir, /tmp, $TMPDIR]`；工作目录可写；非 read-only，非 danger-full-access
- BRIEF：入区原文 SHA `169b0c67d5f2662bcb1f8bd01a03ac1d141463cccbcedaeb1dec03d25980b505`；HEADER 后仅追加运行截止，当前 SHA `4b6993284d6176c027a7ce2503f85e615e90d32cd4546cc88f576bae18873476`
- 授权文件未改：APPROVAL `8dc833e0ff33f178fffe64c53c6f5a5d6a6d2ad1f8b87395ef40576f8beedc12`；PROMPT `7a8045d3fd92e51d01dedd2735f6c20ef8c938c39bb740374983889a6972a9d6`；快照 `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`；验收口径 `950cfeadd414648690f56552aa25788781567524389aaaa3d06bea94a0c73ef9`
- 新 runner：`runner/run_verify_mac.sh` SHA `edb0a616fd0d19c132ea25ac0915bf3c97d3579d5ed83f6afc86e9356c6e3681`；未改旧 `run_modify.py` / `run_verify.py`
- app 文件 SHA 仍未变：config.json `82b5c6442a70a293a0fcddb06b057b99671802dfb9bf43f2ea4fd404e9c5d4ed`；serve.mjs `092f9d10fe06afacc6a3ad10b3a3aaf15c2c57855f81af4e88fdcd5e7900dced`；index.html `ac9b76d8777e070c35148f54793094b41714cd35c1370b3f7dd70bbdeb083e8d`；src/version.js `11d775874f5febba103c782246e41dab3e54f58f1d779727035d7beb2daa00da`；src/main.js `25e08924eb0562985087a5f4fc2f14931be3adf872b17b98a7ac0b03f460c028`；zip `d848109d5b2b28067ea2520df80f72c63ac13071991c24f7e93381405f38b899`
- 旧锁：Box `RUNNING.lock` 为 2026-11-25 K2_SKIN 锁（session `01a21183-1952-73e0-a5c8-a4a4b260f731`，runner 83082 / Codex 83114）。已在 Mac 确认两 PID 已死，原样备份为 `/workspace/tasks/WEB_GAME_AI_RESKIN/RUNNING.lock.stale_k2skin_20261126_165250`（SHA `d05eb7d7c7def43f8b1e0ef9dcdc54f34cbd6379d2e0d79005545b9a28562412`），再上本阶段锁 `stage=VERIFY_MAC hop=1`。启动前 Mac `verify_mac` 目录无活锁。另有无关陈旧锁 `NETPUB_GATE_COURSE/RUNNING.lock`（pid 12940 已死），未接管。
- 未覆盖 v0.2 目录。
- 授权：Jarvis 会话 `5e70bd5f-a81f-454e-ae5d-468c4aafcecc` position 6482「先核验现状，确认能玩再出包录屏。」；position 6914「别诊断了，继续推进吧」。父端已 ReadTranscript 核见。
