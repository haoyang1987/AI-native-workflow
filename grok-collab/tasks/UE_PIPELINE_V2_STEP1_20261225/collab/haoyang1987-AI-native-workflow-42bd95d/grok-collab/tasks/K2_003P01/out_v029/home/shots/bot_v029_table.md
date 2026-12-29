# K2B bot_v029 1x 表（PC BJQJPC-0853，bot_box1x_v029.mjs，timeScale=1，PAR=1，按游戏时间投币+打满熊）

- 包：`C:\Users\Admin\playable_k2\k2b_v0_2_9\dist\K2_003P01_K2B_v0.2.9.html`
- HTML SHA：`88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1`
- CONFIG runtime 期望：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（相对基线 `460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560` 只多 payDwell=0.4）
- 时间口径：游戏秒；PC 墙钟 CTA 不作失败理由
- 跑完时间：2026/11/4 18:23:01（Asia/Shanghai）

| branch | seed | CTA | ctaSec | d2→settle | tYouJin | tD2 | d2Delay | tSettle | t300 | 1st cashPick | choice | lostMeat | recovered | gross | spent | net | income30 | wolves | waves | payDwell brief | firstDeduct@ | maxCarry | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| guard | 1000 | true | 180.97299999998506 | true | 170.771 | 174.772 | 4.001 | 176.987 | 170.771 | 18.304 | 126.142 | 31 | 1 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.377 | 20 | ok |
| cutter | 11000 | true | 183.37739999999388 | true | 172.954 | 176.961 | 4.007 | 179.398 | 172.954 | 18.846 | 107.596 | 39 | 6 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.387 | 20 | ok |
| guard | 1037 | true | 181.9853999999856 | true | 171.776 | 175.777 | 4.001 | 178.006 | 171.776 | 18.742 | 127.175 | 32 | 0 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.379 | 20 | ok |
| cutter | 11037 | true | 182.35489999999442 | true | 171.89 | 175.911 | 4.021 | 178.355 | 171.89 | 18.741 | 107.933 | 39 | 6 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.37 | 20 | ok |
| guard | 1074 | true | 177.62349999998642 | true | 167.435 | 171.436 | 4.001 | 173.638 | 167.435 | 18.844 | 123.528 | 31 | 0 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.357 | 20 | ok |
| cutter | 11074 | true | 180.97159999999462 | true | 170.396 | 174.403 | 4.007 | 176.972 | 170.396 | 18.72 | 105.717 | 39 | 1 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.377 | 20 | ok |
| guard | 1111 | true | 178.25399999999343 | true | 168.505 | 172.518 | 4.013 | 174.261 | 168.505 | 19.218 | 126.555 | 39 | 1 | 360 | 300 | 60 | 120 | 15 | 8 | PASS | 0.34 | 20 | ok |
| cutter | 11111 | true | 184.2842999999938 | true | 173.847 | 177.875 | 4.028 | 180.298 | 173.847 | 19.331 | 109.758 | 42 | 3 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.374 | 20 | ok |
| guard | 1148 | true | 179.42599999999322 | true | 169.474 | 173.495 | 4.021 | 175.425 | 169.474 | 18.799 | 126.552 | 39 | 2 | 360 | 320 | 40 | 120 | 17 | 9 | PASS | 0.375 | 20 | ok |
| cutter | 11148 | true | 182.04919999999396 | true | 171.626 | 175.633 | 4.007 | 178.049 | 171.626 | 18.838 | 108.251 | 42 | 3 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.377 | 20 | ok |

## summary
```json
{
  "guard": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 179.65,
    "minCtaSecAmongReached": 177.62349999998642,
    "maxCtaSecAmongReached": 181.9853999999856,
    "avgD2DelaySec": 4.01,
    "avgMilestone300": 169.59,
    "avgLostMeat": 34.4,
    "avgRecoveredMeat": 0.8,
    "avgNetIncome": 56,
    "avgIncome30sAfterChoice": 120,
    "avgShooGameSec": 1,
    "avgWolfShooed": 12,
    "avgRealMs": 179206.4,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 3
  },
  "cutter": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 182.61,
    "minCtaSecAmongReached": 180.97159999999462,
    "maxCtaSecAmongReached": 184.2842999999938,
    "avgD2DelaySec": 4.01,
    "avgMilestone300": 172.14,
    "avgLostMeat": 40.2,
    "avgRecoveredMeat": 3.8,
    "avgNetIncome": 40,
    "avgIncome30sAfterChoice": 160,
    "avgShooGameSec": 1.18,
    "avgWolfShooed": 9.8,
    "avgRealMs": 182038.2,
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
