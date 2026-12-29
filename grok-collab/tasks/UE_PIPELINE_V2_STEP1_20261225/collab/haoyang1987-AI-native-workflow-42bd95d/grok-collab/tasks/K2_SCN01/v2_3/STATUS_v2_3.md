# K2_SCN01 v2.3 状态

结论：**定版候选**（v2.2 比例冻结；下沿收齐 + R1/R2 空地约 40%）。模块数 43/43；failures=0。未改 TASK.md。

## 相对 v2.2 仅两处
1. 相机 target 南移（俯角 55° / 方位 -20° / ortho_scale 25.5 锁定），前墙与街面进画、下沿不切。
2. R1 拿掉 ['BOX_STACK', 'PROP_CLUTTER']；R2 拿掉 ['PLANT_POT_M', 'PROP_CLUTTER']，中央空地抬到约 40%。

## 机位
- location：`(42.5877, -8.6808, 57.5759)`
- target：`[5.0, 5.0, 0.45]`
- type：`ORTHO`；ortho_scale=`25.5` m（锁定）
- 俯角：`55.0°`；方位：`-20.0°`
- 建筑宽度占比实测：约 **62.5%**
- 下沿余量 bottom_margin：`0.1028`
- 是否二次平移 target：`False`

## 灰阶（同 v2.2）
- 墙 G1=`0.78`，内墙 G2=`0.66`
- 地板 G3=`0.38`，G4=`0.3`
- 墙高 1.2m / 厚 0.5m；家具 ×`1.15` vs v2

## 家具清单与数量
- CABINET_FILE: 2
- CHAIR_OFFICE: 7
- DESK_EXEC: 1
- DESK_WORK: 4
- MONITOR_DESK: 6
- PLANT_POT_S: 2
- RECEPTION: 1
- RUG_RECT: 1
- SAFE_OPEN: 1
- SHELF_TALL: 2
- SOFA_3S: 1
- TABLE_COFFEE: 1
- WATER_COOLER: 1

## 空地占比实测（交战清空区 free / 房间面积）
- R1: open_ratio=0.4011 (40.1%; free 24.227 / room 60.4 m²)
- R1a: open_ratio=0.4155 (41.5%; free 3.989 / room 9.6 m²)
- R2: open_ratio=0.414 (41.4%; free 28.981 / room 70 m²)

## SHA
- modules：`c5e4a1e0184a509ce07cced64217b02d4e121227adcac0c502584ae2d60208a4`
- assembled：`17a4ef1e3822669572f4dec4011f409c4cf1407707dc71650f440570c1774c28`
- panorama：`75ecdc5a0fbaf2e0f14b293eaa65b96f46ed432473322bbe2069c5f93f7880fb`
- CMP：`b151385d012d9238c1ca55bab0419cb03b9587a5721425c0ebb6730779bbf66b`

## failures
- 0
