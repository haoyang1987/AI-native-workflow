# K2B bot_v029 1x 表（PC BJQJPC-0853，bot_box1x_v029.mjs，timeScale=1，PAR=1，按游戏时间投币+打满熊）

- 包：`C:\Users\Admin\playable_k2\k2b_v0_2_9\dist\K2_003P01_K2B_v0.2.9.html`
- HTML SHA：`88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1`
- CONFIG runtime 期望：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（相对基线 `460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560` 只多 payDwell=0.4）
- 时间口径：游戏秒；PC 墙钟 CTA 不作失败理由
- 跑完时间：2026/11/4 20:42:44（Asia/Shanghai）

| branch | seed | CTA | ctaSec | d2→settle | tYouJin | tD2 | d2Delay | tSettle | t300 | 1st cashPick | choice | lostMeat | recovered | gross | spent | net | income30 | wolves | waves | payDwell brief | firstDeduct@ | maxCarry | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| guard | 1000 | true | 182.33839999998568 | true | 172.122 | 176.124 | 4.002 | 178.339 | 172.122 | 18.977 | 126.452 | 31 | 5 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.373 | 20 | ok |
| cutter | 11000 | true | 179.4746999999959 | true | 169.038 | 173.051 | 4.013 | 175.475 | 169.038 | 18.749 | 105.777 | 39 | 2 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.378 | 20 | ok |
| guard | 1037 | true | 178.77759999998642 | true | 168.61 | 172.632 | 4.022 | 174.771 | 168.61 | 18.838 | 123.995 | 31 | 1 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.362 | 20 | ok |
| cutter | 11037 | true | 180.44519999999324 | true | 169.987 | 174.008 | 4.021 | 176.473 | 169.987 | 18.9 | 103.302 | 39 | 2 | 380 | 320 | 60 | 160 | 17 | 9 | PASS | 0.375 | 20 | ok |
| guard | 1074 | true | 177.0415999999882 | true | 166.846 | 170.868 | 4.022 | 173.056 | 166.846 | 18.834 | 120.69 | 33 | 0 | 340 | 300 | 40 | 120 | 15 | 8 | PASS | 0.373 | 20 | ok |
| cutter | 11074 | true | 180.1789999999937 | true | 169.805 | 173.832 | 4.027 | 176.186 | 169.805 | 18.763 | 105.921 | 39 | 2 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.389 | 20 | ok |
| guard | 1111 | true | 178.36929999999398 | true | 168.585 | 172.606 | 4.021 | 174.39 | 168.585 | 18.72 | 127.579 | 39 | 5 | 340 | 300 | 40 | 120 | 15 | 8 | PASS | 0.363 | 20 | ok |
| cutter | 11111 | true | 184.55649999999287 | true | 174.168 | 178.189 | 4.021 | 180.564 | 174.168 | 18.874 | 108.843 | 42 | 3 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.363 | 20 | ok |
| guard | 1148 | true | 180.19419999999275 | true | 170.41 | 174.417 | 4.007 | 176.201 | 170.41 | 19.01 | 127.771 | 39 | 5 | 340 | 300 | 40 | 120 | 15 | 8 | PASS | 0.37 | 20 | ok |
| cutter | 11148 | true | 180.90079999999432 | true | 170.381 | 174.415 | 4.034 | 176.915 | 170.381 | 18.747 | 108.293 | 39 | 1 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.388 | 20 | ok |

## summary
```json
{
  "guard": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 179.34,
    "minCtaSecAmongReached": 177.0415999999882,
    "maxCtaSecAmongReached": 182.33839999998568,
    "avgD2DelaySec": 4.01,
    "avgMilestone300": 169.31,
    "avgLostMeat": 34.6,
    "avgRecoveredMeat": 3.2,
    "avgNetIncome": 48,
    "avgIncome30sAfterChoice": 120,
    "avgShooGameSec": 0.97,
    "avgWolfShooed": 8.4,
    "avgRealMs": 178806.2,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 4
  },
  "cutter": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 181.11,
    "minCtaSecAmongReached": 179.4746999999959,
    "maxCtaSecAmongReached": 184.55649999999287,
    "avgD2DelaySec": 4.02,
    "avgMilestone300": 170.68,
    "avgLostMeat": 39.6,
    "avgRecoveredMeat": 2,
    "avgNetIncome": 44,
    "avgIncome30sAfterChoice": 160,
    "avgShooGameSec": 1.12,
    "avgWolfShooed": 11.4,
    "avgRealMs": 180625,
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
