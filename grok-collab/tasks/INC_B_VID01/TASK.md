# INC_B_VID01 商路订单+中段被截（孵化试玩 P）
> 本卡是该任务唯一准的版本。查不到写"待补"，不编；区分 事实 / 假设 / 待验证。
- 编号：INC_B_VID01　项目：新孵化　类型：P（试玩）　序号：01
- 状态：v0.2.1 创意静音过（2026-10-30 09:48）；待浩洋实拖；CONFIG 锁 A92B1D3B…
- 底座参考：K2_003P01 v1.2.10 循环手感；包装/命名挂孵化，不归 K2；新包建议 INC_B_P01_v0.1.html
- 来源：浩洋 2026-10-28 01:15 选 Inc-B；01:26 改网页试玩；产品 01:30 交试玩规则

## 锁定口径
- 时长主推 20–25s（可剪 15 / 扩 30）
- 主推题材（假设）：末日公路补给站食堂；备选冰原贸易驿站 / 西部驿站烧烤
- 首 3 秒：生肉飞入烤架→翻面冒烟出熟肉（单一因果）；禁同时出订单 UI/敌人/摆块
- 三段：0–8 经营｜8–15 商路被截｜15–22 短防+恢复｜22–25 范围亮起（只结果不摆块）+CTA
- 视频阶段不改 CONFIG；Blender 一律 Codex
- 地块只表达变大结果，不出现摆放决策

## 下一步
1. 创意：布局示意图（烤架/出货口/劫掠来向）+ 逐分镜镜头动线 → 浩洋批
2. 批后：素材制作 → Codex 灰模（先 2s 门再全片，按创意流程）
3. 创意审片 → 测吸量；试玩改包另议

### 2026-10-28 01:21 创意交布局+分镜 v01 → 发卡浩洋
- layout_v01.png SHA 881afc05…；storyboard HTML 37dd5423… / MD a27fd22b…
- 主推 22s；首 3s 投肉烤熟；D1/D2 沙袋机枪；范围亮起不摆块。

### 2026-10-28 01:26 浩洋原话
「在blender建模流程跑通前，暂时不做视频了，这两个还是做网页游戏」
- Jarvis：INC_B 视频线暂停；改做网页试玩原型（商路订单+中段被截）。布局示意 v01 卡作废不批灰模。编号暂沿用 INC_B_*，交付形态改为 P（试玩）。

### 2026-10-28 01:26 浩洋原话
「在blender建模流程跑通前，暂时不做视频了，这两个还是做网页游戏」
- Jarvis：INC_B 视频线暂停；改网页试玩（商路订单+中段被截）。布局示意 v01 卡作废不批灰模。

## 孵化侧试玩验收口径（2026-10-28 01:27｜新项目孵化）
### 必过
1. 放置经营入口：前段经营手感；不以战斗/摆块开场。包装挂孵化。
2. 不摆块：范围变大只作结果表现。
3. 三段可读：经营出单 → 商路被截 → 短防/派援后订单恢复+范围亮起。
4. 题材：主推末日公路补给站食堂（假设）。
### 非目标
不做视频/灰模；不改 K2 CONFIG；不并入 K2 编号。
规则正文等产品。

### 2026-10-28 01:28 浩洋补充
「在做的继续推，全部 Codex。」
- Jarvis→素材制作：视频线仍停；INC_B 灰模不要开；已在做的非视频任务继续；Blender/渲染一律 Codex，不自跑。
- 本卡：素材制作侧无灰模/视频开工；试玩改包由 Web/产品侧承接。

### 2026-10-28 Inc-B 试玩规则（产品，待浩洋批）
- **文首结论**：在 003 做饭链上加「订单交付→一次被截失败态→短防守→范围亮起（只结果）」；最小可玩先验证三段可读，不摆块、不升级建筑。一类变量=Inc-B 事件链。
- **状态机**：S0 厨环 → S1 出单（主推首次收钱后 2s，目标 N=4，交到 g_delivery）→ S2 一次被截（红叉，仅一次）→ S3 短防（敌 4、hp=4、限时 45s，超时免费清场；油金短防开始自动给【假设】）→ S4 订单恢复+范围环 scale 1.0→1.35（只结果）→ 再交一单或 3s CTA。
- **明确不做**：摆块/造建筑；K2-B 升级贴/里程碑；多次劫掠波次；可建造沙袋；不改 K2_003P01 编号；本版不做末日公路换皮。
- **相对 003 CONFIG（旧→新，最小）**：`incB.enabled` true；`firstCashReveal` 主推 `[]`（关 d1/d5 首亮）；新增 `incB.order` / `deliveryZone[32.0,0.7]` / `raid` / `defense` / `territory` / `cta`；**不改** stations/camera/bear/proc 基线；d2 不进结算路径，改由 incB.cta。
- **规格 HTML**：`/workspace/playable/wos1/INC_B_P01_playable_rules.html`　SHA256 `8190cd511fa1a2995c65e7fa3af464a582ee2e755f49567764ca427509dba875`
- **布局 PNG**：`/workspace/playable/wos1/INC_B_P01_playable_layout.png`　SHA256 `9618c9a0c94c97abf8e26d7305226c2d30883020042a87a3cc5a0418e941d7a2`
- **给 Web 最小改动序**：①复用厨环并关/藏首亮贴 → ②delivery+订单 HUD → ③首单后一次 raid 失败态 → ④刷 4 低血劫匪，清完 ring 放大+订单恢复 → ⑤第二单或延时 CTA。
- **【需浩洋批】**：解冻/新增 `incB.*` 全表；delivery 坐标 (32.0, 0.7)；是否关 d1/d5 首亮；raid enemyCount=4/hp=4/once；defense timeLimit=45 + autoClearOnTimeout；territory scaleTo=1.35；油金是否短防开始自动给。
- **下一步**：Jarvis 合卡 → 浩洋批后 Web 改包 `INC_B_P01_v0.1.html` → 创意静音 → 浩洋实拖。与 K2-B 并行、规则分叉。


### 2026-10-28 08:21 Jarvis｜与 K2-B 合卡已发
- 规格 8190cd51… / 布局 9618c9a0… 复核一致。
- 已 1:1 合卡 + 网页试玩原型群 / 孵化群 @浩洋【需浩洋决定】解冻 incB.*。
- 批后 Web 出 INC_B_P01_v0.1.html → 创意静音 → 浩洋实拖。视频线仍停。

### 2026-10-28 10:18 浩洋（卡片）
「两条都批」——K2-B 投币升建筑 + Inc-B 商路被截试玩规则及 CONFIG 解冻数值全部按产品规格批准。
- K2-B：规格 095ce3c0… 布局 e579a544…；解冻 firstCashReveal→三升级贴、u_*、upgrades.levelEffects、milestones.cumSpend；档位切 200/350/550、烤 300/450/650、售 200/400/600；坐标 u_cutter(16.8,2.8) u_grill(24.5,11.2) u_counter(24.0,0.7)；不改 stations/camera/hero/bear/payStep。基于 v1.2.10 出新包（建议 K2_003P01_K2B_v0.1.html），不覆盖 v1.2.10。
- Inc-B：规格 8190cd51… 布局 9618c9a0…；解冻/新增 incB.*；delivery(32.0,0.7)；关 d1/d5 首亮；raid 4敌/hp4/一次；defense 45s+超时自动清场；territory→1.35；油金短防开始自动给（按规格主推）。新包 INC_B_P01_v0.1.html。
- 下一步：Web 交 Codex（6.1 sol 最高档+ultra fast；满载每 10 分钟重试）改包 → 自测+报新 CONFIG SHA → 创意静音 → 浩洋实拖。两包并行、规则分叉。

### 2026-10-28 13:10 Web｜INC_B_P01 v0.1 出包 → 创意静音
- 包 `/workspace/playable/wos1/INC_B_P01_v0.1.html` SHA `0bcdcd9962b3223b0f1910b8626acbd717c9f65508283a2f854d4a26d2e86cf4`
- CONFIG `722c6912a7d4972524cb0a71bd480cfedc121a6055ba043a7bb41d6a8f46cd7d`（只改 firstCashReveal→[]、新增 incB，与规格 §4 一致）；底座 v1.2.10 da239bed… 未变。
- 自测：单文件、0 外链、0 报错，一轮走到 CTA；原脚本 10/15（未过的 5 条不卡流程；45s 超时清场分支测不到）。按规格 §7 前 5 条自判 5/5 过。
- Web 自报风险：范围环太淡、变大不明显；交货区挨着顾客队列；劫匪走向英雄而不是货车（核心「中段被截」可能不成立）；45s 倒计时几乎没压力。
- STATUS `/workspace/playable/wos1/STATUS_INC_B_P01_v0.1.md`；截图 `shots_INCB_v0.1/`。下一步：创意静音 → 浩洋实拖。

### 2026-10-28 13:12 创意｜INC_B_P01 v0.1 静音门不过
- **Inc-B 试玩验收口径（创意五条，以卡为准）**：① 劫匪从东侧公路来，看得出；② 被截的红 ✕ 和丢单一眼可读；③ 45 秒短防有倒计时且有压力；④ 范围环 1.35 只作结果展示，不出现叠块；⑤ 开场 3 秒只有一个可读动作。
- 判定：⑤ 过；③ 无压力，按不过；①②④ 不过。核心「商路中段被截」在画面上不成立。
- v0.1.1 修改：①公路向东延伸到屏边，交满 4/4 后货车沿公路开约 1.5s 到中段，劫匪从右侧屏边沿公路拦截，货车急停抖动、散落货物，红 ✕ 标在货车头顶，HUD 变红，劫匪捡货转向站点；②交货区挪到公路起点，货车放大 ×2、车头朝公路，英雄不挡车；③劫匪改为抢摊位或发货区存货，不主动冲英雄；劫匪放大 ×1.3、加红色标识；倒计时放大放在顶部中央，最后 10s 变红；④范围环线宽 ×3、opacity 0.9，环内铺淡青色 0.15，清场后 0.8s 从 1.0 扩到 1.35，镜头拉远让环在屏内；⑤HUD ✕ 4/4 和 📦 放大 ×1.3。
- 待定：45s 是否缩到约 20s（改数值，需浩洋批，前三项改完再看）；左上角 WHITEOUT SURVIVAL logo 是否换成中性标识（产品/Jarvis 定，不卡这次静音门）。

- 2026-10-28 14:33 Web 交 INC_B_P01 v0.1.1（SHA a0d01222…，CONFIG 722c6912… 未改）；自检创意五条 ①②③不过、④⑤过。Jarvis 定：21 个新增键不进 CONFIG，纯表现的留代码常量；开 v0.1.2 修 ①劫匪沿东侧公路进屏追车 ②红✕挂在货车上、被截时 HUD 才变红；③短防压力要动玩法数值，Web 出候选值，与 45s→20s 一并给浩洋批。

- 2026-10-28 20:55 Web 交 v0.1.2（SHA 56900dfe…，CONFIG 722c6912… 未变），①②过。Jarvis 定：劫匪从屏幕边缘淡入可以接受；被截时序要改成货车行驶中被追上后急停，出 v0.1.3，只改表现。③短防没有损失规则，单调数值做不到；Web 在测试副本里试草案规则（被抢一份扣一份收入，抢光则该单作废），A/B 两组值各配 45s 和 20s，跑 idle 和 normal 两档，出数据后和 45s→20s 合成一张卡给浩洋批。

### 2026-10-29 11:33 Web｜INC_B_P01 v0.1.3 收尾（20/20）
- 包 `/workspace/playable/wos1/INC_B_P01_v0.1.3.html` SHA `044ccf9b…` CONFIG `722c6912…` 未变；外链 0；正式包无实验开关。STATUS `/workspace/playable/wos1/STATUS_INC_B_P01_v0.1.3.md`；截图 `shots_INCB_v0.1.3/`。
- 拦截前货车速度最低 4.933（>0），之后才急停；idle 局 $ 不变；红✕/HUD 不回退。
- 短防实验 160 局：四组都是 idle 全丢、normal 全守；Codex 建议 A45（局限：B 组 catchGap 没测到）。
- Jarvis：转创意静音；过后与「短防时长/损失规则（建议 A45）」合卡发浩洋（改规则属 CONFIG，须浩洋批）。

### 2026-10-29 11:34 创意｜INC_B_P01 v0.1.3 静音过
- 看过 STATUS + T1/T2/T3 + 速度日志；SHA/CONFIG 一致。拦截时序可读；idle $260 不变。路向下延伸（非向东）不卡；WOS logo 由产品定。
- 同意按 A45 报浩洋：每被抢一份扣 1/4 单收入，抢光作废；保持 45s 不缩到 20s。实情：normal 1–2s 清场，四组区分度小，45s/20s 分不开；短防压力靠抢货路径或血量另想，本次不动。
- Jarvis：发卡浩洋（实拖 + 批 A45 数值）。

### 2026-10-29 13:14 浩洋原话（Inc-B v0.1.3 卡片）
「我没看到货被抢的设定，而且拿到钱之后不知道要干嘛」
- 判定：v0.1.3 实拖不过；A45 不批也不否，先搁置（抢货本身不可读，扣钱规则无从谈起）。
- 开 v0.2，两件事：①抢货必须一眼看懂（劫匪在商路中段截车、货箱被搬走、订单数字/货量可见地减少）；②收钱后的去向：钱必须能花（例如升级商路/雇护卫/开新订单），形成「收钱→花钱→变强→再出单」闭环。
- 流程：产品出规则补全 + 布局示意图（Codex 出图）→ Jarvis 发卡浩洋批（涉及规则/CONFIG）→ Web 改包（astra ultra）→ 创意静音 → 浩洋实拖。

### 2026-10-29 产品｜v0.2 规则补全（待浩洋批；不改包）
- **结论**：根因是规则缺失【事实，读包】——劫匪截车后去抢售卖桌存货，车上货在短防开始时被代码直接删除，没有“搬走”动作，也不扣钱；交单本身不给钱；`firstCashReveal: []` 让首收后钱无处可花。
  - ①抢货可见：车上放实物货箱（4 箱×$30，车头标「收入 $120」），劫匪从商路右侧路边冲出，在截车点 (40.0,0.7) 拦车，逐箱扛走（每箱 −$30、货堆变矮、数字变红），打倒扛箱劫匪箱子飞回 +$30，越过逃跑线 z=−9.6 才算真丢。
  - ②钱的去向：车开走后收入变钞票飞回钱堆 g1_cash，钱堆上方亮两个投币地贴二选一——雇护卫 $100（第二单护卫挡劫匪，0 损失）或升车队 $100（5 箱，上限 $150）；第二单自动装车；第二单收钱后自动亮“新商路”里程碑 + 环 1.0→1.35 → CTA。推算出单到 CTA 约 38–56s【假设】；首次决策点在发车后约 11.6s。
- **劫匪方向**：由 v0.1.3 的“路底 x=56 迎面来”改为“商路右侧路边（屏幕右缘，世界 −z）横冲截车”；商路仍向屏幕下方（+x）延伸。
- **规格**：`/workspace/playable/wos1/inc_b_v0_2/INC_B_P01_v0.2_rules_spec.html` SHA256 `6d2523e98ee4fb604a7762fd3afe323f1d1bf91c57cf48f5e5776aeff9a880cd`（18:40 更新第 8 节为终版图；正文未改，之前为 e8172c99…）
- **布局图（终版）**：公司 PC Codex（gpt-6-astra/ultra）第 25 轮 18:28 跑出，runner 日志 EXIT PASS；第 2–24 轮均满载，每 600s 重试，没换模型。box `/workspace/playable/wos1/inc_b_v0_2/`：`INC_B_P01_v0.2_layout_global.png` `f9044a46c0ae9cf8196245dcb8fa8f2898c4662a4afe76e2a086c0373a6bd09d`、`INC_B_P01_v0.2_beat_raid.png` `711389535647617591edefc7068d21ee0c166ae30937c78b1dbae9ed5bb0ca5c`、`INC_B_P01_v0.2_beat_loop.png` `c8da5435f5d3ffc455b0d51bf094cbc51c3c3b3a1cd88db382221f0af1dea982`（box 与 PC 两边 SHA 一致，均为 720×1280，位置为线性推算，误差约 ±60px）。r1 草图的四个问题都已改。r1 草图 `*_r1draft.png` 留在同目录。PC：`C:\Users\Administrator\playable_k2\inc_b_v0_2_layout\out\`。
- **【需浩洋批】CONFIG**：`order.boxValue 30`；`order.secondOrder 'autoLoad' / autoLoadInterval 0.3`；`raid.once true→perOrder true`（每单一次，共 2 次）；`raid.trigger 'firstOrderDone'→'orderDepart'`；`raid.spawnFrom 'roadEast'→'roadSideRight'`，`spawnX [39.0,39.8,40.6,41.4]`，`spawnZ −9.6`；`raid.ambushPoint [40.0,0.7]`；`raid.mode 'carryBoxes' / grabDelay 0.2 / grabInterval 0.5 / carrySpeed 3.2`；`raid.escapeZ −9.6 / rescue true / lossPerBox = boxValue`（等价 A45 的 1/4 单，A45 不再单独批）；`defense.endWhen 'allDeadOrEscaped'`；`income {landAt 'g1_cash', flySeconds 1.0}`；`shop {revealOn 'order1Return', pickOne, idleAutoPick 8s→u_guard, u_guard (21.5,−4.2) $100, u_fleet (21.5,−8.2) $100}`；`guard {count 1, followLaneZ −1.8, blockAtAmbush, atk 2, cd 0.42, range 2.35, invulnerable}`；`fleet {4→5 箱}`；`milestone {after 'order2Return', newRoute (50.0,−6.3)→(50.0,−16.0)}` + territory 环改由里程碑触发 + `cta.after 'secondOrderOrDelay'→'milestone'`。
- **不动项**：portions 4 / revealAfter / delay 2；deliveryZone (32.0,0.7)；enemyCount 4 / hp 4；defense.timeLimit 45 / autoClearOnTimeout / grantYouJinOnStart；territory 1.0→1.35；cta.delay 3；firstCashReveal []；payStep 5 / max_num 20；cash.*（首收 48 张）；stations / camera / hero / bear / proc / queue；车速、急刹 0.22s、劫匪 5.8 / 3.2。
- **待验证/本版不动**：短防压力（normal 1–2s 清场，下版可考虑 grantYouJinOnStart=false 或劫匪分两侧）；首收前约 142s 游戏时间（前段节奏另开一版）；地贴与围栏 x≈29.3 / 离场路径是否互压。
- **下一步**：Jarvis 合卡发浩洋批 → Web 改包 INC_B_P01_v0.2.html（astra ultra）→ 创意静音 → 浩洋实拖。

## 2026-10-29 18:38 浩洋批 v0.2
浩洋原话（卡片）：「Inc-B v0.2 布局和 14 组键都批，开始改包」
- 批准：规格 /workspace/playable/wos1/inc_b_v0_2/INC_B_P01_v0.2_rules_spec.html（6d2523e9…）§6 全部 14 组 CONFIG 键；布局 global f9044a46… / beat_raid 71138953… / beat_loop c8da5435…
- 下一步：Web 走 Codex astra ultra 一次改包 → INC_B_P01_v0.2.html（隐藏 v0.1.3「防守 23s」倒计时；核「升车队」贴是否压围栏/顾客离场路径）→ 创意静音 → 浩洋实拖。

## 2026-10-29 23:32 Inc-B v0.2 创意静音不过
- 硬门过；要改显示层（大地贴/护卫劫匪可读/去 HUD 调试字/车队5箱）。Web 开 v0.2.1，CONFIG 不动。
- 到 CTA 约 196s（首单~130s）待 Web 补「加载到 CTA」列后再和产品报浩洋；今晚不吵。

## 2026-10-30 09:48 创意静音｜INC_B_P01 v0.2.1 过 → 发卡浩洋实拖
- 包 `/workspace/playable/wos1/INC_B_P01_v0.2.1.html` SHA `D1D7B4A5…`；CONFIG 锁 `A92B1D3B…`
- B1 软门重采有效；商店段 HUD 仍偶见 ✕ 0/4（袭击段已是箱图标），不挡门，实拖反馈再说
- Jarvis：已私聊发卡浩洋实拖
