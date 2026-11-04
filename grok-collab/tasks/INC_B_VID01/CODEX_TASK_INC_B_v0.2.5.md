# CODEX_TASK — INC_B_P01 v0.2.5 改包（机制：示范单→第二趟被截；本会话唯一阶段 = 改包+构建）

> 写于 2026-11-03 Asia/Shanghai。会话 `incb025_build`；档位 gpt-6-astra / ultra / default（禁 priority/fast）；新会话，不 resume。
> 只读：本任务书 + `RULES_AGENTS_S6.md`（AGENTS §6 快照）+ `BRIEF_INC_B_v0.2.5.md` + r2 原文 `CREATIVE_r2_20261103.md`（规格冲突以原文为准）。不读 TASK.md 全文。
> **启动前提（runner preflight 核，任一不满足拒绝启动）**：① 本任务（incb025_build）无活的 RUNNING.lock（禁同任务重复启动；其它任务的锁不挡，2026-11-03 18:56 AGENTS §6 新规，不等 K2）；② r2 布局图（Mac 出，任务书 `CODEX_TASK_INC_B_v0.2.5_layout.md`）已经浩洋看过，图路径+SHA 已填入 BRIEF §2，且发车地贴/目的地坐标已从浩洋看过的图上取值填入本任务书 §3（图上「建议值」未经浩洋看不算）；③ BRIEF 与本任务书版本号均为 v0.2.5。

## 0. 授权与基线
- 浩洋 2026-11-03 16:52：「批 r2，动 CONFIG 开做」→ **CONFIG 已批解冻，仅限 §3 清单**。
- 浩洋 2026-11-03 16:07（v0.2.4 不过）：「这个货车我还是玩不懂」——不知道货车是干什么的。
- 基线包：`INC_B_P01_v0.2.4.html` SHA `3DB6901918F40EF1F99D11D832A822C8CFF11E7CA17669599A5F4E8C526B915D`
- 基线 CONFIG：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E`（开工时 `src\config.ts` 必须仍等于它，否则停）
- 工程：runner 已把 `C:\Users\Administrator\playable_k2\inc_b_v0_2_4\` 复制为 `...\inc_b_v0_2_5\`，并已改好构建输出名 `dist\INC_B_P01_v0.2.5.html` 与版本串 `INC_B_P01 v0.2.5`。你只在 `inc_b_v0_2_5` 内工作。

## 1. 要做成什么（玩家体验，按自然局时间；以 r2 原文 `CREATIVE_r2_20261103.md` sha256 `13e75e41677b57e0aa1ec6f65471ff738c835bfc88de31088697b3da98bcdae2` 为准）
1. **0–3s 示范单**：开局货车停在 deliveryZone，车上已预装 2 箱，车头标 `$60`；车旁「发车」地贴 + 手指指向它；英雄踩上地贴 → 立即发车。
2. **3–7s 跟车到站**：镜头跟车沿公路往下开；路尽头的目的地图标（营地/城门，带 $ 徽标）**开局即可见**；到站卸货变一串金币。示范单**不触发 raid**（不刷劫匪、不出劫车预告/横幅）。
3. **7–10s 金币飞回**：金币**沿公路**飞回店里钱堆（g1_cash），左上 `$0→$60` 跳字（与 HUD 位置关系按 BRIEF §5 待定项；未定前按 Jarvis 回复，STATUS 写明取舍）；空车回停靠区。换币、金币起飞、`$` 跳字**同一帧**。
4. **10s 起玩家首单**：车头亮 `📦 0/2`（挂车头、随车移动）；手指从烤架指到车旁绿区（装货区），进入厨环；**公路中段**亮劫匪预告图标（位置按浩洋看过的布局图）。
5. **第二趟被截**：装满发车 → 在 ambushPoint 被截，车头 `$` 减少、箱子被扛走（保留跟镜 + 扛箱三连拍 + ⚠ 防守入口）；打回的箱子补回车上（`$` 同步恢复）；到站金币飞回 → 二选一投币（护卫 / 车队），之后流程（第二单→里程碑→环→CTA）不变。
6. **去掉 v0.2.4 开场扫镜**（S0 常驻货车保留）。
7. 编号口径：示范单不计入 order1/order2；r2「第二单」= 玩家首单 = `order1`，「第三单」= `order2`；`shop.revealOn 'order1Return'`、`milestone.after 'order2Return'` 语义不变，raid.perOrder 只作用于 order1/order2。

## 2. 顺手修（显示层，代码常量，不进 CONFIG）
- F1：`truckIntercepted` 时红✕不得盖住箱子（移位或缩小，箱子在 V2a 帧中可辨）。
- F2：所有货量计数统一写法 `📦 n/N`（消除「✕0/4」与「0/2」两种写法）。

## 3. CONFIG 改动（`src\config.ts` 中 `incB` 段；键名已定，Jarvis 2026-11-03 确认）
| 键 | 旧 | 新 |
|---|---|---|
| `order.revealAfter` | `'firstCash'` | `'start'` |
| `demoOrder`（新增） | — | `{ enabled: true, preloadBoxes: 2, value: 60, raid: false, departOn: 'departPad' }` |
| `departPad`（新增） | — | `{ pos: [<填>, <填>], radius: <填>, appliesTo: 'demo' }` |
| `destination`（新增） | — | `{ pos: [<填>, <填>], icon: true }` |
| `raid.skipDemo`（新增） | — | `true` |
| `fallbackReturnLoad`（新增） | — | `{ enabled: false, boxes: 2 }` |
- `<填>` 由 Web 在启动前从浩洋看过的布局图抄入；若仍为 `<填>` → **不要开工**，STATUS 写「坐标待补」后退出。
- 新增值一律 `Object.freeze`，写注释：`// INC_B_P01 v0.2.5 (2026-11-03 UTC+8, 浩洋批 r2 16:52)`。
- 除上表外 `src\config.ts` 任何字节不许变（portions 2 / portionsOrder2 4 / boxValue 30 / deliveryZone / raid 其余键 / defense / income / shop / guard / fleet / milestone / territory / cta 等）。`demoOrder.value` 必须 = preloadBoxes × boxValue。
- 实现 `fallbackReturnLoad`：`enabled:true` 时，示范单到站空车回程自带 2 箱、回到 deliveryZone 直接发第二趟（跳过装货），厨环顺延到第三单（order2）。**本会话保持 false**；开关已含在「批 r2」内，但只由 Web 岗在 gate 标 `fallback_needed` 后翻开并重跑、报 Jarvis，Codex 不翻。
- 动画时长、手指、图标、计数样式等显示常量写代码，不进 CONFIG。

## 4. 必须保留（不得回退）
- S0 常驻货车；劫车跟镜；扛箱三连拍（truckIntercepted / banditGrab / boxOffTruck）；`⚠ 防守 Ns`；护卫/车队二选一与 idleAutoPick；里程碑、环 1.0→1.35、CTA。
- 现有事件名保留；新增事件建议：`demoShown`、`demoDepart`、`demoArrive`、`demoCashFly`、`fallbackReturnLoad`（供 bot/截图计时）。

## 5. 禁改项
- 不改 tools\*.mjs、refs_*、docs、_keep_*、_cand_*、本任务书、runner 脚本、bot/acc 判定口径。
- 不碰其它工程（`inc_b_v0_2_4` / `_2_3` / `_2_2` / `_2_1` / `_2`、K2 各工程）与其它 runner。
- 不覆盖旧包；不 commit / push / 上传 / 发布（C14）；不 zip、不 bot 长跑、不拷 box（硬门另开会话）。

## 6. 本会话流程
1. 核 `src\config.ts` SHA == C8ACDEC0…；不等 → 停。
2. 按 §3 改 CONFIG；按 §1/§2 改代码。
3. `npm run build` → `dist\INC_B_P01_v0.2.5.html`；`npm test` 必须 PASS（若旧测试断言旧 CONFIG 值导致失败，写清是哪条，**不改测试口径**，STATUS 报 Jarvis）。
4. 浏览器自检一局（非长跑）：确认示范单 0–3s 可发车、镜头跟车、目的地开局可见、到站金币沿路飞回 + $0→$60 同帧、示范期无 raid、10s 后 `📦 0/2` 挂车头 + 公路中段预告、第二趟被截时车头 $ 减少。只记观察，不写 PASS 代替硬门。
5. 写 `STATUS_INC_B_P01_v0.2.5.md` 草稿（简体中文 UTF-8）：新 CONFIG SHA 全长；CONFIG 旧→新逐键；代码改动对照 §1 第 1–7 条 + F1/F2；自检观察（事实/假设/待验证分开，C8）；未做项。
6. 退出。**不要**自写 EXIT（runner 写 `EXIT_incb025_build.flag`）。

## 7. 停止条件
- 需要改 §3 以外的 CONFIG 值才能达成 → 停，STATUS 写「待浩洋批」，不偷改。
- 坐标仍为 `<填>`、基线 SHA 不符、发现有别的会话在跑 → 停。
- 满载由 runner 同档每 10 分钟重试，不降级。
- 单会话约 1.5h / 150 次调用收尾，写 STATUS 交接，不续旧会话。

## 8. runner 硬门（build EXIT，由 runner 判）
- npm test PASS；包存在、≤2MB、版本串 `INC_B_P01 v0.2.5` + 新 CONFIG SHA 前 8 位；旧版本串计数 0；外链 0。
- 包 SHA ≠ 3DB69019…、≠ 预构建；旧包未变。
- cfg_diff 白名单：相对 C8ACDEC0… 只允许 §3 表内键变化；新 SHA 写入 EXIT 与 STATUS。

## 9. 下一会话（gate，另开；不在本会话做）
档位 gpt-6.1-sol / max / default；锁本次 dist + 新 CONFIG SHA；acc + bot + 截图，按 BRIEF §7：
- U0 `demoDepart` ≤3.0s；U1 换币 + 金币飞回 + `$` 跳字同帧、示范期 raid 事件 0；U2 `📦 0/2` 挂车头 + 手指指绿区 + 公路中段劫匪预告；V2a/V2b/V2c 全部 ≤45s；
- 自然局 ≥2 局到 CTA（guard 1 + fleet 1；source 必须是自然 bot，event_driver 不算）；报「玩家首单 orderShown 相对开局」（对照 v0.2.4 guard 181.376s）；
- 截图：U0_depart / U1_cash_fly / U2_order_hud / V1 / V2a / V2b / V2c / V3 / V4_cta，全部来自终版包 file://；
- 任一自然局截车 >45s → EXIT 写 FAIL+`fallback_needed`（gate 不自翻）；由 Web 岗把 `fallbackReturnLoad.enabled` 翻为 true、重锁 CONFIG 后重跑 gate，并报 Jarvis。
