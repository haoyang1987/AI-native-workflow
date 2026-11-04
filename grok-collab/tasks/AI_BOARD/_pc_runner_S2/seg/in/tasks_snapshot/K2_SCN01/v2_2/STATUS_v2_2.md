# K2_SCN01 v2.2 状态

结论：**完成交付**（家具疏排留空地 / 方位 -20° / 地面深于墙）。模块数 43/43；failures=0。未改 TASK.md。

## 机位
- location：`(42.5877, -6.6808, 57.5759)`
- target：`[5.0, 7.0, 0.45]`
- type：`ORTHO`；ortho_scale=`25.49583333333333` m
- 俯角：`55.0°`；方位：`-20.0°`
- 建筑宽度占比实测：约 **62.5%**（目标 60–65%）
- 相机是否二次微调：`True`

## 灰阶
- 墙 G1=`0.78`，内墙 G2=`0.66`
- 地板 G3=`0.38`（前厅），G4=`0.3`（后厅）——比墙深一档
- 墙高 1.2m / 厚 0.5m；家具相对 v2 约 ×`1.15`；门窗保持 v2.1 矮切尺度

## 家具清单与数量（沿墙，对照 ref1）
- BOX_STACK: 1
- CABINET_FILE: 2
- CHAIR_OFFICE: 7
- DESK_EXEC: 1
- DESK_WORK: 4
- MONITOR_DESK: 6
- PLANT_POT_M: 1
- PLANT_POT_S: 2
- PROP_CLUTTER: 2
- RECEPTION: 1
- RUG_RECT: 1
- SAFE_OPEN: 1
- SHELF_TALL: 2
- SOFA_3S: 1
- TABLE_COFFEE: 1
- WATER_COOLER: 1

## 空地占比实测（交战清空区 free / 房间面积）
- R1: open_ratio=0.3357 (free 20.279 / room 60.4 m²; clear_rect [3.3, 1.95, 7.95, 6.55])
- R1a: open_ratio=0.3959 (free 3.801 / room 9.6 m²; clear_rect [0.7, 4.05, 2.7, 6.05])
- R2: open_ratio=0.3294 (free 23.059 / room 70 m²; clear_rect [1.4, 8.1, 7.3, 12.45])

## SHA
- modules：`33e78f71047f2a0149de8cab5d656fd6aa09aa63374114c5bd80c5d2d12e1acd`
- assembled：`d2458ca9503aa75d226e540ba4fe23776fc6e7a095c127e19b5ff746d142d0b7`
- panorama：`b336e3d575d7fe472fc3fb489967847efb8b49442d18496a41396d9eabd76491`
- CMP：`bf50202b04ef4697a766647a1d1ed9a41d03d0d7d31b1368f83a6d9ecf868c66`

## 与 ref1 仍有差距
- 灰阶无贴图/灯牌发光/血迹脚印/角色兵团。
- 家具为几何占位，缺书本/软垫等细节。
- 隔间红光氛围无法用灰模表达。

## failures
- 0
