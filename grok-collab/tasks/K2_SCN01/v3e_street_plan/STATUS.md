# K2_SCN01 v3e STATUS

## 版本
**v3e r1**（出图修订；方案不动）
- 覆盖：LAYOUT_street_v3e.png、FLOW_v3e.png
- 上一版保留：LAYOUT → `_r2pre`；FLOW → `_r0b`
- 模块表未改

## 本轮出图修改
1. **配色**：高危玩家线保持橙色实线；A 怪改为青绿 `#2EE6C8` 虚线；B黄/C粉/D紫虚线；蓝安全实线不变。图例与文字颜色同步。
2. **切边/边距**：上下左右内容边距 ≥40px（标题文字顶 ≥40；已定框底 ≥40）。地图横向仍撑满 1080。
3. **线型**：来怪 A/B/C/D = 粗虚线+箭头；玩家蓝/橙 = 实线。图例用短线样例区分虚/实（非色块）。

## 交付 SHA256
| 文件 | SHA256 |
|------|--------|
| LAYOUT_street_v3e.png | 97026150efcb553791410756aded63c067794d42e6cbcfbabedae158807051a2 |
| FLOW_v3e.png | 0f2b587c54e10b27cb34059b43cf54331054a32c9683e1e85121a373eaa466b3 |
| MODULES_street_v3e.md | ffa820d74b63bb4f43bd0be9bd803a63a15955c2fab701594ac1c893ef8cf4a8 |
| MODULES_street_v3e.csv | 56e76c7f9abdc17ef9cd34892e3fa9a47fd6d0b9dcca7934162dafb2c90a23e9 |
| _draw_v3e.py | 7f9c2fe015d249ebb8ae012a5550e46dd35986a3acb08332960d6a1bad740e03 |

保留：LAYOUT_street_v3e_r2pre.png = 779e54f6bae9be01…
FLOW_v3e_r0b.png = 1fca0115fbf1eec9…

## 画布与占比（脚本实测）
- LAYOUT：**1080 × 1792**
- 地图区（不含图例/标题）：**935px**
- **地图高度占比 = 935/1792 = 52.18%**（目标尽量 ≥50%，已达标）
- FLOW：**1080 × 1268**；底边距实测 41px
- failures：**0**（无叠字、无切边）
