# 006 v1.3 真实桌面手拖核验第 6 轮（不是能玩，也不是可交实拖）

写出时间：2026-11-29 02:42（Asia/Shanghai）
机位：家里电脑 `WIN-20261115RFX`（machineId `087ab802-b470-4619-a432-169f1d9776e8`），账户 Administrator。
官方包：`006_v1.3_playable.zip` 6338422 字节，盒上与家里电脑开工前及收工后复算 SHA256 均为
`fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`。
核验全程未改这个 zip，未动现网冻结与 CONFIG，未改启动器，未把包放到 Desktop，未覆盖
`desktop_verify/`、`desktop_verify_r2/`、`desktop_verify_r3/`、`desktop_verify_r4/`、`desktop_verify_r5/`。
未 resume `01a2227d` 及更早会话，未另开实现会话。未向 Jarvis 或浩洋发过程消息。

脚本结果码 `PLAY_RESULT=ABORTED:NO_RESPONSE_PAGE_FOCUS_NOT_CONFIRMED` **不表示四点打满**，也不是「内容已判失败」。
含义是：切回后窗口仍保持最大化，系统指针已按本轮实际窗口重算并落到画布几何范围内，走位与甩动探测都按住做完了，前几秒没有看到走位或甩链；CDP 已记到切回后 `document.hasFocus()=true` 以及 `window.blur` / `window.focus`，但页内画布监听全程没有收到任何 `pointerdown` / `pointerup`。因此第 6 轮第 5 条「最大化 + 页内焦点 + 画布已收到 pointerdown + 仍无走位/甩链」并未完整满足，不能把冻结假设写成已经在「指针落到正在运行的模拟上」这一条件下被证成或证伪。随后按裁定立刻停住取证，没有空跑转圈 / 北走 / 砸墙 / 进房。

## 关于两遍手拖

02:34:21–02:35:18 先跑过一遍启动与手拖。切窗方式、最大化窗口、落点和「未见走位/甩链」与后面正式取证一致，但 `play_r6.ps1` 当时把 CDP 助手点源在函数内部，函数返回后 `Save-CdpSnapshot` 不在作用域，切窗与探测期间的页内读数没有写下来。该遍证据已完整复制到家里电脑 `capture_r6_pass1/`（未删除任何文件），日志副本在本目录 `from_pc/pass1/`。随后把 CDP 助手改到脚本作用域，换用新的停录文件名 `STOP_RECORD_RUN2.txt` 和新的帧目录 `frames_run2/`（不删除 pass1 的 `STOP_RECORD.txt` 与 `frames/`），再跑了下面记录的正式取证遍。本状态与短视频、全帧包均对应该正式遍。

## 锁屏与环境

- 只读复核（02:27:11）以及正式遍启动（02:37:08）、手拖（02:37:37–02:38:01）多次查询 `LogonUI.exe`，计数均为 0。截屏不是锁屏，也不是全黑。收工时 `END_LogonUI=0`。
- 主屏 `DISPLAY12` 2560×1440（X=0，主键）。副屏 `DISPLAY11` 2560×1440（X=−2560）。系统显示缩放约 150%。
- 开工前系统前台是 Grok Bot（pid=8504，`fg_rect=-859,0,6,1398`，在副屏）。`Wow` 进程数为 0。主屏没有全屏程序占用。`IDLE_RESULT=IDLE_OK`。
- 副屏仍有哔哩哔哩 Chrome 与 Grok Bot。切窗只用真实鼠标点了 Grok Bot 标题栏中部（避开右侧按钮），没有在里面打字，没有关窗。收工后 Grok Bot（pid=8504）仍在，前台回到该窗；本轮核验 Chrome 与临时服务已按脚本只关掉 r6 profile / `serve_tmp_r6.ps1`。
- 浏览器：本机桌面 Google Chrome `158.0.8127.37`（`C:\Program Files\Google\Chrome\Application\chrome.exe`）。独立 `--user-data-dir`（`chrome_profile_r6`，未动用户资料，也未覆盖 r1/r2/r3/r4/r5 的 profile），`--new-window`，非无头、非软件渲染、非沙箱。远程调试端口 **9222**（`--remote-debugging-port=9222 --remote-debugging-address=127.0.0.1 --remote-allow-origins=*`）。
- 家里电脑仍无 `ffmpeg.exe`。主屏用本机 GDI 抓 12fps JPEG（1280×720），拷回盒后用盒上 ffmpeg 7.1.5 编码。这不是 Node 固定步取证。

## 启动方式

- 复用工作副本：`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\work\006_v1.3_playable\`（zip 本身未改）。
- 临时本机回环服务：`scripts_r6\serve_tmp_r6.ps1`（日志写到 `capture_r6`，未写入官方 zip）。
- URL / 端口：`http://127.0.0.1:18066/`。正式遍开工前 18066 空闲。未双击 `index.html`，未使用包内 LF+Python 的 `start.cmd`，未打开 `?audit=1`。未改磁盘上的页面源码。
- 服务日志对游戏资源请求为 200。页面标题为「006 裂巷救援」，`dataset.ready=yes`。
- 启动后窗口先是 1280×720 未最大化，脚本只用 `SW_MAXIMIZE=3` 拉到最大化（未用 SW_RESTORE）。就绪时 `chrome_rect=-7,-7,2568,1400`，`IsZoomed=True`，前台就是该核验 Chrome。`shot01_avg=83.78`，出画。

## 切窗方法（本轮与第 5 轮的差别）

本轮没有只用 `SetForegroundWindow` 把系统焦点切到副屏再切回。实际切法：

1. 用真实鼠标左键点击副屏 Grok Bot 标题栏中部 `(-513, 18)`（窗 `rect=-859,0,6,1398`，避开右侧关闭按钮；预采样 RGB=251,251,251）。
2. 切走成功：前台变为 Grok Bot（pid=8504）。`switch_method=title_bar_click`。未使用 Alt+Tab（标题栏点击已生效）。切走时未调用 ShowWindow / SW_RESTORE / SetForegroundWindow。
3. 再用真实鼠标左键点回游戏画布院子空地 `(1920, 960)`（按当时仍最大化的实际窗口重算，抽样 RGB=181,153,105，在窗口内、在画布上、不是黑边）。切回同样没有用 SetForegroundWindow 或 SW_RESTORE。

切回后：前台仍是该核验 Chrome（pid=11248），标题「006 裂巷救援 - Google Chrome」，地址栏仍是 `127.0.0.1:18066`（见 `02c_after_switchback_topbar.png`）。窗口仍最大化 `rect=-7,-7,2568,1400`，不必再 SW_MAXIMIZE。随后按该实际窗口重算画布：`canvas=1369,90,2471,1400`，甩动分界 `swing_split_x=1997`。

## 页内焦点与指针（CDP 只读 + 会话内监听）

调试端口 9222。页内监听只挂在本会话，不改磁盘源码。要求时点的原始读数见 `cdp_focus.json` 与 `page_events.log`。关键值如下（时间均为 Asia/Shanghai）：

| 时点 | 时间 | hasFocus | hidden | ready | visibilityState | eventCount | 新增页内事件 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 页面就绪 | 02:37:22.781 | True | False | yes | visible | 1 | hook_installed |
| 手拖开始、点击前 | 02:37:37.587 | True | False | yes | visible | 1 | （无新事件） |
| 点击画布后 | 02:37:38.607 | True | False | yes | visible | 1 | **仍无 canvas.pointerdown** |
| 切到 Grok Bot 时 | 02:37:41.117 | **False** | False | yes | visible | 2 | **window.blur**（02:37:40.228） |
| 点回画布后 | 02:37:42.337 | **True** | False | yes | visible | 3 | **window.focus**（02:37:41.495） |
| 确认仍最大化后 | 02:37:43.154 | True | False | yes | visible | 3 | （无新事件） |
| 指针探测后 | 02:38:00.693 | True | False | yes | visible | 3 | **仍无 canvas.pointerdown / pointerup** |
| 收工 final | 02:38:00.988 | True | False | yes | visible | 3 | 同上 |

补充：

- `document.hidden` 全程为 false。切到副屏窗口时，主屏上的游戏窗一直完整可见，这与第 5 轮观察到的现象一致；本轮可以确认页内仍然收到了 `window.blur`，并在点回后收到了 `window.focus`。系统前台是 Chrome 时，`hasFocus()` 在切回后为 true（地址栏有焦点时通常为 false，本轮切回后不是这种情况）。
- 画布 `getBoundingClientRect()`（CSS）：left≈912.875，top=0，right≈1647.125，bottom≈1305.33，内部分辨率 1080×1920。与物理画布 `1369–2471` 在 150% 缩放下对齐（734×1.5≈1101）。
- 第一次点击 `(1920, 960)` 发生时窗口已是前台且 `hasFocus()=true`，页内仍未记到 `pointerdown`。之后三次按住探测（走位、右 43% 甩动、右键甩动）同样未记到任何画布 pointer 事件。窗口级 blur/focus 监听是工作的，因此不能把「监听没挂上」当作这些指针事件缺失的解释。
- 因缺少画布 `pointerdown`，本轮不把第 5 条停判条件写成已经满足。

## 指针落点与探测（正式遍，均为本轮重算，未沿用旧坐标作为未核对外的落点）

- 首次点击 / 点回：`(1920, 960)`，RGB (181, 153, 105)，在窗口内、在画布上、不是黑边。
- 走位探测：摇杆区按住从 `(1920, 1059)` 拖向牌楼 `(1920, 759)`，2.5 秒。两端抽样分别 RGB (173,144,97) / (39,57,42)，均在画布上。位移门：maxd=44，pct_gt20=0.111，mean=0.105，判定无走位。`03b` 里人仍在院子南侧、球在脚边。
- 甩动探测（右约 43% 空白，避开「10金币」地贴）：按住 `(2201, 860)`，RGB (139,112,82)，2.5 秒。maxd=54，pct=0.049，mean=0.095，未见甩链。
- 画布上按住右键 `(2101, 910)`，RGB (149,121,90)，2.5 秒。maxd=79，pct=0.298，mean=0.225，未见甩链。
- 三次按住都真正做完，未丢前台，未打到窗外。HUD 仍为 0 / 0/8 / 0/3，门洞完好。

## 四点（只写看到的，不做推断）

1. 人带着链转身：本轮未见。
2. 甩动 / 打到 A-front：本轮未见甩链，门洞完好，未见破口。
3. 走到 A-front、砸开墙、从同一破口进房：本轮未见走位；人仍在院子、球在脚边，未进房。
4. K2 外观：可见（院子里的主角造型、房间内幸存者、牌楼与场景、HUD）。

## 时间线（正式遍，Asia/Shanghai）

- 02:27:11 只读复核：LogonUI=0，Wow=0，前台 Grok Bot 在副屏，主屏空闲，zip 校验通过，18066 空闲
- 02:37:08–02:37:22 启动临时服务与带 9222 调试端口的独立 profile Chrome，最大化后出画；CDP 挂钩成功，`page_ready` hasFocus=true、ready=yes
- 02:37:37 开始手拖：按实际画布重算后点击 (1920, 960)
- 02:37:40–02:37:42 真实鼠标点击 Grok Bot 标题栏再点回画布；切回后窗口仍最大化，地址栏仍是 127.0.0.1:18066；CDP 记到 blur 然后 focus，hasFocus 回到 true
- 02:37:43–02:38:00 走位、右 43% 甩动、右键甩动三次按住均在画布上做完，位移门以下；探测后仍无页内 pointerdown
- 02:38:00 判定无走位、无甩链，且画布未收到 pointerdown，中止取证，不空跑后续阶段，`PLAY_RESULT=ABORTED:NO_RESPONSE_PAGE_FOCUS_NOT_CONFIRMED`
- 02:38:01 收工：LogonUI=0，前台仍是该核验 Chrome 且仍最大化；随后只关掉本轮 profile 与临时服务；官方 zip 复算仍为 fedc7782…
- 02:41–02:42 盒上整理证据、编码 MP4、写本状态

## 关键哈希（盒上复算）

- 官方 zip：`fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`（6338422）
- 短视频 `desktop_play_r6.mp4`：`57e978be39a8b664b44afc9716f4a2983817d33707a73951dd4179238547922e`（264 帧 / 22.00 秒 / 12 fps）
- 全帧包 `frames_gdi_r6.zip`：`67f0f8fb846572dffdd40f058699bbc224cbe7ba49ecf88a8a8571b7b8ab140b`（16073486；家里电脑打包值相同）
- 家里电脑关键截图与日志包 `from_pc/capture_r6_key_shots.zip`：`dc12c38197fcc078aa1eeb8b68b7ba633712b4260f0e75fb2f08a632165174a0`（60848556）
- `cdp_focus.json`：`7341a7d00df74403f21861a82fdeeae7cf1093c4a63a0a25561d5c569aa3dccf`（21633）
- `page_events.log`：`bffff75cf02033376c03a4b68f6029a26d23a85b98f6ed3ec5acee7d79528859`（3108）
- `02a_after_click.png`：`5c3f1c6a6e99520761cce0e5deed4389db6c3f43519d5fe7a765d215da29de2e`
- `02c_after_switchback.png`：`b588eeea9233333137e21e36b5763f8181443f32db2d0ea88840d7795e556391`
- `02c_after_switchback_topbar.png`：`a69e63e247e5a4678edb3f4b739161df42e0ad12ff7b57859d9fd13381f776a0`
- `02d_after_switchback_maximized.png`：`60160ee074ba3024ed355b7f48bbaab13bdb98710cca3bbc6daa7483731a58c5`
- `03b_walk_probe_end.png`：`03bfa32e54ba7ced78e9e73bdc6d2280409a92d0e70cedf3a9025402bec38dff`
- `04e_swing_rbutton_end.png`：`b63ca2ef8a767c854e0cd5cb09c1628fa44c085fa1a87a027a66e3eb61ee664b`
- `99_aborted.png`：`ba1f93557c700552e90c104e76225f40f9b64a4abbc641ccf8307b2864b4164e`

完整清单见 `EVIDENCE_SHA256.txt`。证据根目录：
`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3/desktop_verify_r6/`

## 结论（给父端）

第 6 轮在家里电脑真实桌面 Chrome 上再次出画。点击落到最大化画布内部 (1920, 960)。切窗采用真实鼠标点击副屏 Grok Bot 标题栏，再真实鼠标点回游戏画布，没有使用 SW_RESTORE，也没有只用 SetForegroundWindow。切回后窗口仍保持最大化 `rect=-7,-7,2568,1400`，地址栏仍是 `127.0.0.1:18066`。指针坐标已按该实际窗口重算，走位、甩动与右键探测均抽样确认在窗口内、在画布上，并真正按住做完。前几秒没有看到走位或甩链。四点 1–3 这轮都没看到；K2 外观可见。官方 zip 未改，启动器未改，当前包不能交浩洋。这不是能玩，也不是可交实拖。

与第 5 轮相比，本轮把页内焦点测清了：切到副屏时游戏窗一直可见（`document.hidden` 仍为 false），但页内确实收到了 `window.blur`（`hasFocus()=false`）；点回画布后收到了 `window.focus`，之后 `hasFocus()=true`、`ready=yes`。与此同时，画布监听在首次点击以及三次按住探测中都没有收到 `pointerdown` / `pointerup`。因此还不能写成「指针已落到正在运行的模拟上」。是否改用更能送达页内 pointer 事件的输入方式，或是否另开新实现会话，由父端/Jarvis 再定；本执行器不自行判定、不静默重开，也不自行改启动器或打新包。
