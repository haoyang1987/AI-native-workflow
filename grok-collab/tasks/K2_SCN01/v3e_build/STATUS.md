# K2_SCN01 v3e r3 STATUS

## 结论
failures=0；三项针对性修复已做。

## Codex
- 2026-10-27 18:29 Asia/Shanghai r3 try=1 capacity → FALLBACK_DIRECT（记入 logs/attempts_r3.log）
- 后续在 BJQJPC-0853 本地 Blender 5.2.1 跑 assemble+finalize

## 交付 SHA
| 文件 | SHA256 |
|------|--------|
| K2_SCN01_modules_v3e.blend | a5101cad55a0b3f8e3fdf672c7d80d56f3c462bb4e97f58d20d4eb340df7175d |
| K2_SCN01_assembled_v3e.blend | 0597bbb2aa14e413df4cc97ebf21f0faf39ba6ac419172a444b62c4ef8303d7a |
| K2_SCN01_street_grey_panorama_v3e.png | 8043c237646550d2b4b9579806c25d25191c630fff355c5aaffd5c2bd9cbffe9 |
| CMP_layout_vs_panorama_v3e.png | 1dbd146caf521272ba56dd9ed6ce464ae7ce10c67bb3ea33e4044cfdaaf08367 |
| module_checklist_v3e.json | 1e0b0c59281aa0f9789ff8b90108871ecd14eeb2599e48f17204f0890a09598e |
| layout_metrics_v3e.json | 19271076151b32f9b9c8b6e01e5c320907efe2dfb0fb0458471534dc61197da8 |

## 镜头（未改）
- 俯角 55° / 方位 -20°
- target=[17.2, 14.2, 0.5] ortho_scale=84.0 H_DIST=54.0

## r3 改动
1. 车行道/场地垫层/院子改为连续 polygon mesh（bevel），取消 2m tile 拼路；外缘一圈 SITE_PERIMETER_WALL
2. 删除 ROAD_LANE/PARKING/CURB_STEP/CROSSWALK 模块实例；短 LANE_DASH 仅在车行道/院内；修掉 curb 折线误闭合造成的穿场对角线
3. CMP 编号改为阿拉伯数字「10/11/12/4/5/6/7」（避圈号缺字）

## 像素自审
- 边距 L411 R383 T72 B99 均≥40；outer void 无亮细线（bright-in-void=0）
- 轮廓 jumps>8：L3/R3（较 r2 的 tile 锯齿大幅下降）
- 全灰 rgb_diff≤1；CMP 标签「11 西撤离」「12 东撤离」正常

## 备份
- r2 → v3e_build/_r2/

## 偏差 / 剩余
- 左右边距仍偏大（ortho=84 保竖向不切边）
- 折线路段仍是折线多边形（非 NURBS 真曲线）；远看已无 2m 台阶感，近看折点仍在
- 路缘为沿中心线的薄墙带，个别弯折处可能略厚/重叠
