你在公司 PC 的新工作目录做 006「裂巷救援」对照版实现。制作流程走 Codex。底座是本目录的研发编辑器 whitebox_editor.html，不要悄悄换回旧工程。

必读：BRIEF_CODEX_EDITOR_COMPARE.md、LEVEL_PLAN.md、WORDING.md、SOURCES.md。需要冻结数值或布局时再读 refs/ 下的 FREEZE_TECH_PLAN.md、TECH_PLAN.md（布局、墙段 ID、地贴以技术说明第 3 节为准，不另造坐标）、TECH_PLAN_v1_3.md、EFFECT_GOALS_v1_3.md、FINDINGS.md。

目标：从这份编辑器出发，做出可实拖的 006 对照包，按 LEVEL_PLAN 的操作表和空间表重做裂巷救援。编辑器默认打开的是移动城堡，不要把它当 006 动作样板，也不要把它当成已经满足干净录屏。编辑器没有 Rapier，导出主要是关卡 JSON 而不是现成 006 可玩包：缺什么就用最小改动补上，并写进缺口说明，不要假装没有。不要为迁就编辑器改已冻结的数值或玩法。

验收用原话，不要写得更严：
1. 转圈时角色身体要跟着动，不能只有铁链在甩。一眼能看出是人在带链转；只靠手臂、躯干不转不算过。不设转角度数门。不要写成「完整链弧」或「绕身一周才算过」。转圈不得挤到左侧长凳。
2. 握把发力甩开，有份量。
3. 沿用已批双门砸开 B-front（Z=−9.00 m），并从同一破口进房。K2_SKIN 全程可见。砸墙速度门 4 m/s 与冲量门 1.15 Ns 不得默改。

用词必须按 WORDING.md：甩是 U+7529，凳是 U+51F3。写「左侧长凳」，禁止「左侧长决」。

对照包 compare/006_v1.3_effect_3_playable.zip 只读，期望 SHA256 08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9，严禁改写、移动或覆盖。不要覆盖任何旧官方包。

方案尽量简单。不影响效果的细节不得停流程。广告侧要求（首 3 秒、投放体积、9:16）是次要的，不挡本对照版先做出来。

禁止 resume 01a22590-c1e7-7881-ac9d-6f3f2a06a391、01a224bc-c8ad-7000-8dbf-78571eb83b57 以及更早的 006 实现会话。不要改全局 config.toml。不要 danger-full-access，不要 bypass，不要 --resume。

官方 EXIT=PASS 只表示本趟包和证据已按 BRIEF 齐备，不等于效果已收口，也不等于已定稿。不要写「不得把此包交给浩洋」。

产物写在本工作目录：
- 可运行对照包（建议 006_editor_compare_playable.zip，并写明本地启动方式）
- STATUS_EDITOR_COMPARE.md（简体中文 UTF-8）
- EXIT_EDITOR_COMPARE.json：必须含 result（PASS 或 FAIL）、session、stage（EDITOR_COMPARE）、evidence 列表；每一项是 {"check","path","sha256"}，SHA 写全长。空 evidence 不能写 PASS。
- PACKAGE_GAPS_EDITOR_COMPARE.md：记下编辑器能力缺口与最小补法。

分层验证必须分开写：能生成、能跑、是否已在本机实拖过、效果是否收口、是否已定稿。不要混成一道门。本趟当前一步是做出可运行对照包并留下证据和缺口说明，不要自建例程，不要改只读材料，不要解锁机器。
