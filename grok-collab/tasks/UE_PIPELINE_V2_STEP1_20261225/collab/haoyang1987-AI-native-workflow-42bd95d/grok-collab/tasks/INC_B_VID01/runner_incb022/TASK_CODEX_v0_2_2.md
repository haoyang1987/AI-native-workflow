# TASK_CODEX_v0_2_2 — INC_B_P01 v0.2.2 改包（Codex 本会话唯一阶段）

> 写于 2026-10-31（Asia/Shanghai）。Web 执行端。工程：`C:\Users\Administrator\playable_k2\inc_b_v0_2_2\`（自 v0.2.1 robocopy）。runner：`C:\Users\Administrator\inc_b_v0_2_2\`。
> 授权：浩洋 2026-10-31 批 **A+B1**。本会话只做改包 A+B1 → 构建 → EXIT_incb022_build；**不做 bot 长跑、不 zip、不拷 box**。

## 0. 授权与基线

- 基线包 SHA：`D1D7B4A58D4078C3F5AF2E1C3FDC1D5AB74EEC4832AEFFCB68351F635DA6135D`（v0.2.1，898522B）
- 基线 CONFIG SHA：`A92B1D3B7E7784C96F594D66C0F6B8895E4FD90ADA244ABEAAF2DE367D6265F1`（开工记旧；结束后必须 ≠ 旧）
- 目标包：`dist\INC_B_P01_v0.2.2.html`（tools 已由 Web 改好输出名/版本串）
- BRIEF：以工程旁 runner 的 BRIEF 摘要 + 本 TASK_CODEX 为准；不读 TASK.md 全文历史

## 1. 改动清单（只做这些）

### A 显示（代码常量，**不进 CONFIG**）
1. 装车发车起镜头跟到 `raid.ambushPoint`；截车+扛箱过程 ≥3s 可读；可跳过回店
2. 截车同帧可读：急停抖 / 红✕ / −$30 飞字 / 短红闪
3. 首单 HUD 出现时，公路截车点预亮约 2s

### B1 CONFIG（**唯一允许改的数值**）
- 仅**首单** `order.portions`：4→2；**第二单仍 4**
- 若需拆键（如 `portions` / `portionsOrder2` 或等价），diff 必须仍「仅 portions 相关」；其它键相对基线不变
- 目标 ≤45s 见首次截车；达不到只在 STATUS 记实测 orderDepart/截车时刻，**禁止**偷改 raid/defense/shop/CTA/deliveryZone/enemyCount/hp/timeLimit/territory/stations/camera 等其它 CONFIG

## 2. 禁改项

- 禁止改：raid/defense/shop/CTA/deliveryZone/enemyCount/hp/timeLimit/territory/stations/camera 等非 portions 键
- 禁止改：`tools\*.mjs`（Web 已改输出名，watchdog 锁 SHA）、`refs_v0_2\`、`docs\`、`_keep_*`、`_cand_*`、本任务书、runner 脚本
- 禁止碰其它工程（k2b、echo、inc_b_v0_2、inc_b_v0_2_1 等）与其它 runner 进程
- 禁止 commit / 推远程 / 真实上传发布
- 禁止 zip、禁止 bot 长跑、禁止拷 box（下一阶段 Web 做）
- 禁止覆盖旧包：不得改写 `..\inc_b_v0_2_1\`、`..\inc_b_v0_2\` 下任何文件

## 3. 本会话流程（一个阶段）

1. 只读：本 TASK_CODEX + runner 旁 `RULES_AGENTS_S6.md`（AGENTS§6 摘录）+ `prompt_incb022.txt` 要点；需要时看 BRIEF 摘要
2. 实现 A（显示常量）+ B1（首单 portions=2 / 第二单=4）
3. `npm run build` 产出 `dist\INC_B_P01_v0.2.2.html`
4. `npm test` 必须 PASS
5. 写 `STATUS_INC_B_P01_v0.2.2.md` 草稿（简体中文 UTF-8）：CONFIG 旧→新 SHA、portions 说明、跟镜/截车实现要点、实测是否 ≤45s 见截车（达不到只记事实）
6. 退出；**不要**自己写 EXIT flag（由 runner 在 Codex 退出且 npm test PASS 且 CONFIG diff 合规后写 `EXIT_incb022_build.flag`）

## 4. 停止条件

- 发现必须改未批 CONFIG 键 → **停**，在 STATUS 写「待浩洋批」，勿偷改
- 满载：同档等，不降级（由 runner 重试）
- 做完上述即停；本会话不做截图 bot / 创意静音 / 发卡

## 5. 产物

| 产物 | 路径 |
|---|---|
| 包 | `dist\INC_B_P01_v0.2.2.html` |
| STATUS 草稿 | `STATUS_INC_B_P01_v0.2.2.md` |
| EXIT（runner 写） | `C:\Users\Administrator\inc_b_v0_2_2\EXIT_incb022_build.flag` |

## 6. 硬门（runner GATE）

- npm test PASS
- 包存在、≤2MB、版本串 `INC_B_P01 v0.2.2`、无外链、嵌入 CONFIG SHA 与 `src\config.ts` 一致
- 包 SHA ≠ v0.2.1（D1D7B4A5…）、≠ 预构建
- CONFIG 新 SHA ≠ A92B1D3B…；相对基线 diff **仅** portions 相关，且语义为「首单 2 / 第二单 4」
