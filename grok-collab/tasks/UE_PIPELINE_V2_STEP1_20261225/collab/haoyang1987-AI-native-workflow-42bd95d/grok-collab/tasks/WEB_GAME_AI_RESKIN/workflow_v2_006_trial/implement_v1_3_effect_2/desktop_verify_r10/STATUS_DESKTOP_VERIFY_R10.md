# STATUS_DESKTOP_VERIFY_R10

时间均为 Asia/Shanghai。本文件只报告第 10 轮家里电脑真实桌面手拖，不覆盖 r9 / r8 / 官方包 / EXIT / 既有 STATUS。

## 结论（先看这里）

- **PLAY_RESULT=RAN**（finish 在未丢前台、流程走完后写入；**不等于四点打满**）。
- **出画：是。** 浩洋家里电脑 WIN-20261115RFX（machineId `087ab802-b470-4619-a432-169f1d9776e8`，账户 Administrator）真实桌面 Google Chrome 158.0.8127.37，独立配置 `chrome_profile_r10`，窗口最大化于主屏 DISPLAY12，地址 `http://127.0.0.1:18066/`，页标题「006 裂巷救援」，`dataset.ready=yes`，前台 `hasFocus=true`，画布 `#game` 实渲染（非空白、非沙箱出画）。
- **四点总判：未打满。** 不得据此声称可交实拖或「能玩」。
  1. 人带着链转完整链弧，身体跟着转：**不成立**
  2. 握把发力甩开：**成立**
  3. 沿用已批双门砸开 `B-front` 并从同一破口进房：**成立**
  4. 继续用已可见的 v0.2 K2_SKIN，没有回退：**成立**

## 授权与机位

- 浩洋于 2026-11-29 11:44 在 Jarvis 选择卡 t1592s7360 回复：「可以，现在就用家里这台核验」。已授权取前台、核验窗可铺主屏；主屏右侧飞书不再构成停手理由。
- 只在家里电脑执行。未解锁公司 PC（BJQJPC-0853），未改 Mac，未 resume Codex，未改家里沙箱，未改 CONFIG / 双门 / 冻结文档，未把此包发给浩洋，未删除任何文件或目录。
- 启动当下 11:48:05 先拍主屏+副屏再判：未锁屏（LogonUI=0），主屏不是全屏游戏、未见用户正在操作且不像给核验用；前台曾为副屏 Grok Bot（pid 8504）。PRECHECK_RESULT=OK_PROCEED。依据：`stills/precheck_screens_0_x-2560_y0_2560x1440.png`、`stills/precheck_screens_1_x0_y0_2560x1440.png`、`logs/precheck.log`。

## 包、回环、浏览器

- 官方包盒上路径：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v2_006_trial/implement_v1_3_effect_2/006_v1.3_effect_2_playable.zip`
- SHA256 拷到 Windows 工作副本后、解压后、收尾时均为 `de60ea68c820eba1404a0dad21148c20979ac4838a5e70259f85f277d1a6cc7f`（6338062 字节）。未写入或改动该官方 zip。旧包 `fedc7782…` 未覆盖。
- 家里无真正 Python 3。工作副本解压为文档根，临时回环沿用 r8 的 PowerShell TcpListener（`serve_tmp_r10.ps1`，端口 18066）。未改官方启动器。
- Windows 工作目录（新建，未写入 r8 旧目录，未覆盖 r9 目录，收尾未删除）：
  `C:\Users\Administrator\Documents\Codex\2026-11-29\006_v1.3_effect_2_desktop_verify_r10\`
- 回环 powershell pid 25852；Chrome pid 29460（仅关闭本轮 profile，用户哔哩哔哩 Chrome / Grok Bot / 飞书未关）。调试口 9222。START_RESULT=READY，SETUP_RESULT=READY。
- 收尾 12:06:01–12:06:04：停 GDI 录像，关闭本轮 Chrome 与回环；前台回到副屏 Grok Bot；LogonUI 仍为 0。工作目录保留。全量 GDI 帧 10441 张仍留在该目录 `capture_r10\frames_run2\`（约 12 fps，11:51:32 起）。

## 四点分判

### 1. 完整链弧 + 身体跟着转：不成立

本轮做了两次相关手拖，画面都不够「完整链弧」：

- 11:56:39 在内院用摇杆绕圈 3 圈 / 3600 ms：人物被走到左侧长凳并挤在墙角，链基本贴身，不是绕身一周。依据：`stills/07_spin_mid.png`、`stills/07_spin_after.png`、`stills/sheet_joy_spin.jpg`（GDI `spin_frame_3684`–`3732`，约 11:56:39–11:56:43）、视频 `desktop_play_r10.mp4` / `desktop_play_r10_canvas916.mp4` 中 joyspin 段。
- 12:03:31 进房后在画布右侧做圆形甩动 3 圈：可见身体转向、链球甩出（对第 2 点也有帮助），HUD 4/8→7/8；但抽样帧只见部分弧与靠右墙收势，**未见链绕身体一周的完整圈**。依据：`stills/12_chain_arc_before.png`、`stills/12_chain_arc_mid.png`、`stills/12_chain_arc_after.png`、`stills/sheet_chain_arc.jpg`（GDI `arc_frame_8628`–`8676`）、视频中 arc 段。

未静默重开实现，未改 CONFIG。

### 2. 握把发力甩开：成立

多段中帧可见握把发力、链球甩开、身体摆姿，不是只有链在空甩：

- 11:52:58 牌楼栅栏甩击中段：链/球甩出，HUD 0/8→2/8，栅栏打开。`stills/04_swing_paifang_mid.png`、`stills/04a_paifang_bars_after.png`
- 11:59:09 对目标墙 smash1 中段：挥击姿势、链球向右伸出、木箱腾空，HUD 2/8→3/8。`stills/09_smash1_inner_wall_mid.png`、`stills/sheet_smash1.jpg`

### 3. 砸开 B-front 并从同一破口进房：成立

目标墙按任务定义认定为本轮走过牌楼、进入第一进内院后、女人与骷髅所在房间南侧的那面厚墙（B-front 候选）。此路线上走进第一进内院后已贴在该墙前（walk4 几乎不位移，pct=1.367），未见另有约 2 m 可行走空隙再撞到更北的墙；砸开并走进的就是女人与骷髅那一间。未改已批双门（4 m/s、1.15 Ns）与 CONFIG。

- 砸前墙体连续：`stills/09_smash1_inner_wall_before.png`（HUD 2/8）。
- smash1（左甩 1800 ms）+ smash2（偏北甩 2000 ms）后，墙可通行。
- 12:01:11 向北走 1000 ms，运动 pct=30.708（对比砸前 walk4 的 1.367），人物从该墙破口进入女人与骷髅房间。依据：`stills/10_breach_walk_before.png`（仍在墙南）、`stills/10_breach_walk_mid.png`（过破口）、`stills/10_breach_walk_after.png`（已在房内，与红发女人、骷髅/木乃伊同室，HUD 4/8）、`stills/sheet_enter.jpg`（GDI `enter_frame_6948`–`6984`）、视频中 smash1 / smash2 / enter 段。

### 4. v0.2 K2_SKIN 保持可见、无回退：成立

自 ready（11:50:52）至收尾终帧（12:06:01）角色均为红格纹 K2 皮肤，中途无回退。依据：`stills/01_ready_screens_1_x0_y0_2560x1440.png`、`stills/01_chrome_ready.png`、全程关键静帧、`stills/12_final.png`、两段视频全程。

## 短视频与静帧

- 主屏实录剪辑（GDI 12 fps 1280×720 片段拼接，约 81.8 s，非全场 10441 帧）：`desktop_play_r10.mp4`
- 画布 9:16 裁切版（720×1280，同一时间轴）：`desktop_play_r10_canvas916.mp4`
- 片段顺序：ready → walk1 至牌楼 → 甩开牌楼栅栏 → 进内院 → walk4 被挡 → 摇杆绕圈（第 1 点失败形态）→ smash1 → smash2 → 破口进房 → 右侧画圆甩链 → 收尾。
- 启动当下主/副屏：`stills/precheck_screens_*`
- 收尾主/副屏：`stills/12_final_screens_*`
- GDI 抽样接触条：`stills/sheet_chain_arc.jpg`、`sheet_joy_spin.jpg`、`sheet_smash1.jpg`、`sheet_enter.jpg`
- 回环 / 浏览器日志与各次 probe：`logs/`
- 顶层静帧与日志打包（不含全量帧）：`from_pc/capture_r10_toplevel_noframes.zip`
- 短视频用的 981 张高光帧：`from_pc/capture_r10_highlights_r10.zip`
- 全量帧未整包拷回盒上（体积约 0.75 GB），保留在家里电脑上述工作目录。

## 保护项复核（本轮后仍一致，未覆盖）

- 官方 EFFECT_2 zip：`de60ea68c820eba1404a0dad21148c20979ac4838a5e70259f85f277d1a6cc7f` 6338062
- 旧包：`fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712` 6338422
- EXIT_IMPLEMENT_v1_3_EFFECT_2.json：`533e24415c7aaa8185076f63b8babb0f7b7cd5dbd2d0d5c02de349fee5aeb823` 5476
- STATUS_IMPLEMENT_v1_3_EFFECT_2.md.mac_exit：`7e79c01206063650d1260714b55490a2636625b391ce84002604689bbd6c15fa` 5910
- 盒上 08:38 STATUS_IMPLEMENT_v1_3_EFFECT_2.md：`4e11c7792a6db9d7be265cabb1792d254b2ca207fad8442aae47957e0d341b8f` 433
- r9 STATUS_DESKTOP_VERIFY_R9.md：`c5235c6e431b0cad3fbeb3abc44607ed2f6207c2eb6ed53728192e64c6a270ac` 7867

各证据文件 SHA256 与字节数见同目录 `EVIDENCE_SHA256.txt`。
