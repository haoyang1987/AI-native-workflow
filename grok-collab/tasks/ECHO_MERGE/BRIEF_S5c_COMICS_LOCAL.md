# BRIEF ECHO_MERGE S5c 漫画补回（只本地，不部署）
浩洋 2026-11-11 18:50 原话：「Echo 漫画先只做本地版出截图，暂不部署也先不动公开地址」

## 背景
- S4d PASS：五册漫画 390 页，词↔页映射 6468/6983（0.926），索引 out/s4d_comics_index.json（box out_S4d/box_sync_echo_S4d.zip）。
- S5b-3 线上（dc0a4573…）只装 src/app+core+vendor+content，src/public 628K，无任何漫画图 → 漫画学单词页为空。
- 原图：box /tmp/s4d_pc_layout/materials_purchased/comics（清单 SHA256SUMS_comics.txt）；PC 端 materials_purchased/comics。

## 做什么
1. 以 S5b-3 当前线上代码为底座（不改其他页面、不改词库数值）。
2. 漫画转 webp（长边≤1600，质量≈80），按 s4d 索引接进单词卡/漫画场景页；未匹配 515 词只记 gap，不硬配。
3. 本地起站，出截图：漫画入口、单词卡带漫画、漫画场景页、手机 390 宽 1 张，共 ≥4 张。

## 禁止
- 不部署、不碰 wrangler deploy / Cloudflare / workers.dev 设置 / Access。
- 漫画原图与 webp 只留本机与 box，不推 GitHub 或任何公开仓。
- 不开 S6b，不动 S6a r3b。

## EXIT（out_S5c/EXIT_S5c.json）
status PASS/PARTIAL/FAIL；截图路径+SHA；构建 zip SHA；webp 张数与总大小；映射命中数；node 测试结果；gap 列表。
硬超时 90 分钟，70 分钟收尾写 PARTIAL。档位 astra max，priority 不开。
