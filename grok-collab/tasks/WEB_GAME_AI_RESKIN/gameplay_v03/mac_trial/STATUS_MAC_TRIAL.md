# 006 v0.3 Mac 桌面 Chrome 试开结果

时间：2026-11-26 16:37（Asia/Shanghai，UTC+8）
机器：HaoyangMacBook Pro（machineId `1c4e281f-300d-4b31-ae1e-6f044a08cd59`）
范围：把已原样打好的 v0.3 app 包放到 Mac，用桌面 Chrome 打开，确认能否出游戏画面。未改已批数值，未重开制作，未启 T-2，未做正式 VERIFY，未按录制，未玩完一局。未把软件渲染或 Headless 当作出画面依据。

## 包与路径

- Box zip：`/workspace/tasks/WEB_GAME_AI_RESKIN/gameplay_v03/mac_trial/WEB_GAME_AI_RESKIN_006_v0.3_app.zip`
- Box / Mac zip SHA-256（解压前复核一致）：`d848109d5b2b28067ea2520df80f72c63ac13071991c24f7e93381405f38b899`（1519959 字节）
- Mac 解压路径：`/Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03/app/`
- 内含 `serve.mjs`、`index.html`、`src`、`vendor`、`assets`、`config.json`
- BUILD：`006-v0.3-5e9a02611304cdf9`；`package.json` version `0.3.0`
- 解压后未修改任何游戏文件或 `config.json`（文件时间仍为 2026-11-25）
- 未覆盖 v0.2：`/Users/zhaohaoyang/Documents/Codex/2026-11-25/web_game_ai_reskin_006_demo_v02_k2skin/` 仍在
- 未写入家里电脑或公司 PC

## 启动方式

- 检查 `127.0.0.1:4176` 空闲后，在 app 目录执行：`node serve.mjs`（未改 `serve.mjs`，未使用 PORT 覆盖）
- URL：`http://127.0.0.1:4176/`
- 端口：4176
- 服务已留下：是。监听进程 `node` PID 38391，`127.0.0.1:4176` 仍在 LISTEN
- 终端输出：`裂巷救援 · http://127.0.0.1:4176/`

## 桌面 Chrome

- 是桌面 Google Chrome 应用（`/Applications/Google Chrome.app`），不是 Headless，不是 `file://`，未使用 box 浏览器
- 按要求先用 `open -a "Google Chrome" "http://127.0.0.1:4176/"` 打开已有用户配置里的窗口（进程 PID 29018，命令行无 `--headless`）。该窗口标题为「裂巷救援 · 006」，页面直接进入试玩，角色外观为 K2，加载层文案曾为「正在装配链球…」
- 该已开窗口在加载完成后：`#loader` 带 `hidden`、`display:none`，`#game` 画布 540×960，WebGL 可用，页内计时在走，皮肤为 `k2`

## 截图方法与限制

- 系统 `screencapture` 对主屏、外接屏和区域截取均失败，错误为 `could not create image from display` / `could not create image from rect`。原因是执行 Shell 的进程没有屏幕录制（TCC）权限，不是游戏没出画
- 因此另启了一个可见的桌面 Chrome 窗口（独立临时配置，PID 39219，命令行无 `--headless`），用页面合成结果 `Page.captureScreenshot`（`fromSurface: true`）拍下标签页视口。这是桌面 Chrome 里实际合成出的画面，不是 Headless
- 截图文件名：`chrome_desktop_cdp.png`（2880×1724 PNG，Retina 视口；不含浏览器标签栏外框）

## 是否出了游戏画面

- 是。加载层已消失，`#game` 画布上出现了游戏场景，不是只有 HTML 壳、白屏、崩溃页，也不是一直停在「正在装配链球…」
- 截图中可见：中间 9:16 画布为灰色地砖场地；下方有持深色链球的角色，站在绿色十字营地标记附近；有「铁球 -10 币」「仓棚 0/4」地贴和右侧小棚；上方砖墙围成的房间里有三个人物；HUD 显示币 0、砖 0/8、铁球 Lv.1、0/3；页脚为「手动操作」「9:16 / 00:31」；左侧为「骷髅街区」「v0.3」，行动记录「00:00 已进入骷髅街区」；右侧操控台已选「手动」「K2 角色」，录制按钮未按下

## 截图与 SHA

- Mac：`/Users/zhaohaoyang/Documents/Codex/2026-11-26/web_game_ai_reskin_006_demo_v03/screenshots/chrome_desktop_cdp.png`
- Box：`/workspace/tasks/WEB_GAME_AI_RESKIN/gameplay_v03/mac_trial/chrome_desktop_cdp.png`
- SHA-256：`02466876569a6bf0410b582bd6f35f80b8c8ed02ee516a47e3dcdf521464532a`（1006298 字节，Mac 与 Box 一致）
- 伴随元数据：`chrome_desktop_cdp_meta.json`（Mac / Box 同名目录）
- 截取时刻（元数据 UTC `2026-11-26T08:36:31.361Z`）= 2026-11-26 16:36:31（Asia/Shanghai）
- 当时 DOM：loaderHidden=true，gameTime=00:30，skin=k2，标题「裂巷救援 · 006」

## 关键文件 SHA-256（解压后原样，未改）

- `app/serve.mjs`：`092f9d10fe06afacc6a3ad10b3a3aaf15c2c57855f81af4e88fdcd5e7900dced`
- `app/index.html`：`ac9b76d8777e070c35148f54793094b41714cd35c1370b3f7dd70bbdeb083e8d`
- `app/config.json`：`82b5c6442a70a293a0fcddb06b057b99671802dfb9bf43f2ea4fd404e9c5d4ed`
- `app/package.json`：`22802ade42810124df68198d61f78dad4f00458457dec8fdcbe3fce2b19f3887`
- `app/src/version.js`：`11d775874f5febba103c782246e41dab3e54f58f1d779727035d7beb2daa00da`
- `app/src/main.js`：`25e08924eb0562985087a5f4fc2f14931be3adf872b17b98a7ac0b03f460c028`
