# INC_B_VID01 BRIEF v0.2.5（机制：示范单→第二趟被截｜CONFIG 已批解冻）
写于 2026-11-03 Asia/Shanghai；16:59 按 r2 原文逐条对照改正。规格冲突以 r2 原文为准；版本/历史以 TASK.md 为准。≤8KB。

## 0. 规格来源（必读）
- r2 原文：`/workspace/tasks/INC_B_VID01/CREATIVE_r2_20261103.md`，sha256 `13e75e41677b57e0aa1ec6f65471ff738c835bfc88de31088697b3da98bcdae2`（1619B；创意 11-03 16:10，浩洋 16:52 批）。

## 1. 目标
开局先完整跑一趟必成功的示范单（不安排劫匪），让玩家看懂「货上车→运到目的地→金币飞回」；第二趟才被截；自然局截车 ≤45s。

## 2. 开工前置（缺一不开 build）
1. ~~K2 v3.7 硬门 EXIT 且 PC 释机~~ → 2026-11-03 18:56 浩洋新规（AGENTS §6，SHA 19536444…）：不等 K2，**布局图经浩洋看过即在 PC 开**；与其它任务并行，只禁本任务（incb025_build）重复启动（见本任务 RUNNING.lock）。
2. **r2 布局图先行**（AGENTS §2.2 / §6.3 C11、skill layout-first；Jarvis 11-03 确认）：浩洋 Mac 上 Codex 出图，任务书 `CODEX_TASK_INC_B_v0.2.5_layout.md`，产出 `~/Documents/Codex/incb025_layout`。图上标 4 样：发车地贴、目的地、手指引导路径、劫匪预告+截车点。浩洋看过后在此补：图路径+SHA、批的坐标。当前：**未出图、浩洋未看**。
3. 坐标（发车地贴、目的地）只从浩洋看过的图上取；出图前留空，不编（C8）。图上建议值≠已批值。
4. 改 CONFIG 内坐标/数值须浩洋批（C15）；若布局需动 ambushPoint 等表外键 → 停，待浩洋批。

## 3. 当前版本与锁
- 底座：`/workspace/playable/wos1/INC_B_P01_v0.2.4.html` SHA `3DB6901918F40EF1F99D11D832A822C8CFF11E7CA17669599A5F4E8C526B915D`（912043B）
- 旧 CONFIG：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E`（本版作废，改完重锁记新 SHA）
- PC 工程：复制 `C:\Users\Administrator\playable_k2\inc_b_v0_2_4\` → `...\inc_b_v0_2_5\`（不覆盖旧工程/旧包）
- runner：`C:\Users\Administrator\inc_b_v0_2_5\`；会话 `incb025_build`；EXIT `EXIT_incb025_build.flag`（runner 写）
- 目标包：`dist\INC_B_P01_v0.2.5.html` → box `/workspace/playable/wos1/INC_B_P01_v0.2.5.html`
- 任务书：改包 `CODEX_TASK_INC_B_v0.2.5.md`；布局图 `CODEX_TASK_INC_B_v0.2.5_layout.md`
- 规则主本：AGENTS.md `9d64b629…`；codex-dispatch `ae8f1871…`；phaser-playable-release `f4b9acfb…`；layout-first `2adaf927…`

## 4. 浩洋原话（仍生效）
- 11-03 16:07 实拖 v0.2.4 不过：「这个货车我还是玩不懂」（卡点：不知道货车是干什么的）
- 11-03 16:52：「批 r2，动 CONFIG 开做」
- 11-01 17:58「第一轮没看到货车」、10-31 10:23「劫车完全没体验到」：已补部分不得回退

## 5. 规格逐条（r2 原文）
- R1 0–3s：车上预装 2 箱，车头标 `$60`；车旁「发车」地贴，手指指向它；英雄踩地贴即发车。
- R2 3–7s：镜头跟车沿公路往下开；路尽头目的地图标（营地/城门，带 $ 徽标）**开局即可见**；到站卸货变一串金币。示范单不触发 raid。
- R3 7–10s：金币**沿公路**飞回右上钱 HUD，其上 `$0→$60` 跳字；空车回停靠区。
- R4 10s 起：车头亮 `📦 0/2`；手指从烤架指到车旁绿区，进入厨环（做肉装下一车）；**公路中段**亮劫匪预告图标。
- R5 第二趟装满发车：在截车点被截，车头 `$` 减少、箱子被扛走；打回来就补上；到站金币飞回 → 二选一投币（护卫/车队）。
- R6 显示层（Jarvis 已拍板）：车头 $ 价签+📦计数、目的地图标、金币沿路飞回、劫匪预告、手指引导、去掉开场扫镜（S0 常驻货车保留）。
- R7 保留：劫车跟镜、扛箱三连拍、⚠防守入口、护卫/车队、里程碑+环、CTA。
- 编号口径：示范单=第 1 趟，不计入 `order1/order2`；r2「第二单」=第二趟=`order1`，「第三单」=`order2`。shop `order1Return`、milestone `order2Return` 语义不变。
- 已定（Jarvis 11-03 17:09 定）：钱 HUD 右上不动，$ 跳字与金币终点均为它；r2「左上」不改 HUD；只标此一种。

## 6. CONFIG 改动清单（键名已定，Jarvis 11-03 确认）
| 键 | 旧 | 新 |
|---|---|---|
| `incB.order.revealAfter` | `'firstCash'` | `'start'` |
| `incB.demoOrder` | — | `{ enabled:true, preloadBoxes:2, value:60, raid:false, departOn:'departPad' }` |
| `incB.departPad` | — | `{ pos:[留空], radius:留空, appliesTo:'demo' }` |
| `incB.destination` | — | `{ pos:[留空], icon:true }`（公路尽头） |
| `incB.raid.skipDemo` | — | `true`（raid 从第二趟起；perOrder 仍 true） |
| `incB.fallbackReturnLoad` | — | `{ enabled:false, boxes:2 }`（默认关） |
- 留空项只从浩洋看过的布局图抄入。其它键全部不动（portions 2 / portionsOrder2 4 / boxValue 30 / deliveryZone / ambushPoint 及 raid 其余 / defense / shop / guard / fleet / milestone / territory / cta / income）。`demoOrder.value` = preloadBoxes×boxValue。
- 流程（C10）：只改上表 → runner cfg_diff 白名单核 → 重锁记新 SHA → Jarvis 写 TASK 旧→新与新 SHA。上表以外要改 → 停，STATUS 写「待浩洋批」。

## 7. 验收（自然局计时，相对开局；事件驱动不算）
- U0：0–3s 踩贴发车（`demoDepart` ≤3.0s；bot 自然走上地贴）。
- U1：到站换币 + 金币飞回 + `$` 跳字**同帧**；`$0→$60` 可见；示范期 raid 事件=0。
- U2：≈10s 起 `📦 0/2` 挂车头（随车）+ 手指指绿区；公路中段劫匪预告可见。
- 截车：三连拍 V2a `truckIntercepted` / V2b `banditGrab` / V2c `boxOffTruck` 全部 ≤45s（自然局 bot 计时）。
- CTA：自然局 ≥2 局到 CTA（建议 guard 1 + fleet 1），`source` 须为自然 bot，不许 event_driver 代替；报 首趟发车/示范到站/玩家首单出单/首截/投币/到 CTA，两列（相对开局、相对出单）。
- 软肋复测：v0.2.4 guard 局 181.376s 才首出单；本版量出「玩家首单 orderShown 相对开局」写进 STATUS。
- 常规：`npm test` PASS；外链 0；≤2MB；版本串 `INC_B_P01 v0.2.5`+新 CONFIG SHA 前 8 位；旧版本串 0；包 SHA≠3DB69019…。
- **备选（已含在「批 r2」内，Jarvis 11-03 确认）**：任一自然局截车 >45s → gate 在 EXIT/STATUS 标 `fallback_needed`（gate 不自翻）→ 由本岗把 `fallbackReturnLoad.enabled` 翻为 true 后重跑 gate 并报 Jarvis。效果：示范单空车回程自带 2 箱直接发第二趟，厨环顺延到第三单（order2）。翻开后重锁 CONFIG 记新 SHA。

## 8. 顺手修（显示层）
- F1：V2a 红✕盖住箱子 → ✕ 移开/缩小，箱子可读。
- F2：计数写法统一为 `📦 n/N`（v0.2.4 V4「✕0/4」与 E2「0/2」不一致）。

## 9. 档位与执行规矩（Jarvis 11-03 确认）
- 布局图：浩洋 Mac Codex **gpt-6.1-sol / max / default**（不占公司 PC）。
- 改包 build：公司 PC **gpt-6-astra / ultra / default**（首版机制改动，需重新设计）。
- 硬门 gate（acc+bot+截图）：**gpt-6.1-sol / max / default**。
- **禁 priority / fast**；满载同档每 10 分钟重试不降级。
- 改包排期（2026-11-03 18:56 改）：浩洋看过布局图即在 PC 开，不等 K2；不同任务可并行，只禁本任务重复启动。
- 新会话不 resume；runner 代替轮询；`RUNNING.lock` 10 分钟心跳，结束删。一会话一阶段：build/gate 分开，build 不做 bot 长跑/zip/拷 box。
- 出包走 skill `phaser-playable-release`（含 6b/6c），创意静音过了才发卡。
- C4：本版一类变量 = 表达链/订单机制；F1/F2 为显示小修，STATUS 单列。

## 10. 当前一步 / 下一步 / 软注
- 当前一步：BRIEF + 改包任务书已按 r2 原文对照；布局任务书就绪；**未派活**。
- 下一步：拷输入到 Mac → 出布局图 → Jarvis 内审 → 浩洋看/批坐标 → 补 §2/§6 → 启 `incb025_build`（PC，不等 K2）。
- 软注：坐标留空；$ 跳字=右上钱 HUD（已定）；目的地「开局可见」与路尽头 x 远离开局视野的矛盾、预告「公路中段」与 ambushPoint [40,0.7] 位置关系，由布局图给方案后定。
