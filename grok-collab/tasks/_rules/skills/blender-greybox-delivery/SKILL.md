---
name: blender-greybox-delivery
description: Blender 场景、视频灰模、复刻交接用。区分局部核验和完整 G5，核底座、无贴图灰阶、逐帧防穿插、动线和镜头。
metadata:
  owner: Jarvis
---
# Blender 灰模交付

> **暂停（2026-12-22）**：Blender 灰模 + Seedance 换皮不在两条主线内，main `workflow/capabilities.md` 标“暂停”。本技能原文保留，恢复前不用于派活。

素材制作派活，Codex 在复制场景中制作并核验。原 C20 见[制作通则索引](../../PRODUCTION.md)。输入版本、时长、帧数、fps、尺寸、接缝和限制取 BRIEF。局部检查明确所验帧、对象、未覆盖项，不据此声明完整 G5。仅授权关键帧就止于关键帧。

## 1–3. 输入、材质与规格

- 开工前与交接前重算参考片和底座母版 SHA256，留 `qa/base_sha_before.json` 和对应的 after 文件。两次与冻结值一致。发现母版被改，本轮受影响产物无效，报 Jarvis 核恢复范围，禁止覆盖原件。
- 全灰阶无贴图，禁 ImageTexture、彩色占位、贴图去色。UI/FX 只留锚点。问题对象逐项列出。
- 已授权视频用 ffprobe 查时长、帧数、fps、分辨率，拼接片另核接缝时刻。偏差写明，不擅改规格。

## 4–7. 完整 G5 证据

1. **逐帧穿插为零**　角色胶囊对墙、门、家具等网格做 BVH 最近距离检查。交 `*_collision_summary.json`、逐帧 CSV、最小余量和对应角色、障碍、帧号，列明隐藏或切掉的墙。`hits=0` 方可过。失败列穿插帧，在获准布局内修复并重验相关镜头和衔接段。整段结论覆盖所有帧。
2. **俯视图**　每段给路径、墙体、门洞和起止点叠加图，核不穿实体，位移有要求则实测。改变站位、动线时重新走[布局](../layout-first/SKILL.md)。
3. **镜头对照**　逐镜交参考与灰模帧并排图、相机参数、偏差。与无穿插冲突时优先消除穿插，冻结冲突报 Jarvis。
4. **评审**　`qa/greybox_review.json` 记录静音、小屏和关键帧联系表三项实审结果。全片按[视频阶段](../video-gate-review/SKILL.md)评审。灰模止于 G5。Seedance 等下一阶段需本次明确覆盖且满足[授权](../../AGENTS.md)要求。

## 8–9. 交接

Codex 在 STATUS 写规格、产物和完整 SHA、各项实测、failures 计数、已知偏差，回读中文。EXIT 关联 STATUS 和本轮适用的上述证据及输出。runner 按[派活协议](../codex-dispatch/SKILL.md)校验，另核底座、片源与逐帧碰撞结果。失败不交下游。Jarvis 抽核哈希、帧、穿插和镜头对照，按[交付方式](../haoyang-decision-card/SKILL.md)处理需浩洋确认的版本。
