# K2_003P01 K2B v0.2.10 BRIEF（家里 PC）
> 写于 2026-11-04 Asia/Shanghai｜Web｜机 Haoyang｜档 gpt-6-astra / max / default｜hop=1
> 对照静音：out_v029/CREATIVE_mute_v0.2.9.md（只卡 05c；飞肉叠狼 xz；fleeAway=false）。

## 1. 目标一句话
显示层让飞肉回程有朝柜台的水平位移；shots 05c 取帧改为（水平离狼或已落桌）且（fleeAway 或离桌位移）；过硬门。CONFIG 不动。

## 2. 版本与锁
- 工程：C:\Users\Admin\playable_k2\k2b_v0_2_10\
- 底座 v0.2.9 SHA 88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1（本版 dist 必须 ≠ 此值）
- CONFIG 锁：1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA（整表冻）
- 产物：dist/K2_003P01_K2B_v0.2.10.html；shots_v0_2_10；tools_k2b_v0210；前缀 K2B0210

## 3. 本阶段唯一任务
1) 只改显示层飞肉回程：`src\v12\thief.ts` 的 `v12ThiefDropRecovered` 落点勿再用与狼同 xz 的 route.steal；改为朝柜台水平飞。
2) 改 `tools_k2b_v0210\shots_v0210.mjs` 的 05c 条件；等待 12–15 游戏分；勿只靠 dropBackFlyMid 早帧。
3) `npm test`；写 STATUS（含 dist/CONFIG 全 SHA + 改动清单）；PROGRESS 末行 ALL_DONE。
硬门由 runner 跑：npm test + shots + acc_base≥41 + acc_new + bot 2×5 + v0.2.4 对照。

## 4. 禁改
CONFIG/CTA；tools\build|test|runtime|three_inline；acc_*；cfg_*；refs_*；其他工程/进程（ECHO/AI_BOARD/Inc-B/K2_002/旧 k2b）。禁上传发布。禁摆拍。

## 5. 停止
EXIT PASS→拉回 out_v0210；FAIL→停等拍，不开同 BRIEF 第三轮。
