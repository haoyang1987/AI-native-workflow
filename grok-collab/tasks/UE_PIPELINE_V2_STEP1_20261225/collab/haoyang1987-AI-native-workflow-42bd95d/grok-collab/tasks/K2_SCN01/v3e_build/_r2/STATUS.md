# K2_SCN01 v3e r2 STATUS

## 结论
脚本 failures=0；像素自审见下。

## Codex
- 2026-10-27 18:12 Asia/Shanghai：try=1 capacity → FALLBACK_DIRECT（此前连续 6 次满载，按规矩 PC Blender）
- 后续迭代均在 BJQJPC-0853 本地 Blender 5.2.1 跑 assemble+finalize

## 交付 SHA
| 文件 | SHA256 |
|------|--------|
| K2_SCN01_modules_v3e.blend | a5101cad55a0b3f8e3fdf672c7d80d56f3c462bb4e97f58d20d4eb340df7175d |
| K2_SCN01_assembled_v3e.blend | 16ce8e29e77c1624df62baa5b6349c28549b758d0f6cc7e48d879b57343bd50b |
| K2_SCN01_street_grey_panorama_v3e.png | f95891220d83d521765e41665138d603c326201449abd7a2523c268227bd1562 |
| CMP_layout_vs_panorama_v3e.png | a215a95a0e99fe8632164d0d2da8bd88690e500be4656bbffe72b96cb8272495 |
| module_checklist_v3e.json | 1e0b0c59281aa0f9789ff8b90108871ecd14eeb2599e48f17204f0890a09598e |
| layout_metrics_v3e.json | 48fce75e934deaad1ac187887053c913f8fe919410df4616eebb3603a4a611e8 |

## 镜头
- 俯角 55° / 方位 -20°（不变）
- target=[17.2, 14.2, 0.5] ortho_scale=84.0 H_DIST=54.0
- cam.location ≈ [67.94, -4.27, 77.62]

## 街道分层
- 车行道：独立 corridor 几何，沥青 MAT_G8≈0.16（比人行道更深）
- 人行道：场地垫层 G8b=0.38，抬高 0.15m + CURB_STEP 路缘
- 院子/停车：0.32 + PARKING_STALL_MARK
- 车道线：G8L=0.70
- 外缘 curb_ring 收住，无超大锯齿沥青底板

## CMP
- 标注 = Blender world_to_camera_view 投影
- 镜头 -20° 致相对布局北向旋转；CMP 含北向箭头 + 说明
- 画面：④右上、⑤下方、⑪上方、⑩左侧（与布局北向上对照一致）

## 像素自审（1920×1080）
- 边距 L=391 R=366 T=75 B=72（目标≥40）
- 切边：outer40 wall px = 0
- 沥青/人行道/院子灰阶带可分

## 备份
- r1 → v3e_build/_r1/

## 偏差 / 剩余
- 左右边距偏大（~360–390px）：竖向已贴齐 ≥40px，ortho=84 为保底不切边；横向上街区未能更满。
- 场地外缘仍有少量台阶状锯齿（tile 2m 量化），已用 curb_ring 收，但未做到完全平滑墙缘。
- 车行道为抬高 corridor 压在人行道垫层上（灰盒可读优先）；物理上应是路低于人行道，下轮可改布尔挖洞。
- 西巷/弯折街道可读（CMP+像素带），但与布局折线的贴合精度仍可再收。
