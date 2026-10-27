# K2_SCN01 v3e r1 街区灰模 STATUS

## 结论
failures=0 PASS（相对 _r0 修切边/布局/箱子/CMP；Codex 6 次满载后退回直跑）

## Codex 重试记录（UTC+8，模型 gpt-6.1-sol / effort=ultra / tier=fast，路径 Codex_26.1021.3705.0）
```
===== Codex retry session start =====
2026-10-27 17:09:14 UTC+8 SESSION_START model=gpt-6.1-sol effort=ultra tier=fast max_attempts=6
2026-10-27 17:09:14 UTC+8 attempt 1 START
2026-10-27 17:10:09 UTC+8 attempt 1 END rc=1 capacity=1
2026-10-27 17:10:09 UTC+8 WAIT_10MIN before attempt 2
2026-10-27 17:20:16 UTC+8 attempt 2 START
2026-10-27 17:20:59 UTC+8 attempt 2 END rc=1 capacity=1
2026-10-27 17:20:59 UTC+8 WAIT_10MIN before attempt 3
2026-10-27 17:31:05 UTC+8 attempt 3 START
2026-10-27 17:32:16 UTC+8 attempt 3 END rc=1 capacity=1
2026-10-27 17:32:16 UTC+8 WAIT_10MIN before attempt 4
2026-10-27 17:42:23 UTC+8 attempt 4 START
2026-10-27 17:42:45 UTC+8 attempt 4 END rc=1 capacity=1
2026-10-27 17:42:45 UTC+8 WAIT_10MIN before attempt 5
2026-10-27 17:52:52 UTC+8 attempt 5 START
2026-10-27 17:53:22 UTC+8 attempt 5 END rc=1 capacity=1
2026-10-27 17:53:22 UTC+8 WAIT_10MIN before attempt 6
2026-10-27 18:03:28 UTC+8 attempt 6 START
2026-10-27 18:04:10 UTC+8 attempt 6 END rc=1 capacity=1
2026-10-27 18:04:10 UTC+8 FALLBACK_DIRECT after 6 attempts
2026-10-27 18:04:16 UTC+8 SESSION_END
```
- ListMachines：BJQJPC-0853（d812de87…）connected=true；未改用其他机器。
- 中断后续跑：沿用原 `run_codex_v3e.cmd` 会话（PID 138704）至 attempt 6，未重复开新 Codex。
- 6 次均为 capacity=1 → `FALLBACK_DIRECT`：Blender 5.2.1 `--background --factory-startup` 跑预置脚本。

## 交付（box `/workspace/tasks/K2_SCN01/v3e_build/` ↔ PC `C:\Users\Administrator\k2_scn01\v3e_build\`）
| 文件 | SHA256 |
|------|--------|
| K2_SCN01_modules_v3e.blend | f9f9467f0c295058e92e142f07f4e709d1ca66fc0efa2d602b53944b14c5a20c |
| K2_SCN01_assembled_v3e.blend | 685cda2d2ae8ef34fa9122eb5810a363a05ba6ab3f956cfb8524d84f69c581b0 |
| K2_SCN01_street_grey_panorama_v3e.png | 39144c6472983a0aab48e89a6d70fcd4a72ecaca2903353abfbc0b17e1b07768 |
| CMP_layout_vs_panorama_v3e.png | 50bac14847ca312f2157962e2e3582a4df97d13c5527923cc81d69fc29213476 |
| module_checklist_v3e.json | ef90d4cd54ea1037c59f76cd2e6fcd141ae3463a966ef81f96122a0abed8f2c3 |
| layout_metrics_v3e.json | 9587e0585690638df91767b791cc52075d6c59279e6643d43dc035c8f0cd4d60 |

旧版：`_r0/`（PC 与 box 均保留）

## 参数
- 灰阶：墙 0.78/0.66，地 0.38/0.30；物资 L=圆筒浅灰0.42 / M=方盒0.16 / H=菱锥深灰0.08
- v2.3 主屋：(12,0) 冻结 + SIGN_ASH
- 镜头：55°/-20°；target=(18,16,0.5)；ortho_scale=82（相对 r0 的 52/68 扩画）
- 关键点：⑩南进场、⑪西巷撤离、⑫东废车撤离、④警局、⑤仓库、⑥诊所、⑦主屋（CMP 细线标注，场景内不建编号）
- 实例约 1329；loot L×3 M×7 H×3

## 自审（Read 全景+CMP + 像素）
- [x] 全灰阶无贴图（通道差≈3）
- [x] 整块街区入画：建筑/仓库/东侧车未切边（亮内容 thr>50 边距 L291 R390 T29 B68 px）
- [x] 不规则街道多边形 + 西死巷 + 南⑩ + 西⑪ + 东⑫；主屋可辨
- [x] L/M/H 形状+尺寸+灰阶可辨
- [x] CMP 标注关键点

## 偏差（如实）
- 街道为 LAYOUT 多边形砖块近似，非样条马路；墙段折线近似外轮廓
- 地面大平面在低亮度阈下铺满画幅；目视余量看建筑轮廓（上沿亮内容边距约 29px，偏紧）
- soft-poly 靠 Bevel；布局编号仅 CMP 标注
