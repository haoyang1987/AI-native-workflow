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
