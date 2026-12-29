# 裂巷救援 · 006 v0.1

**DEMO / PASS**。在本机 Chromium Headless Shell 中，手动键盘通道和 AutoBot 均能从街口破墙、击碎木柜、接到幸存者。两条浏览器原始录像均已完整解码，分别在新页面重载其 JSON 后，11 条碰撞与救援事件的最大偏差均为 **0 个物理步**。待 Jarvis 核收、浩洋实拖。

[直接打开试玩](out/index.html) · [便携工程包](out/WEB_GAME_AI_RESKIN_006_v0.1.zip) · [中文操作说明](out/README.md) · [五帧联览](evidence/sequence.jpg)

| 实录样片 | 导出规格 | 实测画面 | 首次破墙 / 碎柜 / 获救的 tick | 配套文件 |
| --- | --- | --- | --- | --- |
| [手动 WebM](evidence/browser/manual.webm) | 540 × 960，VP8，无音轨 | 5.150 秒，131 帧，平均 25.44 fps | 134 / 228 / 262 | [H.264](evidence/browser/manual.mp4) · [操作日志](evidence/browser/manual-inputs.json) |
| [自动 WebM](evidence/browser/auto.webm) | 540 × 960，VP8，无音轨 | 6.940 秒，186 帧，平均 26.80 fps | 210 / 349 / 380 | [H.264](evidence/browser/auto.mp4) · [操作日志](evidence/browser/auto-inputs.json) |

## 试玩与实测

- **操作**　WASD / 方向键移动，按住空格甩球。从出生点向前可打通。点「自动」观看脚本，按移动键或空格即可原地接管。C 切换清洁视图，V 开始或结束录制。视频与日志通过页面下载。
- **物理因果**　Three.js 0.180.0 + Rapier 0.19.3；可见手锚牵引四段动态链节和铁球。空闲 240 步的水平偏移为 0.00 m，原地甩动达到 1.09 m。只按前进 230 步，英雄停在墙外 z=0.492 m，破坏事件为零。只有铁球与目标的 Rapier 接触事件同时满足球速与冲量门槛，命中的砖或柜才转为碎片；英雄靠近获救点后，幸存者改变颜色、举手并跟随。[输入与碰撞实测](evidence/browser/input-causality.json) · [物理自测与阈值](evidence/physics.json)
- **接管与回放**　三种输入源共用 applyInput(cmd) 和固定 step(1/60)。AutoBot 仅采样只读状态并输出方向与甩球。接管实测从 tick 45 连续推进至 72，角色向右移动 0.911 m。默认种子 606。按原始输入逐步重算，两份下载日志的事件对象、顺序、tick 与冲击记录一致，终点英雄、球和幸存者的位置误差均为 0。[接管日志](evidence/browser/takeover.json) · [回放漂移](evidence/browser/replay-drift.json)
- **画面与录制**　固定斜俯视；蓝色英雄、砖红屋墙、木色家具及金色幸存者。实看两条影片和五张截图，破墙碎柜后可见地面，绿色获救环和标志在清洁画面中可见。默认录制无文字。另一次实录勾选 HUD 并前后切换清洁视图，解码抽帧确认文字依次显示、消失、恢复。[HUD 编码实测](evidence/record-hud/report.json) · [解码抽帧](evidence/record-hud/video-hud-on-off-on.png)
- **启动与便携性**　已从 file:// 打开，无外部 HTTP(S) 请求，页面运行错误 0。另实测 node serve.mjs 返回完全相同的 HTML。ZIP 已逐项解压比对，含该页面、可重建源码、锁定依赖、中文说明和两组样例。[浏览器实测](evidence/browser/report.json) · [服务入口实测](evidence/local-start.json) · [压缩包校验](evidence/portable.json)
- **触屏与残砖**　全新 390 × 844 触屏模拟页用双指动态调整方向、持续甩球，完成救援。此前在桌面局切窄屏后仅直推的一次测试超时，未保留当时终点，原因未确认。单独物理复算观察到一种残砖挡路情形，向右横移约半米再前进可通过。[触屏操作记录](evidence/browser/touch-inputs.json) · [残砖复算](evidence/passage.json)

## 适用边界与交接

目标为支持 WebGL2、WebAssembly、captureStream 和 MediaRecorder 的桌面 Chrome。本次在 arm64 macOS 的官方 Chromium Headless Shell 141.0.7390.37、SwiftShader 软件光栅下实测。手动样片由浏览器自动化发送真实键盘输入事件。已安装的 Google Chrome 158.0.8127.38 在当前运行环境启动时 SIGABRT，桌面窗口实拖、硬件 GPU 帧率和手机真机均为**未验证**。30 fps 为录制申请值。漂移结果仅覆盖本机、同构建和同种子；跨浏览器、跨版本、渲染帧逐像素一致性未验证。[环境与启动记录](evidence/browser/environment.json)

会话 `01a210f7-a921-7253-ba6d-bf0ba56ae125`，hop=1，档位以 [HEADER.json](HEADER.json) 为准。HEADER_OK 为 2026-11-25T12:29:58+08:00，截止 2026-11-25T13:59:58+08:00，构建标识 `006-v0.1-16db29ae4914`。原始三份资料在收尾再次核过 SHA；外部建议按参考处理，旧工程、Blender 与换皮均未参与本轮。下一步由 Jarvis 核收，并由浩洋在目标浏览器确认手感。

## 文件与 SHA-256

| 产物 | SHA-256 |
| --- | --- |
| [离线单文件试玩](out/index.html) | `e1e55d38baabb61ac5d05a2a9e517c5cc7af260885b6a7912a1435cd87950822` |
| [独立工程、试玩与双通道样例压缩包](out/WEB_GAME_AI_RESKIN_006_v0.1.zip) | `a8256d9375631f5afece98f46b7722a627b708c46bac1659884dee630a87bf5e` |
| [手动WebM 原始下载](evidence/browser/manual.webm) | `2dcaef14d4e24fd1967edbe30b128c22aadb4221c401164d50accb7c5cde03fb` |
| [自动WebM 原始下载](evidence/browser/auto.webm) | `ec7295aa6b6921eab019af836f3f92e5381add8dccae39cef246dc339694ff8b` |
| [产物与原始证据 SHA-256 清单](evidence/SHA256SUMS.txt) | `59564484daaa4f874bb055386ce5319e77f576ce0cf304e9cb490510a6808266` |

其余逐文件路径与完整 SHA-256 在 [清单](evidence/SHA256SUMS.txt) 和 [阶段 EXIT](EXIT_DEMO.json)。最终机器校验另见 [本次校验回执](evidence/exit_validation.json)；外层 runner 退出时写入正式回执 runner/logs/exit_validate.log。
