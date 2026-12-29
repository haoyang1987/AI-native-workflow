# 006 v1.3 真实桌面出画核验（不是能玩，也不是可交实拖）

写出时间：2026-11-28 23:30 左右（Asia/Shanghai）  
机位：家里电脑 `WIN-20261115RFX`（machineId `087ab802-b470-4619-a432-169f1d9776e8`）  
官方包：`006_v1.3_playable.zip` 6338422 字节，盒上与家里电脑复算 SHA256 均为  
`fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`。核验全程未改这个 zip，未动现网冻结与 CONFIG，未把包放到 Desktop。

## 锁屏与环境

- 开工与核验过程中多次查询 `LogonUI.exe`，计数均为 0；截屏不是锁屏，也不是全黑。
- 主屏 `DISPLAY12` 2560×1440（X=0，主键），当时全屏是《魔兽世界》（任务日志「暮色森林/Redridge」，时间约 23:20–23:21）。
- 副屏 `DISPLAY11` 2560×1440（X=−2560）是哔哩哔哩 Chrome 与 Grok Bot 窗口。系统显示缩放约 150%。
- 浏览器：本机桌面 Google Chrome `158.0.8127.37`（`C:\Program Files\Google\Chrome\Application\chrome.exe`）。未使用无头、未加软件渲染参数、未用 Codex 沙箱浏览器。
- 家里电脑预先没有 `ffmpeg.exe`（WinGet / scoop / chocolatey / Program Files / Documents / Desktop / Downloads / D: 均未找到）。公司 PC 上的 ffmpeg 本体为 145MB / 227MB，超过 CopyToBox 100MiB 上限。gyan.dev essentials 下载约 16KB/s，已中止，未改官方包。因此主屏录像用本机 GDI 抓 12fps JPEG（1280×720），拷回盒后用盒上 ffmpeg 7.1.5 编码。这不是 Node 固定步取证，也不是沙箱出画。

## 启动方式

- 官方 zip 解压到工作副本：`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\work\006_v1.3_playable\`（zip 本身未改）。
- 该包 `start.cmd` 为 LF、只调 Python，无 `serve.ps1`。核验用工作副本里的临时本机回环 TCP HTTP 服务（`serve_tmp.ps1`），未写入官方 zip。
- URL / 端口：`http://127.0.0.1:18066/`
- 服务日志里对 `/`、`/src/main.ts`、Rapier、three、`/assets/k2/hero.glb`、`/assets/k2/survivor.glb`、`/audit/build`、CONFIG 快照等请求均为 200。未见 404。
- Chrome 使用独立 `--user-data-dir`（核验目录下 `chrome_profile`），`--new-window`，指向上述回环地址。没有双击 `index.html`。

## 是否看到游戏画面

**是，真实桌面 Chrome 出画。** 主屏在 23:21:29 录制开始后约 0.75 秒到约 15.8 秒（GDI `frame_0009.jpg`–`frame_0190.jpg`）可以看见标题「006 裂巷救援」、地址栏 `127.0.0.1:18066`，以及 9:16 画布里的基地、牌楼、仓棚、角色和链球。之前的 `00`/`01`/`02` 和之后的 `06` 起主屏又被《魔兽世界》盖住。约 15 秒后魔兽收回前台，后续按键无法继续当手拖核验。发现后没有再向主屏发键，以免打到魔兽。

出画不等于能玩，也不等于可交实拖。

## 四点观察（只写实际看见的）

1. **人带着链转：只看到局部，不能写成整段已验。**  
   同一画布里，链球从脚边转到头顶再甩到身侧，躯干和持链手臂朝向跟着变（例如 `03_spawn_swing.png` / `frame_0009.jpg` 多为背对、球在脚边；`frame_0087.jpg` 更正面、球抬到头肩附近；`04_walk_north.png` 与 `frame_0140.jpg` 手臂伸出、球在身侧）。看到的是躯干/肩臂跟着甩动改向，不是只有铁链在转。脚步是否整圈跟着转，这十几秒里看不完全，不能写成已验整段转圈。

2. **甩动有份量：看到甩开，份量只能说到画面里的弧度。**  
   链节可见，球离开身体到头侧、身侧，有甩开的弧。因为人一直停在基地院子里，没有在这批画面里打到 A-front，所以「带得动、砸墙有份量」没有在这次桌面里打满。不要把这一段说成砸墙手感已验。

3. **砸开可破坏墙并从同一破口走进去：这次桌面画面里没有看到。**  
   可见时段内 A 房门洞仍是完好的栏/墙，英雄仍在牌楼南侧院子，没有走到门心、没有破墙、没有进 A 房。`05_gate_swing.png` 起主屏已被魔兽盖住。此项未在真实桌面核验通过。不得用 Node 固定步 `wall-entry.json` 代替。

4. **角色是 K2 外观：可见画面里是的。**  
   英雄为红黑格子衫（K2 格子衫），A 房内有白衣幸存者，牌楼门洞后还有一名格子衫角色。仓棚、地面、墙面是带纹理的正式材质，不是整屏纯色低模。此项按这次出画画面可以确认。

## 证据路径（盒上）

目录：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3/desktop_verify/`

- `00_desktop_before_chrome.png`  SHA256 `40789a09e8a0785b0feff0455f4be900b5519f84610a073490de48c4d11398bf`  (5571970 字节) — 开 Chrome 前主屏（魔兽，未锁屏）
- `01_chrome_opened.png`  SHA256 `ce49690d848d427cf3cd9a5e3e0455092344dec66acbf04ee7d89defd9ede2fe`  (5705365 字节) — Chrome 已启动后约 8 秒，主屏仍是魔兽
- `02_after_load_wait.png`  SHA256 `8db90a9fa729170cf411a5b89e83bb9da06e610540f675c12b4a0c48e1bc6995`  (5564987 字节) — 再等 8 秒，主屏仍是魔兽
- `03_spawn_swing.png`  SHA256 `12a3f4147d53a0c4bef333045624a63d036ce990dfc03698703e4a698f71a50a`  (1318436 字节) — 游戏窗口已到主屏前台，出画，球在脚边
- `04_walk_north.png`  SHA256 `250be301dd56b1a32161cda6dceee34eadfc27f03de7a16f1f73e3166be75983`  (1335275 字节) — 仍出画，手臂扬起、链球甩开
- `05_gate_swing.png`  SHA256 `24d1b26852e45396ea0542dd39ce6e2af9a33856c553d06e2b2e1d214b2a0aa8`  (4537858 字节) — 魔兽开始盖回前台，地址栏残影还在
- `06_after_gate_swing.png`  SHA256 `80950a830be59d179cf5bbdbc037805310d8ae6cd8a6c5d67c5a63dd9df6174a`  (5676214 字节) — 主屏已回到魔兽
- `desktop_play_game_visible.mp4`  SHA256 `bb1ca0b3a9895833b9b72895ac18d718bff61a2f66f710f3a6e666238e64fc59`  (480642 字节) — 由 `frame_0009`–`frame_0190` 按 12fps 编码，约 15 秒，1280×720
- `frames_gdi.zip`  SHA256 `2d769b5d3c4a0c0115b9a81ce4e0c87f7de2590b108652711740189eadaa85d8`  (69674510 字节) — 全部 540 帧 JPEG（含出画前/后的魔兽主屏）
- 代表性帧：`frame_samples/frame_0009.jpg`、`frame_0087.jpg`、`frame_0140.jpg`、`frame_0166.jpg` 等
- `run.log`  SHA256 `a072102cf0bd4f3ffbc6b228d244a01d8d622091d27df4c0c00f6c3d6f3fadae`  (5974 字节)、`server.log`  SHA256 `b57044dd3e6d102c4772ead604a214219bfeadaaceb27bd90005318aaf2c418f`  (2714 字节)、`server-status.json`  SHA256 `8a52aabec5c660da2655ac8b0140b00b277243c33b132b9475518fb7481b3f0c`  (250 字节)、`preflight.txt`  SHA256 `92bf8475f39f488219ef24974fb7d4a14b63e5fb55f3214e7329f8a4f03c1a0c`  (1165 字节)、`find_tools.txt`  SHA256 `7d7cb0c424a61f11f2dcbb67cafdecf069fc42db1c6a4042c835c3850e8b936a`  (1587 字节)、`record_frames.log`  SHA256 `dc6d374024768bd2d5ac119828420c8edba5853969c9f31e60258e925955244b`  (234 字节)
- 完整哈希表：`EVIDENCE_SHA256.txt`

家里电脑工作目录仍保留（未删文件）：  
`C:\Users\Administrator\Documents\Codex\2026-11-28\006_v1.3_desktop_verify\`

## 结论（给父端）

- 官方 zip SHA 仍为 `fedc7782…`，字节未改。
- 躲开沙箱后，家里电脑真实桌面 Chrome 158 能打开 `http://127.0.0.1:18066/` 并出画。
- 已在桌面看到 K2 格子衫英雄与幸存者，以及链球甩开、躯干手臂跟着转向的局部。
- 没有在这次真实桌面里看到砸开 A-front 或从破口进房。主因是主屏全屏魔兽在约 15 秒后抢回前台，不是服务 404，也不是画面一直出不来。
- 因为用户当时正在主屏玩魔兽，核验过程中一度把 006 窗口切到前台，并可能有部分 WASD/空格落到魔兽；发现后没有再向主屏发键，也没有另开实现会话或 resume。
- 官方口径保持：这不是能玩，也不是可交实拖。
