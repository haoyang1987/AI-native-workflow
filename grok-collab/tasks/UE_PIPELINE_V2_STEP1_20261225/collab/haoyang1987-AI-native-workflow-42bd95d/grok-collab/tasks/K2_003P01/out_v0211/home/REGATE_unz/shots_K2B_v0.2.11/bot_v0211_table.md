# K2B bot_v0211 1x 表（PC BJQJPC-0853，bot_box1x_v029.mjs，timeScale=1，PAR=1，按游戏时间投币+打满熊）

- 包：`C:\Users\Admin\playable_k2\k2b_v0_2_11\dist\K2_003P01_K2B_v0.2.11.html`
- HTML SHA：`45F0F8634505D0247FF9D25EB52C51323A7E832991DF5A0114795EF6C1CB7282`
- CONFIG runtime 期望：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（相对基线 `460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560` 只多 payDwell=0.4）
- 时间口径：游戏秒；PC 墙钟 CTA 不作失败理由
- 跑完时间：2026/11/4 23:54:42（Asia/Shanghai）

| branch | seed | CTA | ctaSec | d2→settle | tYouJin | tD2 | d2Delay | tSettle | t300 | 1st cashPick | choice | lostMeat | recovered | gross | spent | net | income30 | wolves | waves | payDwell brief | firstDeduct@ | maxCarry | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| guard | 1000 | true | 180.11469999998414 | true | 169.659 | 173.662 | 4.003 | 176.128 | 169.659 | 18.893 | 124.817 | 31 | 3 | 360 | 320 | 40 | 120 | 17 | 9 | PASS | 0.361 | 20 | ok |
| cutter | 11000 | true | 179.52679999999614 | true | 169.027 | 173.061 | 4.034 | 175.534 | 169.027 | 18.682 | 105.197 | 39 | 1 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.378 | 20 | ok |
| guard | 1037 | true | 182.8109999999839 | true | 172.614 | 176.633 | 4.019 | 178.815 | 172.614 | 19.036 | 127.994 | 32 | 2 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.381 | 20 | ok |
| cutter | 11037 | true | 181.2249999999943 | true | 170.783 | 174.799 | 4.016 | 177.25 | 170.783 | 18.76 | 105.717 | 39 | 2 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.388 | 20 | ok |
| guard | 1074 | true | 175.88139999998575 | true | 165.699 | 169.7 | 4.001 | 171.889 | 165.699 | 18.773 | 120.959 | 33 | 0 | 340 | 300 | 40 | 120 | 15 | 8 | PASS | 0.362 | 20 | ok |
| cutter | 11074 | true | 181.1510999999951 | true | 170.723 | 174.738 | 4.015 | 177.176 | 170.723 | 18.791 | 106.066 | 39 | 2 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.379 | 20 | ok |
| guard | 1111 | true | 178.55249999999438 | true | 168.814 | 172.815 | 4.001 | 174.559 | 168.814 | 18.638 | 126.871 | 39 | 1 | 360 | 300 | 60 | 120 | 15 | 8 | PASS | 0.359 | 20 | ok |
| cutter | 11111 | true | 184.3384999999946 | true | 173.835 | 177.835 | 4 | 180.365 | 173.835 | 18.8 | 108.469 | 39 | 0 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.364 | 20 | ok |
| guard | 1148 | true | 179.268199999996 | true | 169.265 | 173.293 | 4.028 | 175.267 | 169.265 | 18.799 | 128.221 | 39 | 2 | 360 | 320 | 40 | 120 | 15 | 8 | PASS | 0.366 | 20 | ok |
| cutter | 11148 | true | 183.86939999999694 | true | 173.54 | 177.547 | 4.007 | 179.916 | 173.54 | 18.808 | 107.246 | 39 | 5 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.374 | 20 | ok |

## summary
```json
{
  "guard": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 179.33,
    "minCtaSecAmongReached": 175.88139999998575,
    "maxCtaSecAmongReached": 182.8109999999839,
    "avgD2DelaySec": 4.01,
    "avgMilestone300": 169.21,
    "avgLostMeat": 34.8,
    "avgRecoveredMeat": 1.6,
    "avgNetIncome": 48,
    "avgIncome30sAfterChoice": 120,
    "avgShooGameSec": 0.89,
    "avgWolfShooed": 9.8,
    "avgRealMs": 178798.4,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 4
  },
  "cutter": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 182.02,
    "minCtaSecAmongReached": 179.52679999999614,
    "maxCtaSecAmongReached": 184.3384999999946,
    "avgD2DelaySec": 4.01,
    "avgMilestone300": 171.58,
    "avgLostMeat": 39,
    "avgRecoveredMeat": 2,
    "avgNetIncome": 40,
    "avgIncome30sAfterChoice": 160,
    "avgShooGameSec": 0.78,
    "avgWolfShooed": 11.8,
    "avgRealMs": 181507.4,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 2
  }
}
```

## 说明
- `payDwell brief`：双贴出现后短站 <0.4s 游戏秒，期望不扣款（PASS=不扣）。
- `firstDeduct@`：该局长站投币首次扣款的平均游戏秒，期望 ≥0.4。
- `maxCarry`：该局猎熊时观测到的最大背肉，打满熊目标 ≥20。
- 未到 CTA 若因 bot 路线/狼节奏，标 status=timeout，**不以墙钟慢为 FAIL**。
