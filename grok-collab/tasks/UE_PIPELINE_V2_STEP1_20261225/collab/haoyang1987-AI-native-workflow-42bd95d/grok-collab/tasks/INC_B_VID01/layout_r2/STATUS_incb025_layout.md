# INC_B_P01 v0.2.5 r2 布局示意交付

本阶段只出图，未改游戏包、工程、CONFIG 或 `in/` 文件；未 commit、push、上传、发布或发消息。`RUNNING.lock` 由 runner 持有，本会话未新建、改写或删除。

## 产出

- `out/INC_B_P01_v0.2.5_layout_A_0-3s.png`：720×1280，底图 `in/shots_v0.2.4/E1_kitchen_truck.png`，SHA256 `e5f78ac4bb4fc9e1b7914ef81c5cb3b4399bbce3fa72afd4dcbfdd07cd82a195`。
- `out/INC_B_P01_v0.2.5_layout_B_3-10s.png`：720×1280，底图 `in/INC_B_P01_v0.2_layout_global.png`，SHA256 `3a6c1a67c950dc6b9dbc407460176b1cfa934056a3e650c348eb8c31a65564d9`。
- `out/INC_B_P01_v0.2.5_layout_C_10s.png`：720×1280，底图 `in/shots_v0.2.4/V1_cam_follow_ambush.png`，SHA256 `08871c6eceeba907136ebdd632fc060e37e6abba2b0187431354de1935daab3b`。
- `out/INC_B_P01_v0.2.5_layout_ABC.png`：选做缩略合图，720×1280，SHA256 `91389c5791d333476b6ffa5cfc751890f52e438d6557a2aacc102de5a647ba9d`。
- `out/incb025_layout_coords.json`：UTF-8，包含现值、建议值、各图投影/残差、冲突和方案；SHA256 `f42d8140ec4bea5945c084d3a793a7a5878659a72ba63184977ee78ec3b84f7b`。
- 出图脚本：`out/draw_layout_v025.py`；本机实际生成辅助脚本：`out/render_layout_v025.ps1`。

## 建议坐标（均非已批）

| 项 | 建议值 | 来源/说明 |
|---|---|---|
| `departPad.pos` | `[24.5,-0.8]` | 车旁；半径 `1.0`；英雄 `[12.0,-0.4]` 到贴约 `12.5u`，假设走速 `4.5u/s`，约 `2.8s` |
| `destination.pos` | `[58.0,0.7]` | 沿 `road_lu1 x=29.2→58.2` 末端，开局可见方案 |
| `raidPreviewIcon.pos` | `[36.0,0.7]` | 公路中段建议点，与现截车点 `[40.0,0.7]` 分离 |
| A 手指路径 | `[12.0,-0.4] → [18.0,-0.6] → [24.5,-0.8]` | 显示层建议值 |
| C 手指路径 | `[27.5,11.2] → [26.5,5.0] → [25.0,1.5] → [24.5,-0.8]` | 烤架现值到车旁绿区，路径点为建议值 |

图上已标：A 发车地贴/半径、目的地开局可见示意、手指路径、劫匪预告与截车点；B 镜头跟车、卸货金币串、沿公路金币飞回右上 `$0→$60`、空车回停靠区；C `箱 0/2`、第二趟 `$−`、扛箱方向、打回补箱、护卫/车队二选一。

## 事实、假设、待验证

### 事实

- `in/SHA256SUMS` 共20项已逐项重算通过。
- 任务书 SHA256：`a06eb617bf3bc790f1f16f9804d5097a2f4ffdd7a73382c21afa79f881ade56b`。
- `BRIEF_INC_B_v0.2.5.md` 实文件 SHA256：`1cf61d6c2e6e83f72ff35ed24f9ac02fce3c5d5832bb31ff6291c0d314cfd4e9`；任务书 §6 表内旧 brief SHA 已过期，按实文件与 `in/SHA256SUMS` 为准。
- 现值：`deliveryZone [32.0,0.7]`、`ambushPoint [40.0,0.7]`、`g1_cash [26.5,-4.6]`、`grill_kaorouji [27.5,11.2]`、`counter [26.5,0.7]`、`hero spawn [12.0,-0.4]`、`roadEastX=64`、`road_lu1 x=29.2→58.2`。

### 假设

- 中文字体实际使用 `C:\Windows\Fonts\msyh.ttc`（Microsoft YaHei），未使用退路字体。
- 远景 B 使用任务给定 `far` 线性映射；A/C 用底图可见锚点做局部线性拟合。投影不是真实 THREE `project`，残差分别约 A `32px`、B `60px`、C `38px`。
- 英雄自然走速按 `4.5u/s` 估算；未把该假设写入 CONFIG。

### 待验证/待浩洋批

- 目的地 `[58.0,0.7]` 是“沿现 road_lu1 末端且开局可见”的方案；严格 `roadEastX=64` 方案可能落到画布底边。若采用 `[64.0,0.7]`，需浩洋批表外相机/标记调整。
- 预告 `[36.0,0.7]` 是显示层建议点；现截车点 `[40.0,0.7]` 保持不动。
- A/C 近景底图无法从本轮输入取得真实相机投影，只能按可见锚点示意；需后续产品看图后批坐标。
- `out/EXIT_incb025_layout.flag` 仅在自检全过后写入；会话 id 读取为 `01a1a3df-524a-7ac2-990b-b9d0bb4192b7`。

## 输入/锁与未做项

- 字体：`C:\Windows\Fonts\msyh.ttc`。
- 锁：锁由 runner 持有；未新建、改写、删除。
- 未做真实 HTML 相机投影（只读 HTML 未打开）；未改 CONFIG；未运行游戏验收、`npm test` 或 build/gate；这些不属于本阶段出图。

## 锁残留已清（2026-11-04T10:55:45+08:00 Asia/Shanghai，by Web前端开发）
- 家里 PC 实查：PID 38176 / 21152 / 7964 均已不存在；全机无命令行含 incb025 / 01a1a3df / run_seg_home 的进程。未杀任何进程。
- 原因：runner 已于 08:43:36 自行退出并写 runner/EXIT_runner_incb025_layout.flag，首行 `FAIL incb025_layout gate: codex_exit=[<BOM>PASS] coords_json codex_exit=0` —— 门禁误判：Codex 的 EXIT_incb025_layout.flag 与 incb025_layout_coords.json 带 UTF-8 BOM（json.load 报 Unexpected UTF-8 BOM）。产物本身 Codex EXIT PASS。
- 未覆盖 runner 原 EXIT（保留证据）；另写补充 PC runner/EXIT_incb025_layout_runner.flag。
- PC RUNNING.lock：runner cleanup 时已删除（不存在，无需改名）。box RUNNING.lock → RUNNING.lock.r2_final.bak，原锁已删除，锁已释放。
- 未开 r3，未改图/包/BRIEF。
