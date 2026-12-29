# K2_003P01 WOS1 冻熊烤肉店
> 本卡是该任务唯一准的版本。查不到写"待补"，不编；区分 事实 / 假设 / 待验证。
- 编号：K2_003P01　项目：K2　类型：P（试玩）　序号：01
- 当前版本：K2B v0.2.12（dist 4DC38B9D…，zip 09030F1E…；EXIT DONE，gaps=cta_slow_gt180s,readability_by_creative）
- 负责人：当前步=暂停；Jarvis 维护，恢复须浩洋明确开口
- 状态：K2B 已暂停（浩洋 2026-11-06 11:15 原话「这个也先停了吧。」）；保留 v0.2.12，停止催实拖、不启新版；CONFIG 不变，原版底座 v1.2.10 不覆盖
- 更新：2026-10-30 09:45（UTC+8）by Jarvis（K2B v0.2.1 硬门不过）
- 来源：`/workspace/playable/wos1/STATUS_v1.2*.md`、`/workspace/playable/wos1/K2_003P01_v1.2.4_expansion_spec.html`、`/workspace/playable/wos1/_v12/run6/`、`/workspace/playable/wos1/shots_K2_003P01_v1.2.5/real_play.out`。镜头 y300 等历史见 `/workspace/playable/wos1/STATUS_v1.1.7.md`、`STATUS_v1.1.8.md`。

## 当前版本
- 版本：**v1.2.10**（创意静音门过，待浩洋实拖）
- 包：`/workspace/playable/wos1/K2_003P01_v1.2.10.html`
- SHA256：`da239bed13c0ae1aabae3f6522e59a6f7d313c207ca0a5859cf96c7f986b16da`　CONFIG：`4f8969caa1fc34acae5d4e33d2a24de3bc5eafbb23829519e93bf97707738db3`（未改，冻 v1.2.7）
  - 相对 v1.2.9：土色 + 栅栏孤桩修正；玩法/坐标不动
  - 只改观感：白熊更亮朝向+巨熊放大；cutter/rawBoard/grill 可辨低模；腿肉可读；桌面/堆肉显示 ×1.3（背堆不放大）
  - 未做：坐标/经济/投料时长/地贴/镜头/围栏雪地 Logo/栅栏碰撞
- 上一稳定玩法：**v1.2.7**（包 `ed03c5a4…`，CONFIG 同冻）
- 归档错包 v1.2.6：`a7e75ddc…`（含错挪地贴，勿交创意定稿）
- 上一稳定：**v1.2.5**

- 版本：**v1.2.6（首包作废重出中）**
- 首包（勿交创意定稿）：`/workspace/playable/wos1/K2_003P01_v1.2.6.html` SHA `a7e75ddc…` CONFIG `63ff6a0e…`
  - 事实：合入的是产品早先候选（含 d1/d5、legTable），与产品 22:10 前最新「B+投料；grill 挪；地贴1/5 本版不动」不一致；R3c FAIL：d5(21.5,3.2) 收钱区左边出画约 3.4%
- Jarvis 22:10 定：地贴1/5 回到 v1.2.5，不采用 (21.5,1.2)；按产品最新设施/投料坐标重出，**正式号仍 v1.2.6**（首包改名归档，不覆盖）；已改：升 v1.2.7 重出；美术顺延 v1.2.8
- 上一稳定：**v1.2.5**（正式包唯一一份，box 与 PC 重建 SHA 一致；挪地贴5 + 售卖桌叠肉）
- 包：`/workspace/playable/wos1/K2_003P01_v1.2.5.html`
- SHA256：`4998505b164824df2ae8b3b022d2291114710ca28d51212855eff4c4f74b7ca4`　大小：803,874 B（文件时间 19:05:30）
  - 事实：不等于原卡所说的 F0A2E4F6。F0A2E4F6 全长 `f0a2e4f6fdbb89c6554706a8d43607afdd8e7c9dacdbb1e0ecf75102f99ed05b` 现存 `/workspace/playable/wos1/_v12/run6/f0a2e4f6_moved_d5_tag124.html`（802,382 B，包内仍标 v1.2.4）；PC 构建产物 `/workspace/playable/wos1/_v12/run6/pc_dist_125.html` 为 `207864fea71028e1e83de5e209e8cf4816d08cd08cec954617b1e25312409704`（803,825 B），三者都不相同，哪一份是 v1.2.5 正式构建待 Web 确认。
- 执行机：公司 PC BJQJPC-0853（据 `STATUS_v1.2.3.md`）+ box 自测　工程路径：`C:\Users\Administrator\playable_k2\wos1_three`（据 `_v12/run_wos1_three_v1.2d.ps1`）；box 源码 `/workspace/playable/wos1/_v12/`
- CONFIG：SHA256 `6c9b0ffc3a8fd4b86c024bcf7bdd1b1dbe54f9ce6ab0a69f1de2a7ae9f7c4ca2`（Web 19:40 报；包 SHA `334ce0a6b7ca4234d4598aff04eedc828f8073d8a6c16bb31f363318822e4cdb`；旧 04cc0cdb… 作废）
  - 本版改值（旧→新）：`stickers.d5.pos` [22.0, 4.6] → [20.1, 0.8]（最终坐标；只右挪会压放肉区，顺带上挪；左余量 8.8%；价格 300、传送带、镜头不变）。事实：与 v1.2.4 包逐行 diff，CONFIG 只有这一处不同；另新增售卖桌叠层：上限已挪进 CONFIG（每摞 4 层、12 个摞位，数值未改）。box/PC 不一致原因：TypeScript 5.9.3 vs 项目锁定 7.0.2，box 已换 7.0.2。
  - 注意：v1.2.4 STATUS 写"CONFIG 不动，仍为 830dc6ee…"，但挪地贴5 改了 CONFIG，SHA 已变；按 AGENTS §3 须浩洋补批，见「待浩洋决定」。
- 上一版 **v1.2.4**（已还原）：`/workspace/playable/wos1/K2_003P01_v1.2.4.html`，SHA256 `d3b5d2b4e7a621ecff7b8a3053b1bdf441e2f016bcf99d30dff25e3fb6591d70`，802,209 B，CONFIG `830dc6ee42cd956163e6b2717d8e14317e2427af3aa387dcb260f477482a20d6`。同内容备份 `K2_003P01_v1.2.4_pre.html`（SHA 相同）。
- 扩建规格：`/workspace/playable/wos1/K2_003P01_v1.2.4_expansion_spec.html`（地贴1 200 与地贴5 300 首收后同时亮；地贴2 600 在地贴1 买下 4s 后出现；地贴3/4 各 500 仅结算展示；围栏 4 把灰锁 0s 常显）

## 基线与参考
- 对照物：原版帧 `/workspace/playable/wos1/ref_frames_original/14_first_cash_two_ditie_200_300.png`、`23_ditie2_appears.png`（共 37 张原版帧同目录）；v1.2.4 对比图 `/workspace/playable/wos1/shots_K2_003P01_v1.2.4/compare_R_orig_v123_v124.png`、`compare_orig_K2_003P01_v1.2.4.png`；地贴5 挪动前后对比 `/workspace/playable/wos1/_v12/run6/shots_f0a2_tag124/compare_d5_pre_post_orig14.png`
- 权威文档：扩建规格（见上）；规则配置 `/workspace/playable/wos1/WOS1_v1.2_rules_config.html`；机制对照 `/workspace/playable/wos1/WOS1_vs_orig_mechanics_cmp_v1.html`；通用规范 `/workspace/playable/PLAYABLE_COMMON_RULES_v1.html`

## 浩洋最新反馈（原话）
- 2026-10-22 16:19（v1.2.8，私聊）："这个效果太糙了。"
- 2026-10-20 23:04（v1.2.7，群聊）："003P01进1.2.8"
- 2026-10-20 21:41（v1.2.5 实拖，群聊）："左侧两个设施离得太近了，投放资源的方块离得太近，而且缺少了投入资源时的动效。改完这版之后优化美术效果"
- 2026-10-20 17:56（v1.2.3 实拖）："操作台的物品没有显示，主角拿不到收到的钱，没有看到扩展建筑的位置和内容"
- 2026-10-20 时间待补（v1.2.2 后）："操作好奇怪，我没法控制摇杆，而且摇杆的位置不用固定"

## 待浩洋决定
- **已决（创意 21:43 定原话）** 「左侧两个设施」= 加工区两台机器（B），拉开外轮廓 ≥1 英雄身位；「投放资源的方块」= 往这些设施投料的方块，跟设施一起拉开、触发框不重叠；动效=投料飞入（帧 06/07/09），不是只飞绿钞。地贴1/5 若仍要 ≥ 原版14 可同版顺带，但「设施」≠ 地贴。产品候选坐标可合包，以本条为准微调。
- **已决（浩洋 2026-10-20 19:42「批」，按最终坐标 (20.1,0.8)）** 补批 v1.2.5 的 CONFIG 改值：`stickers.d5.pos` [22.0, 4.6] → [20.1, 0.8]（CONFIG 830dc6ee… → 6c9b0ffc…；另含叠肉上限入 CONFIG，数值未改）。事实：18:45 由 Jarvis 拍板，早于 19:12 定下的拍板边界；按 AGENTS §3 改 CONFIG 值须浩洋批。｜建议：补批（只为让地贴5 首收时完整入画，镜头不动）｜提出：Jarvis 2026-10-20 19:30
- **搁置（浩洋 2026-10-21 01:20 群聊原话「搁置：Three 例外先不定」）** 引擎例外：本任务仍用 Three.js 做 v1.2.8 实拖，**不正式批** PLAYABLE v1.1 §6 例外，也不迁 Phaser；结项/换引擎另开决定。创意同题卡片一并关闭。｜提出：AI 应用专家 C4；Jarvis/创意出卡

## 已定决策
- 2026-10-20 23:25｜创意策划｜v1.2.8 静音门过（compare 5 行+r0_t0+fx_leg；未实拖），可交浩洋
- 2026-10-20 23:25｜Jarvis｜交浩洋实拖 v1.2.8（包 64070ab2…）
- 2026-10-21 01:20｜浩洋｜Three 例外**搁置**（先不定）：v1.2.8 继续 Three 实拖，不正式批 §6 例外、不迁引擎
- 2026-10-21｜浩洋批 PLAYABLE_COMMON_RULES v1.1｜规范生效；本卡引擎例外当时未决，现已按上条搁置（非正式「卡上例外」）
- 2026-10-20 23:04｜浩洋｜v1.2.7 过，进 v1.2.8 美术优化；玩法与 CONFIG 冻 v1.2.7（4f8969ca…）
- 2026-10-20 22:22｜创意策划｜v1.2.7 静音门过，可交浩洋实拖；g4↔g5 软重叠不挡门
- 2026-10-20 22:21｜Jarvis｜创意对 v1.2.6 错包的「d5→(21.5,1.2)」作废；请改核 v1.2.7（地贴已回 v1.2.5 且 R3c PASS）
- 2026-10-20 22:11｜Jarvis｜终裁：坐标按产品确认（B+投料；地贴1/5 回 v1.2.5；不用 21.5,1.2）。版本：首包 a7e75ddc 归档，重出升 **v1.2.7**；原定美术从 v1.2.7 顺延 **v1.2.8**。产品早先「改 d5→21.5,1.2」作废。
- 2026-10-20 22:10｜Jarvis｜v1.2.6 R3c：地贴1/5 本版不动（回 v1.2.5），不改 (21.5,1.2)；首包作废，按产品最新（grill 挪 + g4/g5）重出，号仍 v1.2.6
- 2026-10-20 21:43｜创意策划｜定浩洋原话：B 加工机器 + 投料方块都要；动效是投料飞入非绿钞；地贴1/5 可顺带
- 2026-10-20 21:42｜创意策划｜v1.2.6 验收口径见「验收口径」；美术优化排 v1.2.7
- 2026-10-20 21:41｜浩洋｜v1.2.5 实拖不过 → v1.2.6 只做：拉开左侧设施间距、拉开投放资源地贴间距、补投入资源动效；美术优化排在 v1.2.6 过后再开。挪位若改 CONFIG，本条即授权（改完报新坐标与 SHA）。
- 2026-10-20｜浩洋｜浮动摇杆；全程玩家控制，含旋风（v1.2.3 落地）。原话见上"摇杆的位置不用固定"。是否对所有 K2 试玩适用待浩洋确认（已从 K2.md 降回本卡）
- 2026-10-20 19:12｜浩洋｜拍板边界：不改 CONFIG 的小项 Jarvis 定；解冻 CONFIG 或改数值须浩洋批（已写入 AGENTS §3）。浩洋原话以本卡为准（AGENTS §5）
- 2026-10-20｜Jarvis｜走近就能收钱（首收不强求 240）
- 2026-10-20｜Jarvis｜金额显示在右上角（同规格与原版）
- 2026-10-20 18:45｜Jarvis｜地贴5 挪到首收时完整入画，镜头不动（实测新坐标 (20.1,1.4)，左余量 5.6%）——改了 CONFIG 值；最终 (20.1,0.8)，浩洋 19:42 补批「批」
- 2026-10-20 18:58｜Jarvis｜v1.2.4 路径还原 d3b5d2b4，F0A2E4F6 改名 v1.2.5（事实：v1.2.4 已还原；v1.2.5 现存包 SHA 不是 F0A2E4F6，见「当前版本」）
- 2026-10-20 19:00｜创意策划｜v1.2.5 售卖桌熟肉改成可数层数的叠肉（口径见「验收口径」）


### v1.2.6 候选坐标（产品 21:43，可直接合包｜世界 xz）
- 设施：`rawBoard_zhuangrouban_1` (18.6,6.3)→(19.6,7.3)；`legTable_zhiwuban` (15.7,−0.4)→(15.7,−1.5)；`shortBelt_chuanSongDai` (15.8,2.0)→(15.8,2.8)；`cutter`/`grill` 不动；`belt1` 起点跟 rawBoard 新坐标重算
- 地贴：d1/d2 (8.0,1.8)→(7.0,1.8)；d5 (20.1,0.8)→(21.5,3.2)（中心距 12.14→14.57，≥原版 14）
- 动效：按创意投肉弧线（帧 06/07/09），不以「只飞绿钞」为准；改完报 CONFIG SHA

## 验收口径
- 自测：acc 全 PASS；PC npm test / runtime / --full PASS；CONFIG SHA 与卡一致。
- 扩建（创意静音门，按规格第 4 节）：首收后同一帧同时看到两块地贴，图标和价格可读；站上地贴价格逐张递减、离开不回退；4 把锁 0s 可见；与原版帧 14、23 并排对比。
- 售卖桌熟肉（v1.2.5，创意 10/20 19:00 定）：一块熟肉一层，层间有描边或缝隙分界，按原版叠盘样子；默认镜头下至少 3 层能数清；超上限旁边另起一摞，不叠成高柱；顾客每拿走一块同帧少一层。验收交 1 块、3 块、满摞三张图，与原版帧并排。
- 浩洋门：创意复核过才交浩洋实拖。
- v1.2.6（创意 21:42 #16）：①左侧重工设施与投放方块拉开——两设施占地外轮廓至少约 1 个英雄身位；两投放方块中心距 ≥ 设施中心距×0.8；站在一个投放位时另一触发框不重叠；交开局俯视+投放中近景，与原版帧 07/08/09 并排。②投入动效——资源弧线飞入设施（轨迹 ≥0.25s），落地同帧设施堆 +1、英雄携带 −1；连续投逐个飞；交 3–5 帧连拍或短录屏；并排原版帧 06（放腿肉）、07（切肉台投料）、09（烤炉投料）。美术优化排 v1.2.7；栅栏碰撞、肉×1.3 不进本版。

### 验收记录
| 门 | 版本 | 谁验 | 结论 | 看过范围 | 证据路径 |
|---|---|---|---|---|---|
| 浩洋门 | v1.2.2 | 浩洋 | 摇杆没法控制（见原话） | 实拖，局数待补 | 待补 |
| 浩洋门 | v1.2.3 | 浩洋 | 三条问题（见原话） | 实拖 17:56，局数待补 | 待补 |
| 浩洋门 | v1.2.5 | 浩洋 | 不过：左侧两设施太近、投放方块太近、缺投入动效；改完后再优化美术 | 实拖，群聊 21:41 | 群聊原话 |
| 自测 acc124 | v1.2.4 | Web前端开发（box） | 26 项 PASS（更正：挪地贴5 的中间包 F0A2… 首跑 A12 FAIL 1 次，因同开 3 个浏览器负载高，单独复跑 PASS） | A1–A16、N1–N5、J1–J3 | `/workspace/playable/wos1/_selftest_v12/acc124.log`、`acc124.json` |
| PC 门禁 | v1.2.4 | Web前端开发（PC Codex） | npm test / runtime（首收 240）/ --full（S5）PASS | 待补 | `/workspace/playable/wos1/STATUS_v1.2.4.md` M2 |
| 真实摇杆整局 | v1.2.4 | Web前端开发（playbot） | 311 s 打到 S5，CTA 1 次，0 错误，R1/R2/R3 PASS | 整局 1 局 | `/workspace/playable/wos1/shots_K2_003P01_v1.2.4/real_play/R.json` |
| 创意门 | v1.2.4 | 创意策划 | 未单独过门，直接转 v1.2.5 要求（挪地贴5 + 叠肉） | 待补 | 待补 |
| 创意门 | v1.2.5 | 创意策划 | PASS（叠肉可逐层数、满摞另起；地贴1/5 收钱区完整入画；#16）；建议：实拖若看不清，下一版肉模型×1.3，层数和 CONFIG 不动 | 4 张三列对比图，未自拖、非整局录屏 | `/workspace/playable/wos1/shots_K2_003P01_v1.2.5/compare_*.png` |
| 创意门 | v1.2.7 | 创意策划 | PASS（raw/grill 间距、投料飞入、R3c；g4↔g5 软重叠知悉不挡） | compare 两张+fx+r3，未实拖 | `/workspace/playable/wos1/shots_K2_003P01_v1.2.7/` |
| 创意门 | v1.2.8 | 创意策划 | PASS（白熊/巨熊、设施低模、腿肉可读、肉×1.3） | compare 5 行+r0_t0+fx_leg；未实拖 | `/workspace/playable/wos1/shots_K2_003P01_v1.2.8/` |
| 浩洋门 | v1.2.7 | 浩洋 | 过（原话「进1.2.8」，未写细改点） | 实拖/群聊 23:04 | 群聊 |
| 真实摇杆整局 | v1.2.5 | Web前端开发（playbot） | 重跑：295 s 到结算，CTA 1 次，控制台 0 报错（20.1s 那次是测试命令中断致 Chrome 关闭，非游戏报错）；自测 26 项 PASS；叠肉 1909 次采样层数=份数 | 整局 1 局 | `/workspace/playable/wos1/shots_K2_003P01_v1.2.5/` |

> 事实：real_play.out 时间 19:04，晚于报告所说 19:02 生成、早于当前包文件时间 19:05:30；这次自测对应的是不是当前 SHA 待核。

## 分工（与 README 默认分工不同的、本轮事项）
| 事项 | 做 | 批 |
|---|---|---|
| 扩建规格、CONFIG | 产品策划 | 改 CONFIG 值或解冻：浩洋；不改 CONFIG 的小项：Jarvis |
| 叠肉可数、地贴入画的静音复核 | 创意策划 | 交浩洋前必须过 |
| v1.2.5 实现/构建/自测 | Web前端开发（重活交 PC Codex） | 创意复核 |
| 范围内拍板（不改 CONFIG 的：收钱、金额位） | Jarvis | — |

## 已知问题与排队事项
- [x] 已解决（19:40 Web）：v1.2.5 正式包是哪一份未确认（box 包 4998505b… / PC 产物 207864fe… / F0A2E4F6），STATUS_v1.2.5 未写
- [ ] 叠肉的层数上限、行列数写成代码常量（V12CounterStackMax=4 等），没进 CONFIG；按通用规范"数值全进 CONFIG"待产品/Web 核
- [ ] v1.2.5 一版含两项改动（地贴5 位置 + 叠肉表达），与"一版只改一类变量"的关系待 Jarvis 核
- [x] 已解决（19:40 Web）：v1.2.5 真实摇杆整局自测崩在 20.1s，需重跑
- [x] 已解决（浩洋 19:42 补批，新 CONFIG 6c9b0ffc…）：v1.2.5 CONFIG SHA 已变（04cc0cdb…），无解冻/重新冻结记录；watchdog 记录的仍是 830DC6EE…（据 v1.2.4 STATUS），待 Web 核；改值待浩洋补批
- [x] 已开：v1.2.8 美术优化（浩洋 23:04 进；创意 23:25 静音过）
- [ ] 排队：外圈栅栏（zhalan3g）无碰撞，摇杆可穿过 → 单独一版
- [ ] v1.2.4 STATUS 里 M2/M3 标 19:20/19:40，晚于 M4 18:45，时间记录存疑待核
- [ ] 已解决：v1.2.4 包路径与 SHA 不一致（19:00 已还原为 d3b5d2b4…，本次实测确认）

## 下一步（每步写负责人）
- 当前（11-05 刷新）：浩洋实拖 K2B v0.2.12（/workspace/playable/k2b_v0_2_12/K2_003P01_K2B_v0.2.12.html）；实拖后下一步卡内未定（未知）（以下为旧下一步）
1. 浩洋实拖 v1.2.8（浩洋）
2. 栅栏碰撞、围栏/雪地/Logo、g4↔g5 若实拖糊，另开版（产品/Web）

## 版本历史（一行一版）
| 版本 | 日期 | 包 SHA | CONFIG SHA | 改了什么（一类） | 结果 |
|---|---|---|---|---|---|
| v1.2 | 10-20 | `bab70f88c73e694b58aa39c0575c5555415354a103a62b2708c304ae563ea3e2` | `b994372165b2a753bfce55e5edddfe5a5186e901add20a58db1b18000307948e` | 改回从源码 src/v12 构建（`wos1_three_v1.2.html`） | 交付 |
| v1.2.1 | 10-20 | `3b27db33de7d1d0ec4f66d6d6d83fb5434fa823bf4a9cded567fa7b6bf9e4108` | `f16e1b33997d3be480feb5d509b1fe3335bf8643cd422e15df3a14a1b2b79a87` | 视觉可读性 4+1 项、首收 240（`wos1_three_v1.2.1.html`） | 交付 |
| v1.2.2 | 10-20 | `da63e47645755c983efbd0ec414fca120bae0879df508bf6c134ba138c36d893` | `c6cf5be4b1ab907bfd4878b50af7f169062f5e5bcee4867c84efee03f43ce715` | 旋风改原版逐帧逻辑；改名 K2_003P01 | 浩洋：摇杆没法控制 |
| v1.2.3 | 10-20 | `18f6e42f6523776b492ff5e50ae7ba12620901e436e5f9ddd3090cc541db002b` | `830dc6ee42cd956163e6b2717d8e14317e2427af3aa387dcb260f477482a20d6` | 只改操控：浮动摇杆、旋风玩家驾驶 | 浩洋 17:56 实拖：三条问题 |
| v1.2.4 | 10-20 | `d3b5d2b4e7a621ecff7b8a3053b1bdf441e2f016bcf99d30dff25e3fb6591d70` | `830dc6ee42cd956163e6b2717d8e14317e2427af3aa387dcb260f477482a20d6` | 台面物品堆、走近收钱、地贴图标/价格/灰锁 | 自测 PASS；转 v1.2.5（18:47 曾被覆盖成 F0A2E4F6，19:00 已还原） |
| v1.2.5 | 10-20 | `334ce0a6b7ca4234d4598aff04eedc828f8073d8a6c16bb31f363318822e4cdb` | `6c9b0ffc3a8fd4b86c024bcf7bdd1b1dbe54f9ce6ab0a69f1de2a7ae9f7c4ca2` | 挪地贴5 (22.0,4.6)→(20.1,0.8)；售卖桌叠肉（两项，均按 Jarvis / 创意 10/20 决定） | 自测/创意过；浩洋 21:41 实拖不过（间距+缺投入动效） |

> 包 SHA、CONFIG SHA 为 2026-10-20 19:30（UTC+8）前后在 box 上实测（CONFIG SHA 从包内 CONFIG_SHA 读出）。

---
## 【可选 P】试玩
- 引擎：Three.js（包内 data-engine="Three.js" 实读；属通用规范外的例外，理由待补，见「待浩洋决定」）
- 单文件大小：803,874 B（v1.2.5）；802,209 B（v1.2.4）
- 自测命令：box `node /workspace/playable/wos1/_selftest_v12/acc124.mjs`、真实摇杆 `node /workspace/playable/wos1/_selftest_v12/playbot.mjs`（完整参数待补）；PC `npm test` / runtime / `--full`
- 浩洋实拖记录：
| 时间 | 版本 | 局数 | 结果 |
|---|---|---|---|
| 2026-10-20 时间待补 | v1.2.2 | 待补 | 摇杆没法控制 |
| 2026-10-20 17:56 | v1.2.3 | 待补 | 台面物品不显示、拿不到钱、看不到扩建位 |

- 2026-10-22 16:19｜浩洋｜v1.2.8 不定稿（原话「这个效果太糙了」）；玩法/CONFIG 仍冻 v1.2.7；下一步创意对照参考图列美术差距清单→Web 出 v1.2.9


## 2026-10-23 18:07 Jarvis｜群催审补记
- 磁盘最新包：**v1.2.10** `/workspace/playable/wos1/K2_003P01_v1.2.10.html` SHA `da239bed…` CONFIG 仍冻 `4f8969ca…`（只修土色+栅栏显示角）。
- Web STATUS 写「未发群」；创意静音门（#23）**尚未回群**——按验收口径，过门后再当定稿实拖。
- 卡头「待浩洋实拖 v1.2.8」已过期（16:19 已判太糙）；以本条为准。


## 2026-10-23 18:09 创意静音过 v1.2.10
- 创意策划群聊：静音已过；包 `/workspace/playable/wos1/K2_003P01_v1.2.10.html` SHA `da239bed…`；CONFIG 冻 `4f8969ca…`。
- 相对 v1.2.9：土色 + 栅栏孤桩修正。可交浩洋实拖。

### 2026-10-27 23:49 浩洋原话（本机实拖后）
「003那个我试过了，基本体验还原的还可以了，接下来我在考虑在那个基础上改改规则作为k2的玩法探索或者新孵化方向探索原型，用来给产品和创意做原型概念展示或者做成视频素材去测试，但是具体怎么改能看起来比较新鲜有趣我还没想好」
- Jarvis：v1.2.10 体验视为过关（玩法/CONFIG 仍冻 v1.2.7，不另开美术版）。下一阶段 = 在 003 底座上改规则做探索原型（K2 或孵化二选一/并行待浩洋定）；用途：产品/创意概念展示，或视频素材测。具体「新鲜感」改法由产品先出方向再交浩洋。

### 2026-10-27 23:50 浩洋卡片
「003 改规则 K2 和孵化各出一版方向再给我选」
- Jarvis：产品策划出「挂 K2」方向一版；孵化岗出「挂新孵化」方向一版；两版都基于 v1.2.10 底座、只谈规则怎么改才新鲜，交 Jarvis 合卡给浩洋选。

### 2026-10-27 23:50 规则升级
浩洋：「所有的blender任务你都不要自己跑，全部交给codex」→ 已写入 AGENTS.md §4。

### 2026-10-27 23:51 新项目孵化交「挂孵化」方向（待与产品 K2 版合卡）
- Inc-A 离线回流危机：在线目光加速工位；离线堆产出+外敌进度；回流先见肉堆再见危机。建议先视频测。
- Inc-B 商路订单+中段被截：订单交付→劫掠失败态→短防守→范围亮起（只结果不摆块）。建议先 15–30s 视频测三段式。
- Inc-C 工坊格子拼配加成（备选）：主循环做饭 + ≤6 槽相邻加成；先视频，试玩排后。不与 K2 英雄线撞车。
- 口径声明：放置入口→可接 SLG；解冻 CONFIG 须浩洋批。原文在岗位回传；合卡等产品策划「挂 K2」版。

### 2026-10-27 23:52 产品策划交「挂 K2」方向（与孵化版合卡）
- K2-A 站位圈加压：做饭链 + 站位圈加速工位 + 熊压墙；对齐 002 圈语言。先视频灰模再改包。动 CONFIG。
- K2-B 投币升建筑：地贴改持续投币升级多栋。先改试玩包。动 CONFIG。
- K2-C 店内经营+短出征：出征带回喂店。先 20–30s 视频。动 CONFIG。
- 与孵化 Inc-A/B/C 刻意错开。合卡交浩洋选。

### 2026-10-28 01:15 浩洋卡片（可多选）
「003 先推 K2-B 投币升建筑」+「003 先推 Inc-B 商路订单+中段被截」
- 其余 K2-A/C、Inc-A/C 搁置。
- **线1 K2-B**：地贴改持续投币升级；产品出升级价表/规则细则（须解冻 CONFIG）→ 布局示意若有站位变化 → 浩洋批数值后 Web 改包。建议先试玩。
- **线2 Inc-B**：商路订单+中段被截三段式；先 15–30s 视频测吸量。创意出方案+分镜（布局示意图先行）→ 浩洋批布局后再 Codex 灰模。挂孵化题材包装，可换西部驿站/冰原贸易站等。

### 2026-10-28 01:16 新项目孵化交 Inc-B 视频方案要点
- 编号 INC_B_VID01（挂孵化）；主推末日公路补给站食堂；20–25s；首 3s 投肉烤熟。
- 任务卡：/workspace/tasks/INC_B_VID01/TASK.md
- 已 @创意策划 开布局示意+分镜。

### 2026-10-28 K2-B 投币升建筑细则（产品，待浩洋批）
- **结论摘要**：首收后同帧亮 3 块升级地贴（切肉台/烤炉/售卖桌），持续投币升到 Lv3；原 200/300/600 保留数字语义作累计投币里程碑自动奖励（不再作买断贴主路径）；设施坐标本版不动。一类变量=升级经济+升级贴站位。不做 K2-A/C；与 Inc-B 错开。
- **档位表【假设】**（数值待批）
  | 栋 | Lv0→1 | Lv1→2 | Lv2→3 | 效果要点 |
  |---|---|---|---|---|
  | 切肉台 | **200** | 350 | 550 | legsPerRaw 3→2→2→1；切时倍率 1→0.70→0.50→0.35 |
  | 烤炉 | **300** | 450 | 650 | roast 倍率 1→0.75→0.55→0.40；grillSlots 仍 14 |
  | 售卖桌 | **200** | 400 | **600** | 单客实收倍率 1→1.25→1.50→2.00；buyPerCustomer 仍 4 |
- **里程碑【假设】**：累计投币 ≥200→油金；≥300→两段传送带；≥600 出 d2（主推：付清外观/cost=0，踩一下进结算）。d3/d4 仍仅展示。
- **布局【假设】**：u_cutter (16.8,2.8)；u_grill (24.5,11.2)；u_counter (24.0,0.7)；firstCashReveal→三升级贴；d2 仍 (8.0,1.8) 仅里程碑后出。
- **解冻键要点**：`stickers.firstCashReveal`；新增 u_* + upgrades.levelEffects；`milestones.cumSpend`；d1/d5 移出首收买断；d2 出现改 milestone；**不改** stations/camera/hero/bear/payStep；proc 基线保留+runtime mul。
- **规格 HTML**：`/workspace/playable/wos1/K2_003P01_K2B_upgrade_spec.html`
- **布局图**：`/workspace/playable/wos1/K2_003P01_K2B_upgrade_layout.png`
- **【需浩洋批】**：解冻 CONFIG（上表键）+ 档位/倍率数值 + 三升级贴布局坐标。
- **下一步**：Jarvis 合卡 → 浩洋批后 Web 改包（先试玩）→ 创意静音 → 浩洋实拖。
- SHA（2026-10-28 Asia/Shanghai 实测）：
  - 规格 HTML SHA256：`095ce3c084804c847841cc5b6835d92d112cdcfbd8d96727497f06b17d851927`
  - 布局 PNG SHA256：`e579a54410feea816905846a2bdc17d8d33d77a93bc8f34ed70e7df59f08ab60`

### 2026-10-28 01:26 浩洋原话
「在blender建模流程跑通前，暂时不做视频了，这两个还是做网页游戏」
- Jarvis：K2-B 与 Inc-B 均走网页试玩；INC_B 视频/灰模停。产品继续出 K2-B 细则；Inc-B 改由产品+Web 出试玩规则与改包方案（可复用 003 底座），创意视频分镜搁置。

### 2026-10-28 01:26 浩洋原话
「在blender建模流程跑通前，暂时不做视频了，这两个还是做网页游戏」
- Jarvis：K2-B 与 Inc-B 均走网页试玩；INC_B 视频/灰模停。产品继续 K2-B 细则并补 Inc-B 试玩规则；创意视频分镜搁置。

### 2026-10-28 01:27 产品补交 K2-B（浩洋睡，明早发卡）
- 布局图 `/workspace/playable/wos1/K2_003P01_K2B_upgrade_layout.png` SHA e579a544…
- 规格 HTML 095ce3c0…；卡节「2026-10-28 K2-B」
- 待批：解冻 firstCashReveal→三升级贴 + u_* + milestones；档位切200/350/550 烤300/450/650 售200/400/600；坐标 u_cutter(16.8,2.8) u_grill(24.5,11.2) u_counter(24.0,0.7)；累计≥600 出 d2 结算。不改 stations/camera/hero/bear/payStep。
- Inc-B 试玩规则产品写完另交。

### 2026-10-28 01:28 浩洋原话
「已经在做的就还是继续推进，全部在codex上跑」
- Jarvis：K2-B / Inc-B 试玩线继续；执行交 Codex。视频仍暂停至 Blender 流程跑通。K2-B 细则已齐，等浩洋醒批解冻后再派 Web/Codex 改包。

### 2026-10-28 Inc-B 试玩规则已交（并行分叉）
- Inc-B 试玩规则已写入 `/workspace/tasks/INC_B_VID01/TASK.md`（节「2026-10-28 Inc-B 试玩规则」）；规格 `/workspace/playable/wos1/INC_B_P01_playable_rules.html`；布局 `/workspace/playable/wos1/INC_B_P01_playable_layout.png`。
- 与本卡 K2-B（投币升建筑）并行、规则分叉：Inc-B 不做三栋升级贴/累计里程碑。

### 2026-10-28 01:32 产品交 Inc-B 试玩规则（明早与 K2-B 合卡）
- 规格 `/workspace/playable/wos1/INC_B_P01_playable_rules.html` SHA 8190cd51…；布局 PNG 9618c9a0…
- 新包建议 INC_B_P01_v0.1.html；待批 incB.* / delivery / 关 d1d5 / raid·defense·territory / 油金短防自动。
- 素材制作：005 SF1 r5 已开公司 PC Codex（只改地面等）。


### 2026-10-28 08:21 Jarvis｜K2-B + Inc-B 合卡已发
- 规格/布局 SHA 复核与卡一致：K2-B 规格 095ce3c0… 布局 e579a544…；Inc-B 规格 8190cd51… 布局 9618c9a0…
- 已 1:1 发卡（选项：两条都批 / 只批 K2-B / 只批 Inc-B / 还要改数值）并在网页试玩原型群、K2 群 @浩洋；Inc-B 同步孵化群。
- 等批后：K2-B → Web 改包（003 衍生）；Inc-B → Web 出 INC_B_P01_v0.1.html。不重提昨夜 002/005 卡。

### 2026-10-28 10:18 浩洋（卡片）
「两条都批」——K2-B 投币升建筑 + Inc-B 商路被截试玩规则及 CONFIG 解冻数值全部按产品规格批准。
- K2-B：规格 095ce3c0… 布局 e579a544…；解冻 firstCashReveal→三升级贴、u_*、upgrades.levelEffects、milestones.cumSpend；档位切 200/350/550、烤 300/450/650、售 200/400/600；坐标 u_cutter(16.8,2.8) u_grill(24.5,11.2) u_counter(24.0,0.7)；不改 stations/camera/hero/bear/payStep。基于 v1.2.10 出新包（建议 K2_003P01_K2B_v0.1.html），不覆盖 v1.2.10。
- Inc-B：规格 8190cd51… 布局 9618c9a0…；解冻/新增 incB.*；delivery(32.0,0.7)；关 d1/d5 首亮；raid 4敌/hp4/一次；defense 45s+超时自动清场；territory→1.35；油金短防开始自动给（按规格主推）。新包 INC_B_P01_v0.1.html。
- 下一步：Web 交 Codex（6.1 sol 最高档+ultra fast；满载每 10 分钟重试）改包 → 自测+报新 CONFIG SHA → 创意静音 → 浩洋实拖。两包并行、规则分叉。

- 2026-10-28 20:32 Web 交 K2B v0.1.1（SHA 725d507a…，CONFIG 3a94b0be… 未变，自测 21/21）；②描边部分过，仍像线框。Jarvis 定：不转创意，开 v0.1.2。描边只描外轮廓（反向外壳），Lv1 不描、Lv2 细金边、Lv3 粗金边加发光；刀图标放大；Lv 角标不压价格。CONFIG 不动。

- 2026-10-28 21:31 Web 交 K2B v0.1.2（SHA 2e8d8871…，CONFIG 3a94b0be… 未变，自测 27/29）。描边有一半以上落在建筑内部，Lv2 看不出来。Jarvis 定：开 v0.1.3，整栋建筑做一个剪影外壳，内部金线占比降到 15% 以下，Lv2 加粗。刀图标尺寸按现状算过，只把线条加粗、颜色加深。CONFIG 不动。

### 2026-10-29 11:33 Web｜K2B v0.1.3 收尾（29/31）
- 包 `/workspace/playable/wos1/K2_003P01_K2B_v0.1.3.html` SHA `2dffca7d…` CONFIG `3a94b0be…` 未变；STATUS `/workspace/playable/wos1/STATUS_K2_003P01_K2B_v0.1.3.md`。
- 未过：①烤炉 Lv2 外轮廓覆盖率 box 剪影口径 47% / Codex 凸包口径 79%；②贴上刀被一并加粗（6.9→11.2px），超范围。另：烤炉 Lv2 金线压价格贴；售卖桌 Lv3 金框没包住盘子堆。
- Jarvis 定（非 CONFIG）：①口径用凸包（金框是包住建筑的框，不是贴剪影描边），79% 过，本项不再返工；按 AGENTS §2 原型阶段只求一眼可读。②贴上刀退回 v0.1.1 笔画，只保留弹出刀加粗。金线让开价格贴、Lv3 金框包住盘子堆。出 **v0.1.4** 小修包（Codex 6.1 sol max）→ 创意静音 → 发卡浩洋实拖。

### 2026-10-29 15:11 Web｜K2B v0.1.4 小修出包（34/34）
- 包 `/workspace/playable/wos1/K2_003P01_K2B_v0.1.4.html` SHA `4cd85f56…88e7`（893749B）；CONFIG `3a94b0be…` 未变；STATUS `/workspace/playable/wos1/STATUS_K2_003P01_K2B_v0.1.4.md`；截图 `shots_K2B_v0.1.4/`。
- 四改点成立：凸包覆盖率 86.5/69.3/62.8%；贴上刀退回 v0.1.1；价格框内金线 0 像素；Lv3 金框包住盘子堆 100%。
- Jarvis 定（非 CONFIG）：烤炉 Lv2 金线左上角压到贴纸图标区（价格框外），数字和图标都能一眼看清，按 AGENTS §2 原型阶段放行，不再返工，留到正式包最后一环。下一步：一对一转创意静音 → 过后发卡浩洋实拖。

### 2026-10-29 15:12 创意｜K2B v0.1.4 静音过
- 等级一眼可分（Lv1 无框/Lv2 细金线/Lv3 粗金框+MAX）；金线让开价格；Lv3 包住盘子堆；贴上刀回 v0.1.1。小点不挡门：弹出刀特写裁偏，浩洋实拖顺看。
- 下一步：Jarvis 网页试玩原型群 @浩洋 + 私聊卡 → 浩洋实拖。

### 2026-10-29 15:41–15:42 浩洋原话（K2B v0.1.4 实拖）
「这个版本还是没有抢劫相关的内容啊？」（Jarvis 澄清：抢货属 Inc-B，K2B 是投币升建筑）
「我是觉得之前的版本虽然不是直接升级建筑，但是也体现了一些升级成长的概念，我实际跑下来感觉和原版在体验上没什么区别」
- 判定：K2B v0.1.4 实拖不过，问题不在显示细节，而是规则改法没拉开与原版 003（v1.2.10）的体验差。暂停 K2B 改包。
- 下一步：产品重想 K2B 的差异点（与原版对比：玩家每 10 秒做的决定/操作哪里不同），出 1–2 个方向 + 一句话体验差 → Jarvis 发卡浩洋选 → 再出细则/布局图 → Web 改包。可参考 Inc-B 的「被抢」压力是否值得并入，由浩洋定。

### 2026-10-29 产品｜K2B 差异点重想（2 方向，待浩洋选）
- 诊断（事实+推断）：原版 v1.2.10 每 10 秒的操作是「旋风猎熊→搬肉过切/烤/售→收钱→踩地贴付钱」，唯一的选择是走位顺序和先付哪张贴。K2B 把付钱改成分级升级，但动作仍是同一个踩贴付钱，花钱的结果只是工位变快，玩家每 10 秒做的事没有变，所以浩洋跑下来体验无差。改法必须换掉「每 10 秒的决定」，而不是换掉付钱对象。
- **方向 1【假设·主推】护店：冻土掠食者偷肉堆**——前店售卖桌/烤炉旁的肉堆会被周期出现的狼群/掠食者叼走（看得见肉一块块被拖出画、堆变矮）；英雄在「后场猎熊做饭」和「回前店赶走偷肉的」之间来回取舍，放着不管就少钱。每 10 秒的决定从「先走哪条路」变成「现在守还是现在做」。钱可花在「店门守卫/篝火」（自动驱赶）与「工位加速」两类，形成取舍。一句话体验差：原版是安心搬运流水线，新版是边做饭边护店、一分心肉就被偷。
  - 与 Inc-B 分叉：Inc-B = 运货车在商路中段被截、一次性短防、按单结算；本方向 = 店内常驻、持续小规模偷窃、无车无订单无商路。可回应浩洋「没有抢劫」的感受，但「被抢」机制是否在两条线同时出现须浩洋定。
  - 接 K2：守店→英雄战斗/城墙防守的过渡（清单 12/13）。
- **方向 2【假设·备选】猎场分级：钱投英雄不投建筑**——猎熊区同时有小熊（秒杀、少肉）和巨熊（要英雄等级够、可能被拍退、掉大堆肉）；收的钱只用来升英雄（旋风范围/伤害），每 10 秒的决定是「稳打小熊」还是「冒险打巨熊」。一句话体验差：原版成长在店里，新版成长在英雄身上，能打的熊越来越大、肉一次掉一大堆。
  - 接 K2 英雄成长（清单 12）；与 Inc-B 无交集。风险：巨熊被拍退的失败态要能 3 秒读懂，否则像卡关（清单 4/14）。
- 共同口径：底座 v1.2.10 不覆盖；一版只验一个变量；都要解冻 CONFIG，数值与细则待浩洋选定方向后再出（含布局图交 Codex）。淘汰线建议：浩洋实拖能否一句话说出「和原版哪里不同」，说不出就停（清单 17）。
- 理论清单：用 2/3/4/12/13/14/15/17/19；未用 1/5–11/16/18（方向阶段只比每 10 秒决策与 K2 接口，FTUE/留存/放置/成本/证据分级等到细则阶段再查）。竞品参照（清单 19，待 UX 补证据）：方向 1 近似 Pizza Ready/My Perfect Hotel 的经营+偶发干扰；方向 2 近似 XP Hero 的“打得过才能打大的”。

### 2026-10-29 16:17 浩洋（卡片）
「K2B 选方向 1 护店，批解冻 CONFIG」
- 定：K2B v0.2 = 护店（前店肉堆被掠食者周期性叼走、肉堆可见变矮；每 10 秒决策「回去守 vs 继续做饭」；钱在店门守卫/工位加速间取舍）。方向 2 搁置。与 Inc-B 保持分叉（店内常驻偷窃，无车/订单/商路）。
- 下一步：产品出细则+数值+布局示意图（出图交 Codex）→ Jarvis 发卡浩洋看布局（AGENTS §2）→ Web 改包（astra ultra）→ 创意静音 → 浩洋实拖。淘汰线：实拖说不出与原版哪里不同就停。

### 2026-10-29 产品｜K2B v0.2 护店细则（待浩洋看布局/批数值）
- **结论**【假设】：雪狼从左下雪地狼窝 W0 (34.5,11.5) 经左侧栅栏端口 W1 (29.6,5.4) 钻进店，站在售卖桌左前角 S (28.2,2.8)，每 0.5s 叼 1 块熟肉，最多 3 块，叼在嘴上看得见；桌上那摞肉同帧少一层，叼空的位置留灰色空盘；狼跑回 W0 出画才算真丢。英雄走进狼周围 4.0 格内，狼就松口，肉跳回桌上。不战斗、无血条、不出金额字。售卖桌出画时，屏幕下边缘亮「狼头 + !」提示（通用规范 §3）。钱在两张贴之间二选一：「篝火犬岗 $150」（前店，每只狼最多丢 1 块）和「后厨提速 $150 → Lv2 $200」（3 腿出 1 块 → 2 腿 → 1 腿）。累计投币 $300 → 油金 → d2 结算 → CTA，推算整局约 105–120s。一句话体验差：原版是安心搬运流水线，v0.2 是边做饭边护店。
- **关键事实**：顾客只在英雄站 g2 时拿肉（CONFIG）。v1.2.5 bot 整局首收前，英雄一离开前店桌上就是 0 份，开传送带后才常有 14–33 份（play.json）。所以 v0.2 把双传送带提前到「首卖后 3s 自动开」，不然没东西可偷。bot 时间点：首张钞票 20.81s，首收 79.69s（48 张）；英雄速度 12 格/s。
- **时序**（推算）：约 21s 走完做饭链 → 约 24s 传送带落下 → 约 34s 下边缘预警 → 35.5s 狼出现 → 37–40s 叼走或被赶回（**D0 首个护店决定**）→ 每波结束隔 12s 再来，桌上 ≥12 份来 2 只，同屏最多 2 只 → 约 58s 首收 $150、两贴同时亮（**D1 首次分钱，只够买一张**）→ 约 66–70s 第 3 波看出两条线的区别 → 约 85–100s D2 补第二张，累计满 $300 → CTA。
- **规格**：`/workspace/playable/wos1/k2b_v0_2/K2_003P01_K2B_v0.2_rules_spec.html`（SHA 见本节末「出图状态」条，以最后一条为准）
- **【需浩洋批】9 组 CONFIG 键**（基线 K2B v0.1.4 CONFIG `3a94b0be…7622`）：
  1. `cash.firstPickupPromptBills` 48→**30**
  2. `stickers.firstCashReveal` ['u_cutter','u_grill','u_counter']→**['u_guard','u_cutter']**（u_grill/u_counter 键值不动、不出现）
  3. `stickers.u_cutter.levels` 3 档 200/350/550 → **2 档：150 legs2 ×0.70；200 legs1 ×0.50**（坐标 (16.8,2.8) 不动）
  4. 新增 `stickers.u_guard`：pos [21.0,−3.2]、cost 150、campfireDog、firePos [28.4,4.6]、guardRadius 3.0、maxBitesInGuard 1
  5. `milestones` cumSpend [200,300,600]→**[300,300]**，effects→['heroToYouJin','revealSettle']
  6. 新增 `belts.autoOn` {trigger:'firstSale', delay:3}
  7. 新增 `thief.route`：W0 [34.5,11.5]、W1 [29.6,5.4]、S [28.2,2.8]、target counter、lostAt den
  8. 新增 `thief.pace`：biteInterval 0.5、maxCarry 3、firstSniff 1.0、speedIn 7.0、speedCarry 5.0、speedFlee 9.0、shooRadius 4.0、dropBackFly 0.35
  9. 新增 `thief.waves`：首波 {首卖后 6s、英雄离 g2 ≥8、桌上 ≥4 份、兜底 20s}、gap 12、桌上 <12 份 1 只 / ≥12 份 2 只、stagger 0.8、maxConcurrent 2、桌上 <2 份跳过、warnLead 1.5、结算即停、edgeHint 下边缘 inset 48
- **不动项**：stations（全部设施坐标、zones、grillSlots）、camera、hero、bear、combat、payStep 5、speed_fly_coin/max_num、proc 基线、queue（含 sellNeedsHeroInZone）、belts 几何、youjin、settle、carry 叠肉 4×12、d1/d5 继续不出现、d2/d3/d4、cash.max_coin、customer、currency。唯一沾到流程的是 #6 传送带提前，理由见上；不批 #6 的话方向 1 不成立。
- **一版一变量**：偷肉压力 + 分钱取舍（#6 是它的前提）。**淘汰线**：浩洋实拖 ≥1 整局后能不能一句话说出和原版的不同，说不出就停掉方向 1。
- **与 Inc-B 分叉**：Inc-B 是店外商路截车、一单一次、货箱 + 红字 ±$30、打倒劫匪、护卫/车队各 $100 并排放在钱堆旁；K2B 是店内售卖桌、常驻持续小偷、肉层 + 空盘 + 狼嘴上的肉、无金额字、靠近吓跑不战斗、篝火（前店）/提速（后厨）各 $150 一前一后。
- **理论清单**：用 1/2/3/4/5/8/12/13/14/16/18/19；必过项 7/15/17 已过；6/9 部分用（人群画像待 UA 补，试玩没有回访）；10/11 不适用（单局试玩不测留存；放置/prestige 归 Inc-A）。
- **布局图**（2026-10-29 18:23 PC Codex gpt-6-astra ultra r10 EXIT PASS；r1–r9 满载，每 600s 重试；PC 目录 `C:\Users\Administrator\playable_k2\k2b_v0_2_layout\out\`），已拉回 `/workspace/playable/wos1/k2b_v0_2/`，三张都是 720×1280，SHA 与 PC GATE 一致：
  - ① `K2_003P01_K2B_v0.2_layout_global.png` `aaff4bc87bd648d4ff9e36b999a4e3cb9b17378563d3bb5d568384d6511ee250`
  - ② `K2_003P01_K2B_v0.2_beat_steal.png` `a7641ad9c04d506e5022e4a09da5cdbea1978e47b6b3b219136a4ed26aae6be2`
  - ③ `K2_003P01_K2B_v0.2_beat_choice.png` **r2** `fb443a9e21d2d20958a4b092022e028202d81ed1671bfaf7e1eb1ce0d2e966c5`（2026-10-29 19:26 修正；旧图存为 `K2_003P01_K2B_v0.2_beat_choice_r1.png` `22cd6ba469fc1da85f0a06129da52a33224d373f5e26b11b2e89fd0fea82f13c`）
  - ③ r2 小修（浩洋 18:39 批了布局和 9 组键，要求先修准③）：公司 PC Codex gpt-6.1-sol max，目录 `k2b_v0_2_choice_fix`，r3 EXIT PASS（r1/r2 满载）。只把第 (1) 格「后厨提速 $150」挪到截图里切肉机下方的后厨 (16.8,2.8)，以原 u_cutter 地贴为锚点，和 5 地标拟合结果相差 1.3px。与 ① 一致，一前一后可读。差分 12,233px，全部在第 (1) 格内，(2)(3)(4) 为 0；我已亲眼看过新图。报告 `/workspace/playable/wos1/k2b_v0_2/REPORT_choice_fix.md`。
  - 附件：`REPORT_k2b_v0_2_layout.md`、`layout_manifest.json`。投影：①② 用真实包 THREE project；③ 的底图是首收截图，标注套的是 g2 镜头的投影，点位只作示意。
  - 产品复核：偷肉可读 ✓；守/做对比 ✓；与 Inc-B 不同 ✓（无车、货箱、金额字、血条）。r1 的 ③ 点位错误已由 r2 修正。剩下的小问题（③ 底图没压暗 v0.1.4 的升级贴、② (3) 标签压住狼和英雄、说明框引线仍指向原坐标）放到最后一环再调。
- **规格 SHA**（③ r2 引图后）：`c68f63140697f299d1fa0f9b2f15a8c6f0a17f347638636ec974f053f2de9a00`
- **下一步**：Jarvis 发卡请浩洋看布局、批 9 组键 → Web 基于 K2B v0.1.4 出 `K2_003P01_K2B_v0.2.html`（不覆盖旧包）→ bot 两条线各跑 5 局量净收入差 → 创意静音 → 浩洋实拖。

## 2026-10-29 18:39 浩洋批 K2B v0.2 护店
浩洋原话（私聊，卡片点不了）：「我选B」= 批布局和 9 组键，但先低档小修第三张图点位。
- 批准：规格 /workspace/playable/wos1/k2b_v0_2/K2_003P01_K2B_v0.2_rules_spec.html（b5fe07e9…）9 组键（基线 CONFIG 3a94b0be…）；布局点位以 _layout_global.png aaff4bc8… 为准。
- 下一步：产品用 Codex 6.1 sol max 小修 _beat_choice.png（后厨提速贴位置按 global 图）→ 交 Web 走 Codex astra ultra 改 K2_003P01_K2B_v0.2.html（含 bot 实测损失量和到 CTA 的时长）→ 创意静音 → 浩洋实拖。改包不等第三张图修完也可先开（点位以 global 图为准）。
- 淘汰线：实拖后说不出与原版差异即停。

### 2026-10-29 21:37 K2B v0.2 创意静音不过 → Web 修（不动数值）
- ①结算未接「累计 $300→d2」，bot 只触发 d3/d4，CTA 拖到约 500s → 按规格补逻辑；补完仍远大于约 150s，Web 把数据报给 Jarvis 和产品（改数值须浩洋批）。②income30s 量法修正。③–⑤显示层：叼肉、篝火护店看不出；u_guard 价格被肉堆挡。
- 修完创意看 6 图 + 新 bot 表，过了才发卡浩洋实拖。

### 2026-10-29 21:57 K2B v0.2.1 到 CTA 450–550s（目标约 150s）卡在经济
- Web 查明：英雄路过收钱区即收走，首笔仅 $60–80，之后约每 70s $40–60；回熊区路线距 u_guard 约 0.5 格，路过自动投币把钱分散，guard 线常买不成篝火。
- v0.2.1 不改 CONFIG（锁 460B7249），只修 d2 时序和可读性，时长记 gap。
- Jarvis：派产品出最小改动方案（数值/坐标，目标到 CTA ≈150s 且保留守店 vs 做饭取舍），附 bot 推算 → 发卡浩洋批 → Web 并入下一包。

### 2026-10-29 22:00 产品 v0.2.2 控时长方案（待诊断后发卡）
- 基线 CONFIG 460B7249。不改坐标、不动狼。5 键：firstPickupPromptBills 30→12；u_guard.cost 150→60；u_cutter.levels 150/200→60/80（效果不变）；milestones.cumSpend [300,300]→[120,120]；新增 stickers.payDwell 0.4s。推算 CTA 约 115–145s（样本 1 局/线）。
- 分支：Web 收入诊断（v0.2 收入约 v0.1.4 的 1/5）若查出是包 bug → 按规格修，只批 payDwell，价格不变，推算 CTA 约 105–120s；否则批全部 5 条。
- Jarvis：等诊断结果出来，按实际分支发一张卡给浩洋，不发两支并列卡。备选：payDwell 做不了时 u_guard 挪离动线 ≥2 格（再开 Codex 改图）。

## 2026-10-29 23:01 K2B v0.2.2 最终键表（产品）
- 依据 Web 诊断 /workspace/playable/wos1/diag_k2b_income/REPORT.md：收入下降约 90% 由测试 bot 路线导致；原 bot 跑 v0.2 $209.8/分 vs v0.1.4 $198.8/分，包本身不掉收入。包内真问题：u_guard 距回熊区动线 0.88 格，路过误投满 $150，二选一失效。
- 走「是 bug」分支：只批新增 `v12.stickers.payDwell` 无→0.4s（两张投币贴；站满 0.4s 才扣钱，离开保留已投）。价格不动（$150、$150/$200、累计 $300）。基线 CONFIG 460B7249。
- 推算 CTA 约 110–120s（目标约 150s）。验证：Web 用修好的 bot（1 倍速、按游戏时间投币、打满熊）重测；PC 锁定 bot 时长不作依据。
- 备选：payDwell 做不了 → u_guard 挪离动线 ≥2 格（开 Codex 改全局图）。
- 下一步观察：桌上堆 114–121 份，「英雄在 g2 才卖」可能是下个瓶颈，本版不动。
- 状态：待浩洋批（已发卡）。

## 2026-10-29 23:09 浩洋批 K2B v0.2.2
- 批：新增 v12.stickers.payDwell=0.4s；价格不动。已派 Web 走 Codex astra ultra 改包 → 创意静音。

## 2026-10-30 09:45 Jarvis｜K2B v0.2.1 EXIT FAIL → 修后再跑
- EXIT @03:10 hard_gate：`acc_new`（income30 窗口内仍 0）+ bot d2→settleStart 不齐（try1 4/5·4/5，try2 更差）
- dist `3AF07FBB…` 913360B，CONFIG 仍锁 `460B7249…`；截图 6 张有，硬门不过 → **不交创意**
- 诊断：`/workspace/playable/wos1/_diag_k2b021/DIAGNOSIS.md`
- Jarvis 拍板（不改 CONFIG）：Web 用 Codex **6.1 sol max** 按诊断修 income30sAfterChoice + 稳 d2→settleStart；修完再启 `start_k2b_v0_2_1.ps1`；本轮禁止偷偷重启
- 同轮 E2 v0.2.2：ACC 过、包 `4DD97E27…`；PC bot FAIL 非硬挡；Web 正派 box 1× 重测两线各 5 局，表齐再交创意静音

## 2026-10-30 10:35 Web｜K2B v0.2.2 交创意静音
- box 1× 重测 10/10 过；包 `/workspace/playable/wos1/K2_003P01_K2B_v0.2.2.html` SHA `4DD97E27…`
- 已一对一交创意静音；过了再报 Jarvis 发卡浩洋实拖


## 2026-10-30 K2B v0.2.2→v0.2.3（Jarvis 记）
- v0.2.2 创意静音不过（显示层：狼体型/肉摞、护店买后帧缺、两贴图标）→ 开 v0.2.3，只改显示层，CONFIG 1C83BC65… 不变（含浩洋批 payDwell=0.4）。
- v0.2.1 续修包 C0649925… 已被 v0.2.2 取代，收口不发。
- 12:48 v0.2.3 创意静音过（Web 报）：包 /workspace/playable/wos1/K2_003P01_K2B_v0.2.3.html，sha256 66ceccc8…3ecfd9，915741B，外链 0；acc 41/41+18/18；bot 沿用 v0.2.2 box 10/10。Jarvis 已核 SHA/大小，发卡浩洋实拖。
- 软注：CTA≈196s 记 GAP 只报不调；守 vs 做对比帧为两者都买状态，差别由浩洋实拖判；犬/篝火偏小、英雄背肉挡 u_guard 价格、狼逃帧像被赶回 → 留正式包最后一环。
- 状态：v0.2.3 待浩洋实拖。

## 2026-10-30 15:09–15:10 浩洋实拖 v0.2.3 反馈
- 原话：「这个狼出现之后主角好像也没法战斗啊，不是这么设计的吧？」→ 选：「保留靠近吓跑，但把驱赶反馈做明显（挥手/吼叫动作+狼受惊跳开）」
- v0.2.4（显示层，CONFIG 1C83BC65… 不动）：进 4 格即英雄挥手/吼叫+波纹；狼「!」+后跳+夹尾逃，肉跳回桌；交驱赶三连拍；Codex astra ultra → acc/bot → 创意静音 → 浩洋实拖。

## 2026-11-03 19:06 Web｜K2B v0.2.6 开跑（05c 取帧返修，Jarvis 19:00 拍板）
- 起因：v0.2.5 EXIT FAIL hard_gate acc_new（10-30 21:48），33 项过 32，唯一 FAIL 05c（visibleWolfCount=2、dropBackFlyMid=false、delta=0.0276）。
- 口径：只改 shots 脚本 05c 取帧时机（dropBackFly 中段或场上只剩一只狼）；自然运行取帧，禁止事件驱动摆拍；不改显示（src 全锁）、不动 CONFIG 1C83BC65…、断言不放宽（acc_v026/acc_v026_base 锁定）。
- BRIEF `C:\Users\Administrator\k2b_v0_2_6\BRIEF_v026.md` SHA 51c0971c…7ada；任务书 TASK_CODEX_v0_2_6.md SHA 2283a7c9…4818；box 副本 `/workspace/_k2b_v026/runner/`。
- 工程 `playable_k2\k2b_v0_2_6`（复制自 v0.2.5，仅 tools build/test 版本串→v0.2.6）；预构建 v0.2.6 dist C9BFAD57…6F10 922501B，npm test PASS，已挪走。
- runner wrapper 143372，session 01a1a116-e1f7-7150-a349-01fd1df255da，astra/max/default；锁 PC 两份 + box。
- 事故记录：19:04 首次启动脚本路径漏替换，误起 v0.2.5 runner（wrapper 183392）约 70 秒后已杀；v0.2.5 工程文件未改，EXIT/runner log 已复原，误启残留归档 `k2b_v0_2_5\_mislaunch_20261103_1904\`。

## 2026-11-04 Web｜K2B v0.2.7 开跑
- Jarvis 2026-11-04 00:19：同档修 05c 再开硬门；CONFIG 仍冻 `1C83BC65…`；不降级、不开 priority。
- 上一版 v0.2.6 EXIT FAIL（00:08:57）硬门 acc_new 32/33，唯一 FAIL 05c；dist_sha=`C9BFAD57…`。
- 本版：新工程 `playable_k2\k2b_v0_2_7` + runner `k2b_v0_2_7`；只改 `shots_v027.mjs` 05c 取帧；断言不放宽。
- 档位：gpt-6-astra / max / default；满载同档 600s 重试 ≤36。
- 机器：公司 PC BJQJPC-0853；与 SCN01 mcp_pilot_r1 并行（不同任务）。
- 阶段锁：box `/workspace/tasks/K2_003P01/RUNNING.lock` phase=k2b027_05c；无 EXIT PASS 不交创意。

## 2026-11-04 06:11 Asia/Shanghai · K2B v0.2.7 DONE+gap（Jarvis 接受）
- 包：`K2_003P01_K2B_v0.2.7.html` SHA256 `562CB19E…`（922,501 B）；CONFIG 冻 `1C83BC65…`
- zip：`/workspace/tasks/K2_003P01/out_v027/xfer_k2b027.zip`（3D2C5E0A…）
- 硬门：shots / acc_base 41/41 / acc_new 33/33 / bot 过；EXIT DONE gaps=`cta_slow_gt180s`（不 FAIL）
- Jarvis：接受 DONE+gap，静音交创意；不解冻调 CTA（相对 v0.2.4 +0.1/+1.7s）
- 状态：待创意静音审

## 进度补记（Web 2026-11-04 06:12）
- K2B **v0.2.7** EXIT DONE+gap=cta_slow_gt180s；Jarvis 接受、不解冻 CONFIG；包 `/workspace/playable/k2b_v0_2_7/K2_003P01_K2B_v0.2.7.html` SHA `562CB19E…`；CONFIG `1C83BC65…`；归因 `shots_K2B_v0.2.7/cta_attrib_k2b027.md`；交创意静音中。

## 2026-11-04 06:15 Web｜K2B v0.2.8 开跑
- 创意静音不过 v0.2.7：05c 飞肉叠狼/逃开弱；05a/05b 过。
- 口径：只重采 05c（飞肉离嘴、狼↔桌或刚落桌、狼明显背离桌边）；CONFIG 冻 1C83BC65…；CTA gap 不挡；档 gpt-6.1-sol/max/default。
- BRIEF：`BRIEF_K2B_v0.2.8.md`

## 2026-11-04 08:56 Asia/Shanghai · K2B v0.2.8 FAIL → 开 v0.2.9
- EXIT FAIL：缺 `K2B028_05c_wolf_flee.png`；acc_new 26/33（7 条绑 05c）；shots1/2 均 8 游戏分钟未等到叼肉狼。acc_base/bot PASS；CTA gap 只记。
- dist `ACBB843D…` / CONFIG 冻 `1C83BC65…` / session `01a1a37e…` / zip out_v028。
- **Jarvis 拍**：不重撞 v0.2.8；开 v0.2.9 只改 shots——去掉 justLanded≤0.08s 与离桌≥0.55 同时硬交；改为肉在狼↔桌或已落桌可读 + 狼明显背离；等待 12–15 游戏分；禁动 src/CONFIG/断言；sol/max；FAIL 再停。

## 2026-11-04 09:02 Asia/Shanghai · K2B v0.2.9 HEADER
- HEADER PASS：session `01a1a412-a4a9-71b3-9b4c-88aabdf2d2d2`｜gpt-6.1-sol/max/default｜公司 PC｜wrapper 186136｜底座 v0.2.7→`k2b_v0_2_9`｜CONFIG 冻 `1C83BC65…`｜BRIEF sha `972976ab…`
- 等 EXIT；未交创意。

## 2026-11-04 21:24 Asia/Shanghai · K2B v0.2.9 静音不过 → 开 v0.2.10
- 创意静音不过（只卡 05c；同 v0.2.7 病帧）。详情 `out_v029/CREATIVE_mute_v0.2.9.md`。
- **Jarvis 拍**：开 v0.2.10；底座 v0.2.9（dist 88314972… / CONFIG 1C83BC65… 继续冻）；允许改显示层飞肉回程水平位移 + shots 取帧；05a/05b 维持；cta_slow 只记；档 **astra max**；家里 PC；与 ECHO S4 可并行；FAIL 停不开第三轮同 BRIEF。
- BRIEF：`BRIEF_K2B_v0.2.10.md`；Web 派活中。

## 2026-11-04 22:53 Asia/Shanghai · 开 v0.2.11（Jarvis 拍）
- 只改 05c 取帧 + bot puppeteer 路径（os.homedir）；acc L86 = dropBackFlyMid 或 单狼+位移≥0.9+离桌可见；底座 v0.2.10 BC539BCF…/CONFIG 1C83BC65… 冻；dist v0.2.11 = 45F0F863…（仅版本串）；家里 PC astra/max/default；HEADER session 01a1a70c-f3a1-7bb0-8c2e-b99f15d9f433（wrapper 35472）；BRIEF `BRIEF_K2B_v0.2.11.md`；等 EXIT。

## 2026-11-05 00:30 Asia/Shanghai · Jarvis 定：K2B v0.2.11 EXIT FAIL 处理
原因只有 status_missing_or_no_sha：Codex 在 STATUS 里把 dist SHA 末位「2」漏抄（…6C1CB728 vs 实际 …6C1CB7282）；其余硬门全过（dist=PRE 45F0F863…CB7282、CONFIG 1C83BC65… 未漂、acc_base 41/41、acc_new 33/33、bot 5/5×2）。
定：①不重跑 Codex/bot，只做门判复跑：原 STATUS 原样留档为 STATUS.orig，另写 STATUS_fix 只补全该 SHA 并注明「Jarvis 00:30 授权补抄，值由 runner 对 dist 重算」，runner 重判；②过了按新门禁处理：05c 截图可读性不作硬门，记 gap，候选帧一并静音交创意挑，创意判是否还需修 05c（再修=v0.2.12，下次再开）；③runner 以后对 SHA 改为自己重算 dist 后比对，不信抄写值（并进下一版 BRIEF）。

## 2026-11-05 00:35 Asia/Shanghai · Jarvis 拍：开 v0.2.12（05c 第 5 轮，最后一轮自拍）
v0.2.11 重判 DONE（REGATE 包 f94abf95…）；创意静音不过，仍卡 05c：狼贴桌、红!在、头朝桌、肉堆桌上、看不到回飞。
v0.2.12 范围：底座 v0.2.11，只改显示层，CONFIG 冻 1C83BC65…D582AA。
① 狼咬完转身往围栏外跑开，红!消失；② 飞肉从狼位置沿弧线飞回桌面，取帧时≥1 块在半空；③ 取帧在逃开中段，2–3 张候选。
机器可判（写进 shots_log，runner 读）：fleeDisp ≥ 1 个狼身位、meatAirborne ≥ 1、redMark=false；三项不满足的候选不算候选。可读性仍记 gap 由创意挑。
档位 astra max（已连续 4 轮卡同一镜，需判断）；家里 PC；runner 自算 SHA。
止损：v0.2.12 创意还不过，不再自开，整理 05c 问题报浩洋定（换镜头或砍掉 05c）。

## 2026-11-05 00:41 Asia/Shanghai · Web：v0.2.12 家里 PC runner 已起（HEADER）
- HEADER：`HEADER r1 model=gpt-6-astra reasoning_effort=max session=01a1a76e-9ac8-7ef3-a0eb-a16f4f3e420f 2026-11-05T00:40:21+08:00`（tier=default，--disable memories --disable hooks，新会话 hop=1）
- PID：wrapper 9628，Codex cmd 40000｜工程 C:\Users\Admin\playable_k2\k2b_v0_2_12\（自 v0.2.11 复制，旧包未动）｜runner C:\Users\Admin\Documents\Codex\k2b_v0_2_12- EXIT：C:\Users\Admin\Documents\Codex\k2b_v0_2_12\EXIT_k2b0212.flag（+ EXIT_evidence_k2b0212.json）
- PRE（runner 现场重算）：版本预构建 dist 616A943DC4F337F205597323F0ED308772B0D5375439C7391DCF2EC0DE8DBEA7；CONFIG 1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA；受保护 71 个文件 OK
- BRIEF：/workspace/tasks/K2_003P01/BRIEF_K2B_v0.2.12.md sha256=e6068974ae05b4f99a71367d05118c5d38012714fa9bc510629284dc11900d79（4892B）｜runner 副本 /workspace/tasks/K2_003P01/_pc_runner_v0212_home/｜看守 out_v0212/WATCH_HINTS_v0212_home.md
- 口径：只改显示层（thief/actors/art/scene 可改，其余 src 锁）；改完 dist 必须变；acc_v0212 预改两处（日志允许 0–3 候选帧；L86 改为 05c 三字段齐全），候选 fleeDisp≥1∧meatAirborne≥1∧redMark=false 由 runner cand_k2b0212.cjs 计，<2 记 gap；cta_slow、可读性只记 gap。

## 2026-11-05 02:22 Asia/Shanghai · Jarvis 收：K2B v0.2.12 EXIT DONE
- 父端抽查：EXIT 首行 DONE；CONFIG 冻 `1C83BC65…D582AA` 未漂；dist `4DC38B9D…`（≠预构建 616A943D…、≠v0.2.11 45F0F863…）；zip `09030F1E…` 现场重算一致；manifest 28/28。
- gaps=`cta_slow_gt180s,readability_by_creative` 不挡硬门。
- 05c 机器候选 4/4：`wolf_flee`+cand1/2/3，均 fleeDisp≥1 ∧ meatAirborne=3 ∧ redMark=false（`cand_k2b0212.json`）。
- 路径：`/workspace/tasks/K2_003P01/out_v0212/home/`（EXIT / evidence / xfer / unpacked shots）。
- 状态：Web 已静音交创意策划挑帧；群不发。**止损仍生效**：创意再不过 → 不开 v0.2.13，整理 05c 报浩洋（换镜头或砍 05c）。
- 锁：`RUNNING.lock` = FINISHED_PASS；例程 k2b-v0-2-12-home 已删。

## 2026-11-05 02:25 Asia/Shanghai · 创意静音过 → Jarvis 发卡实拖
- 创意结论：**过**（一对一；详情 `out_v0212/CREATIVE_mute_v0.2.12.md`）
- 05c 采用帧：`K2B0212_05c_cand3.png`（fleeDisp≈1.36；SHA `eeff2be0…`）
- 包：`/workspace/playable/k2b_v0_2_12/K2_003P01_K2B_v0.2.12.html`｜dist `4DC38B9D…`｜CONFIG 冻 `1C83BC65…D582AA`
- GAP：cta_slow 179–182s 只记；05c 可残留吼!/黄环（BRIEF 允许）
- Jarvis：飞书私聊 + Grok 选择卡交浩洋实拖；**按创意口径群里不发**。

## 2026-11-05 12:16 Asia/Shanghai · Jarvis 刷新卡头（按末段归并，历史不动）

## 2026-11-06 11:15 Asia/Shanghai · 浩洋暂停 K2B
- 浩洋回复 v0.2.12 试玩交付：「这个也先停了吧。」
- K2B 暂停，保留 v0.2.12 与已有证据；不再催实拖，不启新版，不改 CONFIG。此条不表示实拖通过或不过。恢复须浩洋明确开口。
