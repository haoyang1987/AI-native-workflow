# 006 v1.3 真实桌面手拖核验第 3 轮（不是能玩，也不是可交实拖）

写出时间：2026-11-29 01:27（Asia/Shanghai）
机位：家里电脑 `WIN-20261115RFX`（machineId `087ab802-b470-4619-a432-169f1d9776e8`），账户 Administrator。
官方包：`006_v1.3_playable.zip` 6338422 字节，盒上与家里电脑开工前复算 SHA256 均为
`fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`。
核验全程未改这个 zip，未动现网冻结与 CONFIG，未改启动器，未把包放到 Desktop，未覆盖第一轮 `desktop_verify/` 与第二轮 `desktop_verify_r2/`。未 resume、未另开实现会话。

## 锁屏与环境

- 开工只读检查（01:19:52）、启动（01:21:52）、发键前（01:22:20）、探测结束到收工（01:24:26–01:24:27）多次查询 `LogonUI.exe`，计数均为 0。截屏不是锁屏，也不是全黑。
- 主屏 `DISPLAY12` 2560×1440（X=0，主键）。副屏 `DISPLAY11` 2560×1440（X=−2560）。系统显示缩放约 150%。
- 开工前系统前台是副屏上的 Grok Bot（`fg_rect=-859,0,6,1398`，midX=−426）。`Wow` 进程数为 0。主屏没有全屏程序占用。副屏仍有哔哩哔哩 Chrome 与 Grok Bot，未关闭、未去点副屏。
- 浏览器：本机桌面 Google Chrome `158.0.8127.37`（`C:\Program Files\Google\Chrome\Application\chrome.exe`）。独立 `--user-data-dir`（`chrome_profile_r3`，未动用户资料，也未覆盖 r2 的 `chrome_profile_r2`），`--new-window`，非无头、非软件渲染、非 Codex 沙箱。
- 家里电脑仍无 `ffmpeg.exe`。主屏用本机 GDI 抓 12fps JPEG（1280×720），拷回盒后用盒上 ffmpeg 7.1.5 编码。这不是 Node 固定步取证。

## 启动方式

- 复用工作副本：`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\work\006_v1.3_playable\`（zip 本身未改）。
- 临时本机回环服务：新脚本 `serve_tmp_r3.ps1`（Http 日志写到 `capture_r3`，未写入官方 zip，也未覆盖上轮 `serve_tmp_r2.ps1` / `serve_tmp.ps1`）。
- URL / 端口：`http://127.0.0.1:18066/`。开工前端口空闲。未双击 `index.html`，未使用包内 LF+Python 的 `start.cmd`。
- 服务日志里对 `/`、`/src/main.ts`、Rapier、three、`/assets/k2/hero.glb`、`/assets/k2/survivor.glb`、`/audit/build`、CONFIG 快照等请求均为 200。未见 404。
- 就绪时游戏窗在主屏最大化（`rect=-7,-7,2568,1400`），与第 2 轮同一最大化布局。系统前台进程即该核验 Chrome，标题为「006 裂巷救援 - Google Chrome」。启动阶段没有再点主屏中心 `1280,720`（该点仍是左侧黑边）。`START_RESULT=READY`。

## 是否看到游戏画面

**是，真实桌面 Chrome 出画。** 从 01:22:06 就绪截图，到点击画布、探测输入、收工前的 `99_aborted.png`，主屏一直是该回环页面和右侧 9:16 画布：院子、牌楼、仓棚、红黑格子衫英雄、A 房白衣幸存者都在。出画不等于按键已生效，也不等于能玩或可交实拖。

## 点击是否落到画布

发键前再次确认：LogonUI=0，前台仍是上述主屏最大化游戏 Chrome 窗。随后按裁定点了物理坐标 **`(1919, 1000)`**，没有点 `1280,720`，也没有点左侧黑边、地址栏或浏览器壳。

- 点击落点像素为 **RGB (180, 153, 104)**，是院子空地的土黄色，不是黑边 (23, 26, 27)。该点与黑边的通道距离为 157。x=1919 落在画布范围 x=1369–2470 内。`on_canvas=True`。
- 同一张图里，主屏中心 (1280, 720) 仍是黑边 (23, 26, 27)，可对照。
- 点击后系统前台仍是该核验 Chrome，标题仍为「006 裂巷救援 - Google Chrome」，窗口仍在主屏（`rect=-7,-7,2568,1400`）。
- 点击后顶栏截图 `02a_after_click_topbar.png` 里，地址栏仍是 **`127.0.0.1:18066`**，没有被键入字符。探测结束与收工截图里地址栏同样如此。
- 说明：`play.log` 里有一行 `address_or_title_still_loopback_or_game=False`，这是脚本文件 UTF-8 与 Windows PowerShell 默认编码不一致，导致脚本里的中文正则没有匹配到真实窗口标题；以截图和 Win32 读到的标题为准，不能根据这一行写成地址栏被改写。

## 前几秒探测：没有走位，也没有甩链（因此提前停下）

点击确认之后，开始主屏 GDI 录像，并短按空格约 2.5 秒（01:22:22.785–01:22:25.828）。这是裁定要求的可观察探测，不是完整四点手拖。

只写实际看见的：

- `02_before_keys.png`、`02b_probe_mid.png`、`02c_probe_end.png` 构图几乎一样：英雄仍停在牌楼南侧院子，面向牌楼，铁球一直在脚边，链没有甩开。
- A 房门洞仍完好，没有震裂或破口。HUD 一直是金币 0、砖 0/8、救援 0/3。
- 画布区域像素对比（before vs probe_end）：最大通道差 180，差 >40 的像素仅 0.357%，均值 0.407。与第 2 轮空跑时的待命/抗锯齿噪声同一量级，不是走位或甩链。10 倍缩小后的运动检测为 mean=0.324、pct>20=0.423%，达不到“有运动”的阈值。
- mid vs end、probe_end vs 收工 `99_aborted.png` 同样只有局部噪声级差异。点击坐标 (1919, 1000) 在这些仍图上始终是 (180, 153, 104)。
- 盒上 ffmpeg 编码也可侧面印证：47 帧、约 3.92 秒、1280×720，P 帧 skip 约 97.7%、B 帧 skip 约 98.6%，码率约 293 kb/s（短片被关键帧体积抬高，画面仍基本静止）。

**因此按裁定立刻停住，没有再空跑后面的转圈、北走、砸墙、进房按键。** 不得把这次 2.5 秒空格写成四点已验或已失败。

探测对比阶段，`play_r3.ps1` 在 `Get-CanvasMotion` 里因为 PowerShell 大小写不敏感，`$db`（位图）被 `$dB`（蓝色通道差）覆盖，脚本在已经写出 `02c_probe_end.png` 之后异常退出。`finally` 释放了按键并写入 `STOP_RECORD.txt`，录像在 01:22:26 停在 47 帧；当时没有写出 `PLAY_RESULT`，也还没关核验 Chrome。随后在盒上完成目视与像素对比，确认没有走位/甩链，**没有再向主屏补发键，也没有用 `SetForegroundWindow` 抢回前台继续打键**。01:24:26 收工脚本只补拍 `99_aborted.png` / 双屏截图，然后只关闭 r3 核验 profile 的 Chrome 与 `serve_tmp_r3.ps1` 临时服务。收工时 LogonUI 仍为 0，前台回到副屏 Grok Bot（`fg_rect=-859,0,6,1398`）。

`PLAY_RESULT=ABORTED:NO_RESPONSE_AFTER_PROBE` 表示本轮在画布点击后的前几秒看不到走位或甩链、因而提前停下；**不表示四点已打满，也不单独构成“内容已判失败”。**

## 四点观察（只写实际看见的）

1. **人带着链转：没看到。**  
   探测的 2.5 秒空格里，英雄一直停在开局姿态，球在脚边。没有看到躯干、持链手臂和脚步跟着转，铁链本身也没有甩起来。此项未在本轮桌面打满。因提前停下，后面计划中的长按转圈没有发出。

2. **甩动有份量：没看到。**  
   没有看到链的弧，球没有离开脚边甩开，更没有打到 A-front。不要把这一轮写成甩动已验。

3. **走到 A-front，加强甩动砸开墙，从同一破口进房：没看到。**  
   英雄没有走到牌楼门洞南侧。A-front 栏/墙全程完好，没有震裂或崩开，没有从破口进房。因前几秒无响应已停下，本轮没有发出北走/砸墙/进房按键。不得用 Node 固定步代替。

4. **角色是 K2 外观：可见画面里是的。**  
   英雄为红黑格子衫，A 房内有白衣幸存者，牌楼门洞后还有一名格子衫角色。仓棚、地面、墙面是带纹理的正式材质，不是整屏纯色低模。此项按这次出画画面可以确认。

## 证据路径（盒上）

目录：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3/desktop_verify_r3/`  
家里电脑抓帧目录（未清掉旧的 `capture` / `capture_r2`）：`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\capture_r3\`

- `01_chrome_ready.png`  SHA256 `39ddd91e584a14d174744c6800245dfff41a5e4b37adeec4cad934c602597102`  (1244110 字节) — 发键前出画，地址栏 `127.0.0.1:18066`，标题「006 裂巷救援」
- `02a_after_click.png`  SHA256 `2ef9c407fc8f5c5577198f8d31f6d17154c252538074948762c9b1ca396b6767`  (1243588 字节) — 点击 (1919, 1000) 之后，落点为院子空地
- `02a_after_click_topbar.png`  SHA256 `a69e63e247e5a4678edb3f4b739161df42e0ad12ff7b57859d9fd13381f776a0`  (15685 字节) — 地址栏仍为 `127.0.0.1:18066`
- `02a_after_click_crop.png`  SHA256 `1bd9568d7170ff0afe52fbf8690656d77902da182ed6cfee31321dd94489d04f`  (180079 字节)
- `02_before_keys.png`  SHA256 `7cb86ce36bd601fc507c9a557dc5387cdb2532b1aaa95ec2a6209a09484918a0`  (1242795 字节)
- `02b_probe_mid.png`  SHA256 `d0e42465297e146be657deaf188da27714767997a227ca71d8421e63542e22e7`  (1242379 字节) — 短按空格中段，人仍在院子、球在脚边
- `02c_probe_end.png`  SHA256 `d853f5dba0df86ace7984dc11e0692ca45ff7f2fe84f67fc4aecdf416c2921ae`  (1242514 字节) — 探测结束，构图几乎不变
- `02c_probe_end_crop.png`  SHA256 `3152821d32886ad6e0475b51d555330c7f613ced1b07592a7f50603820355034`  (179227 字节)
- `99_aborted.png`  SHA256 `e66e7ced79f693bc60e2803ce19ae78eb061e9705c34bf76faef1af12057bfbc`  (1242725 字节) — 收工前仍是开局院子构图
- `desktop_play_r3.mp4`  SHA256 `c1c6c4db585a561b48250b58e1d0af53eb7859b1613592436666e00b8066c65a`  (143671 字节) — 全部 47 帧按 12fps 编码，约 3.92 秒，1280×720
- `frames_gdi_r3.zip`  SHA256 `d28033ac7c5a82cc6b8011eb60af1162c52378285b12e281c6a3ec02e25ac0f9`  (2854087 字节) — 全部 47 帧 JPEG
- `start.log`  SHA256 `bf8b833f1ee0a909f3ee940a78b2ff8ee29249d111fc7af35a0f28e1b3396468`  (2633 字节)
- `play.log`  SHA256 `f0e803a7092070005da516126b6959915b4339bb560a11797cd683501c89e9ed`  (1235 字节)
- `server.log`  SHA256 `c37c537f2ec100d52beb17a3833bf27f7df54c7ac275a7e924089404df2ef47a`  (2470 字节)
- `closeout.log`  SHA256 `f3946ff8444abb6454c012710cfc34dadd0d9c22a2e54f7647bd1e55a5d5c2ea`  (5705 字节)
- 完整哈希表：`EVIDENCE_SHA256.txt`
- 像素对比辅助图在 `analysis/`，只用于核对“前几秒有没有走位/甩链”，不是正式四点通过的证据。
- 本轮实际跑过的发键脚本：`scripts/play_r3.as_run.ps1`（与当时的 `play_r3.ps1` 相同）。

家里电脑工作目录仍保留（未删文件）：
`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\`

## 结论（给父端）

- 官方 zip SHA 仍为 `fedc7782…`，字节未改。
- 家里电脑未锁屏。真实桌面 Chrome 158 能打开 `http://127.0.0.1:18066/` 并出画；资产 200，不是 404。
- 本轮点击已落到右侧 9:16 画布内部：物理坐标 (1919, 1000)，像素 (180, 153, 104)，不是左侧黑边。地址栏仍是 `127.0.0.1:18066`。发键时系统前台一直是该游戏 Chrome 窗。
- 修正点击后，短按空格约 2.5 秒，画面里完全没有走位，也没有链/球甩开。已按裁定提前停下取证，没有继续空跑整段按键。
- 本轮在真实桌面里再次确认了 K2 外观（格子衫英雄、白衣幸存者、带纹理场景）。
- 本轮没有在真实桌面里看到人带着链转整圈、甩动打到 A-front、砸开墙或从破口进房。
- 收工后前台已是副屏 Grok Bot，未再抢前台重试。
- 官方口径保持：这不是能玩，也不是可交实拖。启动器未改，当前包不交浩洋。
