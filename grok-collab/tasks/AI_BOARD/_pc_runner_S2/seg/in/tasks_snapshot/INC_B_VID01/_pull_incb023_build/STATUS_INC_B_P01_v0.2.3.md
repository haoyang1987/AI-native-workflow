# STATUS_INC_B_P01_v0.2.3（草稿）

时间：2026-10-31（Asia/Shanghai）  
工程：`C:\Users\Administrator\playable_k2\inc_b_v0_2_3`  
阶段：build-only，显示层修复；未修改 CONFIG、runner、tools、refs、docs、旧包。

## CONFIG 锁证明

- `src/config.ts` SHA-256（改动前核对）：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E`
- `src/config.ts` SHA-256（构建后核对）：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E`
- 构建输出中的 `configSha` 与 HTML `wos1-config-sha` 均对应同一 SHA；未触发“待浩洋批”。

## 显示层改动

1. `src/v12/scene.ts`
   - `raidCameraHoldSeconds` 从 `3.2` 调整为 `4.4`，保证截车到扛箱阶段有至少 3 秒镜头保持。
   - 增加显示常量 `raidGrabDelaySeconds: .05`、`banditScaleBoost: 1.25`、`banditCarryBoxScale: 1.35`。
   - 劫风使用更高对比配色、放大体型，并增加持箱黄色环形提示；截车浮字改为“⚠ 劫车”，不再使用 `-$30` 衰减浮字。
2. `src/v12/actors.ts`
   - 防守阶段抓箱延迟改为显示常量控制；箱子在 `banditGrab` 同帧从货车移除并立即挂到劫风身上，持箱时有倾身、标记脉冲和环形高亮。
   - 明确发出 `banditGrab` 与 `boxOffTruck` 事件；救回箱子时恢复箱体显示比例。
3. `src/v12/chain.ts`
   - `defenseStart` 前清除失败横幅和拦截闪屏；抓箱时钟从 0 开始，避免防守入口继续被红 X 占屏。
4. `src/v12/hud.ts`
   - `S3` 时实际显示 `⚠ 防守 Ns` 计时器。
   - 订单箱图标按“总箱数 − 已抓取 + 已救回”计算，抓走的箱子立即变灰；防守阶段不再用失败红色边框主导 HUD。
5. `src/v12/logic.ts`
   - 劫车镜头在出现持箱劫风后跟随持箱者，保持扛箱离场可读。

## 硬门采样口径

- 第 1 帧可记录 `truckIntercepted` 作为截车起点。
- **第 2 帧必须是 `banditGrab`（或同义持箱状态），并能看到劫风已挂箱。**
- **第 3 帧必须是 `boxOffTruck`，或订单 HUD 箱数/图标已减少。**
- 禁止再使用 `truckIntercepted+0/140/360ms` 的红 X/浮字衰减三连作为创意证据。
- 本版通过 `raidCameraHoldSeconds: 4.4`、即时挂箱和持箱跟镜头满足上述采样意图；本会话未运行截图 bot 或长跑，最终肉眼门由 runner/Jarvis 按同一口径抽查。

## 构建与测试

- `npm run build`：PASS
  - 输出：`dist/INC_B_P01_v0.2.3.html`
  - 大小：`906454` bytes（≤ 2 MiB）
  - dist SHA-256：`BBB39D9A37F54DB8F26F55FC09BF177E1467CED43E9EFEE4E90456E5D06C9099`
  - 输出 tag：`INC_B_P01 v0.2.3`
- `npm test`：PASS，`failures: 0`
  - 包存在、CONFIG SHA 嵌入一致、无外链、无 `fetch/XHR/import()`、无替换字符、正交相机与 debug hook 检查通过。

## 收尾边界

- 未写 `EXIT_incb023_build.flag`；按任务约定由 runner 在本会话退出且 gate 通过后写入。
- 未 commit、push、upload、publish、zip、bot 长跑、拷贝到 box，也未覆盖旧包。
