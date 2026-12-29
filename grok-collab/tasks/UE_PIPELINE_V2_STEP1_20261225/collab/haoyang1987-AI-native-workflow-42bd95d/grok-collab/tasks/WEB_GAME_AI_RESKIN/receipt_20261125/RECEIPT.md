# 006 v0.1 网页试玩 Demo 截止核收回执

- 核收时刻：2026-11-25 14:15（Asia/Shanghai）
- 例程：006网页试玩Demo截止核收（一次性，核后自删，不续期）
- 会话：01a210f7-a921-7253-ba6d-bf0ba56ae125
- 构建：006-v0.1-16db29ae4914
- HEADER_OK：2026-11-25T12:29:58+08:00
- 截止：2026-11-25T13:59:58+08:00
- EXIT 完成：2026-11-25T12:50:25+08:00

## 官方结果

- EXIT_DEMO.json：PASS，34 项证据，无 ASK。
- runner/logs/exit_validate.log：`OK result=PASS`（mtime 12:51:14，晚于 EXIT）。
- 缺 runner/EXIT_runner_DEMO.flag；STATUS_runner_DEMO.md 无结束行。判定为 wrapper Fin() 未落盘，不把 EXIT 改为 FAIL，亦未重启。

## 父端抽查

- 抽查项：out/index.html
- SHA-256：e1e55d38baabb61ac5d05a2a9e517c5cc7af260885b6a7912a1435cd87950822（与 EXIT 一致）
- 另复核一致：out/WEB_GAME_AI_RESKIN_006_v0.1.zip a8256d9375631f5afece98f46b7722a627b708c46bac1659884dee630a87bf5e；STATUS.md b2039e35a7fce1592c43a9c4371ab88cce89f85baa66646ec0e0ec872d5392cf；manual.webm 2dcaef14d4e24fd1967edbe30b128c22aadb4221c401164d50accb7c5cde03fb；auto.webm ec7295aa6b6921eab019af836f3f92e5381add8dccae39cef246dc339694ff8b
- STATUS.md：简体中文 UTF-8，无 BOM。

## 实际测试（非仅源码）

- 环境：arm64 macOS，官方 Chromium Headless Shell 141.0.7390.37，SwiftShader；file:// 打开便携 HTML。方法：界面按钮 + Playwright 键盘/指针事件，状态只读观测，浏览器下载样例。
- 手动：真实键盘事件跑通破墙 / 碎柜 / 救援；WebM 540×960 VP8，131 帧，约 5.15s。
- 自动：AutoBot 通关；WebM 540×960 VP8，186 帧，约 6.94s。
- 重播：两份下载日志重载，11 条碰撞与救援事件 maxTickDrift=0，终点英雄/球/幸存者位置误差为 0。
- 接管：脚本至 tick 45 由键盘原地接管至 72，英雄向右约 0.911 m。
- 本地服务：node serve.mjs 返回与离线 HTML 相同字节/SHA。
- 触屏：390×844 模拟后补成功；此前在已完成桌面检查的同一标签改窄屏直推曾超时一次。
- 父端复核：ffmpeg 计包 131 / 186，抽帧可见从完整外墙到破口救人，默认录像为清洁画面（无 HUD 字）。

## 限制（原样保留）

- 待 Jarvis 核收及浩洋在桌面 Chrome 实拖确认。
- 本机桌面 Chrome 158 在当前执行环境启动时 SIGABRT。实测为 Chromium Headless Shell 141；手机真机、硬件 GPU 帧率和跨平台回放漂移未验证。
- 残砖可能挡路；向右横移约半米再前进可通过。

## 可交付路径

Mac 原位（建议浩洋直接打开）：

- /Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo/out/index.html
- /Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo/out/WEB_GAME_AI_RESKIN_006_v0.1.zip
- /Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo/out/README.md

Box 回收：

- /workspace/tasks/WEB_GAME_AI_RESKIN/receipt_20261125/out/index.html
- /workspace/tasks/WEB_GAME_AI_RESKIN/receipt_20261125/out/WEB_GAME_AI_RESKIN_006_v0.1.zip
- /workspace/tasks/WEB_GAME_AI_RESKIN/receipt_20261125/out/README.md
- /workspace/tasks/WEB_GAME_AI_RESKIN/receipt_20261125/EXIT_DEMO.json
- /workspace/tasks/WEB_GAME_AI_RESKIN/receipt_20261125/WEB_GAME_AI_RESKIN_006_v0.1_receipt.tar

操作摘要：WASD 或方向键移动，按住空格甩球；点「自动」或 B 看脚本，按移动键或空格可原地接管；R 重置（种子 606）；C 清洁视图；V 录制。
