# K2B bot_ctrl_v024_par1 1x 表（PC BJQJPC-0853，bot_box1x_v027.mjs，timeScale=1，PAR=1，按游戏时间投币+打满熊）

- 包：`C:\Users\Administrator\playable_k2\k2b_v0_2_4\dist\K2_003P01_K2B_v0.2.4.html`
- HTML SHA：`64D5ECCA2FC39CE1B38806F303670F9650289527C9176FF9A9704FFD9713B5CC`
- CONFIG runtime 期望：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（相对基线 `460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560` 只多 payDwell=0.4）
- 时间口径：游戏秒；PC 墙钟 CTA 不作失败理由
- 跑完时间：2026/11/4 05:55:01（Asia/Shanghai）

| branch | seed | CTA | ctaSec | d2→settle | tYouJin | tD2 | d2Delay | tSettle | t300 | 1st cashPick | choice | lostMeat | recovered | gross | spent | net | income30 | wolves | waves | payDwell brief | firstDeduct@ | maxCarry | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| guard | 1000 | true | 198.438400000011 | true | 188.397 | 192.444 | 4.047 | 194.444 | 188.397 | 39.689 | 119.733 | 28 | 1 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.375 | 20 | ok |
| cutter | 11000 | true | 195.9328000000104 | true | 186.083 | 190.083 | 4 | 191.933 | 186.083 | 37.603 | 123.7 | 39 | 1 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.393 | 20 | ok |
| guard | 1037 | true | 195.8044000000102 | true | 185.825 | 189.863 | 4.038 | 191.813 | 185.825 | 39.614 | 121.256 | 30 | 0 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.369 | 20 | ok |
| cutter | 11037 | true | 196.4182000000105 | true | 186.318 | 190.318 | 4 | 192.418 | 186.318 | 38.651 | 122.225 | 39 | 1 | 360 | 320 | 40 | 120 | 17 | 9 | PASS | 0.421 | 20 | ok |
| guard | 1074 | true | 193.26440000000983 | true | 183.211 | 187.246 | 4.035 | 189.296 | 183.211 | 38.839 | 118.629 | 27 | 1 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.381 | 20 | ok |
| cutter | 11074 | true | 198.67170000001104 | true | 188.822 | 192.822 | 4 | 194.672 | 188.822 | 39.585 | 124.912 | 39 | 5 | 340 | 300 | 40 | 120 | 17 | 9 | PASS | 0.407 | 20 | ok |
| guard | 1111 | true | 195.11080000001022 | true | 185.611 | 189.611 | 4 | 191.111 | 185.611 | 38.124 | 145.464 | 39 | 5 | 340 | 300 | 40 | 120 | 15 | 8 | PASS | 0.4 | 20 | ok |
| cutter | 11111 | true | 195.52800000001025 | true | 185.528 | 189.528 | 4 | 191.528 | 185.528 | 37.905 | 123.332 | 39 | 0 | 380 | 320 | 60 | 120 | 17 | 9 | PASS | 0.393 | 20 | ok |
| guard | 1148 | true | 196.48120000001046 | true | 187.031 | 191.031 | 4 | 192.481 | 187.031 | 38.562 | 145.242 | 39 | 0 | 340 | 300 | 40 | 120 | 17 | 9 | PASS | 0.35 | 20 | ok |
| cutter | 11148 | true | 196.2551000000105 | true | 186.305 | 190.305 | 4 | 192.255 | 186.305 | 40.015 | 124.415 | 39 | 3 | 360 | 320 | 40 | 120 | 15 | 8 | PASS | 0.405 | 20 | ok |

## summary
```json
{
  "guard": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 195.82,
    "minCtaSecAmongReached": 193.26440000000983,
    "maxCtaSecAmongReached": 198.438400000011,
    "avgD2DelaySec": 4.02,
    "avgMilestone300": 186.02,
    "avgLostMeat": 32.6,
    "avgRecoveredMeat": 1.4,
    "avgNetIncome": 52,
    "avgIncome30sAfterChoice": 120,
    "avgShooGameSec": 1.17,
    "avgWolfShooed": 6.2,
    "avgRealMs": 382648.2,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 5
  },
  "cutter": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 196.56,
    "minCtaSecAmongReached": 195.52800000001025,
    "maxCtaSecAmongReached": 198.67170000001104,
    "avgD2DelaySec": 4,
    "avgMilestone300": 186.61,
    "avgLostMeat": 39,
    "avgRecoveredMeat": 2,
    "avgNetIncome": 48,
    "avgIncome30sAfterChoice": 120,
    "avgShooGameSec": 1.24,
    "avgWolfShooed": 8.4,
    "avgRealMs": 408902.2,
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
