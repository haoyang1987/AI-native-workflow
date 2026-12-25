# 模板外部经验与渠道规格

2026-12-22 检索整理，作为[素材模板规范](../workflow/lines/templates.md#骨架规矩)里“骨架规矩”和毕业检查的依据。

网页试玩默认只用来做玩法演示和录视频，不当试玩广告投放。所以：第一、二节只在决定投试玩广告时才用；第三节里“按帧驱动、不用墙钟和 `Math.random`”是录视频也必须守的，“`Math` 函数各引擎结果不同”只影响在 Safari 等非 Chromium 环境里重放，投试玩广告时才要管；第四节 UE 部分全部适用。渠道规格经常变：每接一个新渠道、或距上次核对超过 3 个月，先按下表链接重新核对，再改本文件的日期。以下内容为转述，原文见链接。

## 一、试玩上线：各渠道封装

所有渠道都要求一个自包含的包，运行时不发任何网络请求。大小上限多在 5 MB 左右，但包的形态、MRAID 版本和跳商店的调用各不相同，给一个渠道做的包，换渠道通常点不出去。

| 渠道 | 大小和形态 | 跳商店 | 其他要求 | 来源 |
|---|---|---|---|---|
| Meta | 单个 HTML ≤ 2 MB，或 ZIP ≤ 5 MB 且 ≤ 100 个文件；只用于应用安装目标 | `FbPlayableAd.onCTAClick()` | — | [admiral.media](https://admiral.media/playable-ads/meta/)、[Meta 开发者文档](https://developers.facebook.com/docs/app-ads/formats/playable-ad/) |
| Google Ads（应用广告系列） | ZIP ≤ 5 MB，≤ 512 个文件，资源用相对路径 | `ExitApi.exit()`（需引入 `exitapi.js`）；不引入时 Google 自己加 Install 按钮 | `<head>` 里要有 `<meta name="ad.orientation" content="portrait">` 这类方向声明；标签要写明结束标签，`<path />` 这类自闭合写法不收，内联 SVG 可能要拆成单独文件；不能用 localStorage；用户互动前不出声 | [Google Ads 帮助](https://support.google.com/google-ads/answer/9981650?hl=en) |
| Unity Ads | 单个压缩过的 `index.html` < 5 MB，所有资源 base64 内联 | `mraid.open()`，只能在玩家互动后点 CTA 时调用，不能是第一下点击 | MRAID 3.0 由 Unity 注入，包里不要再放 MRAID 脚本；不能用 expand、resize、自定义关闭按钮；支持 iOS 13+、Android 5+；不自己发归因事件 | [Unity 试玩规格](https://docs.unity.com/en-us/user-acquisition/creatives/specifications/playable) |
| AppLovin | 单个 HTML ≤ 5 MB，资源内联 | `mraid.open()` | MRAID 2.0；先等 ready 事件或确认状态不是 loading 再调 MRAID；横竖屏都要能用 | [AppLovin 规格](https://support.applovin.com/en/growth/promoting-your-apps/welcome-to-applovin/creative-specs-and-guidelines)、[sprites.ai 汇总](https://www.sprites.ai/playable-ads/specs) |
| TikTok | ZIP 压缩后 < 5 MB，`index.html` 在第一层，旁边放 `config.json` | `window.openAppStore()` | `config.json` 里 `Playable_orientation`：0 都行、1 竖屏、2 横屏；TikTok SDK 放在 body 末尾、自己脚本之前；不用 MRAID，不能外部请求和跳转 | [sprites.ai 汇总](https://www.sprites.ai/playable-ads/specs) |
| Mintegral | 单个 HTML ≤ 5 MB，横竖屏不固定尺寸 | 未公开，按渠道对接时核对 | — | [sprites.ai 汇总](https://www.sprites.ai/playable-ads/specs) |
| ironSource 交易平台 | 形态不同：MRAID 2.0 标签（裸 HTML 片段），设备下载总量 ≤ 4 MB，资源用 HTTPS 绝对地址 | MRAID | 与 DAPI 形态不是一回事，按实际接入的渠道核对 | [sprites.ai 汇总](https://www.sprites.ai/playable-ads/specs) |

我们的模板要求单个 HTML ≤ 800 KB，比上表都严，不用改。

## 二、试玩上线：审核和设计经验

Unity 列出的最常见拒审原因（按频率）：内容跑不起来；用游戏元素偷偷跳商店；不适配横竖屏；声音不理会 iOS 静音键；安装按钮坏了；锁屏或切后台后声音不停；没有玩家互动就跳转；假报错或假系统提示；一点就到 CTA、没有玩法。来源：[Unity 试玩最佳实践](https://docs.unity.com/en-us/user-acquisition/creatives/best-practices/playable)。

同一来源的设计建议：

- 第一帧就是能操作的局面，不放 logo、开场动画。点击目标只有一个、清楚。
- 平台会在顶部和底部画倒计时、关闭、隐私按钮，位置还会变。可点的东西（HUD、提示、下载按钮）放中间安全区，上下边只放背景。横屏时上下要留更多。
- 结束屏延续试玩里的角色和奖励，只留一个 CTA，用动词开头。不做假关闭按钮、假系统界面，不把 CTA 伪装成玩法。
- 包体超限时，先合并图集、降低图片分辨率、压缩音频，最后一步一定要压缩代码。
- 先在桌面浏览器测（包在没有 MRAID 时也要能跑），再上真机测。很多拒审问题只在真机上出现。

## 三、网页仿真和录制的确定性

- ECMAScript 规范里 `Math` 的 37 个函数中只有 14 个结果唯一，22 个允许各引擎有不同结果，`Math.random` 本来就会变。Chrome、Firefox、Safari 用的数学库不同，同一个调用可能差在最后一位。来源：[stdlib：Whose maths is it?](https://blog.stdlib.io/whose-maths-is-it/)、[stdlib across engines](https://blog.stdlib.io/stdlib-across-engines/)。结论：仿真状态里只用结果唯一的运算（加减乘除、`Math.sqrt`、`floor`、`round`、`abs`、`min`、`max`、`imul`、`fround` 等）；`sin`、`cos`、`atan2`、`hypot`、`exp`、`pow` 只用在画面上，或者换成自带实现、查表，或者像 006 那样把状态量化。
- 逐帧渲染视频的成熟做法（Remotion）：所有动画只由帧号驱动；不用 `Math.random`、CSS 动画和墙钟，否则会闪烁、重渲不一致；要随机就用带种子的随机数。来源：[Remotion：Flickering](https://www.remotion.dev/docs/flickering)、[Remotion：CSS 动画](https://www.remotion.dev/docs/troubleshooting/css-animations)。我们的 `playable-core` 用固定步长和虚拟时钟，已经是这种做法；规矩是骨架里不要引入例外。

## 四、UE 命令行渲染

| 经验 | 对模板的要求 | 来源 |
|---|---|---|
| MRQ 命令行有三种用法：指定序列加设置资产、指定整个队列、用 Python Executor 完全自控。Python Executor 需要在项目 `Content/Python` 放 `init_unreal.py` 来注册 | `render.py` 用 Python Executor，渲染设置在代码里生成，不依赖存好的设置资产（新版本存的资产旧版本打不开） | [Epic：MRQ 命令行渲染](https://dev.epicgames.com/documentation/unreal-engine/using-command-line-rendering-with-move-render-queue-in-unreal-engine?lang=en-US) |
| UE 的实时效果要用上一帧的数据，可分发的最小单位是一个镜头，不是一帧 | 要并行就按镜头拆，不按帧拆 | 同上 |
| 抗锯齿、光照、粒子都需要预热帧，否则镜头开头几帧不干净。MRQ 抗锯齿设置里有“用镜头切换做预热”；Movie Render Graph 的预热帧更耗时 | 每个镜头前留预热帧，数量写进 `template.json`，按实测定 | [Epic：Pre-roll](https://dev.epicgames.com/documentation/unreal-engine/setting-up-pre-roll)、[Off World Live：Warm-ups](https://knowledge.offworld.live/articles/6313353-warm-ups) |
| 引擎 tick 和输出帧率保持一致，模拟结果才和 MRQ 渲染一致 | 引擎固定帧率 = 序列帧率 | [Epic：Display Rate](https://dev.epicgames.com/documentation/unreal-engine/setting-your-display-rate?lang=en-US) |
| Niagara 系统参数不变时应能重复得到同样结果 | Niagara 打开确定性、固定种子；程序化摆放用带种子的 Random Stream | [Epic：Niagara 缓存与重用](https://dev.epicgames.com/documentation/en-us/unreal-engine/caching-and-reusing-your-system)、[带种子的程序化示例](https://github.com/b0ssk/ue5-procedural-dungeon-bp) |
| 贴图还在加载就开始渲染，会糊，用时也不稳定 | 开 Flush Streaming Managers，或命令行加 `-notexturestreaming` | [Epic 论坛](https://forums.unrealengine.com/t/varying-render-times/2880116/6)、Epic 命令行示例 |
| 中途停下第二天续渲，粒子和灯光不会从原位置接上 | 一个镜头一次渲完，不断点续渲 | [Epic 论坛](https://forums.unrealengine.com/t/any-way-to-stop-resume-render-maintaing-consistency-with-niagara-and-light-effects/2382219) |
| 开了 MRQ 自带的命令行编码器，偶尔编完不退出 | MRQ 只输出 PNG 序列，由我们的 ffmpeg 编码和质检；外层脚本设总超时，超时就结束进程、记失败 | [Epic 论坛](https://forums.unrealengine.com/t/movie-render-queue-doesnt-exit-after-encode/2565772) |
| 首次打开会编译着色器、建派生数据缓存，很慢 | 批量前先空跑一次；首次渲染用时单列，不算进效率 | [Epic 论坛](https://forums.unrealengine.com/t/recompiling-building-shaders-textures-animations-etc-first-pie-launch-every-time/2521020) |

## 五、UE 做买量视频

| 经验 | 对 UE 线的要求 | 来源 |
|---|---|---|
| 4X 竞品 Top100 里，88 条以俯看为主，80 条有地面标记，84 条能看到物资、队伍或场地变化。评审先看玩家做了什么、局面怎么变 | 灰模先锁路线、敌我距离、要保住的东西；静音复述目标、动作、结果；光照版缩到手机宽度复查；特效排接触前、峰值、消散后三帧看 | 团队《UE 素材评审手册》，`grok/collab` 分支 `grok-collab/sessions/素材内容表达及用户研究/材料/REPORT_报告正文.md`（2026-12-16） |
| Meta 9:16（Reels、Stories、竖版 Feed）要求上 14%、下 35%、左右各 6% 不放文字、logo 和关键元素；1080×1920 上约为上 269、下 672、左右 65 像素 | 关键动作和文字放中间安全区；模板带一张只在预览时显示的安全区参考层 | [Meta 安全区汇总](https://adsuploader.com/blog/meta-ads-safe-zones) |
| TikTok 信息流广告下方被文案、账号名、按钮遮得更多，各家测量从约 540 到 660 像素不等，且随文案长度变化 | 下方留得比 Meta 更多；以 TikTok 后台预览为准 | [TikTok 规格汇总](https://www.manypixels.co/blog/social-media-design/tiktok-ad-specs)、[Creative Milkshake](https://www.creativemilkshake.com/blog/tiktok-safe-zone) |
| UE 做大群体的成熟做法是把动画烘到贴图（VAT）再用实例化渲染，或用 Mass 管行为、Niagara 渲染，每个单位不做成完整角色 | 军队、尸群用 VAT 实例化或 Mass、Niagara 群体方案 | [Jettelly：MassBattle](https://jettelly.com/blog/how-massbattle-runs-100-000-fighters-in-unreal-engine/)、[UE 群体方案汇总](https://vrealmatic.com/unreal-engine/crowds) |
| 从 sRGB 图片编成 H.264 时，ffmpeg 默认转换常让颜色偏移，只写输出标记不一定生效 | 编码时显式做 sRGB → BT.709 转换，并写色彩标记；抽帧和 PNG 对比颜色 | [FFmpeg colorspace](https://trac.ffmpeg.org/wiki/colorspace)、[ASWF 编码指南](https://github.com/AcademySoftwareFoundation/EncodingGuidelines/blob/main/Quickstart.md) |
| Fab 标准许可分个人版和专业版；只限 UE 的资产可以渲成视频商用，但要在引擎里使用 | 公司商用按专业版核对；资产文件不拿出 UE | [Fab 许可说明](https://dev.epicgames.com/documentation/fab/licenses-and-pricing-in-fab)、[Epic 论坛](https://forums.unrealengine.com/t/license/1874357) |

参考：已有外包工作室用 UE 为 Belka Games 的《Train of Hope》做买量视频，见 [Sunstrike Studios 案例](https://sunstrikestudios.com/en/portfolio/game-ad-video-creative-unreal-engine-train-of-hope/)。有开源的 AI 技能在做“Python 搭关卡 + MRQ 无头渲染 + 数值校验帧”，可参考思路：[unreal-render](https://github.com/skyeyesec333/unreal-render)。

内容已转述，原文以链接为准。
