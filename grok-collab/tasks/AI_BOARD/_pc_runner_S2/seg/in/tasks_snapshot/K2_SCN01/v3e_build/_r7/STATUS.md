# K2_SCN01 v3e r7 STATUS

## 结论
failures=0（南墙外梯形=YARD_WH 顶/底/东侧面已按射线命中删除；西侧地面与 r4 一致；近景已按新 target 重渲）

## 做法
1. r6 → `_r6_bad/`；assembled 从 `_r4/` 恢复（SHA 288f2e0f…）
2. 全景相机射线（thumb×1.5625 → 1600×1290）：命中 **YARD_WH**（非 SITE_SIDEWALK）
3. 评估网格面索引与原始网格不一致（Bevel）；按命中世界坐标匹配原始面后删除
4. 近景 target 固定 police/warehouse/clinic；ortho 25.5；55°/-20°；全景保持 r4

## 命中（删前 pass1）
| thumb | full px | 对象 | eval面 | 世界坐标 |
|---|---|---|---|---|
| (630,745) | (984.4,1164.1) | YARD_WH | 53 | [39.86, 13.56, 0.18] |
| (600,735) | (937.5,1148.4) | YARD_WH | 53 | [38.67, 12.25, 0.18] |
| (680,740) | (1062.5,1156.3) | YARD_WH | 29 | [40.48, 16.25, 0.18] |
| (650,750) | (1015.6,1171.9) | miss | — | — |
| (610,740) | (953.1,1156.3) | YARD_WH | 53 | [39.18, 12.65, 0.18] |
| (670,735) | (1046.9,1148.4) | YARD_WH | 53 | [39.98, 15.85, 0.18] |
| 地面(350,640) | (546.9,1000) | SITE_SIDEWALK | 457 | [28.02, 1.58, 0.15] |

## 删除内容
- pass1: YARD_WH 原始面 **F0（顶 z=0.18）**、**F3（东侧）**
- pass2: 剩余底面（删后重编号为 F0，z=0.12）
- pass2 后再射：6 点全部 miss（空）；地面仍 SITE_SIDEWALK
- 残留：YARD_WH 仅剩 3 个竖直面（南/北/西薄边），不再形成梯形灰片

## 近景相机（实际 location）
- police: target=[9.199, 23.393, 0.6] ortho=25.5 location=[59.9424, 4.9239, 77.72]
- warehouse: target=[30.438, 12.204, 0.6] ortho=25.5 location=[81.1814, -6.2651, 77.72]
- clinic: target=[4.806, 7.071, 0.6] ortho=25.5 location=[55.5494, -11.3981, 77.72]

## 全景相机（保持 r4）
- target=[17,15,0.5] ortho=56 55°/-20° 1600×1290

## 交付 SHA（完整）
| K2_SCN01_modules_v3e.blend | a5101cad55a0b3f8e3fdf672c7d80d56f3c462bb4e97f58d20d4eb340df7175d |
| K2_SCN01_assembled_v3e.blend | 86e94f5749e8d181e6e145d39df3317896bc04c6a908a419bd4167a6c7b6c6de |
| K2_SCN01_street_grey_panorama_v3e.png | e9311131573ffa2cfe8441487d181f499142a646b819927250028ebbc724d4cd |
| CMP_layout_vs_panorama_v3e.png | f4987e7f3d410228ddb0835ebfcf394354341fd6b6b82f079c9180a3eb2ff4cd |
| K2_SCN01_closeup_police_v3e.png | 98c15821cd4e33de10915c6598ce9a38d19d9c03397c99cf187dd9609245925d |
| K2_SCN01_closeup_warehouse_v3e.png | 4454b003ab3c017a9a1574de75abdf363cff0a26921b535cb3e7cf5f52e17840 |
| K2_SCN01_closeup_clinic_v3e.png | 0c0c935d4b39ce97d7d80b7ec702fb3ad89e683fc007bce0c32c056fd2994c75 |
| module_checklist_v3e.json | 1e0b0c59281aa0f9789ff8b90108871ecd14eeb2599e48f17204f0890a09598e |
| layout_metrics_v3e.json | dc817f2384837643c685a8f7db0dc28ccb67abd686ce25d0682846047af0cf04 |

## 自审（Read + 像素）
- 南墙外梯形：r4 该区亮灰≈15.9% → r7 ≈0.6%（已消失）；差分图仅见原梯形轮廓
- 仓库西侧墙内地面：与 r4 像素均值完全一致，无 r6 黑洞
- 近景 SHA 均 ≠ r4；确已重渲；warehouse 内容质心约 (549,362)（相对 r4 (552,361) 略移）
- 未扩大删除范围；未动 SITE_SIDEWALK / 围墙 / 道具

## 路径
- PC: `C:\Users\Administrator\k2_scn01\v3e_build\`
- Box: `/workspace/tasks/K2_SCN01/v3e_build/`
- 坏档: `_r5_bad/` `_r6_bad/`；好档基线 `_r4/`
