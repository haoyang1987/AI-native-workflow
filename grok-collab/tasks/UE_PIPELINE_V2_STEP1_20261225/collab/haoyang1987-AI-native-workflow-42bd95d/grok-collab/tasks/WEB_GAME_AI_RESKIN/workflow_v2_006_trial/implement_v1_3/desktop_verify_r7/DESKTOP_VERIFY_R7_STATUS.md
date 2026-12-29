# 006 v1.3 真实桌面手拖核验第 7 轮（CDP 已把 pointerdown 送到 #game，见到走位；四点未打满，不是可交实拖）

写出时间：2026-11-29 03:11（Asia/Shanghai）
机位：家里电脑 `WIN-20261115RFX`（machineId `087ab802-b470-4619-a432-169f1d9776e8`），账户 Administrator。
官方包：`006_v1.3_playable.zip` 6338422 字节，盒上与家里电脑开工前及收工后复算 SHA256 均为
`fedc7782c29faa52b5eed3823512ed44db76b4b3f921edba09ada7399e4b1712`。
核验全程未改这个 zip，未动现网冻结与 CONFIG，未改启动器，未把包放到 Desktop，未覆盖
`desktop_verify/`、`desktop_verify_r2/`、`desktop_verify_r3/`、`desktop_verify_r4/`、`desktop_verify_r5/`、`desktop_verify_r6/`。
第 6 轮 STATUS 仍为 SHA256 `1d1c821631713a176ac28f69af94616c6ccf95cf323bb84318c6fdeeca496065`（13506 字节），未被改写。
未 resume `01a2227d` 及更早会话，未另开实现会话。未向 Jarvis 或浩洋发过程消息。本轮只交证据，不把当前包当正式包。

脚本结果码 `PLAY_RESULT=RAN` **只表示**：切回后窗口仍最大化、页内 `hasFocus()=true` 且记到 `window.focus`，CDP `Input.dispatchMouseEvent` 已把落在 `#game` CSS 矩形内、target 为 `game/CANVAS` 的 `pointerdown` 送到页面，走位探测的画面差分过门，随后按预定流程把四点相关操作跑完，中途没有丢前台、没有中止。**不表示四点打满，也不是能玩，也不是可交浩洋实拖。** 本轮没有改启动器。

## 空闲检查（只读，先做）

03:01:41 Asia/Shanghai 跑现成 `idle_check.ps1` 以及本轮 `idle_check_r7.ps1`。LogonUI=0，Wow=0。前台是副屏 Grok Bot（pid 8504，rect `-859,0,6,1398`，midX=-426）。主屏 DISPLAY12 2560×1440 原点 X=0，截图为桌面壁纸与图标，没有全屏占用。副屏 DISPLAY11 原点 X=-2560，左侧哔哩哔哩 Chrome，右侧 Grok Bot。判定 `IDLE_RESULT=IDLE_OK`，在家里电脑开做，未抢前台、未解锁、未改看公司 PC。

## 如何打开页面

临时 HttpListener 只读工作副本 `work\006_v1.3_playable`，地址 `http://127.0.0.1:18066/`，未写入官方 zip，未双击 `index.html`，未用包内 LF+Python `start.cmd`，未打开 `?audit=1`，未改磁盘页面源码。
真实桌面 Chrome 158.0.8127.37，独立 `chrome_profile_r7`，远程调试端口 9222。
03:02:24–03:02:39 启动。就绪时窗口最大化 `rect=-7,-7,2568,1400`，`IsZoomed=True`，前台即该核验 Chrome，标题「006 裂巷救援」，`dataset.ready=yes`。开工与收工 LogonUI 均为 0。

## 切窗（仍用第 6 轮已验证的真实鼠标，不是探测主路径）

真实鼠标点副屏 Grok Bot 标题栏 `(-513, 18)`，再真实鼠标点回游戏画布 `(1920, 960)`。没有用 SW_RESTORE，也没有只用 SetForegroundWindow。切回后窗口仍最大化 `rect=-7,-7,2568,1400`，前台仍是该核验 Chrome，地址栏仍是 `127.0.0.1:18066`（顶栏裁图）。CDP 在切到 Grok Bot 时记到 `window.blur`、`hasFocus=false`；点回后记到 `window.focus`（以及 `hasFocus()=true`）。切回后未再最大化（已经是最大化）。物理画布重算为 `1369,90,2471,1400`，仅用于 GDI 取证与画面差分，不用 150% 去除去猜探测坐标。

首次就绪后的画布点击仍用 `SetCursorPos` + `mouse_event`（窗口激活同类路径）。该次点击几何上落在院子空地，但页内 hook **没有**收到 `pointerdown`（与第 6 轮一致）。

## CSS 几何（探测坐标来源）

全程多次用当前页 `#game.getBoundingClientRect()`、`devicePixelRatio`、`visualViewport` 写入 `css_geometry.json` 与 `cdp_focus.json`，数值稳定：

- `cssRect`: left=912.875, top=0, right=1647.125, bottom=1305.333, width=734.25, height=1305.333
- `devicePixelRatio=1.5`
- `visualViewport`: offset=0,0, size=2560×1305.333, scale=1
- `hasFocus=true`，`ready=yes`，url=`http://127.0.0.1:18066/`

探测点按该 CSS 矩形比例取点，交给 CDP，没有用物理像素除以 150%：

- 走位：左 57% 摇杆区 fx=0.285，fy=0.74 → 0.45（向牌楼 / 北 / 屏幕上方拖 2.5 秒），CSS `(1122.136, 965.947) → (1122.136, 587.400)`
- 甩动：右 43% 空白 fx=0.785, fy=0.58，CSS `(1489.261, 757.093)`，避开「10金币」地贴
- 右键对照：fx=0.70, fy=0.626，CSS `(1426.85, 817.139)`

## 主路径：CDP `Input.dispatchMouseEvent`

Hook 只经本会话 `Runtime.evaluate` 注入，监听 `#game`、`document`、`window` 捕获阶段的 `pointerdown`/`pointerup`、`mousedown`/`mouseup`、`touchstart`/`touchend` 以及 `keydown`/`keyup`，记录 type、target id/tagName、坐标与按键。未改磁盘源码，未用页内脚本改 `foreground`、调用游戏 API 或自造输入代替探测。

切回并确认最大化与页内焦点之后，走位 / 甩动主路径是 `Input.dispatchMouseEvent`（`mousePressed` / `mouseMoved` / `mouseReleased`，拖动期间保持 `buttons` 掩码；右键为 `button=right`、`buttons=2`）。

页内确认（必须先于画面判断）：

- 走位探测后 hook 记到三次捕获阶段 `pointerdown`（window / document / game），**target=`game` / `CANVAS`**，clientXY=`1122.136,965.947`，落在 `#game` CSS 矩形内，button=0，时间 03:03:05.682（页内 ISO 为 2026-11-28T19:03:05.682Z，即 Asia/Shanghai 03:03:05.682）。
- 随后右 43% 与右键探测同样送到 `#game`（例如 swing 点 `1489.261,757.093`）。
- `fallback_used=none`。因为 `dispatchMouseEvent` 已经把 `pointerdown` 送到 `#game`，按裁定没有再跑 `dispatchTouchEvent` 或扫描码键盘。

## 画面上看到的（只写看见的）

走位探测（03_before_pointer → 03a / 03b）：人从牌楼南侧院子向北走到牌楼下/门洞处，镜头随人北移，能看到牌楼北侧内院与房间。脚本画面差分 `maxd=182`，`pct_gt20=53.824`，`mean=32.736`，判 `walk_probe_motion=True`。亲看 03b：人已离开起始院子位置，站在牌楼处，球仍在附近，HUD 仍是 0 / 0/8 / 0/3。这是本轮见到的走位。

甩动探测（04_before_swing 仍为 0/8、人在牌楼、球在脚边 → 04b）：人在牌楼处换成甩动姿态，左侧有黄色爆发，中间 HUD 从 0/8 变为 1/8。脚本按像素差分门（mean≥4 或 pct≥8）判 `swing_probe_right43_motion=False`（maxd=177，pct=3.498，mean=2.554）；右键对照同样未过门（pct=2.686，mean=2.026）。亲看仍应记下：04b 能看到甩动姿态和黄色爆发，以及 0/8→1/8，位置在牌楼门洞附近，不能据此写成已经砸开内侧 A-front 可破墙。

四点后续按走位已响应继续做完（脚本因此写了 RAN），但取点一直用屏幕 CSS 固定比例，人在转圈探测时被拖到左侧棚子旁，之后的「北走上前 / 砸墙 / 进房」没有把人带到内侧可破墙并进房：

- 05 / 05b 转圈：人大部分被挡在左侧棚子后，画面里没有看清铁链转满一圈的链弧。
- 07「at_afront」：人仍在院子左侧棚子旁，并未站在牌楼内侧可破墙前。
- 08 / 09 甩动：人在棚子旁探出，09 可见手臂伸出；牌楼和内侧墙仍完好，HUD 仍是 0 / 1/8 / 0/3。
- 11 / 12 所谓「进房」结束帧：人仍在院子左侧棚子旁，没有进入内侧房间，门洞/墙完好。

## 四点（只写看见的）

① 人带着链转一整圈：没看到完整的一圈链弧。转圈阶段人已偏离牌楼，主要在左侧棚子旁。
② 甩动打到 A-front：在牌楼门洞附近看到甩动姿态和黄色爆发，HUD 0/8→1/8；没有看到内侧可破墙被砸开。
③ 走到 A-front、砸墙、从同一破口进房：走到了牌楼（院子北侧门洞处），之后没有进到内侧 A-front、没有砸开墙、没有进房。结束时人仍在院子左侧棚子旁。
④ K2 外观可见：是。红格上衣、链球、牌楼与院子场景从就绪起就能看见。

因此：本轮证明了 CDP 指针可以进入正在运行的页面并落到 `#game`，而且走位是有效的；四点没有打满。不改启动器，不把当前包交浩洋。

## 收工

只关闭了本轮核验 Chrome（`chrome_profile_r7`）和本轮临时服务。副屏 Grok Bot（pid 8504）与哔哩哔哩 Chrome（pid 7048）仍在。收工后前台回到副屏 Grok Bot。LogonUI 仍为 0。官方 zip SHA 未变。家里电脑未把文件放到 Desktop，未删除既有目录。

## 证据与 SHA256

目录：`implement_v1_3/desktop_verify_r7/`。
短视频 `desktop_play_r7.mp4` SHA256 `a98b1682c3527cfe29985a2ddd94b6219a7bef3e460b90a59cde8ef8aa309ac9`（2810522 字节，1035 帧 / 86.25 秒，1280×720，12fps，ffmpeg 7.1.5）。
全帧包 `frames_gdi_r7.zip` SHA256 `06c61509f079e0ee1517cd07636badf6a385ae3f707f032bf0221d6232f1fad5`（62324706），与家里电脑打包复算一致。
打包 `from_pc/capture_r7_key_shots.zip` SHA256 `ce0a63b3cb919830807529eec4b19c0bd23d75c551a0b9cae8ac970a8dce6a48`（72812562）。
脚本包 `from_pc/scripts_r7.zip` SHA256 `0d888dfb48913a6799d5f9cf02dff3a78e892944f474e38840d65e03c57ca540`。
`cdp_focus.json` SHA256 `f2f7ee1a9c44045921244ce8b3357f93a9c7cfd83fff058a33f7574e01b0cc12`（391868）。
`page_events.log` SHA256 `470e2373ea2c87ed884bc7ea2f0c5a779637fccaa0a56731225d4f5ef5965c0f`（82277）。
`css_geometry.json` SHA256 `3118d261511ba5c0ea079d617325e7210de6e65e32dca46ff0d25e7633f9e321`（8745）。
`play.log` SHA256 `8e0449f29d0d00e87536e82c9d47e2243c72edfa36e2af7784e585a1603263b0`（38493）。

关键静帧 SHA256（互不相同，除非画面本身相同）：

- `02a_after_click.png` `397cb96758a4dcfd90be17f4bcbb0890cae85004bbf21af084f5aa5d288de29c`
- `02c_after_switchback.png` `68d374c7fae837bf51e24c863569d6d0f058a8e7698118bcbb5e8902ce3818e6`
- `02d_after_switchback_maximized.png` `851740079473e81e020c7ebc079347bfabe35fb6bea62ef91c2597312e65ac0a`
- `03_before_pointer.png` `ace162ecfb61e293fdece0b8e0a4bf0e246b940a048aabf47a7ab0495a550369`
- `03b_walk_probe_end.png` `1ba2264229fde3558c13bbaeb911d18d07d1aec9c499fc8c3af020eece55d3f9`
- `04_before_swing.png` `1e57e2af2ae8338885274237f4aa0ca018bf1b61b24e4eae71631e7c57f79c43`
- `04b_swing_probe_end.png` `bff4c3add13c2272d9ae5f770b3a7b2af8be06b93153789aae40fe0896e69a77`
- `05b_spawn_spin_end.png` `bbcea8021201c753568cd2e21d9be02d358fd3bdbd7cea2e3857e3583086ccf8`
- `07_at_afront.png` `75a45edefc36bfad2e4feb60979998cfeaaa3e462ee5bc1d5a475f229f36bbad`
- `09_after_hits.png` `49620efafabe19ef0a6c07ed0d3be2a97264dad392a7f0e76975a3a93371482e`
- `11_inside_room.png` `fa14b072382cff82e7f705e7b4056c6998d5eced199b635534e6ff821d6440d4`
- `12_final.png` `d9e96dd34d2cdeb496ad41ba8cc45839f57bb5f1877eb056c41ab08df52ecfd5`

`02a` / `02c` / `02d` 三张顶栏 SHA256 相同，都是 `a69e63e247e5a4678edb3f4b739161df42e0ad12ff7b57859d9fd13381f776a0`（地址栏同为 `127.0.0.1:18066`，顶栏画面一致）。完整清单见 `EVIDENCE_SHA256.txt`。

Hook / play / serve / start 脚本在 `desktop_verify_r7/scripts/`，未覆盖 r6 脚本。
