# 006 v1.3 真实桌面手拖核验第 4 轮（不是能玩，也不是可交实拖）

写出时间：2026-11-29 01:53（Asia/Shanghai）
机位：家里电脑 `WIN-20261115RFX`（machineId `087ab802-b470-4619-a432-169f1d9776e8`），账户 Administrator。
官方包：`006_v1.3_playable.zip` 6338422 字节，盒上与家里电脑开工前及收工后复算 SHA256 均为
`fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`。
核验全程未改这个 zip，未动现网冻结与 CONFIG，未改启动器，未把包放到 Desktop，未覆盖
`desktop_verify/`、`desktop_verify_r2/`、`desktop_verify_r3/`。未 resume、未另开实现会话。
未向 Jarvis 或浩洋发过程消息。

脚本结果码 `PLAY_RESULT=RAN` **不表示四点打满**，也不单独构成内容已判失败。见下文：切回后窗口被还原、指针坐标落到窗外、PowerShell 函数输出把“无位移 / 已中止”误判成继续。

## 锁屏与环境

- 开工只读检查（01:42:05）、启动（01:46:45–01:46:59）、手拖开始（01:48:12）到收工（01:48:19）多次查询 `LogonUI.exe`，计数均为 0。截屏不是锁屏，也不是全黑。收工时 `LogonUI_end=0`。
- 主屏 `DISPLAY12` 2560×1440（X=0，主键）。副屏 `DISPLAY11` 2560×1440（X=−2560）。系统显示缩放约 150%。
- 开工前系统前台是副屏上的 Grok Bot（`fg_rect=-859,0,6,1398`，midX=−426，pid=8504）。`Wow` 进程数为 0。主屏没有全屏程序占用。`IDLE_RESULT=IDLE_OK`。
- 副屏仍有哔哩哔哩 Chrome 与 Grok Bot。切窗只切了焦点，没有在里面打字，没有关窗。
- 浏览器：本机桌面 Google Chrome `158.0.8127.37`（`C:\Program Files\Google\Chrome\Application\chrome.exe`）。独立 `--user-data-dir`（`chrome_profile_r4`，未动用户资料，也未覆盖 r1/r2/r3 的 profile），`--new-window`，非无头、非软件渲染、非 Codex 沙箱。
- 家里电脑仍无 `ffmpeg.exe`。主屏用本机 GDI 抓 12fps JPEG（1280×720），拷回盒后用盒上 ffmpeg 7.1.5 编码。这不是 Node 固定步取证。

## 启动方式

- 复用工作副本：`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\work\006_v1.3_playable\`（zip 本身未改）。
- 临时本机回环服务：新脚本 `serve_tmp_r4.ps1`（Http 日志写到 `capture_r4`，未写入官方 zip，也未覆盖上轮 `serve_tmp_r3.ps1` / `serve_tmp_r2.ps1` / `serve_tmp.ps1`）。
- URL / 端口：`http://127.0.0.1:18066/`。开工前 18066–18068 均空闲，本轮用 18066。未双击 `index.html`，未使用包内 LF+Python 的 `start.cmd`。
- 服务日志里对 `/`、`/src/main.ts`、Rapier、three、`/assets/k2/hero.glb`（1246672 字节）、`/assets/k2/survivor.glb`（4347124 字节）、`/audit/build`、CONFIG 快照等请求均为 200。未见 404。
- 就绪时游戏窗在主屏最大化（`rect=-7,-7,2568,1400`），与第 2、第 3 轮同一最大化布局。系统前台进程即该核验 Chrome，标题为「006 裂巷救援 - Google Chrome」。`START_RESULT=READY`。

## 是否看到游戏画面

**是，真实桌面 Chrome 出画。** 从 01:46:59 就绪截图 `01_chrome_ready.png`，到点击画布、切窗期间的主屏截图，主屏一直是该回环页面和右侧 9:16 画布：院子、牌楼、仓棚、红黑格子衫英雄、A 房白衣幸存者都在。HUD 一直是 0 / 0/8 / 0/3。出画不等于指针已生效，也不等于能玩或可交实拖。

切回焦点后，游戏窗被还原成 1280×720（见下一节），画面仍在，但布局已不再是原先那份最大化 9:16。

## 点击是否落到画布

发键/指针前确认：LogonUI=0，前台仍是上述主屏最大化游戏 Chrome 窗。随后点了物理坐标 **`(1919, 1000)`**，没有点 `1280,720`，也没有点左侧黑边、地址栏或浏览器壳。

- 点击落点像素为 **RGB (180, 153, 104)**，是院子空地的土黄色，不是黑边 (23, 26, 27)。该点与黑边的通道距离为 157。x=1919 落在当时画布范围 x=1369–2470 内。`on_canvas=True`。
- 点击后系统前台仍是该核验 Chrome，标题仍为「006 裂巷救援 - Google Chrome」，窗口仍在主屏最大化（`rect=-7,-7,2568,1400`）。
- 点击后顶栏截图 `02a_after_click_topbar.png` 里，地址栏仍是 **`127.0.0.1:18066`**，没有被键入字符。

## 切窗是否完成

**切窗动作完成，切回后前台仍是该核验 Chrome，地址栏仍是回环地址；但切回时窗口不再是最大化。**

- 切窗目标：已经开着的副屏 Grok Bot（pid=8504，`rect=-859,0,6,1398`）。`set_focus_side=True`。切过去时主屏截图 `02b_during_focus_switch.png` 仍是最大化的游戏窗（副屏窗口不在主屏上），地址栏仍是 `127.0.0.1:18066`。没有在 Grok Bot 里打字，没有关窗。
- 随即切回该核验 Chrome：`set_focus_back=True`。切回后前台 pid=27552、名称 chrome、标题「006 裂巷救援 - Google Chrome」，`switchback_title_loopback_or_game=True`，`switchback_fg_midX=640`（仍在主屏），`Test-GameForeground` 通过。顶栏 `02c_after_switchback_topbar.png` 里地址栏仍是 **`127.0.0.1:18066`**，没有被键入字符。LogonUI 仍为 0，主屏没有被全屏游戏占用。
- **问题：切回时 `Set-WindowFocus` 调用了 `ShowWindow(SW_RESTORE=9)`，把已经最大化的游戏窗还原成启动时的 1280×720（`rect=0,0,1280,720`）。** `02c_after_switchback.png` 可见窗口控制按钮，以及窗口右侧和下方的桌面壁纸。此后物理坐标 `(1919, 1100)` / `(1919, 800)` / `(2200, 900)` 都落在这个 1280 宽窗口的右侧外面，不再是最大化布局下的画布内部。

## 指针探测怎么做的、前几秒是否已有走位或甩链

切回并确认前台后，按裁定做了指针探测，**不是只按空格**：

1. 走位探测：计划在摇杆区从 `(1919, 1100)` 按住拖到 `(1919, 800)`，保持 2.5 秒。日志写明 `pointer_down button=1 from=1919,1100 to=1919,800 hold_ms=2500`。但此时窗口已是 1280×720，这些坐标在窗外桌面上。拖动过程中脚本记到 **`ABORT during pointer move: lost foreground`**（按裁定松开指针，没有再抢前台）。实测画布差分：`maxd=26`，`pct_gt20=0.416`，`mean=0.548`，低于本轮沿用的位移门（mean≥4 或 pct≥8）。`03b_walk_probe_end.png` 里人仍停在牌楼南侧院子，铁球在脚边，门洞完好，HUD 仍是 0 / 0/8 / 0/3，与切回后构图几乎一样。
2. 甩动探测：计划在右 43% 空白处 `(2200, 900)` 按住 2.5 秒。因前台已丢失，脚本在按下前就 **`ABORT before pointer: lost_foreground_before_pointer`**，这次按住没有真正落到画布上。差分 `maxd=0` / `pct=0` / `mean=0`。右键对照探测因后续误判被跳过。

**因此：切窗后的指针探测，没有在原最大化 9:16 画布上完成一次有效的按住-拖动-保持。前几秒没有看到走位，也没有看到甩链。** 这不能写成“指针已落到画布且游戏无响应”，也不能写成“已经看到响应”。

根因有两层，都要写进记录，不要混成内容失败：

1. 切回焦点时 `ShowWindow(9)` 把游戏窗还原，随后指针坐标打到窗外桌面，前台丢失。
2. 脚本用 `L`（`Write-Output`）写日志，PowerShell 函数会把日志行连同 `$false` 一起当作返回值。`Hold-PointerSafe` 中止后仍被当成成功；`Test-MotionResult` 在位移门以下仍得到真值数组。于是日志里出现了自相矛盾的一行：`probe_motion=True walk=... False swing=... False`，并错误地写了 `MOTION_DETECTED`、继续四点流程、最后 `PLAY_RESULT=RAN` 和 `play_sequence_completed_without_focus_loss`。后面的转圈 / 北走 / 砸墙 / 进房调用全部在按下前就因丢失前台而中止，耗时约 1 秒，`05b` / `07` / `11` / `12_final.png` 与 `03b_walk_probe_end.png` 的 SHA256 完全相同。这些截图不能当作四点已做完。

按裁定，前几秒没有走位或甩链本应立刻停住取证，不应再空跑后续流程。这次空跑是脚本误判，不是又做了一轮有效手拖。收工时未再抢前台。

本轮键盘只作对照函数（空格扫描码 0x39）留在脚本里，**没有作为主探测执行**，也没有用键盘宣布无响应。

## 四点分项（只写实际看见的）

1. **人带着链转**：看不全 / 没看到。没有看到整圈脚步，也没有看到躯干或持链手臂跟着改向。人一直停在牌楼南侧院子。
2. **甩动有份量、打到 A-front**：没看到。链/球仍在脚边，没有看到甩开的链弧，也没有打到 A-front。
3. **走到 A-front、砸开墙、从同一破口进房**：没看到。人没有走到牌楼里侧可破墙，墙/门洞完好，没有进 A 房。HUD 全程 0 / 0/8 / 0/3。
4. **K2 外观**：看得见。最大化出画与点击后截图里，英雄是红黑格子衫，A 房里是白衣幸存者，不是整屏纯色低模。切回后的小窗里仍能认出同一套外观，只是窗口变小。

## 证据路径与 SHA256

盒上目录：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3/desktop_verify_r4/`
家里电脑工作目录（未删）：`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\capture_r4\`

关键文件（完整清单见 `EVIDENCE_SHA256.txt`）：

- 官方 zip SHA256 `fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`（6338422 字节）
- 短视频 `desktop_play_r4.mp4`：盒上 ffmpeg 7.1.5 编码，68 帧，约 5.67 秒，12 fps，1280×720，码率约 623 kb/s
- 全帧包 `frames_gdi_r4.zip`（68 张 JPEG）
- 家里电脑打包 `from_pc/capture_r4_bundle.zip`
- 关键截图：`01_chrome_ready.png`（出画，最大化）、`02a_after_click.png` / `_crop.png` / `_topbar.png`（点击后）、`02b_during_focus_switch.png`（切到副屏时主屏仍最大化）、`02c_after_switchback.png` / `_topbar.png`（切回后变为 1280×720，地址栏仍是 127.0.0.1:18066）、`03_before_pointer.png`、`03b_walk_probe_end.png`（走位探测结束，构图几乎未变）、`04_before_swing.png` / `04b_swing_probe_end.png`（与 03b 相同，甩动未真正按住）、`12_final.png`（与 03b 相同）
- 日志：`idle_check.log`、`start.log`、`start_status.json`、`server.log`、`play.log`、`record_frames.log`、`IDLE_RESULT.txt`、`START_RESULT.txt`、`PLAY_RESULT.txt`

## 时间（Asia/Shanghai）

- 01:42:05 只读确认：LogonUI=0，Wow=0，前台为副屏 Grok Bot，zip SHA 一致，端口 18066 空闲，`IDLE_RESULT=IDLE_OK`
- 01:46:45–01:46:59 启动临时服务与真实桌面 Chrome，就绪最大化出画，`START_RESULT=READY`
- 01:48:12 开始手拖：点击 (1919, 1000) 落在画布
- 01:48:14–01:48:16 切到副屏 Grok Bot 并切回；切回后窗口变为 1280×720，地址栏仍是 127.0.0.1:18066
- 01:48:16–01:48:17 指针走位探测在窗外丢失前台；甩动探测因前台已丢失未按下。位移门以下。
- 01:48:17–01:48:19 脚本误判后空跑后续阶段并收工，只关掉本轮 `chrome_profile_r4` 与 `serve_tmp_r4.ps1`，未动副屏窗口
- 01:53 盒上整理证据、编码 MP4、写本状态

## 结论（给父端）

第 4 轮在家里电脑真实桌面 Chrome 上再次出画，点击曾落到最大化画布内部，切窗也做完且切回后地址栏仍是 `127.0.0.1:18066`。但切回时窗口被还原成 1280×720，随后的指针探测没有打在原 9:16 画布上，也没有看到走位或甩链。四点 1–3 这轮都没看到；K2 外观可见。官方 zip 未改。还不能改启动器，不能把当前包交浩洋。这不是能玩，也不是可交实拖，也不能写成内容已判失败。是否另开新实现会话，由父端/Jarvis 再定；本执行器不自行判定、不静默重开。
