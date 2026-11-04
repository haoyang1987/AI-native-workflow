# INC_B_VID01 BRIEF v0.2.3（显示层修包）
提炼自 TASK + 创意静音 FAIL（2026-10-31）；冲突以 TASK.md 为准。本文件 ≤8KB。

## 1. 目标
修创意静音两 FAIL：截车三连拍须见「扛箱→箱离车/箱数减」；defenseStart 须见「⚠ 防守 Xs」+ 交战可读。不动 CONFIG。

## 2. 当前版本
- 开版：**INC_B_P01 v0.2.3**（自 v0.2.2 复制，不覆盖）
- 底座包 SHA：`C68DB8B6239E7ECB5025DC228619FB4B63C08C8AD06C291DCD4F0F3DE55E5948`（905163B）
- **CONFIG 锁死**：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E`（首单 portions=2 / 二单 4）— **本版禁止任何 CONFIG 改值**
- PC 工程：`C:\Users\Administrator\playable_k2\inc_b_v0_2_3\`（自 inc_b_v0_2_2 复制）
- runner：`C:\Users\Administrator\inc_b_v0_2_3\`
- 目标包：`dist\INC_B_P01_v0.2.3.html` → 后同步 box `/workspace/playable/wos1/INC_B_P01_v0.2.3.html`
- EXIT（改包）：`C:\Users\Administrator\inc_b_v0_2_3\EXIT_incb023_build.flag`
- 档位：**gpt-6.1-sol + reasoning max + default**（禁 astra ultra / priority / fast）

## 3. 冻结与禁改
- 冻死：`src\config.ts` 全文（含 portions）；raid/defense/shop/CTA/deliveryZone/enemyCount/hp/timeLimit/territory/stations/camera 等一切数值
- 只改显示层代码常量 +（硬门阶段）截图采样时机；不进 CONFIG
- 不改 tools\*.mjs 逻辑以外的锁文件内容时：Web 已改输出名/版本串，watchdog 锁 tools SHA — **禁止 Codex 改 tools**
- 不碰旧工程 inc_b_v0_2_2 / v0_2_1 / v0_2；不覆盖旧包；不 commit/上传/发布；本会话不做 bot 长跑/zip/拷 box

## 4. 创意静音 FAIL（必须修）
1. **截车三连拍 FAIL**：V2a 同帧红✕+−$30 可读，但 V2a→b→c 实质是拦截 FX 衰减（truckIntercepted+0/140/360ms），读不出拦截→互撩扛箱→结果；未见货箱搬走、箱数/HUD 未变。浩洋「劫车体验不到」仍成立。
2. **短防入口 FAIL**：V3 与 V2c 像素差约 2.5%，仍被红✕主导；OCR 无「⚠ 防守 Ns」；看不出短防/护卫开打入口。

## 5. 本版改动清单（显示层）
1. **扛箱可读**：截车后须有一眼可见的劫风贴车扛箱离场；货箱离车或订单箱数/HUD 可见减少。可加/强化 `banditGrab`（或等价）事件与持箱姿态。
2. **defenseStart**：failBanner/红✕ 提前收或降透明，露出「⚠ 防守 Xs」+ ≥1 个交战可读（英雄/护卫打匪或匪带箱）。
3. 【假设】若 1 后仍不像劫车：只加大劫风对比/体型与东侧冲入轨迹（显示常量）。
4. 【假设】若扛箱窗口仍短于可读：`raidCameraHold`（或等价显示常量）对齐「截车+扛箱 ≥3s」。
5. **采样口径（写 STATUS；硬门阶段执行）**：三连拍第2帧必须落在 **banditGrab（或等价扛箱帧）**；第3帧见货箱离车或箱数减少。**禁止**再采 truckIntercepted+0/140/360ms 的 ✕ 飞字衰减三连。

## 6. 硬门与验收
- 改包会话：`npm run build` → `npm test` PASS；包 `INC_B_P01_v0.2.3`；外链 0；≤2MB；包 SHA ≠ C68DB8B6…；**CONFIG SHA 仍 = C8ACDEC0…**（identity cfg_diff PASS）
- EXIT：`EXIT_incb023_build.flag` 由 runner 写（Codex 勿自写）
- 下一阶段（另会话）：acc + bot EXIT 硬门 + 重采扛箱三连拍 + defenseStart 帧；过硬门后父端交创意静音（本岗不交创意/不发卡/不发群）

## 7. 浩洋最新原话（仍生效）
- 2026-10-31 10:23：「劫车的部分还是完全没有体验到」
- 2026-10-31 10:31：批 v0.2.2 A+B1（已落地；本版只修显示）
- portions 等 CONFIG 冻死，不得再改

## 8. 当前一步 / 下一步
- **改包（已 PASS）**：`EXIT_incb023_build.flag` PASS @2026-10-31 13:24:50 Asia/Shanghai；dist SHA `BBB39D9A37F54DB8F26F55FC09BF177E1467CED43E9EFEF4E90456E5D06C9099`（906454B）；CONFIG 仍 `C8ACDEC0…`（identity PASS）；box 已回拉
- **硬门（进行中）**：`incb023_gate` 已启 @17:56 Asia/Shanghai；wrapper=177192 cmd=145620；EXIT=`EXIT_incb023_gate.flag`；锁 dist BBB39D9A… + CONFIG C8ACDEC0…
- **当前一步**：等硬门 EXIT（acc+bot+静音截图；V2b=banditGrab、V3=defenseStart）
- **下一步**：硬门 PASS → 父端交创意静音（不发卡/不发群）
- 软注：商店段 HUD 偶见 ✕；短防压力弱本版不动；STATUS 草稿内 dist SHA 有一处笔误（EE vs EF），以 EXIT/文件哈希为准

## 9. 需要时查 TASK.md
- 「2026-10-31 12:41 Web｜v0.2.2 硬门 EXIT PASS」
- 「2026-10-31 10:23 浩洋实拖｜v0.2.1 不过」
