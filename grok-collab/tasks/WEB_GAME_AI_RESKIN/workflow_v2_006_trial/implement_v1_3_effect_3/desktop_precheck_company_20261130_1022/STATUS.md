# STATUS_DESKTOP_PRECHECK_COMPANY_20261130_1022

时间均为 Asia/Shanghai。本文件只报告 2026-11-30 10:22 对公司 PC 的一次只读预检。未开手拖，未取前台，未发键，未开本轮 Chrome，未覆盖家里电脑 r11 / 08:19 预检，也未改官方包。

## 结论

- **PLAY_RESULT=NOT_RUN**（只读预检后停住，未开本轮 Chrome，未出画）。
- 浩洋 10:18 原话要求改到公司 PC 做四点手拖，已改机：不再等家里电脑主屏空出，也不再用家里这台做这次核验。
- 公司 PC 此时已解锁，但主屏前台是他自己的 Grok Bot 窗口（正开着与 AI 应用专家的这次对话），按既有裁定停住：不硬抢前台、不往主屏发键、不重问「方不方便」。
- 未派新一轮桌面手拖。EFFECT_3 新包 SHA256 `08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9` 仍待公司 PC 主屏空出后再由 Jarvis 派新工作目录核验。
- 未过四点不交包，不先改启动器。

## 预检现场（2026-11-30 10:22:54）

只在公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`，主机名 WIN-GBFB1H6D049，Administrator）。ListMachines 时在线。未解锁操作、未向主屏发键、未抢前台。未改 Mac，未 resume Codex，未用旧包 `de60ea68…`，未在公司 PC 开 Codex 实现。

- 10:20 仍可见 LogonUI.exe PID 66460；父端 10:21:51 再核时 LogonUI 已不在。10:22:54 预检 LogonUI_count=0。
- 无 Wow/Warcraft 游戏进程。战网窗口当时是最小化。
- idle_ms=68750（约 68.8 秒）。空闲毫秒不能当作可取前台的许可。
- 只有一块主屏 DISPLAY1 2560×1440，X=0，无副屏。
- 前台：Grok Bot「Grok Bot」pid 20436，rect=1273,0,2567,1399，primary_overlap_frac=0.4884。画面右侧一半是这次与 AI 应用专家的对话（可见「放公司PC上做啊」）；左侧是桌面壁纸与图标。
- 飞书、Chrome、Gemini、ChatGPT、NewBeeBox、战网当时均为最小化。

依据：
- 公司电脑工作目录（新建，未覆盖家里预检）：`C:\Users\Administrator\Documents\Codex\2026-11-30\006_effect3_company_precheck_1022\`
- 盒上目录：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3_effect_3/desktop_precheck_company_20261130_1022/`
- 主屏截图 `precheck_screens_0_x0_y0_2560x1440.png` SHA256 `8c424722d81cd3894f832e279982bd244e9b66c59a9ec9b92e225c32f0a00ddf`（650563 字节）
- `precheck.log` SHA256 `84171f6adbf1b1e383611f2b28d60e759fbb8fe40eb73b806d23cf04bb82e0e5`（3866 字节）
- `window_inventory.txt` SHA256 `6971747794ff84d8406919d88a9564bcc2f1234bd7041640a1f97f08ac30313b`（2264 字节）
