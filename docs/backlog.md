# 待办

来自 2026-12-22 的全仓评审，按工作流需要排序。标签说明：`WEB` 挡网页线出片，`UE-QC` 挡公司 PC 上做 UE 成片质检，`SEC` 安全，`BUILD` 新机器构建，`AD` 只在投试玩广告时才需要，`LATER` 不急，`FROZEN` 冻结中不修。修完一项就删掉一项，写进提交说明。

## 先修

| 标签 | 位置 | 问题 | 修法 |
|---|---|---|---|
| `SEC` | `integrations/obsidian-publish/redact.mjs:9` | 正则以 `\b` 开头，`OPENAI_API_KEY=…`、`GITHUB_TOKEN=…` 这类写法不会被脱敏；数组和嵌套对象里的敏感键也会漏 | 去掉 `\b`；按值特征补 `sk-`、`ghp_`、JWT 规则；递归时继承父键；补测试 |
| `WEB` `UE-QC` | `packages/workflow-tools/media/titles.py:57`、`gallery.py`、`repair.py`、`matrix.py`、`pipelines/run.py` 等 | 文本读写没写 `encoding='utf-8'`，中文 Windows 下字幕和页面会乱码 | 所有文本读写统一加 `encoding='utf-8'` |
| `UE-QC` | `packages/workflow-tools/media/qa.py:42`、`repair.py:3` | 用了只有 Unix 才有的 `fcntl`，Windows 上质检直接报错 | 换成跨平台文件锁，或在 Windows 上用 `msvcrt.locking` |
| `UE-QC` | `packages/video-studio/process.mjs:5`、`workflow-tools/batch.py:10`、`media/qa.py:15`、`verify-batch.py:38` | ffmpeg 路径写死为 `~/.local/bin/ffmpeg` | 先读 `FFMPEG_BIN`/`FFPROBE_BIN`，再回落到 PATH；集中到一处 |

## 模板化

| 标签 | 位置 | 问题 | 修法 |
|---|---|---|---|
| `WEB` | `packages/workflow-tools/media/plan.py`、`matrix.py`、`bodies.mjs`、`titles.py`、`variant.mjs` | 批量出片只认 007：路径、皮肤、钩子、剧本写死在代码里 | 改为从模板目录读 `params.schema.json`、`variants/` 和说明卡里声明的皮肤、剧本、钩子 |
| `WEB` | `examples/` | 两个样例还不是模板目录结构 | 007 迁到 `material-templates/web/T-WEB-gate-runner/`，补 `params.schema.json`、`variants/`、说明卡；同步改 `build.mjs`、`plan.py`、`variant.mjs`、`media/story/rules.js` 里的路径 |
| `WEB` `UE` | 构建入口 | 构建前不校验参数范围 | 构建前用模板的 `params.schema.json` 校验参数文件，越界拒绝构建 |
| `WEB` | `packages/playable-verify` | 骨架规矩没有自动检查 | 加一项扫描：`rules.js` 里出现 `Date.now`、`performance.now`、`setTimeout`、`Math.random` 就报错 |

## 再修

| 标签 | 位置 | 问题 | 修法 |
|---|---|---|---|
| `BUILD` | `package.json` 的 `build` | 006 需要的 `.glb` 被忽略，干净克隆上构建必失败，007 也跟着不构建 | 根脚本只构建 007；006 单独 `build:006`，缺 GLB 时给明确提示 |
| `BUILD` | `packages/factoryctl/requirements.txt` | 缺 `Pillow>=10.1` | 补上 |
| `WEB` | `packages/playable-core/runtime.js:54` | 手玩时渲染循环里抛一次错，画面就永久卡住 | `requestAnimationFrame` 放进 `finally` |
| `WEB` | `packages/playable-verify/cli.mjs` 墙钟门禁 | 1 秒预算、帧耗时这类门禁在慢机器上随机失败，挡住出片 | 改为只报告，不判失败 |

## 只在投试玩广告时

网页试玩默认只用来录视频，不当试玩广告投放（2026-12-22 浩洋确认）。下面这些只在浩洋决定把某个演示投成试玩广告时才修，修完再投。

| 标签 | 位置 | 问题 | 修法 |
|---|---|---|---|
| `AD` | `packages/playable-core/adapters.js:27`、`runtime.js:29` | 构建不注入 `clickUrl`，点“安装”只会静默重开 | 构建时要求 `clickUrl`；`cta()` 失败不静默重开；验证门禁检查 `clickUrl` |
| `AD` | `examples/*/rules.js` CTA 文案 | 写着 PLAY AGAIN，实际跳商店，容易被拒审。录视频时 CTA 在后期叠加，不受影响 | 由 spec 提供 `ctaLabel` |
| `AD` | `packages/playable-core/adapters.js`、`build.mjs:23` | 只接了 Meta、DAPI、MRAID；没有 Google 的 `ExitApi.exit()` 和 TikTok 的 `window.openAppStore()`。生成的 HTML 没写 `<head>`、`<body>` 和结束标签，也没有 `ad.orientation`，Google 会拒收 | 按渠道出封装：Google 出 ZIP 并补方向声明和完整标签，TikTok 出 ZIP 加 `config.json`。规格见[模板外部经验](reference/template-practices.md#一试玩上线各渠道封装) |
| `AD` | `packages/playable-core/runtime.js:16,55`、`foley.js` | 只看到按容器可见性和 `document.hidden` 停声，没看到 iOS 静音键处理；这两项是 Unity 常见拒审原因 | 真机核对锁屏、切后台、静音键三种情况，缺的补上 |
| `AD` | `packages/playable-core/view/index.js:55` | 没处理 WebGL 上下文丢失，手机切后台后可能一直黑屏 | 监听 `webglcontextlost` 和 `restored` |
| `AD` | `packages/playable-core/build.mjs:20` | 目标 `es2020` 却用了 `.at()`、`OffscreenCanvas`，旧 iOS WebView 会崩 | 换掉 `.at(-1)`；无 `OffscreenCanvas` 时回退 |
| `AD` | `examples/k2-007p01/rules.js:79` | 没像 006 那样固定浮点，iOS 上 bot 轨迹可能和录制时不同。录视频都在 Chromium，不受影响 | `Math.hypot` 换 `Math.sqrt`，或对状态做固定 |
| `AD` | `packages/playable-verify/cli.mjs:91` | 渠道 SDK、外部请求的门禁只查字符串，拦不住 | 用打包产物在渠道容器替身里做契约测试 |
| `LATER` | `packages/video-studio/render.mjs`、`audio.mjs` | 网页线每个 tick 出一帧，只支持 60 fps；模板写别的帧率会被 `cli.mjs` 直接拒绝。质检已经能读模板帧率 | 需要时按 tick 抽帧（例如 30 fps 每两个 tick 取一帧），音频仍按 tick 切，再在 Mac 上实测 |
| `UE-QC` | 编码脚本 | UE 出 PNG 序列后还没有统一的编码脚本，颜色转换和色彩标记容易漏 | 写一个共用的 PNG 序列 → H.264 脚本：sRGB → BT.709 显式转换、写色彩标记、混入后期音轨 |
| `LATER` | `packages/workflow-tools/workflow:50` | `asset-pack` 直接执行无扩展名脚本，Windows 不能执行 | 用 `[sys.executable, path]` |
| `LATER` | 全仓 | 没有 CI，也没有统一测试入口 | 加一个最小 CI：`node --test`、Python 单测、链接检查 |
| `LATER` | `integrations/*` 多处 | 写死 `/Users/<用户名>/...` 个人路径 | 改为从 `HOME` 或环境变量推导 |

## 冻结

| 标签 | 位置 | 说明 |
|---|---|---|
| `FROZEN` | `packages/factoryctl` | 工具指纹含 mtime、心跳失败不杀子进程、Windows 锁语义不同等问题。factoryctl 冻结期间不修 |
