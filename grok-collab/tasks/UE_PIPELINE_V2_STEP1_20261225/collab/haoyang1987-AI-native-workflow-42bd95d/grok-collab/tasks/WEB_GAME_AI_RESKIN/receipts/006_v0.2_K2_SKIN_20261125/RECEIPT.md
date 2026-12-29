# 006 v0.2 K2_SKIN 截止核收（2026-11-25）

核收时间：2026-11-25 16:36–16:40 Asia/Shanghai（截止 16:32:16 之后的一次性例程）。本收据只归档与核对，未改正式旗，未重启任务。

## 结论（不可把正式旗改口为 PASS）

- Codex `EXIT_K2_SKIN.json`：`PASS`，完成于 15:17:59 Asia/Shanghai，28 项证据路径+SHA 在 Mac 与本收据上复算全部一致。
- runner 校验日志：`OK result=PASS`（`runner/logs/exit_validate.log`、`exit_result_K2_SKIN.txt`、`evidence/exit-result.txt` 均为 PASS）。
- **正式 runner 旗 `runner/EXIT_runner_K2_SKIN.flag`：FAIL K2_SKIN abnormal_exit 15:18:42**。原因不是证据缺失或 SHA 不符，而是校验已通过后 `run_k2_skin.sh` 第 452 行状态写入触发 `set -u`：`FINAL_RES\xef: unbound variable`（全角括号 `）` 的首字节 0xEF 被 bash 拼进变量名），随后 EXIT trap 在 `FIN_DONE=0` 且尚无正式旗时写入 fallback FAIL。runner 日志在此之前已写 `VALIDATE OK FINAL_RES=PASS`，Codex 子进程 `CHILD_EXIT code=0 sec=989`。
- 不把官方旗改写成 PASS。v0.1 缺旗历史保留；本阶段已有新 runner 正式旗，但是 FAIL。

## 可玩包

- 便携包：`out/WEB_GAME_AI_RESKIN_006_v0.2.zip`
- 字节：1,509,467
- SHA-256：`a1c7053e6bdecf357d3993d32a624b68f86f657bb83eec4b2a1d89bf7ff01db5`
- 启动：解压后 `node serve.mjs`，桌面 Chrome 打开 http://127.0.0.1:4176/ ，点「K2角色试装」。不要直接 file:// 打开。
- 本收据已解出：`playable/`（亦回填 `out/index.html`、`out/assets/k2/*.glb` 以便 EXIT 路径可复算）
- Mac 原目录：`/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo_v02_k2skin`
- 收据目录：`/workspace/tasks/WEB_GAME_AI_RESKIN/receipts/006_v0.2_K2_SKIN_20261125/`
- 收据 tar：`.../006_v0.2_K2_SKIN_20261125_receipt.tar.gz` SHA-256 `3084fb8bf117fdd1f85c9e66b0771f32f83a096b3530b4de1666cd105447ceaf`（11,769,514 字节）

关键产物 SHA：

- `out/index.html` `4da194518fca58a878e827fc610eef5913be6723da11938fe5d2bbd5b995c6b9`
- `out/README.md` `4a196972fe458ad7a12ac298dbb16b74919ef9cbf39b8a4b5b13641da0728fba`
- `out/assets/k2/hero.glb` `3fc28f69a80a08b964f2bd13fa3e19b20d09c3de279bcf3330ef21429472ffea`
- `out/assets/k2/survivor.glb` `9047bb1168057192db910a75af50ee9815e38d1102e607098a8ff559dddbbe85`
- 对照图 `evidence/skin-comparison.png` `fc546dac6f9124369211da75fcf047919834906c7e4f42ab4de2e42b64a9375c`
- 清洁 WebM `evidence/browser/k2-rescue.webm` `747d12b8eb6aba9487133e9314e51a6e04752ca84b06d526eeaaa708311fbcca`
- H.264 预览 `evidence/browser/k2-rescue.mp4` `4b0dd518419e4825c094a912c46dc8d789cf4df0b15010b147cdb3de90ceae17`（9.45 秒，540×960，247 帧）

## 已核范围

- 模型档位：gpt-6.2-astra / ultra / default，session `01a21183-1952-73e0-a5c8-a4a4b260f731`，HEADER_OK 15:02:16，未降档。
- 真实 K2 资产：英雄 SKL-0052 + TEX-0001 + ANM-0088/0089 转为带 Idle/Run 的蒙皮 GLB；幸存者 CHR-0074 静态网格+贴图。浏览器报告：hero skinnedMeshes=1 textured=1；survivor skinned=0 textured=1。不是按颜色画的几何人。
- 原版/K2 同一局可热切换；资源失败可退回原版（有 `asset-fallback.png` 证据）。
- 脚底/朝向/手锚：局部脚底距 y=0 接近 0；掌锚误差 <1e-6 m；源跑步/待机，右手程序追锚，左手及手指保持源持握姿，未做逐指扣环。
- 手动（241 tick，12 主事件）与自动（483 tick，11 主事件）同输入对比 v0.1，maxTickDifference=0。接管/重播在物理检查 10/10 中覆盖。清洁录制皮肤为 k2，解码帧与 K2 截图像素更接近（英雄 100.00%，幸存者 98.90%）。
- 物理冻结：`sim.js`/`bot.js`/`input.js` 现时 SHA 与开工 baseline 一致（`757bd0d9…` / `278ba97a…` / `87f6abd4…`）。链条仍为 4 节、每节 0.27 m，球半径 0.34 m，球速门 4 m/s，墙/柜冲量门 1.15 / 1.40 N·s。链条短反馈未改，不能谎称已修好。
- v0.1 `index.html` 仍为 `e1e55d38baabb61ac5d05a2a9e517c5cc7af260885b6a7912a1435cd87950822`，未写回。
- 页面/README/STATUS 写明「K2角色试装，环境暂用程序几何」。墙/柜/链球仍为程序几何。浏览器 9 项 result=PASS，pageErrors=[]，externalRequests=[]。Chrome Headless Shell 151，软件 WebGL2/SwiftShader。

## 限制（须向用户原样说明）

- 幸存者静态 A 姿，获救后只跟随位移与朝向；俯视靠近时英雄会挡住幸存者。
- 右手已追锚，左手和手指仍是源持握姿；逐指扣环、砖缝/倒角级脚底贴合未做。
- 只测了 macOS 桌面 Chromium 软件 WebGL2；移动真机、跨浏览器与性能待浩洋实拖。
- 本轮是局部角色试装，不能冒充全套 K2 场景。

## 父端动作

落 TASK：记录上述双轨结论（Codex/校验 PASS，正式旗 FAIL abnormal_exit）、可玩路径与 SHA、限制与链条未改。结果只发本 Grok 私聊，不发群、不发飞书。本一次性例程应按指令删除。
