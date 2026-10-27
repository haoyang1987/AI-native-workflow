# K2_SCN01 v3e r8 STATUS

## 结论
failures=0（自审过：四处内景已疏；室内车道虚线已清；街道未动；未外扩栋体外轮廓）

## 基线
- 从 `_r7/` 恢复 assembled（SHA 86e94f57…）后只改内景家具与室内虚线
- modules 未改（仍 a5101cad…）

## 四处内景改动
| 栋 | 删家具/loot | 重摆件数 | 通道策略 | 外扩 |
|---|---|---|---|---|
| 警局 | 36 | ~20 | 办公桌 2 张间距≈2.2m；走廊 x≈8–11 清空；北侧单排柜架 | 否 |
| 仓库 | 32 | ~15 | 货架南北两排 y≈9.5/15.2（中间走道≈4.5m+）；箱垛只留两端 | 否 |
| 诊所 | 17 | ~10 | 候诊单沙发+茶几；诊室单桌；不贴墙塞满 | 否 |
| 主屋 | 31 | ~18 | R1 东墙两桌间距≈2.8m；R2 单沙发+单架；中央留空 | 否 |

设计通道：一人宽≈0.9–1.0m 起；仓库主走道目标两人≈1.6–1.8m+（本版货架间距更大）。

## 室内不明线条
- 按网格质心判断：删除落入建筑内的 LANE_DASH 共 **4** 条
  - 主屋 (12.5,9.5)、(14.5,13.0)
  - 仓库 (28.0,16.2)、(31.0,16.5)
- 室外虚线保留 21 条（院子停车位/车行道/斑马线）
- 室内保留：墙、门洞、家具块、1m 地砖分区缝（地面分区，非车道线）

## 近景相机
- police target=[9.199,23.393,0.6] loc=[59.9424, 4.9239, 77.72]
- warehouse target=[30.438,12.204,0.6] loc=[81.1814, -6.2651, 77.72]
- clinic target=[4.806,7.071,0.6] loc=[55.5494, -11.3981, 77.72]
- 全景：target=[17,15,0.5] ortho=56 55°/-20° 1600×1290（同 r7）

## 交付 SHA（完整）
| K2_SCN01_modules_v3e.blend | a5101cad55a0b3f8e3fdf672c7d80d56f3c462bb4e97f58d20d4eb340df7175d |
| K2_SCN01_assembled_v3e.blend | 54c441f0ba373ae114b9ca6113d62a1505d8c83c6bf0eda87ca84c6d0046b383 |
| K2_SCN01_street_grey_panorama_v3e.png | 87255498d529ff0b465417a3ade17bda12431f93438f51dfd264daaf1786d3c0 |
| CMP_layout_vs_panorama_v3e.png | a1575133a6e6f159d633a9a18a1433a44068fdabb15b112212061b9dcb37762f |
| K2_SCN01_closeup_police_v3e.png | aa43925c22cc5ff187dd36cdb3162ef39210da7b2718c95ae12254b0d9ec223b |
| K2_SCN01_closeup_warehouse_v3e.png | e3200380c1f716add7cd50997cf1bfb2a23b89f03a451217957162d97dbf9d08 |
| K2_SCN01_closeup_clinic_v3e.png | 6cac1e955377f8a71486945319fd3c2ebdc47fe6bd60bdb1c6b5c9f9aaacb837 |
| module_checklist_v3e.json | 1e0b0c59281aa0f9789ff8b90108871ecd14eeb2599e48f17204f0890a09598e |
| layout_metrics_v3e.json | dc817f2384837643c685a8f7db0dc28ccb67abd686ce25d0682846047af0cf04 |

## 自审
- Read 对照 r7/r8 近景差分：警局/仓库/诊所家具明显减密，走位空隙加大
- 全景相对 r7 变化≈6% 像素（内景疏密）；南墙外梯形仍清（亮灰≈0.6%）；西侧地面与 r7 基本一致（无黑洞）
- Explicit：室内地板无车道虚线（已删 4 条误入室内的 LANE_DASH）；室外虚线仍在
- CMP：未外扩，标注「no footprint expand」
- 已知偏差：① 1m 地砖接缝在俯视下仍可见细网格（属地面分区，未当虚线删）；② 隔墙/门洞边缘在近景里有时像细线；③ 仓库近景构图仍略偏下（同 r7 target，未改机位）；④ 主屋非近景专项，仅全景可见疏密

## 路径
- PC: `C:\\Users\\Administrator\\k2_scn01\\v3e_build\\`
- Box: `/workspace/tasks/K2_SCN01/v3e_build/`
- 备份: `_r7/`；坏档 `_r5_bad/` `_r6_bad/` 未使用
