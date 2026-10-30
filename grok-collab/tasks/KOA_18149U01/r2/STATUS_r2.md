# KOA_18149U01 双轨灰模 r2 最终对账

- 对账 Session ID：`01a18ad3-e225-7761-9463-78d9b6f2aa44`
- TRY1：`01a18ac9-0677-7801-a709-6d7bf34c30dc`，满载失败。
- TRY3：`01a18af7-7afc-7573-a5a7-02d2805fc09f`，误开并行后已终止；本次只清理其 `qa/audit_eval_test/` 与 `scripts/__pycache__/`。
- 本次不改 `scene/*.blend`、`track1/*.mp4`、`track2/*.mp4`、`qa/path_overlay_*.png`、`qa/CMP_*.png`，不重渲。

## r1 统计

- 全部：hit_frames=846，total_hits=3580，tight_rows=3752，floor_penetrations=1131。
- track1：hit_frames=186，total_hits=358，tight_frames=364，floor_penetrations=1131。
- track2：hit_frames=660，total_hits=3222，tight_frames=3388，floor_penetrations=0。

## r2 逐帧审计

- 审计脚本：`r2/scripts/collision_audit.py`；Blender 5.2 `--background --factory-startup`，evaluated depsgraph，BVHTree，0.10m 胶囊采样。包围盒仅用于 BVH 查询裁剪，`min_clearance_m` 来自真实 `BVHTree.find_nearest`。
- 结果：四段共 1320 帧，`total_hits=0`、`tight_frames=0`、`floor_penetrations=0`。

| 轨道/段 | 帧数 | 最小余量 m | actor | obstacle | frame | hits | tight | floor |
|---|---:|---:|---|---|---:|---:|---:|---:|
| track1/A | 300 | 0.316228 | `A_ENEMY_2` | `A_CHEST` | 1 | 0 | 0 | 0 |
| track1/B | 360 | 0.474506 | `B_HERO` | `B_CAGE` | 68 | 0 | 0 | 0 |
| track2/A | 300 | 0.608790 | `KOA_HERO` | `KOA_CHAIN_DOOR` | 300 | 0 | 0 | 0 |
| track2/B | 360 | 0.675000 | `KOA_HERO` | `KOA_SPLICE_DOOR` | 1 | 0 | 0 | 0 |

证据文件：`r2/qa/r2_collision_check_track1.csv`、`r2/qa/r2_collision_check_track2.csv`、`r2/qa/r2_collision_summary.json`。

## 地面与角色状态

- `ground_classification.json` 列出 15 个 track2 道路/场地/slab 对象；判定规则为世界包围盒 top z ≤ 0.05m 且厚度 ≤ 0.20m。
- 角色根 z 不低于地面顶面；floor 穿插为 0。
- 敌人清除采用原地 `hide_render=true` 与 `hide_viewport=true` 关键帧；未沉到 z=-2。
- r1 `A_FIRE` 的 hide 动画已在 r2 复制场景清除并永久隐藏。

## Base SHA

| 文件 | 开始 SHA256 | 结束 SHA256 | bytes |
|---|---|---|---:|
| `base/K2_SCN01_assembled_v3e_r9.blend` | `DD325ECD673F4404AC8D58695F8DEBDCDC03703E4FC4253FE68CECA817DFD13B` | `DD325ECD673F4404AC8D58695F8DEBDCDC03703E4FC4253FE68CECA817DFD13B` | 685956 |
| `base/K2_SCN01_modules_v3e_r9.blend` | `17E241179EF0CD9B2159E9E69E403F71504FA2DCD8AA0C8245082CE009A5D399` | `17E241179EF0CD9B2159E9E69E403F71504FA2DCD8AA0C8245082CE009A5D399` | 545738 |

## 不变产物核对

| 文件 | 当前 SHA256 | bytes |
|---|---|---:|
| `r2/track1/greybox_spliced.mp4` | `F64E90290B5E688835513589819A789633E3C3687D7A75710AAFFC6CBAB0618A` | 2857061 |
| `r2/track2/greybox_spliced.mp4` | `F06A4C7676C66D1AC83429B3C6C65FB7298B8F00304E8516CA49CA6EFBA2C87C` | 4769596 |
| `r2/qa/CMP_r1_vs_r2_track1.png` | `765FC569E64DB453AE553CC4406ABA669B2C613A703431B40324931CD08235FE` | 457498 |
| `r2/qa/CMP_r1_vs_r2_track2.png` | `590EF27CE17A19AF599A82B416AC51E69399FFB9FA30F162EB017ACC5F536634` | 797619 |
| `r2/qa/path_overlay_track1_A.png` | `A6E9CB291BCA0D73556EDB4E495F9FA324C186E97063512F0C495E5BF9A8451A` | 22069 |
| `r2/qa/path_overlay_track1_B.png` | `C01EAB606C2241F133DA973DDBB796B3FE93C23561E94E139B56602C555D8EC3` | 19525 |
| `r2/qa/path_overlay_track2_A.png` | `8B013245F5BAC83701592A7C138E32DA512195EF4B75A965B36E7B5BD80A0924` | 18213 |
| `r2/qa/path_overlay_track2_B.png` | `16E0675D97AC87CEBF5F4BCA3A1B14C0DF62CF5BBBFDB9F3170AA85F26035695` | 18096 |

其中两条 spliced 与上轮清单一致：track1 `F64E9029…`，track2 `F06A4C76…`。CMP 两张保持不变。四张 path_overlay 本次按地面浅色、审计障碍橙色 no-go 规则重画，当前 SHA 已列入 `SHA256SUMS.txt`。

## 偏差

- 轨①复制场景为扩大可通行门洞，分段调整 `A_WALL_S1`/`A_WALL_W`，并移除入口冲突的 `A_FENCE_5`。
- 轨②不回写 base；复制场景只调整道路/场地/slab presentation surface 的 z，使其符合严格 ground rule。
- 轨②路线按已审计的南侧道路/建筑前场开放通道行走，保留拼接门和 Boss 阈值代理物；没有宣称穿过 r9 母版中未验证的室内实体门洞。
- 未执行 Seedance、上传或发布。

完整 SHA256 与 bytes 清单见 `r2/SHA256SUMS.txt`；STATUS 文件本身不嵌入自身 SHA。


## 俯视图核查

本次以 Blender 5.2 `--background --factory-startup` 只读打开 `r2/scene/r2_track2_A.blend` 与 `r2/scene/r2_track2_B.blend`，对 `r2/qa/paths.json` 中 hero/enemy 关键帧路径做 evaluated mesh 的逐三角面 XY 投影相交检查，采样步长不超过 0.025m；结果写入 `r2/qa/overlay_crossing_check.json`。

- track2 A、B 实际被路径穿越的绘制 mesh 只有 `SITE_SIDEWALK`、`ROAD_SOUTH`、`ROAD_MOUTH`。三者均为 `ground_classification=true`（world bbox 顶面分别为 0.01m、0.04m、0.04m，厚度均不超过 0.20m），不在 collision_audit 障碍列表，且与胶囊 z 区间 0.10–1.90m 不重叠。
- `CURB_SOUTH_L`、`SITE_PERIMETER_WALL` 仅有包围盒覆盖，实际投影三角面未与路径相交；这不是 collision_audit 漏检。A/B 的 `solid_obstacle_crossings` 均为 0，结论为 `ground_only_crossings=true`。
- `r2/scripts/plan_paths.py` 的 `draw_overlay` 已改为：地面区只用浅色底图；橙色 inflated no-go 只绘制审计障碍；未对应 evaluated 场景障碍的旧规划代理框不再画成 no-go。四张 `path_overlay_*.png` 已按同一规则重画。
- 本次只读打开场景并重画俯视图；`r2/scene/*.blend`、`r2/track1/*.mp4`、`r2/track2/*.mp4`、`r2/qa/CMP_*.png` 均未写入，重画前后 SHA 核对一致。
- `min_clearance_m=0.0` 说明：此前（12:31 TRY3 会话 01a18af7 改写的版本）track2 A/B 显示的 0.0 既不是哨兵值，也不是真贴墙——那版审计把 AABB 包围盒距离下界当作 min_clearance 输出；胶囊位于 `SITE_PERIMETER_WALL`/`CURB_SOUTH_L`/道路等大物体包围盒内部时下界恒为 0。12:4x 对账已修正 `collision_audit.py`：包围盒只做 BVH 裁剪，报告值取 `BVHTree.find_nearest` 真实距离。现行 CSV 两轨各 660 行、0.0 行数=0，最小余量 track1 0.316228m（A_ENEMY_2→A_CHEST）、track2 0.608790m（KOA_HERO→KOA_CHAIN_DOOR）。哨兵值 999.0 仅表示该帧无障碍进入 BVH 裁剪范围，现行 CSV 中不出现。
