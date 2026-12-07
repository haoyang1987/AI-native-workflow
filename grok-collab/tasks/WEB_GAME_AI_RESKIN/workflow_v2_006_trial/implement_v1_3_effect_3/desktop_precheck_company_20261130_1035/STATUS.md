# STATUS_DESKTOP_PRECHECK_COMPANY_20261130_1035

时间均为 Asia/Shanghai。本文件只报告 2026-11-30 10:35 对公司 PC 的一次只读预检。未开手拖，未取前台，未发键，未开本轮 Chrome，未覆盖 10:22 / 08:19 / r11 / r10 证据，也未改官方包。

用词：第 1 点障碍一律写「左侧长凳」。派发里的用词笔误以「左侧长凳」为准。

## 结论

- **PLAY_RESULT=NOT_RUN**（只读预检后停住，未开本轮 Chrome，未出画）。
- 四点无法判断。不得把 EFFECT_3 离线转圈写成已手拖打满，也不得对旧包 `de60ea68…` 再拖。
- 既有裁定不变：浩洋 10:18 已改到公司 PC；家里电脑不再做这次核验。公司 PC 此时仍解锁，但主屏前台仍是他自己的 Grok Bot（与 10:22 同一 pid、同一矩形、主屏重叠约 0.4884）。按既有裁定停住：不硬抢前台、不往主屏发键、不重问是否方便。
- 未把包交给浩洋，未先改启动器。

## 预检现场（2026-11-30 10:35:32）

只在公司 PC BJQJPC-0853（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`，主机名 WIN-GBFB1H6D049，Administrator）。ListMachines 时在线。未做解锁操作。未改 Mac，未 resume Codex，未在公司 PC 开 Codex 实现，未动家里电脑。

- LogonUI_count=0。无 Wow/Warcraft 游戏进程。战网、飞书、Chrome、Gemini、ChatGPT、NewBeeBox 当时为最小化。
- idle_ms=597063（约 597 秒）。空闲毫秒不能当作可取前台的许可。
- 只有一块主屏 DISPLAY1 2560×1440，X=0，无副屏。
- 前台：Grok Bot pid 20436，title=Grok Bot，rect=1273,0,2567,1399，primary_overlap_frac=0.4884。与 10:22:54 预检为同一窗口位置。
- Chrome 158.0.8127.37 可用；另有 Edge 158.0.4370.45。端口 18066–18071、9222–9223 空闲。
- 本次 `CopyFromScreen` 返回 “The handle is invalid”，未能写出新的主屏截图（控制台会话仍为 Active）。因此本轮画面以窗口清单与 10:22 已核主屏截图（同一前台几何）对照，不以脚本自动结果开拖。

依据：
- 公司电脑工作目录（新建，未覆盖 10:22）：`C:\Users\Administrator\Documents\Codex\2026-11-30\006_effect3_company_precheck_1035\`
- 盒上目录：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3_effect_3/desktop_precheck_company_20261130_1035/`
- `precheck.log`、`window_inventory.txt`
- 10:22 主屏对照：`../desktop_precheck_company_20261130_1022/precheck_screens_0_x0_y0_2560x1440.png` SHA256 `8c424722d81cd3894f832e279982bd244e9b66c59a9ec9b92e225c32f0a00ddf`（650563 字节）

EFFECT_3 新包 SHA256 `08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9`（6339129 字节）仍待公司 PC 主屏空出后再由 Jarvis 派工作目录手拖。盒上已有只读副本：`desktop_verify_company_r1/official/006_v1.3_effect_3_playable.zip`（已核同一 SHA，本轮未写入该 zip）。
