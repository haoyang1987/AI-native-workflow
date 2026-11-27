# K2B bot_ctrl_v024_par1 1x 表（PC BJQJPC-0853，bot_box1x_v029.mjs，timeScale=1，PAR=1，按游戏时间投币+打满熊）

- 包：`C:\Users\Admin\playable_k2\k2b_v0_2_4\dist\K2_003P01_K2B_v0.2.4.html`
- HTML SHA：`64D5ECCA2FC39CE1B38806F303670F9650289527C9176FF9A9704FFD9713B5CC`
- CONFIG runtime 期望：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`（相对基线 `460B7249E8F8C934EE2871A2DB659287A5AFE971BE6C266E557FDBFC8380A560` 只多 payDwell=0.4）
- 时间口径：游戏秒；PC 墙钟 CTA 不作失败理由
- 跑完时间：2026/11/5 02:17:14（Asia/Shanghai）

| branch | seed | CTA | ctaSec | d2→settle | tYouJin | tD2 | d2Delay | tSettle | t300 | 1st cashPick | choice | lostMeat | recovered | gross | spent | net | income30 | wolves | waves | payDwell brief | firstDeduct@ | maxCarry | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| guard | 1000 | true | 185.9929999999853 | true | 175.749 | 179.767 | 4.018 | 182.019 | 175.749 | 18.989 | 129.119 | 33 | 5 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.357 | 20 | ok |
| cutter | 11000 | true | 179.16439999999628 | true | 168.718 | 172.738 | 4.02 | 175.191 | 168.718 | 18.842 | 103.026 | 39 | 6 | 360 | 320 | 40 | 160 | 15 | 8 | PASS | 0.383 | 20 | ok |
| guard | 1037 | true | 182.63579999998336 | true | 172.43 | 176.444 | 4.014 | 178.646 | 172.43 | 18.834 | 127.558 | 32 | 1 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.366 | 20 | ok |
| cutter | 11037 | true | 181.4178999999961 | true | 171.011 | 175.017 | 4.006 | 177.42 | 171.011 | 18.704 | 105.787 | 39 | 2 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.39 | 20 | ok |
| guard | 1074 | true | 178.77049999998454 | true | 168.568 | 172.569 | 4.001 | 174.77 | 168.568 | 18.772 | 124.477 | 31 | 2 | 360 | 300 | 60 | 120 | 17 | 9 | PASS | 0.363 | 20 | ok |
| cutter | 11074 | true | 181.2527999999949 | true | 170.834 | 174.866 | 4.032 | 177.25 | 170.834 | 18.81 | 106.964 | 39 | 5 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.364 | 20 | ok |
| guard | 1111 | true | 177.76739999999512 | true | 167.999 | 172.014 | 4.015 | 173.764 | 167.999 | 19.356 | 125.994 | 39 | 0 | 360 | 300 | 60 | 120 | 15 | 8 | PASS | 0.357 | 20 | ok |
| cutter | 11111 | true | 185.3672999999943 | true | 174.968 | 178.996 | 4.028 | 181.386 | 174.968 | 18.76 | 108.493 | 42 | 1 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.365 | 20 | ok |
| guard | 1148 | true | 179.87049999999368 | true | 169.92 | 173.923 | 4.003 | 175.904 | 169.92 | 18.782 | 127.181 | 39 | 4 | 360 | 320 | 40 | 120 | 17 | 9 | PASS | 0.371 | 20 | ok |
| cutter | 11148 | true | 181.67719999999963 | true | 171.219 | 175.243 | 4.024 | 177.71 | 171.219 | 18.741 | 107.022 | 39 | 1 | 360 | 320 | 40 | 160 | 17 | 9 | PASS | 0.354 | 20 | ok |

## summary
```json
{
  "guard": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 181.01,
    "minCtaSecAmongReached": 177.76739999999512,
    "maxCtaSecAmongReached": 185.9929999999853,
    "avgD2DelaySec": 4.01,
    "avgMilestone300": 170.93,
    "avgLostMeat": 34.8,
    "avgRecoveredMeat": 2.4,
    "avgNetIncome": 56,
    "avgIncome30sAfterChoice": 120,
    "avgShooGameSec": 1.32,
    "avgWolfShooed": 12.2,
    "avgRealMs": 180444.8,
    "payDwellBriefPass": 5,
    "payDwellBriefFail": 0,
    "payDwellLongOkCount": 3
  },
  "cutter": {
    "runs": 5,
    "ctaCount": 5,
    "d2ToSettleCount": 5,
    "avgCtaSec": 181.78,
    "minCtaSecAmongReached": 179.16439999999628,
    "maxCtaSecAmongReached": 185.3672999999943,
    "avgD2DelaySec": 4.02,
    "avgMilestone300": 171.35,
    "avgLostMeat": 39.6,
    "avgRecoveredMeat": 3,
    "avgNetIncome": 40,
    "avgIncome30sAfterChoice": 160,
    "avgShooGameSec": 0.85,
    "avgWolfShooed": 11.4,
    "avgRealMs": 181265.8,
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
