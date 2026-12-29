# K2B v0.2.2 box 1x 重测表（bot_box_v022.mjs，timeScale=1，按游戏时间投币+打满熊）

- 包：`/workspace/playable/wos1/K2_003P01_K2B_v0.2.2.html`
- HTML SHA：`4DD97E27A5564A35B3738E5DCB94ACDA3BFD8D2572940080B262DD6956EEB1C9`
- CONFIG runtime 期望：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（相对基线 `460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560` 只多 payDwell=0.4）
- 时间口径：游戏秒；PC 墙钟 CTA 不作失败理由
- 跑完时间：2026/10/30 10:28:11（Asia/Shanghai）

| branch | seed | CTA | ctaSec | d2→settle | tYouJin | tD2 | d2Delay | tSettle | t300 | 1st cashPick | choice | lostMeat | recovered | gross | spent | net | income30 | wolves | waves | payDwell brief | firstDeduct@ | maxCarry | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| guard | 1000 | true | 196.52500000001163 | true | 186.559 | 190.609 | 4.05 | 192.542 | 186.559 | 35.845 | 120.828 | 29 | 1 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.363 | 20 | ok |
| cutter | 11000 | true | 195.48840000001042 | true | 185.44 | 189.456 | 4.016 | 191.522 | 185.44 | 36.66 | 121.558 | 39 | 1 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.393 | 20 | ok |
| guard | 1037 | true | 194.0751000000104 | true | 184.175 | 188.176 | 4.001 | 190.092 | 184.175 | 36.461 | 119.494 | 27 | 0 | 340 | 300 | 40 | 120 | 17 | 9 | PASS | 0.35 | 20 | ok |
| cutter | 11037 | true | 196.3916000000113 | true | 186.176 | 190.209 | 4.033 | 192.409 | 186.176 | 38.812 | 120.66 | 39 | 4 | 360 | 300 | 60 | 120 | 15 | 8 | PASS | 0.383 | 20 | ok |
| guard | 1074 | true | 212.97520000001504 | true | 202.609 | 206.642 | 4.033 | 209.009 | 202.609 | 38.395 | 118.195 | 30 | 1 | 380 | 340 | 40 | 120 | 19 | 10 | PASS | 0.352 | 20 | ok |
| cutter | 11074 | true | 194.79370000001114 | true | 184.994 | 189.01 | 4.016 | 190.811 | 184.994 | 37.645 | 121.811 | 39 | 3 | 360 | 300 | 60 | 120 | 15 | 8 | PASS | 0.369 | 20 | ok |
| guard | 1111 | true | 189.99560000000926 | true | 180.746 | 184.779 | 4.033 | 186.012 | 180.746 | 33.68 | 138.995 | 39 | 4 | 340 | 300 | 40 | 120 | 15 | 8 | PASS | 0.356 | 20 | ok |
| cutter | 11111 | true | 196.27570000001086 | true | 186.293 | 190.326 | 4.033 | 192.276 | 186.293 | 36.429 | 123.344 | 39 | 1 | 360 | 320 | 40 | 120 | 17 | 9 | PASS | 0.39 | 20 | ok |
| guard | 1148 | true | 194.6265000000105 | true | 185.276 | 189.277 | 4.001 | 190.66 | 185.276 | 36.429 | 144.96 | 42 | 3 | 340 | 300 | 40 | 120 | 15 | 8 | PASS | 0.405 | 20 | ok |
| cutter | 11148 | true | 192.42680000001033 | true | 182.794 | 186.844 | 4.05 | 188.444 | 182.794 | 36.912 | 120.811 | 39 | 2 | 360 | 300 | 60 | 120 | 15 | 8 | PASS | 0.383 | 20 | ok |

## summary
```json
{
  "guard": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 197.64,
    "minCtaSecAmongReached": 189.99560000000926,
    "maxCtaSecAmongReached": 212.97520000001504,
    "avgD2DelaySec": 4.02,
    "avgMilestone300": 187.87,
    "avgLostMeat": 33.4,
    "avgRecoveredMeat": 1.8,
    "avgNetIncome": 44,
    "avgIncome30sAfterChoice": 120,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 5
  },
  "cutter": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 195.08,
    "minCtaSecAmongReached": 192.42680000001033,
    "maxCtaSecAmongReached": 196.3916000000113,
    "avgD2DelaySec": 4.03,
    "avgMilestone300": 185.14,
    "avgLostMeat": 39,
    "avgRecoveredMeat": 2.2,
    "avgNetIncome": 56,
    "avgIncome30sAfterChoice": 120,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 5
  }
}
```

## 说明
- `payDwell brief`：双贴出现后短站 <0.4s 游戏秒，期望不扣款（PASS=不扣）。
- `firstDeduct@`：该局长站投币首次扣款的平均游戏秒，期望 ≥0.4。
- `maxCarry`：该局猎熊时观测到的最大背肉，打满熊目标 ≥20。
- 未到 CTA 若因 bot 路线/狼节奏，标 status=timeout，**不以墙钟慢为 FAIL**。
