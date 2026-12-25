---
name: video-gate-review
description: 视频素材或灰模的方案、关键帧、全片及定稿评审。只执行本轮授权的阶段。
---
# 视频阶段评审

> **业务规则以 GitHub main 为准**：视频与 UE 成片的检查以 main `workflow/README.md#三层检查` 为准；本页是 box 的阶段交付做法。

1. **方案**　复刻按 main `reference/playable-reference/` 先拆解（C12）。提供美术风格参考；布局示意图只在新玩法、新场景时先出（见[布局先审](../layout-first/SKILL.md)），需要时确认浩洋看过方案及布局。
2. **关键帧**　素材制作派 Codex 按指定门段制作。通常为起始约 2 秒及关键帧拼图。只要求静帧时不编码、不全渲。灰模用全灰阶无贴图。创意看完本阶段所有帧，注明范围、意见与结论。未过不全渲。
3. **全片**　仅在创意通过且本轮覆盖全片时制作。核时长、帧数、fps、分辨率、`failures=0` 和完整 SHA。灰模另按[灰模交接](../blender-greybox-delivery/SKILL.md)（已暂停）。机器检查失败不交创意。
4. **创意 #23**　从头到尾原速连看，记实际时段、判断和证据。抽帧仅补充。未过不交浩洋。返修按 main 线路说明的 C4（一版只改一类变量）与 C13（细节放最后），关联修复按影响复验。灯光微差等收尾项在定稿前集中处理。
5. **定稿**　Jarvis 核 SHA、抽帧与参考。按[拍板与交付](../haoyang-decision-card/SKILL.md)由素材制作交一次，附手机可播 H.264。浩洋本机连看决定，Jarvis 记录原话与冻结 SHA。定稿后改动线、节奏或玩法按 main `workflow/data/material-matching.md#内部编号` 的变体位加一。
