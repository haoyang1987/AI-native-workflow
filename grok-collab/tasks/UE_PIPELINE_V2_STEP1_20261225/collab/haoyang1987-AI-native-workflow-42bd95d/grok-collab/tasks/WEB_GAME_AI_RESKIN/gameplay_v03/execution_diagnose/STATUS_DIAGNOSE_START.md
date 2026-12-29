# T-3 006 v0.3 DIAGNOSE 启动收据（入队，非诊断完成）

本文件是 HEADER 实核后的启动收据，不是诊断结论，更不是能玩、出包或录屏完成。本执行端未等完整诊断，未自建例程，未轮询收口，未启 T-2，未 resume 旧 VERIFY，未改写正式 EXIT_MODIFY / EXIT_VERIFY。父端须按下列唯一截止建立回退并交 Jarvis。

- 机器：BJQJPC-0853 / d812de87-cbd5-4df2-999c-d02ba6616ca1（connected）
- 工作区：C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2
- 新会话：01a21690-6238-7802-8833-26732f344957（非 resume，不是 01a2132e-7901-7de0-81b1-5f3796ac5fef）
- 官方 exe：C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.6357.0_x64__2p2nqsd0c76g0\app\resources\codex.exe
- 版本：codex-cli 0.171.0-alpha.13.2（HEADER cli_version 一致）
- 路径说明：先前核过的 26.1120.5083.0 包已不在。本机现有官方 WindowsApps：已安装 26.1117.4957.0（0.171.0-alpha.13，含 sandbox-service）；磁盘上另有 26.1120.6357.0（同为 0.171.0-alpha.13.2，含 sandbox-service，Appx 状态为 Servicing/Staged）。按授权“以目标机实际存在路径为准”采用 6357。未用 AppData Local bin。
- 启动参数：exec --ignore-user-config --skip-git-repo-check -s workspace-write -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -c windows.sandbox="elevated" -c project_doc_max_bytes=0；无 network_access 覆盖，无 danger-full-access，无 bypass，无 priority
- runner PID：57816（收据时存活）
- Codex PID：47448（收据时存活）
- HEADER_OK：2026-11-26T14:34:54+08:00（Asia/Shanghai）
- 唯一 90 分钟截止：2026-11-26T16:04:54+08:00（Asia/Shanghai，自 HEADER_OK 起，禁止撒擀）
- 实核档位：gpt-6.2-astra / ultra / default；service_tier_rollout=default
- sandbox：workspace-write（network_access=false）；permission_profile=managed，含工作区 write；非 read-only，非 danger-full-access
- 短查：codex_diagnose.err.log 0 字节；无 HEADER_DIAGNOSE_BLOCK / POLICY_BLOCK_DIAGNOSE；BRIEF.md 读取 exit_code=0；其后一条 exit_code=1 为 rg --files evidence_verify，似为 rg 不在 PATH，不是 CreateProcess 拒绝
- BRIEF 备份：传入 DIAGNOSE BRIEF 前已原样备份 BRIEF_VERIFY.md，SHA c6b3329fd8adf20599c2b65602079716670e9de59c6644008c93e26a447e1965；另保留 APPROVAL_VERIFY.json SHA ba0137e2ff9c557a2e828b968f844c2ca30a9c766187d1cc7ad11ed07dedfb06
- DIAGNOSE BRIEF 入区时 SHA 4b7173999cee1e2ea651d3f2fb7fea92ef787792339c4857e8accab5b0a3268d；HEADER 后仅追加运行截止，当前 SHA 330fe10c0b447b9473892d6589b932f4ecd0452bfad478520487a2a523172b3a
- 新 runner：runner\\run_diagnose.py SHA a00650df40677c731f73e8da2db5c791d6ca01611382cf5f83c5b3b7cd2d44a2；runner\\start_diagnose.ps1 SHA 8e39e164298a641ec2cc0e20492b3dda773e83a44c5553a63efde94f1b0e872a
- 旧 run_modify.py 未改：SHA a1dbffd8e22a694e288f0f6cf337883e8ac539aec3701a2cf0facd16235b9f74
- 旧 run_verify.py 未改：SHA 54a062043542776d4e10b1566bf85502ea5a87e72de51f191518ef519612a9c3
- 旧正式 EXIT 仍未改写：EXIT_MODIFY.json SHA 75cb1a93e5a84a3389f5ce08ca128bdf68ce8b6943bf315ffcbf941b136b6ba1；EXIT_VERIFY.json SHA 545ec17ddf8cb2916dd4262e9d7bc6d3d9a8cfcbef2e7de140788bbe73b31ff2
- 批准快照未改：CONFIG_APPROVED_SNAPSHOT.json SHA 90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e
- 启动前工作区无 RUNNING.lock；本阶段锁 stage=DIAGNOSE hop=1。box 上 WEB_GAME_AI_RESKIN/RUNNING.lock（K2_SKIN/Mac）未动。
- HEADER_DIAGNOSE.json SHA b4a0f1ac4a62a17f9683f44c15204d569321a45f400f0e3babf2c443eda19f61
- 授权：Jarvis 会话 5e70bd5f-a81f-454e-ae5d-468c4aafcecc，问题卡 position 6824，浩洋选择「先在公司 PC 排查 Chrome/Edge 的 GPU 崩溃，修好后只重做核验」；父端 ReadTranscript 核见
