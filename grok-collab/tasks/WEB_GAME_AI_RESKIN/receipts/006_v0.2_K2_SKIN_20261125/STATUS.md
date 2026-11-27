# 裂巷救援 · 006 v0.2 K2角色试装

**PASS · K2_SKIN**。原版与 K2 角色可在同一局热切换。K2 手动和自动均已完成救援。两套输入的 23 个碰撞与救援主事件和 v0.1 的发生步、对象、事件内容及最终位姿一致。

解压[便携包](out/WEB_GAME_AI_RESKIN_006_v0.2.zip)，在解压目录运行 `node serve.mjs`，用桌面 Chrome 打开 `http://127.0.0.1:4176/`，点击「K2角色试装」。[游戏画面对照](evidence/skin-comparison.png) · [救援全程视频](evidence/browser/k2-rescue.mp4)

## 产物与校验

| 产物 | 字节 | SHA-256 |
| --- | ---: | --- |
| [便携试玩包](out/WEB_GAME_AI_RESKIN_006_v0.2.zip) | 1,509,467 | `a1c7053e6bdecf357d3993d32a624b68f86f657bb83eec4b2a1d89bf7ff01db5` |
| [网页入口](out/index.html) | 2,904,293 | `4da194518fca58a878e827fc610eef5913be6723da11938fe5d2bbd5b995c6b9` |
| [中文启动说明](out/README.md) | 3,558 | `4a196972fe458ad7a12ac298dbb16b74919ef9cbf39b8a4b5b13641da0728fba` |
| [同帧皮肤对照与人物放大](evidence/skin-comparison.png) | 388,812 | `fc546dac6f9124369211da75fcf047919834906c7e4f42ab4de2e42b64a9375c` |
| [清洁 WebM 原件](evidence/browser/k2-rescue.webm) | 2,110,194 | `747d12b8eb6aba9487133e9314e51a6e04752ca84b06d526eeaaa708311fbcca` |
| [H.264 预览](evidence/browser/k2-rescue.mp4) | 777,383 | `4b0dd518419e4825c094a912c46dc8d789cf4df0b15010b147cdb3de90ceae17` |
| [视频四阶段解码抽帧](evidence/browser/video-stages.jpg) | 191,108 | `0d9031c201208fd0c8ea24e1a6bfccd088d7ec7402d077ac82edaa3c05cceff6` |
| [同输入 v0.1 / v0.2 事件对照](evidence/browser/v01-v02-event-comparison.json) | 14,880 | `ccbcc76a5e3d5bfa206d6ec707c4d74b7f724e2813534647b9c094dcdd0c015c` |
| [带许可证说明的资产清单](out/assets/k2/SOURCES.json) | 2,936 | `ca2db533e71aa3f2842f51c143036f62f61c963804ef62dc0d948e5e71dff72e` |

包内含网页、两份 GLB、资产来源、许可证、本机服务及完整救援输入样例。已在全新目录解压、逐文件核对，启动解压出的服务，经 HTTP 读回网页和两份 GLB。[便携包校验](evidence/package-check.json) · [全部产物与证据 SHA-256](evidence/artifact-sha256.txt)

## 资产、转换与使用范围

六个源文件均与只读清单的体积和 SHA-256 一致。公司 PC 的 `D:\K2_AssetLib` 分类导出为来源，授权仅限 006 内部试装，禁止外传、上传外部 AI 或公开发布。完整源路径与哈希随包交付。[来源清单](out/assets/k2/SOURCES.json)

| 资产编号 | 用途 | 源文件字节 |
| --- | --- | ---: |
| SKL-0052 | 英雄蒙皮网格 | 243,328 |
| TEX-0001 | 英雄漫反射 | 974,039 |
| ANM-0088 | 英雄跑步 | 450,752 |
| ANM-0089 | 英雄待机 | 586,192 |
| CHR-0074 | 幸存者网格 | 930,176 |
| CHR-0074-TEX | 幸存者漫反射 | 3,193,039 |

| 成品 | GLB 字节 | 内嵌 1024² JPEG 字节 | GLB SHA-256 |
| --- | ---: | ---: | --- |
| 英雄 | 394,848 | 121,860 | `3fc28f69a80a08b964f2bd13fa3e19b20d09c3de279bcf3330ef21429472ffea` |
| 幸存者 | 315,948 | 145,670 | `9047bb1168057192db910a75af50ee9815e38d1102e607098a8ff559dddbbe85` |

使用本机 Blender 5.3.0 Alpha 后台转换。英雄保留 2,038 个渲染顶点、2,973 个三角形及 56 根骨骼。跑步与待机分别匹配 56/56 根骨骼的名称和父子结构，导出片段长 0.633 秒、1.367 秒。幸存者从四档叠放 LOD 中只取 LOD1，4,144 个渲染顶点、5,980 个三角形，无骨骼。两模型均保留逐顶点 UV 和原始漫反射。英雄纹理保留 1024²，幸存者纹理由 2048² 缩至 1024²。两份 JPEG 与对应分辨率原 PNG 的各 RGB 通道平均绝对误差均低于 1.7/255。[转换记录](evidence/conversion/conversion.json) · [Three.js 回读](evidence/conversion/three_roundtrip.json) · [纹理核验](evidence/conversion/texture_validation.json) · [正反面贴图](evidence/conversion/k2_uv_front_back.jpg)

## 渲染与对齐

**K2角色试装，环境暂用程序几何。** 砖墙、木柜、两类碎片、街景、铁链及铁球沿用原版。模型按米导出，+Y 向上、+Z 向前。站姿高度分别为 2.015 m 与 1.360 m。两模型局部脚底距 y=0 均小于 0.000001 m。英雄随真实移动速度混合跑步与待机，并随英雄 yaw 转向。鞋底随可见路面、门槛与室内地砖调整，室内地面高度约 +0.100 m。每次动画取样后调整锁骨、肩与肘，使右掌内握点追随冻结的 `makeHand()`。

正式救援录制采样 367 个姿态，掌内握点至物理手锚的最大误差 1.41e-07 m。两名角色鞋底对可见地面的最大误差为 3.11e-09 m。另用三段输入复算 1,626 帧的全网格。握点位于手掌内部，距最近的手部三角面约 0.081 m。破墙抽帧中可辨认右袖、手掌和首个链环。[逐帧测量](evidence/alignment/pose-audit.json) · [实拍观察](evidence/alignment/visual-check.md)

## 浏览器实测与冻结项

Chrome Headless Shell 151.0.7922.47 在 Mac 的软件 WebGL2 上通过 9/9 项检查，页面异常与外部网络请求均为 0。局中往返切换后重播至固定终点，输入、事件和位姿一致。只阻断幸存者 GLB 时，页面提示并退回原版，玩家可继续移动。恢复资源后重试成功。[浏览器实测](evidence/browser/browser-report.json)

使用本目录锁定的 `v01_ref/index.html` 对照，底座 SHA-256 为 `e1e55d38baabb61ac5d05a2a9e517c5cc7af260885b6a7912a1435cd87950822`。两个网页从 seed 606 重跑完全相同的输入序列，载入时分别使用各自构建标记。下表列出三类事件的首次发生步。开场皮肤对照取同一物理步 35。切回原版后，终局 tick 483 的 518,400 个画布像素与 v0.1 逐一相同。[原版画面核对](evidence/browser/original-visual-comparison.json)

| 输入 | 首次破墙 tick | 碎柜 tick | 救援 tick | 主事件数 | 最大 tick 偏差 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 键盘手动 | 134 | 184 | 238 | 12 | 0 |
| AutoBot | 214 | 352 | 383 | 11 | 0 |

`sim.js`、`bot.js`、`input.js` 与工作副本改动前逐字节哈希一致，原物理检查 10/10。链条仍为 4 节，每节 0.27 m。球速门槛 4 m/s，墙与柜冲量门槛为 1.15 / 1.40 N·s。[初始源码指纹](evidence/baseline.json) · [物理检查](evidence/physics-frozen.json)

清洁 WebM 由页面 MediaRecorder 实际录得，覆盖开战前静止的 tick 11 至获救后的 tick 483，配套日志从 tick 0 开始。FFmpeg 全量解码 247 帧，540 × 960，9.45 秒，另转为 H.264。取终局解码帧中两角色各自的皮肤差异像素，与同一物理步截图比对，更接近 K2 的比例为英雄 100.00%、幸存者 98.90%。[视频核对](evidence/browser/media-report.json) · [录像配套输入](evidence/browser/k2-record-inputs.json)

## 局限与待办

- 幸存者使用静态 A 姿，获救后随位置和朝向跟随。固定俯视机位下两人靠近时有前后遮挡。
- 右掌握点追随手锚，左手及手指沿用源动作的持握姿态。逐指扣环、逐道砖缝与倒角的脚底贴合未实现。
- 已测 macOS 桌面 Chromium 软件 WebGL2。移动真机手感、跨浏览器表现与不同设备的性能待人工验收。
- Jarvis 抽查对照与样片，浩洋最终实拖。

会话 `01a21183-1952-73e0-a5c8-a4a4b260f731`，hop=1。HEADER_OK 为北京时间 2026-11-25 15:02:16，截止为当日 16:32:16。阶段结果在根目录 `EXIT_K2_SKIN.json`，外层 runner 在本会话退出后执行正式校验并写旗。
