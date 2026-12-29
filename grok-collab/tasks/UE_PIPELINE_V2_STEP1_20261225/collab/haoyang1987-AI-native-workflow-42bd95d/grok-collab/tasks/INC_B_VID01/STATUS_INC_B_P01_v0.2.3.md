# STATUS_INC_B_P01_v0.2.3

## 锁定包与配置

- 包：`dist\INC_B_P01_v0.2.3.html`
- dist SHA256：`BBB39D9A37F54DB8F26F55FC09BF177E1467CED43E9EFEF4E90456E5D06C9099`
- dist 大小：`906454 B`；≤2MB：PASS
- CONFIG SHA256：`C8ACDEC03E4CB7256D2DCA5F2E520E6B71D369B4894680513F0C97FCB38C557E`
- 截图与 bot 均来自上述锁定 dist；未改 `src/**`、`src/config.ts`、`tools/*.mjs`。

## acc 与外链

- `npm test`：PASS（运行后 dist SHA 仍为锁定值）。
- 外链：0。

## bot 跑局实测

| choice | firstInterceptSec（相对 orderShown） | orderToCtaSec | le45_first_intercept | 关键事件链 |
|---|---:|---:|---|---|
| guard | 78.663 | 137.728 | false | PASS |
| fleet | 78.181 | 179.127 | false | PASS |
- 目标 ≤45s 未达到；按事实记录 `le45_first_intercept=false`，未修改 CONFIG 或节奏。

## 创意静音截图（720×1280）

| 文件 | 事件名 | SHA256 | bytes |
|---|---|---|---:|
| `shots_v0_2_3/V1_cam_follow_ambush.png` | `raidCamera/approach` | `6F086C67874551D80326C8443709AED742189046ADD4D6A1A620A20DF0417C2A` | 373836 |
| `shots_v0_2_3/V2a_ambush_1.png` | `truckIntercepted` | `0100A0D28C8EBAA8518022C6F08E7F67C86419F28B7A17D0BAB477B631AE0AB5` | 381864 |
| `shots_v0_2_3/V2b_ambush_2.png` | `banditGrab` | `6D854ADC07A9DB25F553AA9928EF36CEEFD070AA41018C799D51D1EF92C9D668` | 381236 |
| `shots_v0_2_3/V2c_ambush_3.png` | `boxOffTruck_or_boxCountDecrease` | `46D2082DF482AA00FC1373E117B832A960B5A906AAE6FC1A212F3632DCA23988` | 391808 |
| `shots_v0_2_3/V3_defense_entry.png` | `defenseStart` | `5B92E1BCF5F0A5001FF925C8BC1274DD321BD48BEE33B93352D0FBA194C04CF3` | 390174 |
| `shots_v0_2_3/V4_cta.png` | `CTA` | `FF58F92BD326C44E4F32FD28E04D8F75FD9C2355882058B937D3948CC3B340BF` | 344828 |
- V2a/V2b/V2c SHA 互异：PASS。
- V2a：`truckIntercepted` 急停/红 X；V2b：`banditGrab` 劫匪扛箱；V2c：`boxOffTruck_or_boxCountDecrease` 箱已离车。
- V3：`defenseStart`，可见“⚠ 防守 Ns”和交战；V4：CTA。
- 截图未显示 debug overlay 或 `__WOS1.state` JSON。
- 本阶段未宣称 creative handoff，不发卡。

## 取证文件

- `shots_v0_2_3/shots_log.json`：截图事件、尺寸、SHA 与时间。
- `shots_v0_2_3/bot_runs.json`：guard 与 fleet 两局及事件链。

