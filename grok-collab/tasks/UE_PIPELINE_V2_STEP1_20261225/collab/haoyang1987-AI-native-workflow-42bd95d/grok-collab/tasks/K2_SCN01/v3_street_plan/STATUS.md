# K2_SCN01 v3 街道规划 STATUS（v3b）

结论：**手机可读布局图 LAYOUT_street_v3b 已出**；模块表已同步「新增已批」。未建模。failures=0。

## 交付
- `LAYOUT_street_v3b.png` 画布 **1080×1920** 竖版；场景约占上部 63%；编号圆点+右侧/下方图例
- 最小正文字号：**30px**（图例名 30 / 标题 44 / 编号 28）；Noto Sans CJK
- 540 宽预览已自检：编号与图例可读、无标签叠字；C 路粗箭头 出生→绕柜→W3→R1

## 已定（图内「已定」框）
1. 集装箱位置不动，怪绕柜再进窗
2. 3 个新增全批：CAR_WRECK / TRASH_BIN_S / ROAD_LANE_MARK
3. 机位俯角 55°、方位 -20°；只调 target 与 ortho 收街道
4. 鸟居、摊位、灯笼这次不做

## 模块统计
- 复用：16 行（含点缀）
- 新增已批：3

## failures
- 0

## v3c（叠字修复）
- `LAYOUT_street_v3c.png` 画布 1080×2100；图例改为单行「编号 中文 · 复用/新增」；行高 52px（≥字号30×1.4）；英文名仅留 MODULES 表。
- SHA `LAYOUT_street_v3c.png` = `3dd8e412e8e6cedba2ef73e0fc5cca477b84d93fda4bae5977b6c16a1ec1b04e`
- 原图 bbox 自检：图例条文互不重叠；failures=0
