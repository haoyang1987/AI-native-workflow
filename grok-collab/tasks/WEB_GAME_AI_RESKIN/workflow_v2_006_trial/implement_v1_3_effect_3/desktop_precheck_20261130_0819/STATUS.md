# STATUS_DESKTOP_PRECHECK_20261130_0819

时间均为 Asia/Shanghai。本文件只报告 2026-11-30 08:19 的一次只读预检。未开手拖，未取前台，未发消息给浩洋，未覆盖 r11 / r10 / 官方包。

## 结论

- **PLAY_RESULT=NOT_RUN**（只读预检后停住，未开本轮 Chrome，未出画）。
- 主屏仍被他自己的窗口占用，按既有裁定停住：不取前台、不铺核验窗、不再问他是否方便、本轮不再复查。
- 未派新一轮桌面手拖。EFFECT_3 新包 SHA256 `08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9` 仍待主屏空出后再由 Jarvis 派新工作目录核验。

## 预检现场（2026-11-30 08:19:30）

只在家里电脑 WIN-20261115RFX（machineId `087ab802-b470-4619-a432-169f1d9776e8`，Administrator）。ListMachines 时在线。未解锁、未向主屏发键、未抢前台。未改 Mac，未 resume Codex，未用旧包 `de60ea68…`。

- 未锁屏（LogonUI=0）。无 Wow/Warcraft 游戏进程（仅有战网启动器窗口）。
- idle_ms=28370796（约 7.9 小时）。空闲毫秒不能当作可取前台的许可。
- 前台：Battle.net「战网」pid 9180，rect=710,136,2310,1136，primary_overlap_frac=0.434。与 2026-11-29 15:50 r11 预检为同一窗口位置。
- 主屏 DISPLAY12 2560×1440 X=0：左侧为壁纸与桌面图标；右侧大半是战网，页面为《魔兽世界：无垠》（可见「游戏可升级」）。
- 副屏：哔哩哔哩 Chrome 与 Grok Bot（未作为本次停手依据，主屏画面为准）。飞书、NewBeeBox 当时为最小化。

依据：
- 家里电脑工作目录（新建，未覆盖 r11）：`C:\Users\Administrator\Documents\Codex\2026-11-30\006_effect3_precheck_once\`
- 盒上主屏截图：`precheck_screens_1_x0_y0_2560x1440.png` SHA256 `e85388a1345ec48e830b3dec3795f95138e7aab90de2f2ef76414eeca6cd48a0`（3078038 字节）
