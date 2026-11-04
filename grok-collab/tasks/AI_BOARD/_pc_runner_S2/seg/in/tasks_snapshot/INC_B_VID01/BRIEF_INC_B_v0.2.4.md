# INC_B_VID01 BRIEF v0.2.4（显示层：开局见货车）
提炼自 TASK + 浩洋实拖不过（2026-11-01）+ 创意改法；冲突以 TASK.md 为准。本文件 ≤8KB。

## 1. 目标
开局（S0 厨环）即见停靠货车；短扫镜带过商路带；orderShown/装货时货车脉冲+店外上箱可读。**不动 CONFIG**。保留 v0.2.3 已过软门：劫车跟镜+扛箱三连拍+⚠防守入口。

## 2. 当前版本
- 开版：**INC_B_P01 v0.2.4**（自 v0.2.3 复制，不覆盖）
- 底座包：`/workspace/playable/wos1/INC_B_P01_v0.2.3.html` SHA `BBB39D9A37F54DB8F26F55FC09BF177E1467CED43E9EFEF4E90456E5D06C9099`（906454B）
- **CONFIG 锁死**：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E` — **本版禁止任何 CONFIG 改值**
- PC 工程（启机时）：`C:\Users\Administrator\playable_k2\inc_b_v0_2_4\`（自 `inc_b_v0_2_3` 复制）
- runner（启机时）：`C:\Users\Administrator\inc_b_v0_2_4\`
- 目标包：`dist\INC_B_P01_v0.2.4.html` → 后同步 box `/workspace/playable/wos1/INC_B_P01_v0.2.4.html`
- EXIT（改包）：`C:\Users\Administrator\inc_b_v0_2_4\EXIT_incb024_build.flag`
- 档位：**gpt-6.1-sol + reasoning max + default**（禁 astra ultra / priority / fast）
- 会话 id：`incb024_build`

## 3. 冻结与禁改
- 冻死：`src\config.ts` 全文；portions / revealAfter / raid·defense·shop·cta 一切数值；deliveryZone / enemyCount / hp / timeLimit / territory / stations / camera 基线
- 只改显示层代码常量；不进 CONFIG
- 禁止 Codex 改 tools\*.mjs；不碰旧工程 `inc_b_v0_2_3` / `_2_2` / `_2_1` / `_2`；不覆盖旧包；不 commit/上传/发布
- 本会话不做 bot 长跑 / zip / 拷 box（改包 EXIT 后另开会话硬门）
- **不回退** v0.2.3 劫车跟镜+扛箱+⚠防守（已过软门部分必须保留）

## 4. 浩洋实拖不过（根因假设）
- 2026-11-01 17:58 原话：「这个我在第一轮还是没看到货车相关的内容啊」
- 假设：货车默认 visible=false，至 orderShown 才显；厨环镜头下车易出画；发车约 4min 量级

## 5. 本版改动清单（纯显示层，三点）
1. **开局常驻停靠货车**：S0 即 `v12SetDeliveryVisible(true)`；车停 `deliveryZone` idle（坐标仍走 CONFIG，不改数值）。
2. **开场短扫镜 1.5–2.5s**：扫过停靠货车/商路带再缓回英雄；点摇杆可跳过。
3. **orderShown/装货脉冲**：货车脉冲高亮；装货时店外上箱一眼可读。

## 6. 硬门与验收
- 改包会话：`npm run build` → `npm test` PASS；包名 `INC_B_P01_v0.2.4`；外链 0；≤2MB；包 SHA ≠ BBB39D9A…；**CONFIG SHA 仍 = C8ACDEC0…**（identity cfg_diff PASS）
- EXIT：`EXIT_incb024_build.flag` 由 runner 写（Codex 勿自写）
- 创意静音（硬门后，父端交；本岗不交创意/不发卡/不发群）：
  - E0：0–3s 见车
  - E1：≤20s 厨环中车仍可认
  - E2：orderShown→装车店外可读
  - 回归 V1–V3（跟镜 / 承箱三连拍 / 短防入口）

## 7. 浩洋最新原话（仍生效）
- 2026-11-01 17:58：「这个我在第一轮还是没看到货车相关的内容啊」
- 2026-10-31 10:23：「劫车的部分还是完全没有体验到」（v0.2.3 已补显示；本版不得回退）
- portions 等 CONFIG 冻死，不得再改；Jarvis 拍板本显示层小项开改

## 8. 当前一步 / 下一步 / 软注
- **当前一步（2026-11-02 09:37:36 Asia/Shanghai）**：**硬门进行中** `incb024_gate`。改包已 EXIT PASS @09:33:22（dist `3DB69019…` 912043B；CONFIG `C8ACDEC0…`）。禁双开；不启 K2 硬门。
  - 档位：gpt-6.1-sol / reasoning max / default（禁 priority/fast/astra ultra）；满载 WAIT600×36 不降级
  - HEADER PASS @09:37:54 Asia/Shanghai：model=`gpt-6.1-sol` reasoning_effort=`max` tier=default
  - wrapper=**133152** / cmd=**26416**；Codex session=`01a199e7-af1d-7523-9344-2b093249a432`
  - PC runner：`C:\Users\Administrator\inc_b_v0_2_4_gate\`；工程：`playable_k2\inc_b_v0_2_4\`
  - EXIT：`C:\Users\Administrator\inc_b_v0_2_4_gate\EXIT_incb024_gate.flag`（runner 写）
  - ROUTINE_DRAFT：`runner_incb024_gate/ROUTINE_DRAFT_incb024_gate.md`（name=`Inc-B v0.2.4 硬门看守`）
  - 本岗不轮询、不交创意、不发卡、不发群
- **下一步（硬门 EXIT PASS 后）**：父端交创意静音（E0–E2 + V1–V4）；本看守不交创意/不发卡
- 软注：禁双开/K2 硬门排队；不得 npm run build 改 SHA；旧排队/改包 routine 应删或停
- 2026-11-03 硬门 03:46 EXIT PASS；残留 RUNNING.lock（hb 23:31）已清
## 9. 需要时查 TASK.md
- 「2026-11-01 18:01 创意改法｜开局见货车」
- 「2026-11-01 17:58 浩洋实拖｜INC_B_P01 v0.2.3 不过」
- 「2026-10-31 创意静音｜INC_B_P01 v0.2.3 过」

- 2026-11-02 17:43 r1–r36 满载 EXIT FAIL BLOCKED；Jarvis 定接管残留锁同档重启。17:49:42 新 wrapper 159304 / cmd 168212，HEADER 17:49:50；旧 EXIT/日志 _r1 归档。STATUS 时长按「相对开局」「相对出单」两列报（首出单/首截/到 CTA）。
- 2026-11-02 ~23:15 Clash 代理已开（日本-PRO-JP2）；Jarvis 定接管锁同档再启硬门，观察是否少撞满载。r2 中途停 wrapper 159304/cmd 175900（满载 cycle r29）归档 *_r2.*；同档 gpt-6.1-sol/max/default 再启（proxy-retry）。
- 2026-11-02 ~23:27 节点改日本-PRO-JP1 + Codex 桌面重启；清锁新会话同档再启，观察是否秒撞 capacity。
- 观察：r4 HEADER @23:30:14 Asia/Shanghai model=gpt-6.1-sol effort=max；新 session=`01a19ce1-b553-7413-99ee-5ce2c1c69c2f`（非 resume）；**非秒撞** capacity——HEADER 后约 68s、耗约 33933 tokens 后才报 at capacity；wrapper=180756 进入 WAIT600 同档。
