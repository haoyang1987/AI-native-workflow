# T-3 / 006 v0.3 / VERIFY_MAC（hop=1）

## 目标一句话
只在 Mac 对已出画面的同一份 v0.3 包做正式核验（桌面 Chrome 实玩证据），判断能不能玩。本会话不重开制作、不改已批数值、不出包、不录屏。

## 授权与执行机
浩洋原文（Jarvis 会话 5e70bd5f-a81f-454e-ae5d-468c4aafcecc，父端已 ReadTranscript 核见）：
- position 6482：「先核验现状，确认能玩再出包录屏。」（正式核验授权仍生效）
- position 6914：「别诊断了，继续推进吧。」（停止公司 PC GPU 排查，继续已批准核验）
浩洋在截图告知后尚未另回一句话。本轮执行机改为已能出画面的 Mac，不换回公司 PC。详见 APPROVAL.json。

执行机：HaoyangMacBook Pro（machineId 1c4e281f-300d-4b31-ae1e-6f044a08cd59）。
包路径（只读，不得改任何文件）：`/Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03/app/`
BUILD 必须仍是 `006-v0.3-5e9a02611304cdf9`。
zip SHA-256 必须仍是 `d848109d5b2b28067ea2520df80f72c63ac13071991c24f7e93381405f38b899`。
启动：在 app 目录运行 `node serve.mjs`，桌面 Chrome 打开 http://127.0.0.1:4176/（若 4176 已被同一包占用且页面正常，可复用已有服务，不要另起冲突端口；不要 file://）。若需新端口只能用环境变量 PORT，不得改 serve.mjs。

本阶段工作目录（可写证据与 EXIT）：`/Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03/verify_mac/`
不要覆盖 v0.2：`/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo_v02_k2skin/`
不要写入公司 PC 工作区 `C:\\Users\\Administrator\\codex-runs\\006_gameplay_v03_T3_r2`。

## 当前版本与冻结 SHA
批准配置快照 CONFIG_APPROVED_SNAPSHOT.json SHA `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`，不得改经济/规模/物理基准数值。
试开时 app/config.json SHA `82b5c6442a70a293a0fcddb06b057b99671802dfb9bf43f2ea4fd404e9c5d4ed`，核验结束时必须仍是这个值（若发现已被改动，立即停并交回，不要自行改回去以外的修复）。
其它关键文件试开 SHA（结束时复核）：serve.mjs `092f9d10fe06afacc6a3ad10b3a3aaf15c2c57855f81af4e88fdcd5e7900dced`；index.html `ac9b76d8777e070c35148f54793094b41714cd35c1370b3f7dd70bbdeb083e8d`；src/version.js `11d775874f5febba103c782246e41dab3e54f58f1d779727035d7beb2daa00da`；src/main.js `25e08924eb0562985087a5f4fc2f14931be3adf872b17b98a7ac0b03f460c028`。

公司 PC 旧正式旗不得改写：
- EXIT_MODIFY.json SHA `75cb1a93e5a84a3389f5ce08ca128bdf68ce8b6943bf315ffcbf941b136b6ba1`
- EXIT_VERIFY.json SHA `545ec17ddf8cb2916dd4262e9d7bc6d3d9a8cfcbef2e7de140788bbe73b31ff2`（FAIL / LOCAL_BROWSER_GAMEPLAY_BLOCKED，不得改判为 PASS，也不得用本轮结果覆盖该文件）
本阶段只写新文件 EXIT_VERIFY_MAC.json、STATUS_VERIFY_MAC.md、HEADER_VERIFY_MAC.json 与 evidence_verify_mac/。

## 档位与启动
本阶段目标 gpt-6.2-astra / ultra / default，禁 priority，不能静默降档。新会话，不 resume 任何旧会话（不是 01a2132e、01a21690、01a21183）。
以目标机实际存在的 Codex 可执行文件为准，优先官方/已核过的 CLI（Mac 上既有成功路径参考 `$HOME/.local/bin/codex`，须现场核版本与可用性）。启动形态参考既有成功 Mac 例子：`codex exec -m gpt-6.2-astra -c model_reasoning_effort="ultra" -c service_tier="default" -s workspace-write --skip-git-repo-check`。不要改全局 config.toml，不要 --danger-full-access，不要 bypass，不要 priority。不要为了套用公司 PC 的 windows.sandbox 参数而改 Mac 启动；HEADER 须实核模型/推理/档位与 sandbox（应为 workspace-write，且本工作目录可写）。若 HEADER 变成只读，或出现真实 exec 策略拒绝：立即停，不二次试探、不改权限。满载则同档每 10 分钟重试，最多 6 轮，不降级，不换到公司 PC。

## 冻结项与禁改项
不改 app 实现、不改批准配置数值、不重开制作。不启 T-2，不外传公司资产/源码/视频，不调外部 AI，不付费、不发布/上传/提交。不改全局 Codex 配置。冻结 Blender006/007 与旧 v0.1/v0.2 旗。范围保持 Three.js+Rapier。不要把软件渲染或 Headless 当作能玩或实拖证据。系统截屏若因权限失败，可用可见桌面 Chrome 窗口的页面合成截图，但必须证明该窗口不是 Headless；不能只用 Headless 截图宣称能玩。试开阶段的静态出画面截图不足以单独宣称能玩。

## 硬门与验收
交付合格标准：给出「能玩」或「不能玩」的可核对结论与新证据。不能玩则 EXIT FAIL 并写原因，停止，不自动重开制作、不进入出包录屏。

必须检查项（宣称能玩须同时成立）：
1) 现有 app 可在本机启动，桌面 Chrome（非 Headless）打开后出现可操作游戏画面，不是定时动画，不是只有 HTML 壳或停在加载层。
2) 可见且可操作：纵向三房、双资源（金币与砖）、三档铁球、一座可升级仓棚；与已批目标一致的 6 普通骷髅、3 难民、墙可破。
3) 同输入 {x,z,swing}、固定步长 1/60、可接管、可重播；链长口径仍为握把锚点到球心 2.16m；球半径按附件成长且质量均 2.8kg（以实际 config/代码/实测为准，发现偏离只记录，不改数值）。
4) 批准快照与 app/config.json 逐项比对经济/规模/物理基准；有差异列入证据，不默改。
5) 必须有桌面 Chrome 下的手动或等价实拖证据，证明可操作并尽量走完：基地出发连续打三房救人，一趟带回双资源，金币升铁球可见变大，砖升一座仓棚可见拔高。仅脚本重播、仅服务端逻辑测试、或仅试开静态截图，都不足以单独宣称能玩。
6) 产品验收口径（只作检查参考，不改 CONFIG）见 inputs/v03_loop_acceptance_20261126.html（SHA `950cfeadd414648690f56552aa25788781567524389aaaa3d06bea94a0c73ef9`）：首 3 秒只读懂甩球破墙；救人必须回基地落位才计数；全墙可破，最大球不卡门、不穿墙；两块地贴分开路过不误扣。做不到的项如实记录，不要为了过门而改游戏。

可选改进项：无。本阶段不做表现打磨、不修实现、不补制作、不录完整 9:16。

谁能决定：能玩/不能玩由证据判定；需改已批数值或权限时停并交父端，不默改。不得把公司 PC 正式 FAIL 改写成 PASS。

## 当前一步与下一步
当前 VERIFY_MAC：只读规则、快照与现有 app，在 Mac 桌面 Chrome 做能玩核验，写 EXIT_VERIFY_MAC.json。
下一步：仅当本阶段正式 runner 校验 PASS 且父端抽查无误后，由 Jarvis 决定是否交浩洋实拖；出包与完整 9:16 录屏另开阶段，本会话不得做。不能玩则停止交回，等候新授权。
阶段停止：90 分钟内尽力完成核验；未完成写实际结果/剩余，禁止伪 PASS；不在模型会话 wait/sleep 看守长活。真实策略拒绝或 HEADER 只读立即停。

## 已知软注
Mac 试开（2026-11-26 16:36）已证明桌面 Chrome 能出画面，截图 SHA `02466876569a6bf0410b582bd6f35f80b8c8ed02ee516a47e3dcdf521464532a`。那只是出画面，不是能玩核验。系统 screencapture 当时因无屏幕录制权限失败，试开改用可见桌面 Chrome 页面合成截图。本地服务试开时曾留在 127.0.0.1:4176（node PID 38391），入队时先确认是否仍在，再决定复用或重开。
公司 PC 正式 VERIFY 因出画面前 GPU 崩溃 FAIL，逻辑/重播复测通过不等于能玩。本轮不要把那次逻辑结论直接当能玩。
任务级例外：允许同输入脚本/接管；Three.js+Rapier 为已批例外。

## 截止时间
HEADER_OK 北京时间 +90 分钟，由 runner 写入 HEADER_VERIFY_MAC.json 与本 BRIEF 运行栏；当前未实启，禁止造具体时刻。父端建唯一截止兜底，本岗不另建例程或周期轮询。

## 产物路径
STATUS_VERIFY_MAC.md（中文 UTF-8）、evidence_verify_mac/（桌面 Chrome 实玩证据、配置比对、截图/日志）、EXIT_VERIFY_MAC.json、HEADER_VERIFY_MAC.json。
EXIT 字段：result（PASS|FAIL）、session、stage=VERIFY_MAC、evidence[{check,path,sha256}]；未结 ASK 不可 PASS。runner 须校验本阶段 EXIT 路径+SHA。不要写或改 EXIT_MODIFY.json、EXIT_VERIFY.json。

## 当前一步/下一步/软注（Codex 收尾更新）
当前一步：尚未实启。下一步：核验结论交父端。软注：真实未测项如实写。

## 运行截止（HEADER_OK 后追加，不改正文）
- HEADER_OK：2026-11-26T16:56:46+08:00（Asia/Shanghai）
- 本阶段唯一截止：2026-11-26T18:26:46+08:00（HEADER_OK + 90 分钟，Asia/Shanghai）
- session：01a21712-3dba-7711-8144-63918b931be0（新会话，非 resume）
- runner PID：41881；Codex PID：41946
