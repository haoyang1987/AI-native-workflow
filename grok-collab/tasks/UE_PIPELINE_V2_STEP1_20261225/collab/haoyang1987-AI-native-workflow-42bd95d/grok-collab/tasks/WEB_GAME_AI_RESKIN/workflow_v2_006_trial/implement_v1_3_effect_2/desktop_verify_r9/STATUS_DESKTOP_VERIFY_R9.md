# IMPLEMENT_v1_3_EFFECT_2 桌面手拖核验 r9 状态

以下时间均为 Asia/Shanghai（UTC+8）。本文件为新文件，不覆盖 `STATUS_IMPLEMENT_v1_3_EFFECT_2.md`（08:38 旧快照）或 `STATUS_IMPLEMENT_v1_3_EFFECT_2.md.mac_exit`。

## 结论（先读）

- **PLAY_RESULT=NOT_RUN。** 只表示本趟没有在真实桌面 Chrome/Edge 里出画，也没有做手拖。**不表示四点打满，也不等于 RAN。** 未宣称能玩，未把此包当正式包发给浩洋。
- 停因：启动当下先查三机。公司 PC 在线但仍锁屏（LogonUI.exe PID 66460，与今早 08:19 同一进程）；按裁定改看家里电脑。家里电脑在线、已解锁、前台是资源管理器「Program Manager」，上次输入到 11:23:27 约 11.9 分钟。但主屏（DISPLAY12，2560×1440）右侧有可见的飞书窗口，约占主屏面积 40.23%；副屏是哔哩哔哩 Chrome 与 Grok Bot。按裁定：用户主屏上有正在展示的工作窗口时，**不要抢前台、不要往主屏发键、不要解锁**，停住把现场交回。
- 因此：未拉起核验用 Chrome/Edge，未开临时回环服务，未把官方 zip 拷到 Windows，未解压工作副本，未向主屏发键，未取前台。
- 四点均为 **无法判断**，因为没有本趟真实出画或手拖静帧/视频。

## 机位选择（启动当下现场，不沿用旧结论）

1. **公司 PC BJQJPC-0853**（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）：已连接。11:19:30 与 11:20:35 两次只读探查均见 LogonUI.exe PID 66460（Console 会话 1，启动于 2026-11-27 22:07:13，与 `COMPANY_PC_STATUS_20261129T081914` 同一 PID）。判定仍锁屏。未解锁，未抢前台，未在公司 PC 开手拖。新收据：`COMPANY_PC_STATUS_20261129T112035.json`。
2. **家里电脑 WIN-20261115RFX**（machineId `087ab802-b470-4619-a432-169f1d9776e8`，账户 Administrator）：已连接，无 LogonUI，未锁屏。11:21:46 只读空闲检查：`idle_ms=616047`，前台 explorer / Program Manager，脚本 `IDLE_RESULT=IDLE_OK`（脚本把 Program Manager 当作空闲名）。11:21:48 主屏截图与 11:23:27 窗口清单随后纠正了这一脚本结论：主屏右侧飞书可见。未在家里电脑开 Codex 实现会话，未改家里电脑沙箱。新收据：`HOME_PC_STATUS_20261129T112327.json`。
3. **Mac HaoyangMacBook Pro**（machineId `1c4e281f-300d-4b31-ae1e-6f044a08cd59`）：已连接，但 11:20:08 仍锁屏（`IOConsoleLocked=Yes`，`CGSSessionScreenIsLocked=Yes`，锁定时间仍为 2026-11-27 21:13:50）。本趟裁定是 Windows 桌面手拖，未改去 Mac，未解锁。新收据：`MAC_STATUS_20261129T112008.json`。未覆盖 `MAC_PRECHECK.json`。

## 家里电脑主屏占用（停手原因）

- 显示器：主屏 `DISPLAY12` 2560×1440，原点 X=0；副屏 `DISPLAY11` 2560×1440，原点 X=-2560。
- 前台始终是 Program Manager（11:21:46 与 11:23:27），不是飞书。上次输入间隔在检查过程中从 616 秒增到 716 秒，说明本趟只读探查没有引入用户输入，现场也仍无新的键盘鼠标活动。
- 飞书（pid 18300，hwnd 67484）rect=`1079,223,2436,1316`，未最小化，非全屏，`is_fg=False`，主屏重叠比例 **0.4023**。主屏截图 `from_pc/idle_screens_1_x0_y0_2560x1440.png` 可见右侧飞书窗口、左侧壁纸与桌面图标。
- 副屏截图 `from_pc/idle_screens_0_x-2560_y0_2560x1440.png`：左侧哔哩哔哩 Chrome（pid 7048，rect `-2566,0,-847,1398`），右侧 Grok Bot（pid 8504，rect `-859,0,6,1398`）。
- `SystemSettings` / `ApplicationFrameHost`「设置」在 EnumWindows 里显示为可见且与主屏有约 27% 重叠，但 11:21:48 主屏截图左侧是壁纸和桌面图标，未见设置窗口，故按可能被 cloak、未实际绘制处理，不是停手的主因。战网已最小化。
- 未把核验 Chrome 最大化铺到主屏上（那会盖住飞书）。未往主屏发键。

## 是否真实出画

否。没有在真实桌面 Chrome 或 Edge 里打开工作副本，没有可见游戏画面，也没有空画布或软件渲染出画。家里电脑有 Chrome 158.0.8127.37，没有安装 Edge。Python 3 只有 Microsoft Store 占位符、没有真正的 `python.exe` / `py` 启动器；包内 `start.cmd` 为 LF 换行。这些只是预备观察，**不是**本趟停手原因。若之后主屏空闲获准继续，需另说明如何开临时回环服务（r8 曾在无 Python 时用 PowerShell TcpListener，文档根为工作副本）。

## 四点（与 PLAY_RESULT 分开写）

1. 人带着链转完整链弧，身体跟着转： **无法判断**。本趟无手拖、无转圈静帧或视频。
2. 握把发力甩开： **无法判断**。本趟无挥动静帧或视频。
3. 沿用已批双门（4 m/s、1.15 Ns，未改 CONFIG）砸开内侧北砖墙 **`B-front`**，并从同一破口进房： **无法判断**。未走到牌楼、内院、`A-back` 或 `B-front`，没有砸前/砸后或破口进房的本趟证据。不能把第 8 轮旧静帧或 `PLAY_RESULT=RAN` 写成这四点成立。
4. 继续用已可见的 v0.2 K2_SKIN： **无法判断**。本趟没有打开新包画面。

## 官方包与旧证据（未被改写）

现场复算盒上官方包 `/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3_effect_2/006_v1.3_effect_2_playable.zip`：SHA256 `de60ea68c820eba1404a0dad21148c20979ac4838a5e70259f85f277d1a6cc7f`，6338062 字节，与要求一致。本趟未写入该 zip，未把它拷到 Windows，未解压覆盖。旧包 `implement_v1_3/006_v1.3_playable.zip` 仍为 `fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`（6338422 字节）。新 EXIT `533e24415c7aaa8185076f63b8babb0f7b7cd5dbd2d0d5c02de349fee5aeb823`（5476 字节）、盒上旧 STATUS `4e11c7792a6db9d7be265cabb1792d254b2ca207fad8442aae47957e0d341b8f`、`.mac_exit` `7e79c01206063650d1260714b55490a2636625b391ce84002604689bbd6c15fa`、锁原件 `82d53e881724b9c3360d1664ea0c29ddaca667b76ef1c78aedc23c97c8227258`、`.mac_live` `cd8b67c448b2fe6cc8bedbb85ff8bb55299d3a3b14409f54fd965f7e54dae56c`、第 8 轮 `desktop_play_r8.mp4` `9be133e1e31d43eeeb5eee970012fd0bac46b23c84ec89e3ef6eaf0826e25fcb` 均仍与本趟开始时一致。`implement_v1_3/desktop_verify` 与 r2–r8 目录未覆盖。

## 件纪

- 未解锁（公司 PC、Mac 均未尝试解锁）。
- 未抢前台，未往主屏发键。
- 未 resume `01a224bc` / `01a223d1` / `01a2249e` / `01a224ac` 及更早会话，未开新实现会话，未自建例程。
- 未改 CONFIG，未改启动器，未写入官方 zip `de60ea68…`，未改写旧包 `fedc7782…`。
- 未在沙箱里重试出画，未用 Node 固定步代替桌面砸墙。
- 未删任何文件或目录。家里电脑仅新建工作目录并放入只读探查脚本与截图：`C:\Users\Administrator\Documents\Codex\2026-11-29\006_v1.3_effect_2_desktop_verify_r9\`（`scripts_r9`、`capture_r9`）。该目录未删。
- 未向浩洋发送过程或此包。

## 本趟新证据路径

见同目录 `EVIDENCE_SHA256.txt`（本 STATUS 写完后生成）。主要文件：

- `desktop_verify_r9/STATUS_DESKTOP_VERIFY_R9.md`（本文件）
- `desktop_verify_r9/COMPANY_PC_STATUS_20261129T112035.json`（effect_2 根目录亦有同名新文件，不覆盖旧收据）
- `desktop_verify_r9/HOME_PC_STATUS_20261129T112327.json`
- `desktop_verify_r9/MAC_STATUS_20261129T112008.json`
- `desktop_verify_r9/from_pc/idle_screens_0_x-2560_y0_2560x1440.png`
- `desktop_verify_r9/from_pc/idle_screens_1_x0_y0_2560x1440.png`
- `desktop_verify_r9/from_pc/idle_check.log`
- `desktop_verify_r9/from_pc/IDLE_RESULT.txt`
- `desktop_verify_r9/from_pc/window_inventory.log`
- `desktop_verify_r9/from_pc/window_inventory.txt`
- `desktop_verify_r9/scripts/idle_check_r9.ps1`
- `desktop_verify_r9/scripts/window_inventory_r9.ps1`

STATUS 写于 2026-11-29 11:25 Asia/Shanghai。
