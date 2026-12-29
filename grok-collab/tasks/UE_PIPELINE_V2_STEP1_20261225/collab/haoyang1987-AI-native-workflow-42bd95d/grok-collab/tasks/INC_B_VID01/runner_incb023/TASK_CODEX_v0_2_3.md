# TASK_CODEX_v0_2_3 — INC_B_P01 v0.2.3 改包（显示层；本会话唯一阶段）

> 写于 2026-10-31 Asia/Shanghai。Web 执行端。工程：`C:\Users\Administrator\playable_k2\inc_b_v0_2_3\`（自 v0.2.2 robocopy）。runner：`C:\Users\Administrator\inc_b_v0_2_3\`。
> 授权：创意静音 FAIL → Jarvis/父端开 v0.2.3 显示层修；**CONFIG 锁死不变**。本会话只做改包→构建→EXIT_incb023_build；**不做 bot 长跑、不 zip、不拷 box**。

## 0. 授权与基线

- 基线包 SHA：`C68DB8B6239E7ECB5025DC228619FB4B63C08C8AD06C291DCD4F0F3DE55E5948`（v0.2.2，905163B）
- **CONFIG 锁**：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E` — 结束时必须 **仍等于** 此 SHA
- 目标包：`dist\INC_B_P01_v0.2.3.html`（tools 已由 Web 改好输出名/版本串）
- 只读：本 TASK_CODEX + `RULES_AGENTS_S6.md` + `prompt_incb023.txt`；不读 TASK.md 全文

## 1. 创意静音 FAIL（必须修）

1. 截车三连拍：旧采样 truckIntercepted+0/140/360ms 只见 ✕/−$30 衰减，不见扛箱离场与箱数变化。
2. 短防入口：V3 仍被红✕主导，无「⚠ 防守 Ns」，交战不可读。

## 2. 改动清单（只做显示层，**不进 CONFIG**）

1. 截车后劫风贴车扛箱离场一眼可读；货箱离车或订单箱数/HUD 可见减少；可强化 `banditGrab`（或等价）事件/持箱姿态。
2. `defenseStart` 时 failBanner/红✕ 提前收或降透明，露出「⚠ 防守 Xs」+ ≥1 交战可读。
3. 【假设】若仍不像劫车：加大劫风对比/体型与东侧冲入轨迹（显示常量）。
4. 【假设】若扛箱窗口仍短：`raidCameraHold`（或等价）对齐「截车+扛箱 ≥3s」。
5. STATUS 写明：硬门阶段三连拍第2帧必须 banditGrab（或等价）；第3帧箱离车/箱数减；**禁止** truckIntercepted+0/140/360ms 衰减三连。

## 3. 禁改项

- **禁止改** `src\config.ts` 任何字节（含 portions）
- 禁止改 tools\*.mjs、refs_*、docs、_keep_*、_cand_*、本任务书、runner 脚本
- 禁止碰其它工程（含 `inc_b_v0_2_2`）与其它 runner
- 禁止 commit/推远程/上传发布；禁止 zip/bot 长跑/拷 box；禁止覆盖旧包

## 4. 本会话流程

1. 实现 §2 显示层改动
2. `npm run build` → `dist\INC_B_P01_v0.2.3.html`
3. `npm test` 必须 PASS
4. 写 `STATUS_INC_B_P01_v0.2.3.md` 草稿（简体中文 UTF-8）：CONFIG SHA 未变证明、改动要点、采样口径
5. 退出；**不要**自写 EXIT（runner 写 `EXIT_incb023_build.flag`）

## 5. 停止条件

- 发现必须改 CONFIG → **停**，STATUS 写「待浩洋批」，勿偷改
- 满载由 runner 同档重试；本会话不做截图 bot / 创意静音 / 发卡

## 6. 硬门（runner GATE）

- npm test PASS；包存在、≤2MB、版本串 `INC_B_P01 v0.2.3`、外链 0、嵌入 CONFIG SHA 与文件一致
- 包 SHA ≠ C68DB8B6…、≠ 预构建
- CONFIG SHA **==** C8ACDEC0…；cfg identity diff PASS
