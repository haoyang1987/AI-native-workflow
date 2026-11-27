# K2B bot_ctrl_v024_par1 1x 表（PC BJQJPC-0853，bot_box1x_v029.mjs，timeScale=1，PAR=1，按游戏时间投币+打满熊）

- 包：`C:\Users\Admin\playable_k2\k2b_v0_2_4\dist\K2_003P01_K2B_v0.2.4.html`
- HTML SHA：`64D5ECCA2FC39CE1B38806F303670F9650289527C9176FF9A9704FFD9713B5CC`
- CONFIG runtime 期望：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（相对基线 `460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560` 只多 payDwell=0.4）
- 时间口径：游戏秒；PC 墙钟 CTA 不作失败理由
- 跑完时间：2026/11/5 00:25:29（Asia/Shanghai）

| branch | seed | CTA | ctaSec | d2→settle | tYouJin | tD2 | d2Delay | tSettle | t300 | 1st cashPick | choice | lostMeat | recovered | gross | spent | net | income30 | wolves | waves | payDwell brief | firstDeduct@ | maxCarry | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| guard | 1000 | true | 183.68829999998317 | true | 173.5 | 177.51 | 4.01 | 179.692 | 173.5 | 18.958 | 127.002 | 33 | 0 | 340 | 300 | 40 | 120 | 17 | 9 | PASS | 0.353 | 20 | ok |
| cutter | 11000 | true | 180.92049999999512 | true | 170.459 | 174.487 | 4.028 | 176.94 | 170.459 | 18.227 | 104.906 | 39 | 1 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.349 | 20 | ok |
| guard | 1037 | true | 180.1385999999894 | true | 169.977 | 173.983 | 4.006 | 176.163 | 169.977 | 18.834 | 126.098 | 31 | 5 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.361 | 20 | ok |
| cutter | 11037 | true | 180.5811999999955 | true | 170.079 | 174.113 | 4.034 | 176.58 | 170.079 | 18.967 | 105.885 | 39 | 2 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.382 | 20 | ok |
| guard | 1074 | true | 182.6403999999833 | true | 172.45 | 176.455 | 4.005 | 178.658 | 172.45 | 18.723 | 127.274 | 33 | 1 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.378 | 20 | ok |
| cutter | 11074 | true | 184.74599999999475 | true | 174.278 | 178.283 | 4.005 | 180.778 | 174.278 | 18.835 | 108.96 | 42 | 3 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.386 | 20 | ok |
| guard | 1111 | true | 176.4891999999954 | true | 166.759 | 170.766 | 4.007 | 172.514 | 166.759 | 18.671 | 125.682 | 39 | 1 | 340 | 300 | 40 | 120 | 15 | 8 | PASS | 0.363 | 20 | ok |
| cutter | 11111 | true | 185.17949999999584 | true | 174.654 | 178.668 | 4.014 | 181.183 | 174.654 | 18.972 | 109.377 | 42 | 3 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.37 | 20 | ok |
| guard | 1148 | true | 177.71619999999487 | true | 167.682 | 171.692 | 4.01 | 173.741 | 167.682 | 18.734 | 125.782 | 39 | 0 | 360 | 320 | 40 | 120 | 15 | 8 | PASS | 0.354 | 20 | ok |
| cutter | 11148 | true | 181.46439999999575 | true | 170.962 | 174.963 | 4.001 | 177.491 | 170.962 | 18.797 | 105.746 | 39 | 1 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.373 | 20 | ok |

## summary
```json
{
  "guard": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 180.13,
    "minCtaSecAmongReached": 176.4891999999954,
    "maxCtaSecAmongReached": 183.68829999998317,
    "avgD2DelaySec": 4.01,
    "avgMilestone300": 170.07,
    "avgLostMeat": 35,
    "avgRecoveredMeat": 1.4,
    "avgNetIncome": 48,
    "avgIncome30sAfterChoice": 120,
    "avgShooGameSec": 1.33,
    "avgWolfShooed": 11.8,
    "avgRealMs": 179574.8,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 4
  },
  "cutter": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 182.58,
    "minCtaSecAmongReached": 180.5811999999955,
    "maxCtaSecAmongReached": 185.17949999999584,
    "avgD2DelaySec": 4.02,
    "avgMilestone300": 172.09,
    "avgLostMeat": 40.2,
    "avgRecoveredMeat": 2,
    "avgNetIncome": 40,
    "avgIncome30sAfterChoice": 160,
    "avgShooGameSec": 1.08,
    "avgWolfShooed": 11.2,
    "avgRealMs": 182028.4,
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
