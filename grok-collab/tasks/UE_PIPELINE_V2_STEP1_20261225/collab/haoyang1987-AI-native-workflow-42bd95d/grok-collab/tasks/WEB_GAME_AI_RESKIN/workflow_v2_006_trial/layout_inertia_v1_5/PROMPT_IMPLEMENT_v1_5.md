你在公司 PC 的新工作目录做 006「裂巷救援」布局与操作 v1.5 实现。制作流程走 Codex。改写起点是本目录 official/006_v1.4_expand_combat_playable.zip 的只读拷贝，不要悄悄换成对照包、EFFECT_3、Mac 另包或更旧工程。不要写入 006_expand_combat_v1_4、006_editor_compare、EFFECT_3 核验目录或任何 007 目录。

必读：materials/BRIEF_IMPLEMENT_v1_5.md（派单正文）、materials/TECH_PLAN_v1_5.md、materials/CONFIG_V1_5_ADDENDUM.json、materials/LEVEL_PLAN_v1_5.md、materials/DECISIONS_v1_5.md、materials/WORDING.md。v1.4 契约正文不改：materials/TECH_PLAN_v1_4.md、materials/CONFIG_V1_4_ADDENDUM.json、materials/LEVEL_PLAN_v1_4.md、materials/DECISIONS_v1_4.md。需要旧尺度或双门时再读 materials/FREEZE_TECH_PLAN.md（只读不改写，当前冻结登记）及其备份 materials/FREEZE_TECH_PLAN.md.bak_v1.4，以及 materials/TECH_PLAN.md、materials/TECH_PLAN_v1_3.md、materials/CONFIG_APPROVED_SNAPSHOT.json。v1.5 只覆盖布局对标与操作输入；v1.4 未改的战斗、经济与物理仍认旧稿。不要读 TASK 历史来改已冻口径。不要把原片视频字节发送到模型会话或上传外部 AI。

浩洋 18:14 原话必须按原句执行：场景要靠近视频的布局，不是上一版的，还有就是操作规则上，只需要单摇杆移动就好，不需要单独操作铁球，铁球是靠移动的物理惯性模拟甩起来的。

布局主对标本目录 frames/orig/ 抽帧（尤其 orig_t00p00_open.png、orig_t07p00_inside_breached_room.png、orig_t35p00_later_art_layout.png）。不要拿 EFFECT_3 当布局或构图样板。第 3 节坐标与 C-boss 脚点已解冻，必须按原片重摆后交回新坐标表；不得把旧坐标继续写成已冻准绳。C-boss 仍在 C 房、面朝破口，不得与原骷髅、待救者、桌柱重叠。循环仍是 1 个开敞基地 + 纵向 3 间房。墙段 ID、房间角色和档位映射保持不变。

输入只保留 {x,z}。必须去掉独立甩球：空格、按住场景、第二摇杆、swing 位、按住驱动握把、甩球按钮。试玩摇杆随手指触点浮现，不固定位置。WASD 或方向键只映射为同一套移动，不能变成第二种甩球操作。铁球靠走位惯性甩起，松开摇杆后球链继续接受惯性与接触，不得在松手时被强制收回或冻结。「握把发力甩开」不再作为单独操作门，改看走位惯性能否把球甩开并仍有份量。转圈验收原话「身体跟着动，不能只有铁链在甩」须在只用单摇杆走位时成立。不得写成完整链弧或绕身一周才算过。转圈不得挤进左侧长凳（若长凳随布局移动，相对新位置仍成立）。

不得默改：半径 0.34/0.425/0.51 m、每档质量 2.80 kg、链长 2.16 m、门净宽 3.00 m、墙顶 2.40 m、梁下净高 2.30 m、砸墙/打怪双门 4 m/s 与 1.15 Ns、升棚 8/12 普通砖、容量 8/12/16、升球 10/12。墙上不挂血条。待救者不受击。不改成双球。8 段初档可破掉普通砖 24；B-front/B-back 要 2 档、C-front/C-back 要 3 档，掉高级砖 12。小怪 30 血，伤害 10/15/30，Boss 90 血掉 12 币，全图金币 48。救出 C 房须先清掉该房小怪和 Boss。3 档大球仍须能过 3.00 m 门洞。必须改门、改半径/质量/链长或改已批数值才能保住砸墙或打怪则停住交回，不得自行改这些项。发现技术说明有错则停止实现、交回修订，禁止静默回退。不要整份搬晨湾 schema.mjs / march/runtime.mjs。

用词必须按 materials/WORDING.md：甩=U+7529，凳=U+51F3。STATUS 写「左侧长凳」，禁止「长决」「甥」。

只读原件期望 SHA（复算后须一致，严禁改写）：
- official/006_v1.4_expand_combat_playable.zip SHA256 ae67c3ac354a4bfab2addd6ac59a5ef0cbf9f6852886e6572d3c6a0bac5b305f（11163607）
- 对照包 69445d927e77422a953f22bfe9d1b857c194ed20c4d1bbd17cff723ad51b6ea5 与 EFFECT_3 08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9 也不得覆盖。不要用 Mac 另包 351a1a2d…。

本轮先出包，不做桌面实拖，不要因屏保或桌面核验尚未可跑就整条停住，也不要解锁、关屏保或轮询。官方 EXIT=PASS 只表示能生成（及本机/工作副本能打开的证据若有）。能生成 ≠ 能跑 ≠ 桌面手拖 ≠ 效果定稿。不要把 CDP 探针写成手拖 RAN。不要把包发给浩洋。

禁止 resume：01a22bd1-1015-7532-bd12-dd38c69d390f、01a22b44-58d2-7952-9a11-827d963aff60、01a22590、01a224bc、01a2216d、01a22165、01a221c5、01a21d0f、01a21db6、01a21fac、01a21e20、01a220d8、01a21bbb、01a22267 及更早禁名单。必须全新会话。不要 danger-full-access，不要 bypass，不要 --resume。不要改全局 config.toml。不要改共享 TASK.md / 规则层。一律不得删除任何文件。

方案尽量简单。不影响效果的细节不得停流程。广告体积、9:16 录屏等次要，不挡交包。

产物写在本工作目录（不要覆盖 v1.4/对照包/EFFECT_3 原件或只读副本）：
- 可运行正式包：006_v1.5_layout_inertia_playable.zip（新 SHA）。Windows 与 Mac 都能解压启动（保留 Unix 属性，含 start.command 与 start.cmd），并在 STATUS 写明本地启动方式。
- STATUS_IMPLEMENT_v1_5.md（简体中文 UTF-8，无 BOM）。
- 重摆后的新坐标表（可独立文件，并在 STATUS 写明路径）。
- EXIT_IMPLEMENT_v1_5.json：必须含 result（PASS 或 FAIL）、session、stage（IMPLEMENT_v1_5_LAYOUT_INERTIA）、evidence 列表；每一项是 {"check","path","sha256"}，SHA 写全长。空 evidence 不能写 PASS。
HEADER 由 runner 实核后写，不必你改 runner 锁文件。

分层验证必须分开写：能生成、能跑、是否已在本机实拖过、效果是否收口、是否已定稿。不要混成一道门。FAIL/ASK 不自动重开。不要自建例程。不要给浩洋发消息。
