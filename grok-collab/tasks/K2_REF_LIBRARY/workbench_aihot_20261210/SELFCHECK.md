# SELFCHECK · v2

- time: 2026-12-10 Asia/Shanghai
- PASS: 读者默认视图无「诊断」「阅读顺序」「样稿」「PassB」字样（index.html 全文检索 0）
- PASS: 110 条 item 均有 event_id 字段；归入事件 78，未归组 32；事件 16 个；无重复归组、无遗漏
- PASS: 所有条目链接均来自 daily_items_v8_3_16.json，未新增链接
- PASS: 方向卡页内 5 张 K2 方向卡；新孵化页内 73 张顶层卡（68 方向 + 4 研究 + 1 W5/吞噬索引）+ 3 段已舍弃/已剔除记录；逐行比对均在干净源中原文存在；视频卡 237 张与源一致
- PASS: 修复样式冲突：工作台顶部 `.top` 曾把嵌入卡片顶部染黑，已改为 `.site-top`
- PASS: 库内锚点跳转（#dir-inc-w5-74 / #dir-inc-w6-84）打开新孵化视图并停在卡片顶部（不被顶栏遮挡）
- PASS: 后台概览为数据表；信源表、内容表与人工改分可用；改分写入 localStorage，界面标明不写回源文件
- PASS: 试抓、模型、预算仍标未接入
- PASS: 中文无 U+FFFD
- PASS: v8.3.16 源 HTML SHA 仍为 08fa80215d07012fe7afe2249c8af8c057b53ec2431f59f476e189316459a848
- 截图：preview/front.png（默认）、preview/admin.png（后台概览）、preview/dirs.png、preview/incubate.png、preview/events_ungrouped.png、preview/admin_content.png、preview/admin_sources.png
