# K2B bot_v027 1x 表（PC BJQJPC-0853，bot_box1x_v027.mjs，timeScale=1，PAR=1，按游戏时间投币+打满熊）

- 包：`C:\Users\Administrator\playable_k2\k2b_v0_2_7\dist\K2_003P01_K2B_v0.2.7.html`
- HTML SHA：`562CB19E3B10EBCA97E5AD587F2BC9F12DD5BB9951165046696B0D5A4D6B8072`
- CONFIG runtime 期望：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（相对基线 `460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560` 只多 payDwell=0.4）
- 时间口径：游戏秒；PC 墙钟 CTA 不作失败理由
- 跑完时间：2026/11/4 04:47:48（Asia/Shanghai）

| branch | seed | CTA | ctaSec | d2→settle | tYouJin | tD2 | d2Delay | tSettle | t300 | 1st cashPick | choice | lostMeat | recovered | gross | spent | net | income30 | wolves | waves | payDwell brief | firstDeduct@ | maxCarry | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| guard | 1000 | true | 197.6551000000107 | true | 187.346 | 191.354 | 4.008 | 193.704 | 187.346 | 39.128 | 122.235 | 27 | 0 | 360 | 320 | 40 | 120 | 17 | 9 | PASS | 0.356 | 20 | ok |
| cutter | 11000 | true | 196.6503000000106 | true | 186.691 | 190.691 | 4 | 192.691 | 186.691 | 37.172 | 122.737 | 39 | 0 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.371 | 20 | ok |
| guard | 1037 | true | 197.90360000001087 | true | 187.731 | 191.759 | 4.028 | 193.909 | 187.731 | 40.119 | 120.608 | 29 | 0 | 360 | 320 | 40 | 120 | 17 | 9 | PASS | 0.381 | 20 | ok |
| cutter | 11037 | true | 197.0624000000108 | true | 186.904 | 190.915 | 4.011 | 193.065 | 186.904 | 39.183 | 123.467 | 39 | 2 | 360 | 320 | 40 | 120 | 15 | 8 | PASS | 0.393 | 20 | ok |
| guard | 1074 | true | 195.23870000001014 | true | 185.221 | 189.221 | 4 | 191.279 | 185.221 | 38.781 | 120.212 | 29 | 0 | 340 | 300 | 40 | 120 | 17 | 9 | PASS | 0.375 | 20 | ok |
| cutter | 11074 | true | 195.99940000001047 | true | 185.949 | 189.949 | 4 | 191.999 | 185.949 | 40.305 | 120.938 | 39 | 0 | 360 | 320 | 40 | 120 | 15 | 8 | PASS | 0.379 | 20 | ok |
| guard | 1111 | true | 192.83980000000957 | true | 183.29 | 187.29 | 4 | 188.84 | 183.29 | 36.858 | 143 | 39 | 4 | 340 | 300 | 40 | 120 | 15 | 8 | PASS | 0.367 | 20 | ok |
| cutter | 11111 | true | 202.957300000012 | true | 192.857 | 196.857 | 4 | 198.957 | 192.857 | 39.433 | 127.65 | 39 | 5 | 360 | 320 | 40 | 120 | 17 | 9 | PASS | 0.4 | 20 | ok |
| guard | 1148 | true | 195.85070000001042 | true | 186.301 | 190.301 | 4 | 191.851 | 186.301 | 39.277 | 145.98 | 39 | 5 | 340 | 300 | 40 | 120 | 15 | 8 | PASS | 0.367 | 20 | ok |
| cutter | 11148 | true | 198.7736000000111 | true | 188.874 | 192.874 | 4 | 194.774 | 188.874 | 40.103 | 125.062 | 39 | 0 | 360 | 320 | 40 | 120 | 17 | 9 | PASS | 0.393 | 20 | ok |

## summary
```json
{
  "guard": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 195.9,
    "minCtaSecAmongReached": 192.83980000000957,
    "maxCtaSecAmongReached": 197.90360000001087,
    "avgD2DelaySec": 4.01,
    "avgMilestone300": 185.98,
    "avgLostMeat": 32.6,
    "avgRecoveredMeat": 1.8,
    "avgNetIncome": 40,
    "avgIncome30sAfterChoice": 120,
    "avgShooGameSec": 0.86,
    "avgWolfShooed": 5,
    "avgRealMs": 367170.4,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 5
  },
  "cutter": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 198.29,
    "minCtaSecAmongReached": 195.99940000001047,
    "maxCtaSecAmongReached": 202.957300000012,
    "avgD2DelaySec": 4,
    "avgMilestone300": 188.26,
    "avgLostMeat": 39,
    "avgRecoveredMeat": 1.4,
    "avgNetIncome": 44,
    "avgIncome30sAfterChoice": 120,
    "avgShooGameSec": 1.27,
    "avgWolfShooed": 9.4,
    "avgRealMs": 396336.2,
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
