# 小红书笔记只读分析：谷歌反重力（Antigravity）地区限制秒过

抓取与阅读时间：2026-11-24 18:38–18:41（Asia/Shanghai，UTC+8）  
任务约束：只读解释；未执行笔记步骤；未改账号国家/付费资料/网络/工具；未安装、未登录、未索取凭据；未绕过控制。

## 1. 真实来源 URL

- 用户短链：https://xhslink.cn/o/AFJr7eWufLg  
  （同路径 https://xhslink.com/o/AFJr7eWufLg 也 302 到同一笔记）
- 短链 302 目标（小红书站）：  
  https://www.xiaohongshu.com/discovery/item/6ae0b0ff0000000028022ad7  
  分享参数含 `xsec_token=<REDACTED>
- 从本环境跟随跳转后，xiaohongshu.com 再次 302 到国际站并 200：  
  https://www.rednote.com/discovery/item/6ae0b0ff0000000028022ad7  
  （页面 og:url 同此，带完整分享参数）
- 笔记 ID：`6ae0b0ff0000000028022ad7`
- 页面 `<title>` / og:title：谷歌反重力（Antigravity）地区限制秒过 - rednote

本环境无浏览器。正文与图来自上述公开 HTML 的 `__INITIAL_STATE__` 与 CDN 图，不是猜测。

## 2. 笔记元数据（页面 SSR）

- 标题：谷歌反重力（Antigravity）地区限制秒过
- 作者昵称：摆烂王充实（userId `64a2ca8a000000000b017619`）
- 类型：`normal`（图文）；属性含 `long_text_to_image`（方法写在图里，不是长文正文）
- 页面 `time`（发布时间）：2026-10-28 13:11（Asia/Shanghai）
- 页面 `lastUpdateTime`：2026-10-27 22:11（Asia/Shanghai），早于 `time`，含义不明，原文如此
- 抓取时互动：赞 839、收藏 1,126、分享 254、评论 52
- 英文翻译标题（平台机翻，非作者另发）：Google Antigravity Region Lock? Bypassed in a sec!

## 3. 原文范围（什么是笔记原文，什么不是）

### 3.1 文字说明（caption / desc）——全文仅此

> 谷歌反重力（Antigravity）登录地区限制秒过，避坑和实操方法 👇  
> #谷歌反重力 #Antigravity #登录报错 #AI编程 #AI工具 #程序员 #AI新手村 #AI替我说

caption 没有步骤。平台机翻 desc 同义，不另作依据。

### 3.2 五张正文图（方法全部在图里）

本地：`images/img0.jpg`–`images/img4.jpg`（另存平台机翻图 img0_trans / img4_trans，仅作对照，分析以中文原图为准）。SHA256 见 `image_sha256.json`。

**图0（封面）转写：**  
GOOGLE ANTIGRAVITY；谷歌反重力（Antigravity）登录，地区限制「秒过」；先说几个坑，再给一套能跑的步骤；避坑和实操，一次说清。

**图1 转写：**  
标题同 caption。正文：谷歌反重力（Antigravity）网页认证秒过，一跳回桌面客户端，直接被 oauth2.googleapis.com/token 超时糊脸。作者第一反应是「国内 IP 被风控了」。作者判断：大概率不是封号，是「客户端自己没走代理」。  
附图为桌面端登录失败黑底截图，可见英文：There was an unexpected issue setting up your account. 以及对 `https://oauth2.googleapis.com/token` 的 Post 失败，Windows 风格 `dial tcp 74.125.20.95:443` 连接超时 / 对端无响应。按钮有 Continue with different account。  
文末未写完：浏览器登录时走了本地网络工具（代理），所以认——接下图。

**图2 转写：**  
接上：证页秒过；但客户端换访问令牌（Token）那一步绕过了代理、自己直连，才超时。它底层是 Chromium，认代理参数，强制让它走代理就行。  
随后给出两套让 Windows 桌面程序 `Antigravity.exe` 走本机代理端口的启动方式（手动启动参数；以及用脚本/环境变量长期接管快捷方式）。并提醒不要照抄默认端口，换成自己的本地端口。  
（此处不复述可执行命令或脚本内容。）

**图3 转写：**  
上图为已进入后的产品首页「Get Anything Done with Antigravity」。  
【登进去后】安全与数据授权页有个默认勾选的框，勾了对话和代码可能被 Google 拿去训练。有公司代码、生产密钥、客户资料的立刻取消，不影响使用，设置里随时能改。  
中图为 “Security Notice & Data Use” 勾选页截图。  
【避坑】端口不要照抄常见默认值，看自己网络工具的实际本地端口；换代理只改脚本一处；不要再双击原 exe，认准接管后的入口。

**图4 转写：**  
收藏备用，装的时候对着排坑 ✅  
（无更多步骤。）

### 3.3 评论（不是笔记正文）

SSR 只带出评论 52 条中的部分：标注 L1 12 条，本次 HTML 仅加载 5 条一级评论及若干回复。未加载的评论是缺口，不以未见到的评论补步骤。

已加载评论的要点（只作旁证，不当作作者方法）：

- 有人写「登录通过了，但提示用不了模型；Pro 开了，手机端能用，CLI 用不了」。
- 有人说「还是不行」，回复出现「去改区」；另有「改成哪个 ip」「改新加坡了，gmail 不给过」。
- 有人把更改理由写成「经常使用 V」，自称第二天通过；另有人问是否通过。
- 有人「可以进去，地区也改了，但无法使用最新的模型」。

## 4. 产品对象

笔记针对的是 **Antigravity Windows 桌面客户端**（文中明确 `Antigravity.exe`、桌面/开始菜单快捷方式、Chromium 内核客户端），场景是：浏览器里网页 OAuth 认证已过，跳回桌面端换 token 失败。

它不是在讲 Antigravity CLI，也几乎不涉及 Gemini 网页版。图3 产品界面是桌面/IDE 风格欢迎页，不是 CLI 输出。

## 5. 该方法在做什么（解释，非操作指南）

标题写成「地区限制秒过」，但正文诊断的并不是账号地区资格政策，而是一次 **桌面客户端的网络路径问题**：

1. 浏览器走了本机网络工具（代理），所以网页登录页能过；
2. 桌面客户端在换 OAuth token 时直连 `oauth2.googleapis.com`（作者给出的失败是连到 74.125.20.95:443 超时），作者认为客户端没走代理；
3. 作者的「解法」是给官方 Windows 客户端强制指定本机代理，让 token 请求也走同一条出口。

这是在改 **客户端出站路径**，不是官方改区表单，也不是改账号国家/付款资料。标题把超时/代理问题包装成「地区限制秒过」，依据不足：截图错误是连接超时，不是 “not available in your location / not eligible”。

图3 后半是登录后的数据训练授权提示（隐私提醒），与地区资格无关。

## 6. 依据与风险

- **依据偏弱且错位：** 作者用自身一次 token 超时截图，排除「封号/国内 IP 风控」，改为「客户端没走代理」。对作者那种超时，代理路径解释可能成立；但不能证明这能解除 Google 的地区/资格政策，也没有官方文档或账号条款页截图支撑「秒过地区限制」。
- **账号与条款风险：** 强制官方客户端走代理，会改变 Google 看到的出口 IP。即使用意是修超时，也可能被用于伪装所在地，存在违反服务条款、触发风控或影响账号地区判定的风险。笔记未讨论这些风险。
- **评论区另有一条更直接的改区路径**（改账号关联地区、填写「经常使用 V」一类理由）。那是评论而非正文；那类操作会改账号国家关联，审核不确定，失败/反复申请有账号风险。本次未核验未加载的其余评论。
- **数据风险：** 笔记提醒默认勾选可能把对话和代码用于训练——这一点与地区问题无关，但是真实产品设置，值得知情（本次未打开产品、未改设置）。
- **操作风险：** 把快捷方式改去走本机代理端口，若端口/工具配错，只会造成登录或网络失败；不构成本次「解除 CLI 地区资格」的依据。

## 7. 与我们实际错误是否匹配

官方错误（任务给定，未在本笔记中出现）：  
**Antigravity CLI：current account not eligible because not available in your location**。  
同时：Gemini 网页版已登录且正常。

对照：

| 维度 | 笔记 | 我们的情况 |
| --- | --- | --- |
| 产品 | Windows 桌面客户端 `Antigravity.exe` | Antigravity **CLI** |
| 报错形态 | oauth token 连接超时（`oauth2.googleapis.com/token` / dial tcp 超时） | 账号 **not eligible**，因为 **not available in your location** |
| 已成功的部分 | 作者称网页认证能过，卡在跳回桌面换 token | Gemini 网页版已正常；卡住的是 CLI 资格/地区 |
| 作者归因 | 客户端没走代理 | 官方明确是位置/地区不可用，不是超时 |

**结论：不匹配。**  
这篇不能解释、也不能对上我们的 CLI 地区资格错误。网页版 Gemini 正常，只说明同一 Google 账号能用部分已开放服务，不能推出 CLI/Antigravity 已在当前账号地区放行。即使笔记方法对「桌面端 token 超时」有效，也解决不了 “not eligible / not available in your location” 这类政策校验。评论里已有「能登录但仍 CLI/模型不可用」「去改区」等声音，反而说明代理登录与地区资格是两件事。

因此：不应因这条链接去改代理、改账号国家、改付费资料或安装任何绕过工具。本次未执行任何此类步骤。

## 8. 缺口

- 评论 52 条未全部出现在 SSR 中，只读到 5 条一级及部分回复。
- 无浏览器实机渲染核对；但五张原图与 caption/标题已完整取到，方法正文无缺失。
- 未在本任务中打开 Antigravity CLI/桌面端或 Google 账号页复核当前账号条款国家（按约束主动不做）。

## 9. 本目录文件

- `ANALYSIS.md`（本文件）
- `get_cn.body` / `get_cn.headers`、`get_com.body` / `get_com.headers`（公开抓取原文）
- `initial_state.json`、`note_extracted.json`、`image_list.json`、`metas.json`
- `images/` 五张原图及两张平台机翻图，哈希见 `image_sha256.json`
