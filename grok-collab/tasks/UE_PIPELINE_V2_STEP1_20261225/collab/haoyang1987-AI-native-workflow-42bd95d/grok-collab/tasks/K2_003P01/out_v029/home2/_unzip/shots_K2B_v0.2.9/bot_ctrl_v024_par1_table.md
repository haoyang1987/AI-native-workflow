# K2B bot_ctrl_v024_par1 1x 表（PC BJQJPC-0853，bot_box1x_v029.mjs，timeScale=1，PAR=1，按游戏时间投币+打满熊）

- 包：`C:\Users\Admin\playable_k2\k2b_v0_2_4\dist\K2_003P01_K2B_v0.2.4.html`
- HTML SHA：`64D5ECCA2FC39CE1B38806F303670F9650289527C9176FF9A9704FFD9713B5CC`
- CONFIG runtime 期望：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（相对基线 `460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560` 只多 payDwell=0.4）
- 时间口径：游戏秒；PC 墙钟 CTA 不作失败理由
- 跑完时间：2026/11/4 21:13:23（Asia/Shanghai）

| branch | seed | CTA | ctaSec | d2→settle | tYouJin | tD2 | d2Delay | tSettle | t300 | 1st cashPick | choice | lostMeat | recovered | gross | spent | net | income30 | wolves | waves | payDwell brief | firstDeduct@ | maxCarry | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| guard | 1000 | true | 181.94659999998515 | true | 171.745 | 175.753 | 4.008 | 177.954 | 171.745 | 19.393 | 126.893 | 31 | 6 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.371 | 20 | ok |
| cutter | 11000 | true | 179.73999999999413 | true | 169.414 | 173.435 | 4.021 | 175.747 | 169.414 | 18.868 | 105.624 | 39 | 1 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.362 | 20 | ok |
| guard | 1037 | true | 178.42329999998708 | true | 168.263 | 172.264 | 4.001 | 174.43 | 168.263 | 18.721 | 121.966 | 33 | 0 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.368 | 20 | ok |
| cutter | 11037 | true | 178.97349999999432 | true | 168.544 | 172.557 | 4.013 | 174.974 | 168.544 | 18.192 | 105.043 | 39 | 1 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.386 | 20 | ok |
| guard | 1074 | true | 179.47049999998572 | true | 169.281 | 173.297 | 4.016 | 175.492 | 169.281 | 18.829 | 124.687 | 31 | 2 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.376 | 20 | ok |
| cutter | 11074 | true | 181.0355999999935 | true | 170.613 | 174.619 | 4.006 | 177.036 | 170.613 | 18.74 | 105.213 | 39 | 0 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.384 | 20 | ok |
| guard | 1111 | true | 180.19399999999382 | true | 170.389 | 174.403 | 4.014 | 176.208 | 170.389 | 18.693 | 129.203 | 39 | 5 | 340 | 300 | 40 | 120 | 15 | 8 | PASS | 0.377 | 20 | ok |
| cutter | 11111 | true | 183.95629999999326 | true | 173.526 | 177.54 | 4.014 | 179.963 | 173.526 | 18.664 | 107.875 | 39 | 3 | 380 | 320 | 60 | 160 | 17 | 9 | PASS | 0.373 | 20 | ok |
| guard | 1148 | true | 180.88259999999332 | true | 170.876 | 174.897 | 4.021 | 176.89 | 170.876 | 18.672 | 128.19 | 39 | 2 | 360 | 320 | 40 | 120 | 17 | 9 | PASS | 0.366 | 20 | ok |
| cutter | 11148 | true | 181.47309999999462 | true | 171.002 | 175.015 | 4.013 | 177.466 | 171.002 | 18.68 | 105.725 | 39 | 2 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.388 | 20 | ok |

## summary
```json
{
  "guard": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 180.18,
    "minCtaSecAmongReached": 178.42329999998708,
    "maxCtaSecAmongReached": 181.94659999998515,
    "avgD2DelaySec": 4.01,
    "avgMilestone300": 170.11,
    "avgLostMeat": 34.6,
    "avgRecoveredMeat": 3,
    "avgNetIncome": 52,
    "avgIncome30sAfterChoice": 120,
    "avgShooGameSec": 0.68,
    "avgWolfShooed": 10,
    "avgRealMs": 179669,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 4
  },
  "cutter": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 181.04,
    "minCtaSecAmongReached": 178.97349999999432,
    "maxCtaSecAmongReached": 183.95629999999326,
    "avgD2DelaySec": 4.01,
    "avgMilestone300": 170.62,
    "avgLostMeat": 39,
    "avgRecoveredMeat": 1.4,
    "avgNetIncome": 44,
    "avgIncome30sAfterChoice": 160,
    "avgShooGameSec": 0.73,
    "avgWolfShooed": 12,
    "avgRealMs": 180637,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 4
  }
}
```

## 说明
- `payDwell brief`：双贴出现后短站 <0.4s 游戏秒，期望不扣款（PASS=不扣）。
- `firstDeduct@`：该局长站投币首次扣款的平均游戏秒，期望 ≥0.4。
- `maxCarry`：该局猎熊时观测到的最大背肉，打满熊目标 ≥20。
- 未到 CTA 若因 bot 路线/狼节奏，标 status=timeout，**不以墙钟慢为 FAIL**。
