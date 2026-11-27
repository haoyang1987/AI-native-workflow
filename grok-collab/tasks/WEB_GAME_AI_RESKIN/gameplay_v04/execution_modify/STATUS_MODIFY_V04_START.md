# T-3 006 v0.4 MODIFY_V04 启动收据（入队，非改动完成）

本文件是 HEADER 实核后的启动收据，不是比例改动完成，更不是能玩、出包或录屏完成。本执行端未等完整改动或对照图，未自建例程，未启 T-2，未 resume 旧会话，未改写正式 EXIT_MODIFY / EXIT_VERIFY / EXIT_VERIFY_MAC，未写入 Mac 核验目录，未改 Mac 的 RUNNING.lock。父端须按下列唯一截止建立回退。

- 机器：BJQJPC-0853 / d812de87-cbd5-4df2-999c-d02ba6616ca1（connected）
- 工作区：C:\Users\Administrator\codex-runs\006_gameplay_v04_scale（未覆盖 006_gameplay_v03_T3_r2，未覆盖 v0.2）
- 新会话：01a21738-2150-7820-a0f6-b8f0ae06db6e（非 resume，不是 01a21712 / 01a2132e / 01a21690 / 01a21183）
- 官方 exe：C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe
- 版本：codex-cli 0.171.0-alpha.13.2（HEADER cli_version 一致）
- 路径说明：参考路径仍存在且可执行，含 sandbox-service。本机另已安装 26.1117.4957.0（0.171.0-alpha.13，亦含 sandbox-service）；26.1120.6357.0 的 Appx 状态为 Servicing。按授权采用仍存在的官方完整包 6357。未用缺 sandbox-service 的便携 exe。
- 启动参数：exec --ignore-user-config --skip-git-repo-check -s workspace-write -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -c windows.sandbox="elevated" -c project_doc_max_bytes=0；无 network_access 覆盖，无 danger-full-access，无 bypass，无 priority
- runner PID：51804（收据时存活，python.exe）
- Codex PID：19832（收据时存活，codex.exe）
- HEADER_OK：2026-11-26T17:38:07+08:00（Asia/Shanghai）
- 唯一 90 分钟截止：2026-11-26T19:08:07+08:00（Asia/Shanghai，自 HEADER_OK 起）
- 实核档位：gpt-6.2-astra / ultra / default；service_tier_rollout=default
- sandbox：workspace-write（network_access=false）；permission_profile=managed，含工作区 write；非 read-only，非 danger-full-access
- 短查：codex_modify_v04.err.log 0 字节；无 HEADER_MODIFY_V04_BLOCK / POLICY_BLOCK_MODIFY_V04
- 改前 SHA 一致：zip d848109d5b2b28067ea2520df80f72c63ac13071991c24f7e93381405f38b899；app/config.json 82b5c6442a70a293a0fcddb06b057b99671802dfb9bf43f2ea4fd404e9c5d4ed；BRIEF 入区时 b0df5b30e3776ecf2f580dff503bccf0a0fd61350afeba9ca60f4fff406cdb24；HEADER 后仅追加运行截止（公司 PC 为 CRLF），当前 SHA 7d8f43f55832a53a0881d9c2c852b0d07c3524844dc264f053aace2c1df11c2c
- 新 runner：runner\\run_modify_v04.py SHA 35991968411670922473447ecb6fdfc54a4201b2966ba229cc54aefd0f839674；runner\\start_modify_v04.ps1 SHA 33ab0037a1d612ba91dda1445afd1124e3c92275043cb67a11bcf75fb5a22e12。旧 VERIFY/DIAGNOSE/MODIFY runner 未改。
- 锁：Box RUNNING_V04.lock 与公司 PC 工作目录 RUNNING.lock / RUNNING_V04.lock，stage=MODIFY_V04 hop=1，pid=51804，codex_pid=19832。Box 上 WEB_GAME_AI_RESKIN/RUNNING.lock（VERIFY_MAC，会话 01a21712）未动，SHA 仍为 0684645828122821bb268000a0b1a8d33d7c2d23a33fe6217dcebfd8101505a6。
- HEADER_MODIFY_V04.json SHA cba06d2604941e122aa80feeaa8008a95f1047dca10af1a6b480937321446d11
- 授权：Jarvis 会话 5e70bd5f-a81f-454e-ae5d-468c4aafcecc，选择卡 position 6965，浩洋选定「加回高参照，墙和仓棚也加高」；选卡前口头反馈 position 6934；父端 ReadTranscript 核见
