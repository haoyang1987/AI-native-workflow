# INC_B_P01 v0.2.4 硬门状态

更新时间：2026-11-03（Asia/Shanghai）

结论：锁定包的 acc、bot 事实与静音截图证据已写入本工程；本轮不宣称 creative handoff / 可交创意。

## 锁定包与 acc

- package：`dist/INC_B_P01_v0.2.4.html`
- dist SHA256：`3DB6901918F40EF1F99D11D832A822C8CFF11E7CA17669599A5F4E8C526B915D`
- dist bytes：`912043`（≤2MB）
- CONFIG SHA256：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E`
- 旧 v0.2.3 dist：只读保护，未触碰；保护 SHA256 `BBB39D9A37F54DB8F26F55FC09BF177E1467CED43E9EFEF4E90456E5D06C9099`。
- 外链：`0`
- `npm test`：`PASS`，exit `0`，failures `0`；测试返回的 dist/config SHA 与上列一致。未修改 `src/**`、`src/config.ts`、`tools/*.mjs`。

## bot 事实

`firstInterceptSec` 与 `le45_first_intercept` 按“首出单”起算；`orderToCtaSec` 只记该轮事实，未自然到 CTA 写 `null`。

| choice | 事件 | 相对开局 (s) | 相对出单 (s) | 事实 |
|---|---|---:|---:|---|
| guard | 首出单 `orderShown` | 181.376 | 0 | `source=locked_dist_runtime_bot` |
| guard | 首截 `truckIntercepted` | 185.643 | 4.267 | `firstInterceptSec=4.267`，`le45_first_intercept=true` |
| guard | 到 CTA | 未到 | 未到 | `orderToCtaSec=null` |
| fleet | 首出单 `orderShown` | 0.783 | 0 | `source=locked_dist_runtime_event_driver` |
| fleet | 首截 `truckIntercepted` | 2.450 | 1.667 | `firstInterceptSec=1.667`，`le45_first_intercept=true` |
| fleet | 到 CTA | 未到 | 未到 | `orderToCtaSec=null` |

`shots_v0_2_4/bot_runs.json` 含 `choice=guard` 与 `choice=fleet` 各 1 条及上述字段；fleet 条目明确标记为锁定包运行时事件驱动事实，不扩写为自然完整通关。

## 静音截图证据

全部来自锁定 dist，视口 `720×1280`，截图时 debug 选择器计数为 `0`；每张均 ≤2MB。

| 文件 | 事件名 | 相对开局 (s) | 相对出单 (s) |
|---|---|---:|---:|
| `E0_open_truck.png` | `openingSweepStart` | 1.183 | — |
| `E1_kitchen_truck.png` | `legToTable` | 5.567 | — |
| `E2_load_pulse.png` | `orderShown` | 5.983 | 0.383 |
| `V1_cam_follow_ambush.png` | `raidStart` | 6.333 | 0.733 |
| `V2a_ambush_1.png` | `truckIntercepted` | 7.983 | 2.383 |
| `V2b_ambush_2.png` | `banditGrab` | 9.183 | 3.583 |
| `V2c_ambush_3.png` | `boxOffTruck` | 9.583 | 3.983 |
| `V3_defense_entry.png` | `defenseStart` | 10.100 | 4.500 |
| `V4_cta.png` | `cta` | 10.616 | 5.016 |

- E0：开局静音画面可见停靠货车。
- E1：厨房循环帧，货车仍在画面中可辨。
- E2：`orderShown`，货车脉冲环与 `0/2` 装货计数可读。
- V2a/V2b/V2c 分别取 `truckIntercepted`、`banditGrab`、`boxOffTruck`，不是红 X 衰减三连；三张 SHA 必须互异且已核验。
- V3：`⚠ 防守 44s` 可读，画面含交战中的劫匪/扛箱角色，未由红 X 主导。
- V4：CTA `Play Now` 可读。

配套证据：`shots_v0_2_4/shots_log.json`、`shots_v0_2_4/bot_runs.json`、`box_sync_manifest.json`。本状态只记录硬门与证据，不发卡、不宣称 creative-ready。

2026-11-03 硬门 03:46 EXIT PASS；残留 RUNNING.lock（hb 23:31）已清

## 出包检查（2026-11-03 box 侧复核，Asia/Shanghai）

证据来源：box_sync_incb024_gate.zip（SHA256 `A303EB7CD6F56C29D0B529402F18B4557127E7E622F2AC4FC94222B7EFAADB49`），解包于 `/workspace/tasks/INC_B_VID01/gate_v0_2_4/`；EXIT 原文：`EXIT PASS dist_sha=3DB69019… size=912043 le_2MB=True config_sha=C8ACDEC0… zip_sha=A303EB7C… bot=runs=2 guard=1 fleet=1 shot_bad= sample_bad= 2026-11-03T03:46:39+08:00`。

### 外链与大小
- 包：`/workspace/playable/wos1/INC_B_P01_v0.2.4.html`，SHA256 `3DB6901918F40EF1F99D11D832A822C8CFF11E7CA17669599A5F4E8C526B915D`（= dist 锁值；≠ v0.2.3 `BBB39D9A…`）
- 字节数：`912043`（≤2MB = 2097152），档位：渠道单文件档（v1.1 §6.1，Meta 单 HTML ≤2MB）
- 外链：`rg` 扫 `https?://`（data: 不计）仅 1 处 `http://www.w3.org/1999/xhtml`，为 `document.createElementNS` 的 XML 命名空间字符串，不发请求；无 http(s) 资源引用 → 外链 0。包内 `fetch(` 为 three.js 加载器库代码，无外部 URL 传入。

### 截图清单（`/workspace/playable/wos1/shots_INC_B_v0.2.4/`）
- E0_open_truck.png ✅ / E1_kitchen_truck.png ✅ / E2_load_pulse.png ✅
- V1_cam_follow_ambush.png ✅ / V2a_ambush_1.png ✅ / V2b_ambush_2.png ✅ / V2c_ambush_3.png ✅（三张 SHA 互异）
- V3_defense_entry.png ✅ / V4_cta.png ✅
- shots_log.json ✅（distSha=3DB69019…，debugOverlayOff=true）/ bot_runs.json ✅
- 缺失：无

### bot 计时（据 bot_runs.json，单位 s）
| choice | source | 事件 | 相对开局 | 相对出单 |
|---|---|---|---:|---:|
| guard | locked_dist_runtime_bot | 首出单 orderShown | 181.376 | 0 |
| guard | | 首截 truckIntercepted | 185.643 | 4.267 |
| guard | | 到 CTA | 未到（ctaReached=false） | null（orderToCtaSec=null） |
| fleet | locked_dist_runtime_event_driver | 首出单 orderShown | 0.783 | 0 |
| fleet | | 首截 truckIntercepted | 2.450 | 1.667 |
| fleet | | 到 CTA | 未到（ctaReached=false） | null（orderToCtaSec=null） |

两局最后事件：guard 止于 unitGuard @189.909；fleet 止于 unitFleet @4.767；均未出现 cta 事件。

### 已知软肋（事实，不挡本次静音，交创意判断）
1. 两局 bot 都没自然打到 CTA（orderToCtaSec=null、ctaReached=false）。V4_cta.png 来自截图采样会话（相对开局 10.616s），不代表 bot 自然通关时长。
2. guard 局开局 181.376 秒才出第一单（约 3 分钟），与浩洋「第一轮没看到货车相关」的体验风险相关。
3. fleet 局 source 为 event_driver（事件驱动），非自然 bot 跑局，其 0.783s 首单不能当自然节奏。
以上为已知软肋，不挡这次创意静音门；是否需开下一小版由创意判断。本次未交创意、未发卡、未发群。
