# T-3 006 v0.3 VERIFY 启动收据（入队，非核验完成）

本文件是 HEADER 实核后的启动收据，不是能玩结论，不是出包或录屏完成。本执行端未等完整核验，未自建例程，未轮询收口，未启 T-2，未改写正式 EXIT_MODIFY。父端须按下列唯一截止建立回退并交 Jarvis。

- 机器：BJQJPC-0853 / d812de87-cbd5-4df2-999c-d02ba6616ca1（connected）
- 工作区：C:\Users\Administrator\codex-runs\006_gameplay_v03_T3_r2
- 会话：01a2132e-7901-7de0-81b1-5f3796ac5fef（新会话，非 resume）
- 官方 exe：C:\Program Files\WindowsApps\OpenAI.Codex_26.1120.5083.0_x64__2p2nqsd0c76g0\app\resources\codex.exe
- 版本：codex-cli 0.171.0-alpha.13.2（HEADER cli_version 一致）
- 启动参数：exec --ignore-user-config --skip-git-repo-check -s workspace-write -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -c windows.sandbox="elevated" -c project_doc_max_bytes=0；无 network_access 覆盖，无 danger-full-access，无 bypass，无 priority
- runner PID：31844（收据时存活）
- Codex PID：24824（收据时存活）
- HEADER_OK：2026-11-25T22:49:06+08:00（Asia/Shanghai）
- 唯一 90 分钟截止：2026-11-26T00:19:06+08:00（Asia/Shanghai，自 HEADER_OK 起，禁止撒擀）
- 实核档位：gpt-6.2-astra / ultra / default；service_tier_rollout=default
- sandbox：workspace-write（network_access=false）；permission_profile=managed，含工作区 write；非 read-only，非 danger-full-access
- 短查：codex_verify.err.log 0 字节；无 HEADER_VERIFY_BLOCK / POLICY_BLOCK_VERIFY；BRIEF 等读取 exit_code=0；一条后续命令 exit_code=1 似为 rg 不在 PATH，不是 CreateProcess 拒绝
- BRIEF 备份：传到 VERIFY BRIEF 前已原样备份 BRIEF_MODIFY_r2.md，SHA 46c1a8fc263d88a513a6f51ec8a54f8a3b73a5cb288f8599eaefad8824850d37；额外保留 APPROVAL_MODIFY_r2.json SHA ab815148a6ebf3da47791d05019aeef787026c7fe662036f3f3716b374734d6c
- VERIFY BRIEF 入区时 SHA 9807960f8762eb52164d264b603d5c09b3ae627bbb423c91aa008a8fdd913ab0；HEADER 后仅追加运行截止，当前 SHA 8b26d8cb9ed775309ee12318c5ff5ff46ccc321fbc2a17203f70e90c6e2366f6
- 新 runner：runner\run_verify.py SHA 54a062043542776d4e10b1566bf85502ea5a87e72de51f191518ef519612a9c3；runner\start_verify.ps1 SHA 7d047e6b7c093c8511e779b07de340af933a8dcab2df6e7ba58e6b612d07db0b
- 旧 run_modify.py 未改：SHA a1dbffd8e22a694e288f0f6cf337883e8ac539aec3701a2cf0facd16235b9f74
- 旧正式 EXIT 仍未改写：EXIT_MODIFY.json SHA 75cb1a93e5a84a3389f5ce08ca128bdf68ce8b6943bf315ffcbf941b136b6ba1；EXIT_MODIFY.codex_before_runner_fail.json SHA d6b436f4210e29b223a922d3198c2bbfb550718b58ce08c392aa73b295229279
- 批准快照未改：CONFIG_APPROVED_SNAPSHOT.json SHA 90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e
- 启动前无 RUNNING.lock，上次 runner 58984 / Codex 20640 已不在；本阶段锁 stage=VERIFY hop=1
- HEADER_VERIFY.json SHA e57b23dc2c721ffcdde16edd9abb10c59ba575e836cc93f0f11adc45de42c99d
- 授权：Jarvis 会话 5e70bd5f-a81f-454e-ae5d-468c4aafcecc，问题卡 position 6482（展示 2026-11-25T14:12:15.479Z），浩洋选择「先核验现状，确认能玩再出包录屏」；父端 ReadTranscript 核见
