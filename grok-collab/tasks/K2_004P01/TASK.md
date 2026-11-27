# K2_004P01 N3 资源冲刺（Resource Rush）
> 本卡是该任务唯一准的版本。查不到写"待补"，不编；区分 事实 / 假设 / 待验证。
- 编号：K2_004P01　项目：K2　类型：P（试玩）　序号：01
- 当前版本：v2.6（v2.6b，包 5a1c5143…；冻结，任务已暂停）
- 负责人：卡头未写；下一步第 1 项归 UX（找参考），重启由 Jarvis
- 状态：已暂停（2026-10-20 21:43 浩洋叫停；学习门槛不过，等 UX 参考后再重启）
- 更新：2026-10-20 21:43（UTC+8）by Jarvis（浩洋叫停，等参考）
- 来源：`/workspace/playable/n3_v2/STATUS.md`、`/workspace/playable/N3_READABILITY_v2.md`、`/workspace/playable/N3_PRIORITY_GRAYBOX.md`、`/workspace/playable/n3_ACCEPTANCE.md`

## 当前版本
- 版本：**v2.6**（v2.6b，表达可读性润色）
- 包：`/workspace/playable/n3_v2/n3_resource_rush_v2_6.html`
- SHA256：`5a1c51438ade4145e20f06ed6bcf148d76c4be344d783ab2454d5ece493a9c14`（2026-10-20 实测，与 STATUS v2.6b 一致）　大小：1,231,822 B
- 执行机：公司 PC（机器名待补）　工程路径：`C:\Users\Administrator\playable_n3`（PC 上同名包 `C:/Users/Administrator/playable_n3/n3_resource_rush_v2_6.html`）
- CONFIG：**冻结**（v2.3 起数值冻结，config.ts 未改）　SHA256：待补
  - 本版改值：未改（v2.6b 唯一源码改动 `app/src/Game.ts`）。已知值：PRESSURE_PARTS_THRESHOLD=1、ENEMY_HP=85、TURRET_DAMAGE=12

## 基线与参考
- 对照物：静帧 `/workspace/playable/n3_v2/drag_to_glow.png`、`first_rush_all_collected.png`、`gameplay_pickup_float.png`；PC 截图 `C:/Users/Administrator/playable_n3/shots/open_rush.png`、`drag_to_glow.png`、`pickup_feedback.png`、`open_rush_v3.png`
- 权威文档：玩法规则 `/workspace/playable/N3_resource_rush_rules_v1.html`（另有 `N3_resource_rush_rules_v1.1.html`，以哪版为准待补）；TECH_REQ `/workspace/playable/TECH_REQ_n3_resource_rush_v1.md`；验收 `/workspace/playable/n3_ACCEPTANCE.md`；通用规范 `/workspace/playable/PLAYABLE_COMMON_RULES_v1.html`

## 浩洋最新反馈（原话）
- 2026-10-20 21:43（v2.6，群聊）："004停掉吧，这个方向得给我找个参考，我玩不懂现在的版本"
- 2026-10-17 时间待补（针对灰盒 v1）："完全看不懂"（据 `N3_READABILITY_v2.md` 转述，完整原话待补）

## 待浩洋决定
- 无

## 已定决策
- 2026-10-20 21:43｜浩洋｜停 K2_004P01；先找同机制可玩参考，浩洋过目后再重启；当前包不再改
- 2026-10-17｜浩洋/Jarvis｜禁止再交灰占位当可玩；开场直接第一次 Rush，地上 2–3 个一眼能认的发光物；首 3 秒"拖去捡"提示；禁满屏灰；中央禁大倒计时
- 2026-10-17｜浩洋/Jarvis｜可点灰盒优先于观感/文档；玩法以 `N3_resource_rush_rules_v1.html` + TECH_REQ 为准
- 2026-10-18｜Web前端开发｜Rush 全捡提前结束（"全部捡到！"横幅），数值不动（v2.4/v2.5）

## 验收口径
- 自测（Web 硬门）：不看文档，静音 3 秒能知道"拖人去碰光"，否则 FAIL 不发群。
- TECH_REQ H 待人工项：A1 file:// 开且控制台 0 错误、A2 窄屏不越界、A3 输入跟手、A4 至少两轮守浪→Rush→回基、A5 拾取可读且超时消失、A6 倒计时不压过发光物、A7 资源转化可读、A9 CTA 可点、A10 CONFIG 与规则表一致。
- 浩洋门：浩洋实拖。

### 验收记录
| 门 | 版本 | 谁验 | 结论 | 看过范围 | 证据路径 |
|---|---|---|---|---|---|
| 浩洋门 | v1 | 浩洋 | "完全看不懂"（转述） | 待补 | `/workspace/playable/N3_READABILITY_v2.md` |
| Web 硬门（静音 3 秒） | v2.6b | Web前端开发 | 自评 PASS（表达层；开场静帧不能证明触碰后的收集事件） | 开场静帧 + `?shot=2`、`?shot=3` 截图 | `/workspace/playable/n3_v2/STATUS.md` v2.6b 节 |
| TECH_REQ H 人工项 | v2.6 | 待补 | 待补 | 待补 | 待补 |
| 浩洋门 | v2.6 | 浩洋 | 待实拖 | — | — |

## 分工（与 README 默认分工不同的、本轮事项）
| 事项 | 做 | 批 |
|---|---|---|
| 规则/平衡（波数、成本、少捡代价） | 产品策划 | 浩洋 |
| 首 3 秒与静帧表达 | 创意策划 | 浩洋 |
| 实现/构建/截图/录屏 | Web前端开发（PC Codex，工程 `C:\Users\Administrator\playable_n3`） | 创意复核 |

## 已知问题与排队事项
- [ ] 全捡路径整局约 29s，低于规则 §0 目标 45–60s（假设）；是否补节奏待产品定
- [ ] 产品正式平衡表未落盘：WORK_COST_PARTS、PARTS_PER_PICKUP 仍为临时 1（标 ??）
- [ ] CONFIG SHA、交浩洋时间、浩洋原话完整版、执行机机器名待补
- [ ] 包名 `n3_resource_rush_v2_6.html` 没用编号命名（应为 `K2_004P01_v2.6.html` 式），下一版起按 AGENTS §1 命名（评审 C1）

## 下一步（每步写负责人）
1. UX：找 1–2 条资源冲刺/出门捡资源回防类参考，标 0–15s 怎么玩
2. 产品据参考重写规则 → 浩洋过目后 Jarvis 重启卡
3. Web：004 停工，v2.6 包冻结不改

## 版本历史（一行一版）
| 版本 | 日期 | 包 SHA | CONFIG SHA | 改了什么（一类） | 结果 |
|---|---|---|---|---|---|
| v1 | 10-17 | `c5d24ddb040143306650a8088eaed366667496593da9baa45bd043c13b95eb4a`（`/workspace/playable/n3_resource_rush_v1.html` 实测；是否即浩洋看过的那份待核） | 待补 | scaffold 灰盒 | 浩洋：看不懂 |
| v2–v2.5 | 10-18 | `018cbcbda0e518aa6890679e45ca7356448a057ad3bd59e2cc07d24972e8b2a7`（v2.5 包 `/workspace/playable/n3_v2/n3_resource_rush_v2.html`） | 冻结（SHA 待补） | 首段 Rush、结算去矛盾、提前结束、建造表现、全捡横幅 | 过程见 `n3_v2/STATUS.md` |
| v2.6 | 10-18 | `5a1c51438ade4145e20f06ed6bcf148d76c4be344d783ab2454d5ece493a9c14` | 冻结（SHA 待补） | 表达可读性：开场隐 HUD、齿轮零件箱、人形英雄、引导箭头 | 已交浩洋等实拖 |

> 包 SHA 为 2026-10-20 19:30（UTC+8）前后在 box 上 sha256sum 实测全长。

---
## 【可选 P】试玩
- 引擎：Phaser 3（包内含 "Phaser 3.60." 字样）+ TS（据 STATUS `tsc --noEmit`）
- 单文件大小：1,231,822 B
- 自测命令：PC `tsc --noEmit`、`npm run build`、截图 `node app/shot_23.cjs`（完整参数待补）
- 浩洋实拖记录：
| 时间 | 版本 | 局数 | 结果 |
|---|---|---|---|
| 2026-10-17 时间待补 | v1 | 待补 | "完全看不懂"（转述） |

## 2026-11-05 12:16 Asia/Shanghai · Jarvis 刷新卡头（按末段归并，历史不动）
