# K2_003P01_K2B v0.2「shop defence」状态

## 交付包

- `dist/K2_003P01_K2B_v0.2.html`
- 包大小：910064 B，Meta 限制按 2,000,000 B 计算，满足。
- 包 SHA256：`e9ebde83231675b2ec59914114f72bb6458832eaf91ff5b84f245a58e2fde947`
- `src/config.ts` SHA256：`460b7249e8f8c934ee2871a2db659287a5afe971be6c266e557fdbfc8380a560`
- 旧包 `C:\Users\Administrator\playable_k2\k2b_v0_1_4\dist\K2_003P01_K2B_v0.1.4.html` SHA256 保持为 `4cd85f56154dd2998513fb7bb49ba57e89cf309e19171c36cdece02f6cff88e7`。

## CONFIG 门禁

`src/config.ts` 只改了规格批准的 9 组：

1. `cash.firstPickupPromptBills = 30`。
2. `stickers.firstCashReveal = ['u_guard', 'u_cutter']`。
3. `stickers.u_cutter.levels = [{cost:150, legsPerRaw:2, timeMul:0.70}, {cost:200, legsPerRaw:1, timeMul:0.50}]`。
4. `stickers.u_guard = {pos:[21.0,-3.2], cost:150, effect:'campfireDog', firePos:[28.4,4.6], guardRadius:3.0, maxBitesInGuard:1}`。
5. `milestones = {cumSpend:[300,300], effects:['heroToYouJin','revealSettle']}`。
6. `belts.autoOn = {trigger:'firstSale', delay:3}`。
7. `thief.route = {den:[34.5,11.5], gate:[29.6,5.4], steal:[28.2,2.8], target:'counter_shoumaizhuo', lostAt:'den'}`。
8. `thief.pace = {biteInterval:0.5, maxCarry:3, firstSniff:1.0, speedIn:7.0, speedCarry:5.0, speedFlee:9.0, shooRadius:4.0, dropBackFly:0.35}`。
9. `thief.waves` 使用首卖后 6s、英雄离 g2 8 格、桌上 4 份、20s 兜底、间隔 12s、桌上 `<12/≥12` 份对应 `1/2` 只、`stagger:0.8`、同屏 2 只、桌上少于 2 份跳过、提前 1.5s 预警、结算停止和底边 48px `wolfHead` 提示。

配置自检命令输出：`CFG_DIFF pass=true changes_vs_base=55 mismatch_vs_expected=0`。

## 实现与假设

雪狼使用灰白低模，从 W0 经 W1 到 S；首波先嗅 1.0s，叼肉每 0.5s 一块、最多 3 块，肉堆在嘴上，售卖桌同帧减少一层；回到 W0 才计入 `lostMeat`。英雄进入 4.0 格内会驱赶，狼松口并按 0.35s/块把肉弧线送回，之后空嘴逃离。护店犬在篝火 F 处显示犬、火堆和半径 3.0 的暖橙守护圈，圈内每只狼最多叼 1 块；该块仍需英雄追赶取回。

首卖后 3s 双传送带自动落下。首收达到 30 张账单时只显示 `u_guard` 与 `u_cutter` 两贴，首次现金为 $150；累计投币 $300 触发油金英雄，第二个里程碑将 d2 预付并显示，踩入 d2 后进入结算和一次 CTA。没有新增车辆、货箱、订单、金额飘字或狼血条。

【假设】狼的低模尺寸取约为熊的 0.6 倍，守护圈用低多边形环表示；`netIncome` 定义为 `grossIncome - spent`，`income30sAfterChoice` 是首次完成贴纸后 30 个游戏秒内顾客实付；bot 的 `guard` 线随后购买 `u_cutter` Lv1，`cutter` 线随后购买 Lv2。未提供 `beat_choice.png`，贴纸位置按 global layout 图和 CONFIG 坐标执行。其它未在规格中给出的表现细节沿用底包。

## 自测

- `npm test`：PASS。
- `npm run build`：生成 `dist/K2_003P01_K2B_v0.2.html`。
- `tools_k2b_v02/acc_v02.mjs`：22/22 checks PASS；包含无外链、运行时请求 0、0 pageerror/console.error、首收 30 张、自动传送带、狼路线/叼肉/驱赶回肉、波次、两贴同帧、护店犬、累计 $300 到 CTA、无血条和旧包 SHA 检查。
- `tools_k2b_v02/shots.mjs`：真实流程运行，`errors=[]`，`wolfReady=true`；截图与原始帧记录在 `shots_v0_2/` 和 `shots_v0_2/_raw/`，索引为 `shots_log.json`。

## bot 实测

数据写入 `shots_v0_2/bot_v02.json`。两条线各 5 局，字段由 `debug.state()` 读取；脚本未调用 `grantCash`，只使用 `moveTo`、`setTimeScale` 和 `state`。最终 10 局表和两线均值、最小值、最大值、CTA 数量及 ±20% 结论以该 JSON 为准，并在下方登记。

| branch | seed | lostMeat | recoveredMeat | netIncome | ctaSec |
|---|---:|---:|---:|---:|---:|
| cutter | 11000 | 46 | 5 | 50 | 510.1400 |
| guard | 1000 | 50 | 0 | 250 | 542.1621 |
| guard | 1037 | 29 | 0 | 10 | 539.6185 |
| cutter | 11037 | 44 | 0 | 50 | 530.2203 |
| cutter | 11074 | 44 | 6 | 50 | 499.7320 |
| guard | 1074 | 38 | 6 | 250 | 535.5809 |
| cutter | 11111 | 39 | 9 | 50 | 510.0659 |
| guard | 1111 | 46 | 0 | 150 | 542.7211 |
| guard | 1148 | 35 | 1 | 160 | 493.1407 |
| cutter | 11148 | 36 | 8 | 50 | 489.1035 |

汇总：`guard` 5 局，`avgLostMeat=39.6`、`avgRecoveredMeat=1.4`、`avgNetIncome=164`、`min/max=10/250`、`avgCtaSec=530.64466`、`ctaCount=5`；`cutter` 5 局，`avgLostMeat=41.8`、`avgRecoveredMeat=5.6`、`avgNetIncome=50`、`min/max=50/50`、`avgCtaSec=507.85234`、`ctaCount=5`。两条线均 5/5 到 CTA，`errors=[]`。`income30sAfterChoice` 在这 10 局均记录为 0，因此 30s 净收入的 ±20% 比较没有有效分母，按实测保留为“不可判定”，没有把它写成通过；全局到 CTA 的 `netIncome` 均值差异也不改数值键。

## 截图清单

- `shots_v0_2/K2B02_01_wolf_steal.png`：W1/S 附近狼叼肉，桌面堆层减少。
- `shots_v0_2/K2B02_02_guard_vs_cook.png`：前店驱赶与后厨/熊区对比拼图。
- `shots_v0_2/K2B02_03_choice_two_pads.png`：首收后 `u_guard`、`u_cutter` 同帧，价格 $150 可读。
- `shots_v0_2/K2B02_04_cta.png`：结算/CTA 画面。
- `shots_v0_2/shots_log.json`：每张原始帧的游戏时间、状态、坐标和 errors。

acc、构建、配置门禁和 10 局 CTA 均无失败项。30s 净收入的 ±20% 比较因两条线的 `income30sAfterChoice` 都是 0 而不可判定，已如实保留为未判定，没有写成通过。
