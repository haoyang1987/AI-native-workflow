# K2_SCN01 v3e STATUS

结论：**布局图+动线图+模块表完成**（未建模、不上 PC）。非规整街道；搜打撤双路线；四栋内景各异。failures=0。

## SHA256
| 文件 | SHA256 |
|---|---|
| LAYOUT_street_v3e.png | `642a89787f077078b1bb7deb415c582a06e178f1d6933e63e09b5f30b4bbde4c` |
| FLOW_v3e.png | `e63991aeb4c044df43fa5064b5741751d0c55af754ce55958e089d5bcbe9f576` |
| MODULES_street_v3e.md | `ffa820d74b63bb4f43bd0be9bd803a63a15955c2fab701594ac1c893ef8cf4a8` |
| MODULES_street_v3e.csv | `56e76c7f9abdc17ef9cd34892e3fa9a47fd6d0b9dcca7934162dafb2c90a23e9` |

| STATUS.md | `be260fa1d1c0b46f6af51a78ae5de250da1c5ac0a326352498e196c228df2304` |

## 画布
- LAYOUT/FLOW：1080×2400；地图区占比约 **66%**；图例单行 ≥30px；bbox 无叠字

## 模块统计
- 复用 26 · 已批新增沿用 2 · 本版新增 9 · 冻结主屋 1

## 新增模块清单
FLOOR_YARD_2M · PARKING_STALL_MARK · BARRIER_BOLLARD · GUARD_BOOTH · GATE_YARD_3M · CAR_VAN_ABANDON · LOOT_CRATE_L/M/H

## 内景差异
警局多房走廊｜仓库货架+错位隔间｜诊所三小间｜v2.3主屋冻结双厅

## 路线
安全蓝：诊所→主屋→西巷⑪｜高危橙：警局→仓库→东⑫

## 来怪
A T0–4 E1｜B T4–8 院子门｜C T8–12 仓库｜D T10–15 北争撤

## 自报偏差
1. 警局外轮廓用多边形近似参考，非 1:1 描摹。
2. 仓库「错位门洞」在平面图以隔墙开口示意，建模时再抠洞。
3. ortho≈52 / target(16,14,0.5) 为建议值。
4. 参考图彩色 UI/角色未纳入灰模范围。

## failures
- 0
