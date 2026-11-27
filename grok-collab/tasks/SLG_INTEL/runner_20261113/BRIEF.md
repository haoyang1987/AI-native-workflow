# BRIEF · SLG_INTEL P0 日报 2026-11-13（UX 派，hop=1，试跑第 3/3 天）
- 目标：08:45 Asia/Shanghai 前产出两份简体中文 UTF-8 文件：RD\reports\slg_intel_20261113.md（正文，3～5 张 4 行卡或一句「今日无重点」）与 RD\reports\slg_intel_20261113_appendix.md（附录六节）。版式见 inputs\FORMAT_v2.md（取代 plan_v2 §4 七节正文）。本阶段截止 08:38 Asia/Shanghai。
- 执行机：公司 PC BJQJPC-0853；工作根 C:\Users\Administrator\slg_intel\run_20261113（下称 RD）。
- 输入（只读，在 RD\inputs）：filter_rules.yaml（SHA 687c8b0c480663e50427304bfc3f8321ec8da3d5ee8f323f7886effdfdc29fb2，相对昨日未变）、sources.yaml v0.2（SHA c52d2ffc2950767d6e57b045c407062f0332c3fe9c9ba2df36c7a905cd45e41e，相对昨日未变，按砍源跑）、competitor_watchlist_v1.csv（分区=监测清单 30 款 + 自家对照组 Tiles Survive!）、creator_sources_v1.csv（只用优先级=P0 且免登录；跳过 sources.yaml 的 creators_disabled：TapTap 安卓预约榜、Apk Gaming、Deconstructor of Fun）、plan_v2_s2_s4.md（只用 §2 条目格式与 §3 筛选；§4 正文已作废）、FORMAT_v2.md、UX_theory_checklist.md、RULES_AGENTS_S6.md。
- 昨日基线（只读，勿改）：C:\Users\Administrator\slg_intel\run_20261112\work\raw\store_public\20261112.jsonl，以及同目录 creator_play\20261112.jsonl（去重用）。
- 阶段 A 抓取（gpt-6.1-sol max）：prompt_fetch.txt → EXIT_fetch.json。
- 阶段 B 筛选成稿（gpt-6-astra max）：prompt_write.txt → EXIT_write.json。
- 禁止：enabled:false 的源与 creators_disabled 一律不抓；登录态源（adclaw/Sensor Tower 账号、小红书、AGG、UX Insights、Datalens、飞书）P0 不接，附录写「未采」；收入/榜单/在投素材不自己抓，需要时写「见飞书周报」；不下载视频；不发帖/不提交/不上传/不发消息；不改 inputs 与昨日 run；priority 不开；0 编造（没有链接写「未核实」）。
- EXIT 格式：{"result":"PASS|FAIL","session":"...","stage":"...","evidence":[{"check":"...","path":"绝对路径","sha256":"全长小写"}],"notes":"..."}；runner 重算校验。只读 AGENTS §6 + BRIEF + 本包 inputs，不读 TASK 历史。
