# K2_SCN01 v3e STATUS

## 版本
v3e r2（相对 r1 / d0eb9330… 按内容包围盒重裁）

## 交付文件
| 文件 | SHA256 |
|------|--------|
| LAYOUT_street_v3e.png | 779e54f6bae9be01605ed142e89d76a831c50f3dd794542661784a3738ad9fa7 |
| FLOW_v3e.png | 1fca0115fbf1eec9a9c0de97e16bd31a5591bfc183ba5e558030c036e6d826ca |
| MODULES_street_v3e.md | ffa820d74b63bb4f43bd0be9bd803a63a15955c2fab701594ac1c893ef8cf4a8 |
| MODULES_street_v3e.csv | 56e76c7f9abdc17ef9cd34892e3fa9a47fd6d0b9dcca7934162dafb2c90a23e9 |
| _draw_v3e.py | 9d43ba3890ce8de9bfd1204ce9c2eaa1bbdf31fe30b75e14d5e1273c67391465 |
| SHA256SUMS | （本目录） |

旧版保留：LAYOUT_street_v3e_r0.png、LAYOUT_street_v3e_r1.png（r1 SHA=d0eb9330e447640f…）

## 画布与占比（脚本实测）
- LAYOUT 画布：**1080 × 1695**（≤2400）
- 标题带：42px
- 地图区（不含图例）：**937px**
- 图例+已定框：716px（紧贴地图下方，无大片黑带）
- **地图区高度占比 = 937/1695 = 55.28%**（目标 ≥55%，已达标）
- 黑带检测：>20px 连续纯黑行 = 0（标题与地图间仅约 14px 边距，符合「约 20px」）
- 地图横向撑满 1080；内容包围盒裁切 pad≈20px

## 自检
- 编号互距：无 <26px 重叠
- 图例文字重叠：0
- 切边：已定框完整可见
- failures：**0**

## 本轮改动相对 r1
1. 先画地图 → 按非黑像素包围盒裁切（pad 20）→ 再纵向拼接标题+地图+图例，消除上下大片黑底
2. 图例改为 3 列、字号 30px，压缩高度使总高 1695、地图占比 ≥55%
3. FLOW_v3e.png 保持 1080×1600、字号 ≥36px（本轮未改内容）
