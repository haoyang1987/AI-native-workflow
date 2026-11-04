# BRIEF · K2_003P01 K2B v0.2.10（飞肉水平回桌显示层 + 05c 取帧）
> 写于 2026-11-04 21:24 Asia/Shanghai｜Web 按 Jarvis 拍板开｜执行机：家里 PC Haoyang（machineId bf0da956-5960-4ecc-9262-e5ad29506691）｜档 gpt-6-astra / max / default（禁 priority）｜新会话｜hop=1
> 起因：v0.2.9 硬门 PASS 后创意静音不过（只卡 05c；与 v0.2.7 同病帧）。详情 `/workspace/tasks/K2_003P01/out_v029/CREATIVE_mute_v0.2.9.md`（SHA 7BFDB34F…）。
> **状态：EXIT FAIL，诊断已交 Jarvis 等拍**（2026-11-04 22:37:46 Asia/Shanghai EXIT FAIL hard_gate=acc_new，dist BC539BCF…32FC；诊断 `out_v0210/DIAG_v0.2.10_home.md`）

## 目标一句话
让 05c 一眼能看出「飞肉离开狼嘴朝柜台回桌」且「狼已逃开/离桌」，过创意静音；CONFIG 不动。

## 当前版本与锁
- 底座包 v0.2.9：`/workspace/playable/wos1/K2_003P01_K2B_v0.2.9.html`（或 PC `playable_k2\k2b_v0_2_9\dist\` 同字节）SHA256 `88314972D920B7CA499516C0988A3D3D4EFE989EF199D970343D38D474CC25C1`（922501B）
- CONFIG 锁（**整表冻，禁改任何键**）：`1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA`
- 工程名：`k2b_v0_2_10`（自 v0.2.9 复制，**不覆盖** v0.2.7/0.2.8/0.2.9 目录与旧包）
- 产物：`dist/K2_003P01_K2B_v0.2.10.html`；前缀 K2B0210 / shots_v0_2_10 / tools_k2b_v0210
- 规则主本：AGENTS.md SHA `FBD29D91…`；K2.md SHA `6E0EB753…`（只读路径+SHA，不整份复制）

## 冻结项与禁改
- 禁改 CONFIG 任何键；禁调 CTA 数值；禁开 priority；禁真实上传/发布。
- 禁动 Inc-B / K2_002 / ECHO_MERGE / AI_BOARD 目录与进程。
- 断言口径不放宽（acc_base/acc_new 门槛与保护清单逻辑沿用 v0.2.9；版本串改为 v0.2.10）。
- 自然运行取帧，禁止事件驱动摆拍/作弊改状态。

## 本阶段只做（一个会话：改显示层飞肉回程 + shots 取帧 → 构建 → 硬门）
1. robocopy/复制 v0.2.9 工程 → `C:\Users\Admin\playable_k2\k2b_v0_2_10\`；runner `C:\Users\Admin\Documents\Codex\k2b_v0_2_10\`。
2. **显示层**：改飞肉回程轨迹——离开狼嘴后必须有朝柜台的**水平位移**（狼↔桌之间或已落桌）；禁止只在狼 xz 正上方抬高堆叠。玩法/数值不动。
3. **shots 05c 取帧**：条件改为（飞肉水平离狼 **或** 已落桌）**且**（fleeAway=true **或** xz 相对桌角一眼可见离桌位移）；优先单狼；**勿再只靠** `dropBackFlyMid` 早帧（0.06s 级）。等待可 12–15 游戏分。
4. 05a/05b 维持；cta_slow 仍只记 gap、不 FAIL、不调数。
5. 硬门：npm test + shots + acc_base≥41 + acc_new 全过 + bot guard+cutter；写 STATUS（中文 UTF-8）含 dist/CONFIG 全 SHA；生成 xfer zip + manifest。
6. Codex 可执行文件用 npm vendor `codex-cli`（含 `codex-code-mode-host.exe`），勿用缺 host 的 `.sandbox-bin\codex.exe`。
7. 单会话约 80 分钟内收尾写 STATUS；超时由 runner 接硬门。满载同档 WAIT 600s×最多 36，不降级。

## 硬门与验收
- EXIT PASS/DONE：硬门全过；允许唯一 gap=`cta_slow_gt180s`。
- dist SHA ≠ 底座 88314972…（本版改了显示层必须新包）；CONFIG SHA 必须仍 = `1C83BC65…`。
- 05c 截图须满足创意三条（见 mute 文档）；STATUS 写清改动文件清单（src 哪些 + shots 脚本）。

## 浩洋最新原话（仍生效）
- （无本版新原话）CONFIG 解冻/改数值须浩洋批——本版不解冻。

## 停止 / 交付
- EXIT PASS → zip 拉回 `/workspace/tasks/K2_003P01/out_v0210/` → Web 一对一报 Jarvis → 静音交创意。
- EXIT FAIL → STATUS 停等拍，**不开第三轮同 BRIEF**。

## 当前一步 / 下一步 / 软注
- 当前：已 HEADER，等 EXIT（session=01a1a6c0-bf9a-78f1-8d4e-604c31b74c4a；wrapper=5700；codex=9940；档 gpt-6-astra/max/default）。
- 下一步：父端建看守；EXIT 后拉回 out_v0210 → 一次报 Jarvis → 静音交创意。
- 软注：与 ECHO S4 / AI_BOARD S1r3 同机并行（不同任务）可；禁同任务双开。对照创意：`out_v029/CREATIVE_mute_v0.2.9.md` + `CREATIVE_mute_05bc_vs_v027.png`。
