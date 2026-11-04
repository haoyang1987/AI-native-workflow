# DIAG K2B v0.2.10 home（2026-11-04 Web 诊断，只读，未改包/CONFIG）
- EXIT：`EXIT FAIL hard_gate acc_new dist_sha=BC539BCF…32FC size=922516 2026-11-04T22:37:46+08:00`
- CONFIG `src/config.ts` = 1C83BC65C1CFF0C0F12242ED44A93BD0848D9C499A4B04C449B50DF524D582AA（未变）；npm test PASS；shots OK；acc_base 41/41
- acc_new 32/33，失败断言（acc_v0210.mjs L86）：
  `check('05c 只有一只狼或处于 dropBackFly 中段', !!flee && (Number(flee.visual?.visibleWolfCount) === 1 || dropBackFlyMid), ...)`
  detail `{"visibleWolfCount":2,"dropBackFlyMid":false,"delta":0.044}`
- 对照 v0.2.9（out_v029/home2/shots_K2B_v0.2.9/acc_v029.json）：同条也是 visibleWolfCount=2，仅靠 dropBackFlyMid=true 通过。v0.2.10 按 BRIEF 第 3 条不再靠 dropBackFlyMid 早帧，shots 在 meatRecovered 后 0.044s 取帧 → 该断言必挂。
- 归类：主因 (b) 取帧时机 + (c) acc 断言未随 BRIEF 更新（仍绑 dropBackFlyMid）；非 (a)。
- 另一独立 FAIL（runner 未作为首因上报）：bot 门 3 个未跑，`bot_box1x_v0210.mjs` L11 require `C:/Users/Administrator/playable_k2/k2_three/node_modules/puppeteer-core`（公司 PC 路径；v0.2.9 版为 C:/Users/Admin/…）→ MODULE_NOT_FOUND，属 (c) 环境；该文件在 runner 保护清单内（SHA 5A762103…）。
- 05c 画面（shots_log）：飞肉已不可见（落桌，counter=45），不再叠在狼上 ✔；但 horizontalLeave=false（未拍到水平飞行）；目标狼 position 仍 (28.2,2.8)=偷肉点，仅 fleeAway 标志=true，leaveTableVisible=false；第二只狼同点 shoo 跳起，两狼重叠。肉眼：桌角仍是狼（红 !），看不出离桌、看不出肉回程 → 创意静音第三条（狼离桌）仍不过。
- 05b：同 v0.2.9（吼!气泡+波纹+红!+狼嘴无肉）正常。
- 建议：开 v0.2.11 只改 shots 05c 取帧（要求目标狼 xz 位移≥0.9 实测、单狼优先，或在飞肉 horizontalLeave=true 中段取帧）并修 bot 脚本 puppeteer 路径为 C:/Users/Admin；acc L86 改口径（去掉 dropBackFlyMid 依赖，改为 leaveTableVisible/horizontalLeave）属断言调整，须 Jarvis 批（BRIEF 写明"断言口径不放宽"）。
- 进程：5700/9940/39424 均已退出。
- 拉回：home/K2B_v0210_home_diag.zip SHA256 E27EF49A7DFEE6BA8BBF372E2FC25B8A29CCAACA6BFFCA8FC3B462B713880499（已解到 home/_unzip/）
