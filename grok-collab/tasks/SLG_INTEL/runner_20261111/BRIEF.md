# BRIEF · SLG_INTEL P0 日报 2026-11-11（UX 派，hop=1）
- 目标：08:45 Asia/Shanghai 前产出 reports\slg_intel_20261111.md（简体中文 UTF-8），七节齐全。
- 执行机：公司 PC BJQJPC-0853；工作根 C:\Users\Administrator\slg_intel\run_20261111（下称 RD）。
- 输入（只读，在 RD\inputs）：filter_rules.yaml（SHA 687c8b0c480663e50427304bfc3f8321ec8da3d5ee8f323f7886effdfdc29fb2）、sources.yaml（SHA ac70fa4a38d063c73a863215f389091a116f66312559733c6bf561ba97e40967）、competitor_watchlist_v1.csv（分区=监测清单 30 款 + 自家对照组 Tiles Survive!；候选区/超额移出不抓）、creator_sources_v1.csv（只用 优先级=P0 且免登录：YouTube RSS / X 公开页 / TapTap 公开榜单）、plan_v2_s2_s4.md（§2 统一条目格式与源表、§3 筛选、§4 日报七节格式）、UX_theory_checklist.md、RULES_AGENTS_S6.md。
- 阶段 A 抓取（gpt-6.1-sol max）：prompt_fetch.txt → EXIT_fetch.json。
- 阶段 B 筛选成稿（gpt-6-astra max）：prompt_write.txt → EXIT_write.json。
- 禁止：任何登录态源（adclaw/Sensor Tower 账号、小红书、AGG、UX Insights、Datalens、飞书）P0 不接，日报写「未采」；不下载视频；不发帖/不提交/不上传/不发消息；不改 inputs；priority 不开；0 编造（没有链接写「未核实」）。
- EXIT 格式：{"result":"PASS|FAIL","session":"...","stage":"...","evidence":[{"check":"...","path":"绝对路径","sha256":"全长小写"}],"notes":"..."}；runner 重算校验。
