# 页内播放核验

**PARTIAL。抽查了 6 张底稿视频卡。3 个真实单片已在库内发起播放，当前环境无法解析官方播放器域名，实播确认 0 条。另 3 张是网页来源，界面说明了不能直接播放的原因，并保留原链接。** 放大、还原、重新加载和关闭清理已实测。各平台控件的播放、暂停及时间推进仍待片源可达时复核。

本地文件和本机回环入口支持官方页内播放器。直接通过内网主机访问时，此类来源提供原链接。内网同源的媒体直链仍可使用原生播放器，本次底稿没有可作实播检验的此类文件。

## 视频来源盘点

207 张视频卡共有 204 个不同的原链接，迁移后的 207 组卡 ID 与 URL 逐条匹配。可按单片构造官方播放器的共有 197 张，其中 YouTube 193 张（观看页 190、已有嵌入地址 3），哔哩哔哩 4 张。另有 YouTube 搜索页 4 张、Steam 2 张、GameSpot、Google Play、App Store、FunPlus 各 1 张。输入包没有视频文件。底稿文字中提到的历史文件名和核片时长无法用于本次原生播放验收。

## 实际样本

下表均由本地预览搜索真实卡 ID，点击标题打开详情，再按可用入口操作。所有样本都核对了页内后备链接。

| 素材与底稿 ID | 页内结果 | 原链接 |
| --- | --- | --- |
| Paper.io 2 · `v-w6-84-1-inc-w6-84` | YouTube 观看页生成单片播放器。域名解析失败。重试后旧 iframe 已释放，仅保留一个新 iframe。 | [YouTube 原片](https://www.youtube.com/watch?v=tjnyIiCkp9Q) |
| 球球大作战 · `v-d11-3-inc-d11` | 哔哩哔哩单片播放器。Chromium 和 Apple WebKit 都未能解析播放器主机。 | [哔哩哔哩原片](https://www.bilibili.com/video/BV1js411y7Yf) |
| Hole.io · `v-holeio-inc-hole` | 底稿已给出 YouTube 嵌入地址。页内请求该片的官方隐私增强播放器，域名解析失败。 | [YouTube 原嵌入地址](https://www.youtube.com/embed/hm278rqQEdg) |
| Subnautica · `v-subnautica-search-k2-cleanup` | 搜索结果页缺少单片 ID，显示原因，可打开平台搜索结果。 | [YouTube 搜索](https://www.youtube.com/results?search_query=Subnautica+official+trailer) |
| Bloons TD 6 · `v-bloons6-inc-shoot-td` | Steam 商店页没有独立片源，显示商店后备入口。 | [Steam 商店](https://store.steampowered.com/app/960090/Bloons_TD_6/) |
| Hitman Sniper · `v-hitman-shadows-inc-aim` | GameSpot 视频介绍页缺少可核实的嵌入地址，显示原页面入口。 | [GameSpot 原页](https://www.gamespot.com/videos/hitman-sniper-the-shadows-official-launch-trailer/2300-6457513/) |

## 浏览器记录

- Chromium 151 直接打开本地预览。首页及 6 张卡仅查看详情时，外部请求数和媒体元素数均为 0。点击 3 个真实单片后，每次只有 1 个 iframe。3 次实际调用浏览器全屏并还原，关闭后残余媒体元素均为 0。两个官方域名均返回 `net::ERR_NAME_NOT_RESOLVED`，没有视频画面或时间推进。App 只能观察到跨站请求未回传播放状态，因此保留重试和原链接。 [浏览器逐条记录](evidence/playback-browser.json) · [无播放确认的实测画面](evidence/playback-unconfirmed.png) · [网页后备画面](evidence/playback-search-fallback.png)
- Apple WebKit 用入口文件正文及其本地文件 URL 加载同一套资源。B 站样本从点击前 0 个媒体元素变为 1 个官方 iframe，平台请求未携带 Referer。系统返回 `NSURLErrorDomain -1003`（找不到主机），播放器子页面视频元素为 0。放大和关闭释放通过。 [WebKit 记录](evidence/playback-webkit.json)
- 在浏览器内拦截全部请求，以合成页面验证私网来源保护。即使 HTTP Referer 与子页的 `document.referrer` 均为空，标准 iframe、credentialless、opaque sandbox 和双层 iframe 的子页仍能通过 `location.ancestorOrigins` 读到合成父主机名。最终实现把非回环 HTTP(S) 入口按本项目内网处理。对第三方平台单片，HTTP 与 HTTPS 两种入口都只显示原链接，均创建 0 个 iframe、发出 0 个平台请求。内网页嵌套回环页时也生效。独立文件入口无 Referer，独立回环入口最多提供中性回环源和端口，均保留页内播放器。这组检查只使用本机拦截响应。 [隔离与最终行为记录](evidence/playback-privacy.json)

## 联网复核

在可直连片源平台的授权本机环境打开预览，搜索 `v-w6-84-1-inc-w6-84` 或 `v-d11-3-inc-d11`，点封面进入页内预览。在平台画面内播放、暂停、继续并观察时间推进，记录卡 ID、播放时间和结果。若平台显示嵌入、登录或地区限制，原链接与平台提示可以一同用于定位。 [打开本地预览](preview/index.html)
