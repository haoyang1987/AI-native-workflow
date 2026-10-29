# K2_SCN01 v3e r9 STATUS

## 结论
failures=0。本轮在独立目录 `v3e_r9_build` 完成 r9 建模主体、全景与三近景渲染、几何自审与对照图；**未改写** `v3e_build`。Codex 因 capacity 卡在写 STATUS；本 STATUS / SHA256SUMS / 同步由收尾执行器完成，**未重跑建模**，未杀任何进程。

## 会话与执行
- Codex session_id: `01a18839-d4b6-7a12-bb10-70613e8ef808`
- 建模/渲染完成时间：约 `2026-10-29 23:24–23:27 Asia/Shanghai`；CMP 原文件截断后于 `2026-10-30 00:07 Asia/Shanghai` 用 `scripts/make_cmp_r9.py` 重做；本 STATUS 收尾 `2026-10-30 00:08 Asia/Shanghai`
- Blender：`C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`（5.2.1 LTS），一律 `--background --factory-startup --python <script.py>`，不开 GUI
- 后台命令（工作目录 `C:\Users\Administrator\k2_scn01\v3e_r9_build`）：
  1. `blender.exe --background --factory-startup --python scripts\build_r9.py -- --mode modules --src <modules_r8src.blend> --out K2_SCN01_modules_v3e_r9.blend` → 日志 `logs/build_modules_r9.log`
  2. `blender.exe --background --factory-startup --python scripts\build_r9.py -- --mode assembled --src <assembled_r8src.blend> --modules K2_SCN01_modules_v3e_r9.blend --out K2_SCN01_assembled_v3e_r9.blend --report r9_geometry_report.json` → 日志 `logs/build_assembled_r9.log`
  3. `blender.exe --background --factory-startup --python scripts\render_r9.py -- --blend K2_SCN01_assembled_v3e_r9.blend --outdir .` → 日志 `logs/render_r9.log`
  4. `python scripts\make_cmp_r9.py` → `CMP_r8_vs_r9.png`（3200×1380）

## v3e_build 三基线（本轮只读核对，未改）
| 文件 | SHA256 | match |
|---|---|---|
| `K2_SCN01_assembled_v3e.blend` | `448c369dd9610d8950f968db2c6c6d7a745bc1b7ae3cc7d2d352edebb7022c0b` | True |
| `K2_SCN01_modules_v3e.blend` | `a5101cad55a0b3f8e3fdf672c7d80d56f3c462bb4e97f58d20d4eb340df7175d` | True |
| `K2_SCN01_street_grey_panorama_v3e.png` | `89947fb4d95fc3915fdf6dcfbe79899dd2925c967bf1ed8d8f6ecd70ea6d9523` | True |

## 新增清单与实例数
来源：`r9_geometry_report.json`（`failures=0`，`slab_hits=[]`）

| 类别 | 实例数 | 名称前缀 / 模块 |
|---|---:|---|
| 民房（橙瓦白盒） | 2 | `R9_HOUSE_ORANGE_ROOF_INST_*` / `HOUSE_ORANGE_ROOF` |
| 咖啡馆伞 | 2 | `R9_CAFE_UMBRELLA_INST_*` |
| 咖啡馆桌 | 1 | `R9_CAFE_TABLE_INST_*` |
| 公园围栏段 | 18 | `R9_PARK_FENCE_N/S_*` + `R9_PARK_FENCE_SIDE_*` |
| 公园树篱 | 4 | `R9_PARK_HEDGE_*` |
| 喷泉 / 长椅 / 树 | 1 / 1 / 2 | `R9_PARK_FOUNTAIN/BENCH/TREE_INST_*` |
| 车辆 | 5 | `R9_VEHICLE_INST_*`（复用 CAR_SEDAN / CAR_VAN_ABANDON） |
| 路灯 | 8 | `R9_LAMP_STREET_INST_*` |
| 人物尺度占位 | 7 | `R9_PERSON_SCALE_INST_*` |
| **新物件合计** | **51** | report `new_objects` 长度 |

modules 新建：`HOUSE_ORANGE_ROOF`、`CAFE_UMBRELLA`、`CAFE_TABLE`、`PARK_HEDGE`、`PARK_IRON_FENCE`、`PARK_BENCH`、`PARK_FOUNTAIN`、`PARK_TREE`、`PERSON_SCALE`

## 硬门自审
| 硬门 | 结果 | 证据 |
|---|---|---|
| 民房在墙外 | PASS | 全景肉眼：两栋橙瓦民房贴北/东外轮廓外侧；`HOUSE_000` y≈31.44–36.48、`HOUSE_001` y≈30.94–35.98，相对 `SITE_PERIMETER_WALL` ymax=35.75 外探 |
| 不挡⑩⑪⑫ | PASS | 新件落在北院/东空地/路缘，未压进出点圆点与转弯口；几何脚本未改路线对象 |
| 不压车道 | PASS | 车辆偏路缘/院外；道路对象 `ROAD_SOUTH/BEND_E/NORTH/LINK_W/WEST/MID_S` 仍在 |
| 不进四栋室内 | PASS | `no_slab_overlap=true`，`slab_hits=[]`；`r8_interior_present=true`（四栋 `INDOOR_FLOOR_SLAB_*`） |
| 外轮廓不外扩 | PASS | `perimeter_unchanged=true`，包围盒仍 `(-5.05,40.239,-3.45,35.75)` |
| 相机 55°/-20° ortho56 1600×1290 | PASS | report：`ORTHO`、`ortho=56.0`、`resolution=[1600,1290]`；沿用冻结 CAM_V3E（俯角/方位相对 target (17,15,0.5) 为规划口径）；`checks.camera=true` |
| failures | **0** | `r9_geometry_report.json` |

## 渲染产物
- 全景 `K2_SCN01_street_grey_panorama_v3e_r9.png`：**1600×1290**
- 近景 police / warehouse / clinic `*_v3e_r9.png`
- 对照 `CMP_r8_vs_r9.png`：3200×1380（左 r8 / 右 r9）

## 偏差
1. Codex attempt1 已完成 modules/assembled/render 与 geometry report；attempt2–5 因 **capacity** 无法写 STATUS；收尾不调 Codex、不重跑 Blender 建模。
2. 原 `CMP_r8_vs_r9.png`（786605 B）PNG 截断（无 IEND），已用现成 `scripts/make_cmp_r9.py` 重做；**未改 blend**。
3. `build_modules` 有 `Material.use_nodes` DeprecationWarning（Blender 6.0 预期移除），非失败。
4. 人物为尺度占位柱，非完整角色 mesh；车辆为库内轿车/厢式模块实例缩放。
5. 北院余量偏紧：民房略跨外墙外探、公园压缩在 `YARD_NORTH`，符合 PLAN「余量不足则缩小占地、不挪冻结项」。

## 本轮交付 SHA256
见同目录 `SHA256SUMS`（不含其自身）。收尾同步目标：`/workspace/tasks/K2_SCN01/v3e_r9_build/`（逐文件 CopyToBox，禁止 zip）。