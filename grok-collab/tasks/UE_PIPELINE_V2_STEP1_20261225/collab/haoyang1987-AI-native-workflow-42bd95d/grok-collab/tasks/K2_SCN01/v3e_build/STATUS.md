# K2_SCN01 v3e r8 STATUS

## 结论
本轮已由 Codex 直接执行 Blender 后台改模并完成全景与三张近景渲染。四栋室内已疏开，室内地板改为连续纯色 slab，室内车道虚线与道路/路缘误入面片已清理；街道与 SITE_PERIMETER_WALL 外轮廓未外扩。

## 会话与执行
- Codex session_id: `01a17e12-07a8-70f0-a563-7cff8daa7892`；执行者：`Codex /root`。
- 时间：`2026-10-28 00:06:27 Asia/Shanghai`（`2026-10-27 16:06:27 UTC`）。
- Blender：`C:\Program Files\Blender Foundation\Blender 5.2\blender.exe --background --factory-startup --python <script.py>`。
- 最终 Blender 日志：`logs/patch_r8_floor_slab.log`、`logs/patch_r8_indoor_line_cleanup.log`；两次执行均保存 blend 并输出渲染文件。

## 改模摘要
- 家具清理/重放：警局 36 个、仓库 32 个、诊所 17 个、主屋 31 个；稀疏重放 63 个家具/物件。
- 通道：警局桌距约 2.2m；仓库货架行距约 5.7m，中间宽通道；诊所候诊单沙发、中心空；主屋桌距约 2.8m，R1/R2 中部打开。
- 地板：删除室内 1m 网格 tile 警局 130、仓库 124、诊所 64、主屋 149；新建四个连续 slab，z=0.022–0.102。
- 线条：室内 `LANE_DASH_*` 0 个残留（本轮记录删除 4 个）；室外保留 21 个。另从 `ROAD_*`/`CURB_*` 删除误入四栋室内的 103 个面片，残留室内线面 0。
- 外扩：`False`。相对当前 r7 记录的 SITE_PERIMETER_WALL 包围盒 delta 为 `[0,0,0,0,0,0]`。

## 相机与自审
- 全景 target `[17,15,0.5]`、ortho `56`、`1600×1290`；三近景 ortho `25.5`，target 保持警局/仓库/诊所给定值，`1080×1080`。
- 验证：室内 tile 残留 `0`；室内道路/路缘线面残留 `0`；四个 slab 均存在；墙体审计最大 z `1.2`；南侧外轮廓未重新出现大灰片。
- 最终失败项：`[]`。
- 偏差：工作区没有实际 `_r7` 子目录，无法做 r7 blend 文件级 diff；已保留 `K2_SCN01_assembled_v3e_pre_floor_patch.blend` 作为本轮改模前恢复备份，并用外轮廓几何审计证明未外扩。

## SHA256（最终交付物与证据）
- `K2_SCN01_street_grey_panorama_v3e.png`: `89947fb4d95fc3915fdf6dcfbe79899dd2925c967bf1ed8d8f6ecd70ea6d9523`
- `CMP_layout_vs_panorama_v3e.png`: `690cf4fc9b565236f0260acf2b421b24a627aa897daf98641f48a60aebda399c`
- `K2_SCN01_closeup_police_v3e.png`: `b94677ee07a720434f36d88e6e4359c602c6ba6ec5dc136af43c5836919a9baa`
- `K2_SCN01_closeup_warehouse_v3e.png`: `e3246d3558badcf1585eb0a409a4b7d2763e4f7ff9dc4cee3ab0c9dd867a139f`
- `K2_SCN01_closeup_clinic_v3e.png`: `039a688df43c8fe14c0786fd79bf6891ead574dc2a698703c2c74d0fc0afd71d`
- `K2_SCN01_assembled_v3e.blend`: `448c369dd9610d8950f968db2c6c6d7a745bc1b7ae3cc7d2d352edebb7022c0b`
- `K2_SCN01_modules_v3e.blend`: `a5101cad55a0b3f8e3fdf672c7d80d56f3c462bb4e97f58d20d4eb340df7175d`
- `r8_interior_report.json`: `c288c80d87f2cdeb88cb086e286c0ccb02d1b652e464374b162adaa04265efec`
- `r8_floor_patch_report.json`: `cfe655f42b1fd1e6bb36d2c023a34e5cbfb9c1078c23846ca9eab7bdca6b7ac9`
- `r8_indoor_line_cleanup_report.json`: `f988a60cec9d630fe2e8b5f72bb36e1c84eef4aa530ff4e1107964583b964acb`
- `r8_verification.json`: `68101cbd3b7b4e4d6456b20b3dee290eed2456e3cee0cef4aeaa39e2c767c22a`
- `scripts/patch_r8_floor_slab.py`: `346cc021fa2ddf19611cfee15d1706fe953c29082d4d9b65e1e4f00e8aaf0a1d`
- `scripts/patch_r8_indoor_line_cleanup.py`: `54a2f7d46c21c9570ded8e73c8658ee5c95ff185a01f96d8d7d966587ba4a23d`
- `scripts/make_cmp_r8.py`: `c527e2178fb5d0e50437a517921add0f2871099090c1e1b98ebe7fac36b241b6`
- `scripts/verify_r8.py`: `19a7a3b47687db95aa694802edcd5c83169ca172436def7d2893a79b0410e091`
- `K2_SCN01_assembled_v3e_pre_floor_patch.blend`: `54c441f0ba373ae114b9ca6113d62a1505d8c83c6bf0eda87ca84c6d0046b383`
- `SHA256SUMS`：包含上述文件及本两个 STATUS 文件的最终哈希；不把自身列入以避免自引用。
