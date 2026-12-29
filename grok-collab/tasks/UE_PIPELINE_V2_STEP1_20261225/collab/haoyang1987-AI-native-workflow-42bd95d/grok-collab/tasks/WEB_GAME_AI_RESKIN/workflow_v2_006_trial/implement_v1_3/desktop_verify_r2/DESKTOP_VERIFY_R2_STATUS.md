# 006 v1.3 真实桌面手拖核验第 2 轮（不是能玩，也不是可交实拖）

写出时间：2026-11-29 01:09（Asia/Shanghai）
机位：家里电脑 `WIN-20261115RFX`（machineId `087ab802-b470-4619-a432-169f1d9776e8`），账户 Administrator。
官方包：`006_v1.3_playable.zip` 6338422 字节，盒上与家里电脑开工前复算 SHA256 均为
`fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`。
核验全程未改这个 zip，未动现网冻结与 CONFIG，未改启动器，未把包放到 Desktop，未覆盖第一轮 `desktop_verify/` 证据。

## 锁屏与环境

- 开工（00:59:15）、发键全程、收工（01:01:47）多次查询 `LogonUI.exe`，计数均为 0。截屏不是锁屏，也不是全黑。
- 主屏 `DISPLAY12` 2560×1440（X=0，主键）。副屏 `DISPLAY11` 2560×1440（X=−2560）。系统显示缩放约 150%。
- 开工前前台是 explorer / Program Manager，`Wow` 进程数为 0。副屏仍有哔哩哔哩 Chrome 与 Grok Bot，未关闭。
- 浏览器：本机桌面 Google Chrome `158.0.8127.37`（`C:\Program Files\Google\Chrome\Application\chrome.exe`）。独立 `--user-data-dir`（`chrome_profile_r2`），`--new-window`，非无头、非软件渲染、非 Codex 沙箱。
- 家里电脑仍无 `ffmpeg.exe`。主屏用本机 GDI 抓 12fps JPEG（1280×720），拷回盒后用盒上 ffmpeg 7.1.5 编码。这不是 Node 固定步取证。

## 启动方式

- 复用工作副本：`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\work\006_v1.3_playable\`（抽查 src 哈希与官方 zip 一致；zip 本身未改）。
- 临时本机回环服务：新脚本 `serve_tmp_r2.ps1`（Http 日志写到 `capture_r2`，未写入官方 zip，也未覆盖上轮 `serve_tmp.ps1`）。
- URL / 端口：`http://127.0.0.1:18066/`。未双击 `index.html`，未使用包内 LF+Python 的 `start.cmd`。
- 服务日志里对 `/`、`/src/main.ts`、Rapier、three、`/assets/k2/hero.glb`、`/assets/k2/survivor.glb`、`/audit/build`、CONFIG 快照等请求均为 200。未见 404。
- 就绪时游戏窗在主屏最大化（`rect=-7,-7,2568,1400`），系统前台进程即该核验 Chrome，标题为「006 裂巷救援 - Google Chrome」，地址栏为 `127.0.0.1:18066`，画布里可见标题场景「006 裂巷救援」。

## 是否看到游戏画面

**是，真实桌面 Chrome 出画。** 从 00:59:28 就绪截图到 01:00:06–01:00:47 手拖时段，再到录像结束（约 100 秒、1200 帧），主屏一直是该回环页面和 9:16 画布：院子、牌楼、仓棚、红黑格子衫英雄、A 房白衣幸存者都在。出画不等于按键已生效，也不等于能玩或可交实拖。

## 手拖过程（只写实际看见的）

发键前再次确认：LogonUI=0，前台仍是上述 Chrome 窗。随后在主屏中心（1280,720）点了一次，并按计划发出：空格约 10 秒、W 约 2.3 秒、空格约 8 秒、空格+W 约 4 秒、再空格约 8 秒、W 约 4 秒、D 约 0.8 秒。全程未再调用 `SetForegroundWindow`。系统前台一直保持该核验 Chrome，直到录像结束后才关掉核验 profile 的 Chrome 与临时服务。没有魔兽或其他全屏程序抢前台，也没有中途停键。

但是，从关键截图、抽帧和像素对比看，**角色没有走进、链条没有甩开**：

- 开局、所谓“转圈结束”、“走到 A-front”、“甩动”、“砸墙后”、“进房”、“最终”等截图里，英雄都还停在牌楼南侧院子里，面向牌楼，铁球一直在脚边。
- A 房门洞仍是完好的栏/墙，没有破口，没有进房。
- HUD 一直是金币 0、砖 0/8、救援 0/3。
- 逐帧抽样（`frame_0060` / `0120` / `0300` / `0450` 等）同样是这个开局构图。
- 像素对比在英雄、球边缘、A 房幸存者和门洞内角色附近有局部差异（最大通道差可达数百），位置没有发生走位级别的变化，更像待命姿态/抗锯齿/阴影，不能写成挥链转圈或位移。
- 盒上 ffmpeg 编码统计也可侧面印证：P/B 帧 skip 约 98%，100 秒 1280×720 视频码率仅约 128 kb/s，画面基本静止。

因此：按键操作已经发出，系统前台也一直是游戏 Chrome 窗，但这次桌面画面里看不见走位和甩链。一个可核对的原因是：9:16 画布实际在主屏右侧（内容大约在 x=1369–2470），发键前的点击落在主屏中心 1280,720，落在左侧黑边而不是画布上。地址栏全程仍是 `127.0.0.1:18066`，没有被键入字符，所以这些键也没有进地址栏。不能确定页面/画布是否取得了可收键的焦点。这不是锁屏，也不是服务 404。

收工后再次只读查看机位：LogonUI 仍为 0，Wow 仍为 0，但前台已是副屏上的 Grok Bot（`fg_rect=-859,0,6,1398`）。按裁定没有再抢前台、没有向主屏补发键、没有立刻重开一轮。

## 四点观察（只写实际看见的）

1. **人带着链转：没看到。**  
   全程只能看到开局姿态：英雄停在院子里，球在脚边。没有看到躯干、持链手臂和脚步跟着转完一整圈，也不能写成“只有铁链在转”——因为铁链本身也没有甩起来。此项未在本轮桌面打满。

2. **甩动有份量：没看到。**  
   没有看到链的弧，球没有离开脚边甩开，更没有打到 A-front。不要把这一轮写成甩动已验。

3. **走到 A-front，加强甩动砸开墙，从同一破口进房：没看到。**  
   英雄没有走到牌楼门洞南侧。A-front 栏/墙全程完好，没有震裂或崩开，没有从破口进房。此项未通过。不得用 Node 固定步代替。

4. **角色是 K2 外观：可见画面里是的。**  
   英雄为红黑格子衫，A 房内有白衣幸存者，牌楼门洞后还有一名格子衫角色。仓棚、地面、墙面是带纹理的正式材质，不是整屏纯色低模。此项按这次出画画面可以确认。

## 证据路径（盒上）

目录：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3/desktop_verify_r2/`  
家里电脑抓帧目录（未清掉旧的 `capture`）：`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\capture_r2\`

- `01_chrome_ready.png`  SHA256 `b5caf30f7591090b5e100e72448a3054a18b024f5b08d06eaa8b02d1ca2fa45d`  (1244298 字节) — 发键前出画，地址栏 `127.0.0.1:18066`，标题「006 裂巷救援」
- `03_spawn_spin.png`  SHA256 `aaa8c49851bdad2c15e41dd043c63a071bfb3dbecea2ef68ae2170e17d026fe9`  (1243299 字节) — 计划中的转圈中段，人仍在院子、球在脚边
- `03b_spawn_spin_end.png`  SHA256 `ecf98738134674dd717e8f92effa2b590f3d6eefb19757ff3c58696ca2dd7629`  (1243383 字节)
- `05_at_afront.png`  SHA256 `5732ae450ba71ce896bc0cf2cdef4dd2dec5fe8d54964da3e960394617386e4a`  (1244210 字节) — 计划中已走到 A-front，实际人仍在院子
- `06_afront_swing.png`  SHA256 `0462e619019e07bb90eb21d831f7cdc2bfad38750abc41e0099dfe1419ef20e6`  (1243291 字节)
- `08_after_hits.png`  SHA256 `a788c2c00a04e748b5f7807f15a6b7627ef8fcf1218245c16b07336059073bc7`  (1244723 字节) — 门洞仍完好
- `09_walk_into_room.png`  SHA256 `5005aa11dd48d0d40657c8b3874f5ec335e56673df26476842a206b3cd587268`  (1243129 字节)
- `10_inside_room.png`  SHA256 `2b0c48df6a2f4402fae44b89a3debc510ad0faaa90d86b32ebab5dd09e844f5a`  (1244438 字节) — 文件名按计划命名，画面里人并未进房
- `11_final.png`  SHA256 `618f85c5209d6437c02dc896d3518dbcd48d717b6d2ad23a94a370416a26740a`  (1244328 字节)
- `desktop_play_r2.mp4`  SHA256 `806556d1cb1c4174d2ea98a3f03c590c72b7a28bd7576f6c78c4323ad7895bfd`  (1604607 字节) — 全部 1200 帧按 12fps 编码，100 秒，1280×720
- `desktop_play_r2_key_window.mp4`  SHA256 `cc1fa9403e9882311c458a8e0ad38188d2d805e6c410ed872ebf2f0172856a8b`  (816343 字节) — 前 576 帧（约 48 秒，覆盖发键时段）
- `frames_gdi_r2.zip`  SHA256 `f134852e80ea82bde20de6f756d4e57cd16a5e1c5247dbdb4c445bcbd4f0be58`  (72882419 字节) — 全部 1200 帧 JPEG
- `start.log`  SHA256 `228853a2113bfa356666da0bf0980cf904e7c3d4df668acfa9ecbd952a4cfbd4`  (2573 字节)
- `play.log`  SHA256 `9b1c738edbc23d1e3180db7ee57e11d31788807acc7149f746d03f1a188d3dbe`  (7249 字节)
- `server.log`  SHA256 `19198c1939384af3238b9478c221c5e1fa4111a58687a9ae7dda13cead8e1938`  (2470 字节)
- `server-status.json`  SHA256 `92e4f5493c622fb0e2a28facfa8920f1f25e0e0af994e3bd3236394a8c4423a6`  (251 字节)
- 完整哈希表：`EVIDENCE_SHA256.txt`
- 像素对比辅助图在 `analysis/`（contact / diff），只用于核对“画面有没有走位”，不是正式四点通过的证据。

`play.log` 里的 `PLAY_RESULT=RAN` 只表示脚本把按键序列跑完且未因锁屏/丢前台中止，**不表示四点已打满**。

家里电脑工作目录仍保留（未删文件）：
`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\`

## 结论（给父端）

- 官方 zip SHA 仍为 `fedc7782…`，字节未改。
- 家里电脑未锁屏。真实桌面 Chrome 158 能打开 `http://127.0.0.1:18066/` 并出画；资产 200，不是 404。
- 本轮在真实桌面里再次确认了 K2 外观（格子衫英雄、白衣幸存者、带纹理场景）。
- 本轮没有在真实桌面里看到人带着链转整圈、甩动打到 A-front、砸开墙或从破口进房。主屏没有被全屏游戏抢走，系统前台也一直是该 Chrome 窗，但发出的 WASD/空格没有在画面上体现为走位或甩链。
- 收工后前台已是副屏 Grok Bot，未再抢前台重试。
- 官方口径保持：这不是能玩，也不是可交实拖。
