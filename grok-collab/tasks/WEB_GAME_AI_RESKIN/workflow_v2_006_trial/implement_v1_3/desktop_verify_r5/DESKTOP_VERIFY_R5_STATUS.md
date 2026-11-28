# 006 v1.3 真实桌面手拖核验第 5 轮（不是能玩，也不是可交实拖）

写出时间：2026-11-29 02:16（Asia/Shanghai）
机位：家里电脑 `WIN-20261115RFX`（machineId `087ab802-b470-4619-a432-169f1d9776e8`），账户 Administrator。
官方包：`006_v1.3_playable.zip` 6338422 字节，盒上与家里电脑开工前及收工后复算 SHA256 均为
`fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`。
核验全程未改这个 zip，未动现网冻结与 CONFIG，未改启动器，未把包放到 Desktop，未覆盖
`desktop_verify/`、`desktop_verify_r2/`、`desktop_verify_r3/`、`desktop_verify_r4/`。未 resume、未另开实现会话。
未向 Jarvis 或浩洋发过程消息。

脚本结果码 `PLAY_RESULT=ABORTED:NO_RESPONSE_AFTER_POINTER_PROBE` **不表示四点打满**，也不是「还没把指针打到最大化画布上就中止」。
含义是：切回后窗口仍保持最大化，指针已按本轮实际窗口重算并落到画布上，走位与甩动探测都按住做完了，前几秒没有看到走位或甩链，于是按裁定立刻停住取证，没有空跑转圈 / 北走 / 砸墙 / 进房。

## 锁屏与环境

- 开工只读检查（02:05:01、02:11:42）、启动（02:11:52–02:12:06）、手拖（02:12:22–02:12:45）多次查询 `LogonUI.exe`，计数均为 0。截屏不是锁屏，也不是全黑。收工时 `LogonUI_end=0`。
- 主屏 `DISPLAY12` 2560×1440（X=0，主键）。副屏 `DISPLAY11` 2560×1440（X=−2560）。系统显示缩放约 150%。
- 开工前系统前台是 explorer，`fg_rect=0,0,0,0`（桌面）。`Wow` 进程数为 0。主屏没有全屏程序占用。`IDLE_RESULT=IDLE_OK`。
- 副屏仍有哔哩哔哩 Chrome（pid=7048，标题含「哔哩哔哩」）与 Grok Bot（pid=8504）。切窗只切了焦点，没有在里面打字，没有关窗。收工后这两扇窗仍在。
- 浏览器：本机桌面 Google Chrome `158.0.8127.37`（`C:\Program Files\Google\Chrome\Application\chrome.exe`）。独立 `--user-data-dir`（`chrome_profile_r5`，未动用户资料，也未覆盖 r1/r2/r3/r4 的 profile），`--new-window`，非无头、非软件渲染、非 Codex 沙箱。
- 家里电脑仍无 `ffmpeg.exe`。主屏用本机 GDI 抓 12fps JPEG（1280×720），拷回盒后用盒上 ffmpeg 7.1.5 编码。这不是 Node 固定步取证。

## 启动方式

- 复用工作副本：`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\work\006_v1.3_playable\`（zip 本身未改）。
- 临时本机回环服务：新脚本 `serve_tmp_r5.ps1`（日志写到 `capture_r5`，未写入官方 zip，也未覆盖上轮 serve 脚本）。
- URL / 端口：`http://127.0.0.1:18066/`。开工前 18066–18068 均空闲，本轮用 18066。未双击 `index.html`，未使用包内 LF+Python 的 `start.cmd`。
- 服务日志里对 `/`、`/src/main.ts`、Rapier、three、`/assets/k2/hero.glb`（1246672 字节）、`/assets/k2/survivor.glb`（4347124 字节）、`/audit/build`、CONFIG 快照等请求均为 200。未见 404。
- 就绪时游戏窗在主屏最大化（`rect=-7,-7,2568,1400`，`IsZoomed=True`），与第 2、第 3 轮同一套最大化 9:16 布局。系统前台进程即该核验 Chrome（pid=14360），标题为「006 裂巷救援 - Google Chrome」。`START_RESULT=READY`。
- 启动阶段切焦点只用 SetForegroundWindow / BringWindowToTop / AttachThreadInput；若尚未最大化，只用 `SW_MAXIMIZE=3`，没有使用 `SW_RESTORE`。

## 是否看到游戏画面

**是，真实桌面 Chrome 出画。** 从 02:12:06 就绪截图 `01_chrome_ready.png`，到点击、切窗、指针探测和中止截图，主屏一直是该回环页面和右侧 9:16 画布：院子、牌楼、仓棚、红黑格子衫英雄、A 房白衣幸存者都在。HUD 一直是 0 / 0/8 / 0/3。出画不等于指针已生效后游戏就会走位，也不等于能玩或可交实拖。

## 点击是否落到画布

发键/指针前确认：LogonUI=0，前台仍是上述主屏最大化游戏 Chrome 窗。本轮按实际窗口扫描画布（x=1369–2471，y=90–1400），再按院子空地相对位置重算点击点，**没有沿用旧坐标作为未校验的落点**，也没有点 `1280,720` 或左侧黑边、地址栏、浏览器壳。

- 点击落点为物理坐标 **`(1920, 960)`**，像素为 **RGB (181, 153, 105)**，是院子空地的土黄色，不是黑边 (23, 26, 27)。该点与黑边的通道距离为 158。落在本轮画布范围内。`on_canvas=True`。
- 点击后系统前台仍是该核验 Chrome，标题仍为「006 裂巷救援 - Google Chrome」，窗口仍在主屏最大化（`rect=-7,-7,2568,1400`，`IsZoomed=True`）。
- 点击后顶栏截图 `02a_after_click_topbar.png` 里，地址栏仍是 **`127.0.0.1:18066`**，没有被键入字符。

## 切窗是否完成、切回后是否仍最大化

**切窗动作完成。切回时没有使用 `ShowWindow` / `SW_RESTORE` / 任何会改变最大化状态的 ShowWindow，只用 SetForegroundWindow / BringWindowToTop / AttachThreadInput。切回后窗口仍是最大化，不是 1280×720 还原窗。**

- 切窗目标：已经开着的副屏 Grok Bot（pid=8504，`rect=-859,0,6,1398`）。`set_focus_side=True`。切过去时前台变为 Grok Bot。主屏截图 `02b_during_focus_switch.png` 仍是最大化的游戏窗（副屏窗口不在主屏上），地址栏仍是 `127.0.0.1:18066`。没有在 Grok Bot 里打字，没有关窗。
- 随即切回该核验 Chrome：`set_focus_back=True`。切回后立刻读到的实际窗口为 **`rect=-7,-7,2568,1400`，`IsZoomed=True`**。前台 pid=14360、名称 chrome、标题「006 裂巷救援 - Google Chrome」，`switchback_title_loopback_or_game=True`，`switchback_fg_midX=1280`（仍在主屏），`Test-GameForeground` 通过。
- 顶栏 `02c_after_switchback_topbar.png` 里地址栏仍是 **`127.0.0.1:18066`**，没有被键入字符。该顶栏图与点击后顶栏 `02a_after_click_topbar.png`、确认最大化后顶栏 `02d_after_switchback_maximized_topbar.png` 的 SHA256 完全相同（`a69e63e247e5a4678edb3f4b739161df42e0ad12ff7b57859d9fd13381f776a0`）。
- `02c_after_switchback.png` 可见整屏最大化 9:16 布局，右侧没有露出桌面壁纸，窗口没有被还原成 1280×720。本轮无需再调用 `SW_MAXIMIZE`（窗口切回后本来就是最大化）；随后再次确认 `IsZoomed=True`，并按切回后的实际窗口重算了画布。
- LogonUI 仍为 0，主屏没有被全屏游戏占用。`switchback_maximized=True`。`focus_switch_done=True`。

## 指针坐标是否按实际窗口重算、是否打在画布上

切回并确认最大化后，按本轮实际窗口重算画布与指针，**没有沿用旧点 (1919, 1100) / (2200, 900) 作为未校验落点**：

- 本轮画布：`left=1369, top=90, right=2471, bottom=1400`（宽 1102，高 1310），右 43% 分界 x=1997。与第 2、第 3 轮最大化布局的左右范围一致。
- 走位：摇杆区按住从 **`(1920, 1059)`** 拖向牌楼到 **`(1920, 759)`**，保持 2500 ms。按下前抽样：起点 RGB (173, 144, 97)，终点 RGB (39, 57, 42)，均 `in_window=True`、`on_canvas=True`、不是黑边。
- 甩动（左键按住右 43% 空白处）：**`(2201, 860)`**，保持 2500 ms。按下前抽样 RGB (139, 112, 82)，在画布内、在窗口内、不是黑边，也避开了右下「10金币」地贴。
- 甩动对照（画布上按住右键）：**`(2101, 910)`**，保持 2500 ms。按下前抽样 RGB (149, 121, 90)，同样在画布与窗口内。
- 三次按住过程中前台一直是该核验 Chrome，窗口一直最大化，指针没有打到窗外，没有丢失前台。`valid_pointer_landed=True`。

## 指针探测怎么做的、前几秒是否已有走位或甩链

切回并确认最大化、重算坐标之后，按真实玩家方式做了指针探测，**不是只按空格**：

1. 走位探测：在摇杆区按住从 (1920, 1059) 拖到 (1920, 759)，保持约 2.5 秒。画布差分：`maxd=44`，`pct_gt20=0.056`，`mean=0.073`，低于本轮位移门（mean≥4 或 pct≥8）。`walk_probe_motion=False`。`03b_walk_probe_end.png` 里人仍停在牌楼南侧院子，面向牌楼，铁球在脚边，门洞完好，HUD 仍是 0 / 0/8 / 0/3。
2. 甩动探测：在右 43% 空白处 (2201, 860) 按住 2.5 秒。差分：`maxd=106`，`pct_gt20=0.285`，`mean=0.21`，仍低于位移门。`swing_probe_right43_motion=False`。截图里没有看到甩开的链弧，墙/门洞仍完好。
3. 右键对照：在画布 (2101, 910) 按住右键 2.5 秒。差分：`maxd=52`，`pct_gt20=0.083`，`mean=0.107`。`swing_probe_rbutton_motion=False`。人仍在院子，链/球仍在脚边。

**因此：切窗后窗口仍最大化，指针已落到实际 9:16 画布上，走位与甩动按住都真正做完了。前几秒没有看到走位，也没有看到甩链。** 按裁定立刻停住取证，没有再空跑转圈 / 北走 / 砸墙 / 进房，也没有写成 `MOTION_DETECTED` 或 `PLAY_RESULT=RAN`。收工时未再抢前台；随后只关掉本轮 `chrome_profile_r5` 与 `serve_tmp_r5.ps1`，未动副屏窗口。

本轮键盘只作对照函数留在脚本里，**没有作为主探测执行**，也没有用键盘宣布无响应。

第 3 轮提出的模拟冻结假设，这一轮已经在「窗口保持最大化、且有效指针落到正在运行的出画画布上」这一条件下做过探测。本轮看到的是：在该条件下，走位与甩动按住后画面里人没有走、链没有甩开。是否据此另开新实现会话，由父端/Jarvis 再定。

## 四点分项（只写实际看见的）

1. **人带着链转**：没看到。没有看到整圈脚步，也没有看到躯干或持链手臂跟着改向。人一直停在牌楼南侧院子。
2. **甩动有份量、打到 A-front**：没看到。链/球仍在脚边，没有看到甩开的链弧，也没有打到 A-front。
3. **走到 A-front、砸开墙、从同一破口进房**：没看到。人没有走到牌楼里侧可破墙，墙/门洞完好，没有进 A 房。HUD 全程 0 / 0/8 / 0/3。
4. **K2 外观**：看得见。最大化出画、点击后、切回后与中止截图里，英雄是红黑格子衫，A 房里是白衣幸存者，不是整屏纯色低模。

## 证据路径与 SHA256

盒上目录：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3/desktop_verify_r5/`
家里电脑工作目录（未删）：`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\capture_r5\`

关键文件（完整清单见 `EVIDENCE_SHA256.txt`）：

- 官方 zip SHA256 `fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`（6338422 字节）
- 短视频 `desktop_play_r5.mp4`：盒上 ffmpeg 7.1.5 编码，SHA256 `d8106c6b2472cab89085358889af979d7491c0fac5ad79f46030698f5463c1ab`，257 帧，约 21.42 秒，12 fps，1280×720，码率约 146 kb/s
- 全帧包 `frames_gdi_r5.zip` SHA256 `c49d45ca5cbef456b474ee596935da28b409e76d8227be6222d14898e9e6d8bb`（257 张 JPEG）
- 家里电脑打包 `from_pc/capture_r5_bundle.zip` SHA256 `a626fa4c8bdbea3302753d5be0eb1b90678a5c646571727972de98f2ed770030`
- 关键截图 SHA256：
  - `01_chrome_ready.png` `b495ab5d9e8862b8dfd13b4f81a0d81f4f98499b0503274219673cc569402ed7`（出画，最大化）
  - `02a_after_click.png` `b08132fbcdc753781b1feefffb33c8a3f2c283e2a8c05b5dd285667d7beabbf7` / `_crop.png` / `_topbar.png`（点击后，地址栏 127.0.0.1:18066）
  - `02b_during_focus_switch.png`（切到副屏时主屏仍最大化）
  - `02c_after_switchback.png` `a8a6d7d1c1acdc83a1b3c17916fdae25c49f59d7c133f15b42fabb913835dc63` / `_topbar.png`（切回后仍为最大化 9:16，地址栏仍是 127.0.0.1:18066）
  - `02d_after_switchback_maximized.png` `25b55fba1e41f944ea5d2bb33880e61a2ffbf54301bba80b02b5cf1d78fc755d`
  - `03_before_pointer.png` `564de8c05755163b98cd33cf3de4a1e30357afc31c0b6580d9010474787112ce`
  - `03b_walk_probe_end.png` `f9e9ca0f1f531698b3d40108f00574677f4fb861d384d4b49505f26b8902d91d`（走位按住结束，人仍在院子）
  - `04b_swing_probe_end.png` `1d0526894cbaf060998ac16e96c23207af3ec3c321b3f9571b5bbd8fb133398e`
  - `04e_swing_rbutton_end.png` `c13de2a3fc9f420ec3426d91fcb5396ca12a5f8f26f193c8ea170373d603a2ec`
  - `99_aborted.png` `ec6d538cd34b969b9a83fdd7b430a35fd4d622028f0e39dda606556235d217c3`（中止点，构图仍与切回后最大化画面同类：人在院子、球在脚边、门洞完好）
- 日志：`idle_check.log`、`start.log`、`start_status.json`、`server.log`、`play.log`、`record_frames.log`、`IDLE_RESULT.txt`、`START_RESULT.txt`、`PLAY_RESULT.txt`

## 时间（Asia/Shanghai）

- 02:05:01 只读确认：LogonUI=0，Wow=0，前台为 explorer / 桌面，zip SHA 一致，端口 18066 空闲
- 02:11:42 正式只读开工检查，`IDLE_RESULT=IDLE_OK`，Chrome 158.0.8127.37
- 02:11:52–02:12:06 启动临时服务与真实桌面 Chrome，就绪最大化出画，`START_RESULT=READY`，窗 `rect=-7,-7,2568,1400`，`IsZoomed=True`
- 02:12:22 开始手拖：按实际画布重算后点击 (1920, 960)，落在院子空地
- 02:12:24–02:12:26 切到副屏 Grok Bot 并切回（无 ShowWindow / 无 SW_RESTORE）；切回后窗口仍最大化，地址栏仍是 127.0.0.1:18066
- 02:12:27–02:12:32 走位探测在画布上按住拖向牌楼 2.5 秒，位移门以下，人未走
- 02:12:33–02:12:38 右 43% 空白处按住甩动 2.5 秒，位移门以下，未见甩链
- 02:12:38–02:12:44 画布上按住右键 2.5 秒，位移门以下，未见甩链
- 02:12:44 判定无走位、无甩链，中止取证，不空跑后续阶段，`PLAY_RESULT=ABORTED:NO_RESPONSE_AFTER_POINTER_PROBE`
- 02:12:45 收工：LogonUI=0，前台仍是该核验 Chrome 且仍最大化；随后只关掉本轮 profile 与临时服务，未动副屏窗口
- 02:16 盒上整理证据、编码 MP4、写本状态

## 结论（给父端）

第 5 轮在家里电脑真实桌面 Chrome 上再次出画。点击落到最大化画布内部 (1920, 960)。切窗完成，切回时没有使用 SW_RESTORE，窗口仍保持最大化 `rect=-7,-7,2568,1400`，地址栏仍是 `127.0.0.1:18066`。指针坐标已按该实际窗口重算，走位 (1920, 1059)→(1920, 759)、甩动 (2201, 860) 与右键 (2101, 910) 均抽样确认在窗口内、在画布上，并真正按住做完。前几秒没有看到走位或甩链。四点 1–3 这轮都没看到；K2 外观可见。官方 zip 未改，启动器未改，当前包不能交浩洋。这不是能玩，也不是可交实拖。

与第 4 轮不同：本轮已经满足「窗口保持最大化，且有效指针落到正在运行的出画画布上」这一检验条件，不是指针打到窗外或窗口被还原后的空结果。在该条件下，本轮没有看到走位或甩链。是否另开新实现会话，由父端/Jarvis 再定；本执行器不自行判定、不静默重开，也不自行改启动器或打新包。
