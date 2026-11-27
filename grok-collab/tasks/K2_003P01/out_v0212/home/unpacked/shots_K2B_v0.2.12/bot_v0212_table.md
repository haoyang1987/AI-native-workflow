# K2B bot_v0212 1x 表（PC BJQJPC-0853，bot_box1x_v029.mjs，timeScale=1，PAR=1，按游戏时间投币+打满熊）

- 包：`C:\Users\Admin\playable_k2\k2b_v0_2_12\dist\K2_003P01_K2B_v0.2.12.html`
- HTML SHA：`4DC38B9D2FF0EA7B56CDC2FB59265BA09017ADD6396CC9951ACDAF788231413E`
- CONFIG runtime 期望：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（相对基线 `460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560` 只多 payDwell=0.4）
- 时间口径：游戏秒；PC 墙钟 CTA 不作失败理由
- 跑完时间：2026/11/5 01:46:27（Asia/Shanghai）

| branch | seed | CTA | ctaSec | d2→settle | tYouJin | tD2 | d2Delay | tSettle | t300 | 1st cashPick | choice | lostMeat | recovered | gross | spent | net | income30 | wolves | waves | payDwell brief | firstDeduct@ | maxCarry | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| guard | 1000 | true | 183.4162999999835 | true | 173.196 | 177.205 | 4.009 | 179.436 | 173.196 | 18.893 | 127.835 | 33 | 2 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.359 | 20 | ok |
| cutter | 11000 | true | 179.17149999999458 | true | 168.721 | 172.745 | 4.024 | 175.198 | 168.721 | 18.223 | 105.034 | 39 | 1 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.39 | 20 | ok |
| guard | 1037 | true | 181.1776999999838 | true | 170.979 | 174.98 | 4.001 | 177.19 | 170.979 | 18.738 | 126.144 | 31 | 0 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.374 | 20 | ok |
| cutter | 11037 | true | 181.8030999999948 | true | 171.339 | 175.356 | 4.017 | 177.805 | 171.339 | 18.948 | 105.919 | 39 | 2 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.386 | 20 | ok |
| guard | 1074 | true | 180.9214999999845 | true | 170.737 | 174.752 | 4.015 | 176.925 | 170.737 | 18.819 | 125.956 | 31 | 0 | 340 | 300 | 40 | 120 | 17 | 9 | PASS | 0.37 | 20 | ok |
| cutter | 11074 | true | 181.75039999999666 | true | 171.324 | 175.344 | 4.02 | 177.761 | 171.324 | 18.921 | 105.873 | 39 | 2 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.377 | 20 | ok |
| guard | 1111 | true | 179.4318999999953 | true | 169.674 | 173.681 | 4.007 | 175.46 | 169.674 | 18.995 | 127.283 | 39 | 1 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.373 | 20 | ok |
| cutter | 11111 | true | 185.20149999999478 | true | 174.784 | 178.794 | 4.01 | 181.2 | 174.784 | 18.758 | 109.466 | 42 | 1 | 380 | 320 | 60 | 160 | 17 | 9 | PASS | 0.382 | 20 | ok |
| guard | 1148 | true | 179.52399999999543 | true | 169.511 | 173.526 | 4.015 | 175.535 | 169.511 | 18.797 | 126.962 | 39 | 4 | 360 | 320 | 40 | 120 | 17 | 9 | PASS | 0.343 | 20 | ok |
| cutter | 11148 | true | 180.9939999999958 | true | 170.814 | 174.821 | 4.007 | 177.006 | 170.814 | 18.752 | 107.399 | 39 | 5 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.372 | 20 | ok |

## summary
```json
{
  "guard": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 180.89,
    "minCtaSecAmongReached": 179.4318999999953,
    "maxCtaSecAmongReached": 183.4162999999835,
    "avgD2DelaySec": 4.01,
    "avgMilestone300": 170.82,
    "avgLostMeat": 34.6,
    "avgRecoveredMeat": 1.4,
    "avgNetIncome": 52,
    "avgIncome30sAfterChoice": 120,
    "avgShooGameSec": 1,
    "avgWolfShooed": 11.6,
    "avgRealMs": 180362.2,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 3
  },
  "cutter": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 181.78,
    "minCtaSecAmongReached": 179.17149999999458,
    "maxCtaSecAmongReached": 185.20149999999478,
    "avgD2DelaySec": 4.02,
    "avgMilestone300": 171.4,
    "avgLostMeat": 39.6,
    "avgRecoveredMeat": 2.2,
    "avgNetIncome": 48,
    "avgIncome30sAfterChoice": 152,
    "avgShooGameSec": 0.76,
    "avgWolfShooed": 11.8,
    "avgRealMs": 181351.6,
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
