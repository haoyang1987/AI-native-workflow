# 证据清单与核查状态

核查时间：2026-11-25，Asia/Shanghai（UTC+8）。
「已核查」指本次用 WebFetch / curl / X API / GitHub raw 实际请求过，并记下 HTTP 状态或 API 返回。

## 身份与主页

| URL | 状态 | 说明 |
|---|---|---|
| https://x.com/poteto | 已核查（X API 200） | user id 2832427459；简介与 SpaceXSI affiliation 已取回 |
| https://x.com/SpaceXSI | 已核查（随 affiliation 返回） | 显示名 SpaceX Super Intelligence |
| https://www.linkedin.com/in/laurenelizabethtan | 部分核查 | curl 响应 HTTP 302（登录墙），未读取主页正文。搜索索引中有职位摘要，但不作逐字引用 |
| https://ai.engineer/code/2026/talks/lauren-tan | 已核查 HTTP 200 | 官方演讲页，日期 2026-11-11，身份为 SpaceXSI Principal Engineer |

## 她本人的帖与文章

| URL | 状态 | 时间（上海） | 说明 |
|---|---|---|---|
| https://x.com/poteto/status/2078527882499150286 | 已核查（X API） | 2026-07-19 01:10 | 「organic architecture」长帖全文 |
| https://x.com/poteto/status/2090546476464451907 | 已核查（X API） | 2026-08-21 05:08 | 「every team needs a gardener」长帖全文 |
| https://x.com/poteto/status/2093414407196012990 | 已核查（X API） | 2026-08-29 03:04 | /create-verification-skill 与用 Grok Bot 保养验证技能 |
| https://x.com/poteto/status/2094457600259842065 | 已核查（X API） | 2026-09-01 00:09 | pstack 指南 Pt.1。X API 返回了 article 正文。实体里另一个 article 短链 https://x.com/i/article/2094151284949688320 标注 404，**不要用那条短链** |
| https://x.com/poteto/article/2094457600259842065 | curl 响应头 HTTP 200 | 同上 | 保留；正文另有 teapawt 镜像 |
| https://teapawt.org/poteto/article/2094457600259842065 | 已核查 HTTP 200 | 镜像标注 Aug 31 | 已保存 `raw/pstack-guide-teapawt.html` |
| https://x.com/poteto/status/2102050467505430555 | 已核查（X API） | 2026-09-21 23:01 | 帖文写 2,500 PRs；附 2282 秒视频。未完整观看视频 |
| https://x.com/poteto/status/2121673563489140863 | 已核查（X API） | 2026-11-15 02:36 | 宣布 AIE 演讲上线，链到 YouTube 剪辑 |
| https://x.com/poteto/status/2122774297840398639 | 已核查（X API，含 note_tweet） | 2026-11-18 03:30 | 语音入职 10 分钟 + 发送前复述 + 存成 skill |
| https://x.com/poteto/status/2125029185379008573 | 已核查（X API） | 2026-11-24 08:50 | 推荐 pstack /reframe，并链到插件页 |

## 演讲、访谈与文字稿

| URL | 状态 | 说明 |
|---|---|---|
| https://ai.engineer/api/code/reading-download/transcripts/lauren-tan.md | 已核查 HTTP 200 | 官方机器转写，已保存 `raw/ai-engineer-official-transcript.md`。源视频标为 ZZ19zhYnDKY |
| https://www.youtube.com/watch?v=ZZ19zhYnDKY | 未逐段观看；curl 未单独记（官方稿引用） | AIE 直播源，演讲段落约 1:01:02–1:18:38 |
| https://www.youtube.com/watch?v=O_zcc6Xl12g | curl 响应头 HTTP 200 | 她本人转发的独立剪辑。未完整观看 |
| https://www.youtube.com/watch?v=NjoZoUm85x0 | curl 响应头 HTTP 200 | 第三方上传的 2000 PRs 演讲。未完整观看 |
| https://www.textpurr.com/transcript/how-i-shipped-2000-prs-last-month-trusting-ai-agentsgrok-botlauren-tan | 已核查 HTTP 200 | 第三方文字稿，已保存 `raw/textpurr-2000prs.html`。页上日期写 Sep 22，以她 X 帖 9 月 21 日 23:01（上海）为准 |
| https://shared.btbytes.com/2026/all-code-is-slop-except-mine.html | HTTP 403 | 声称清理稿，**本次未使用** |
| https://www.youtube.com/watch?v=y1-9yeYLJUo | curl 响应头 HTTP 200 | YC Lightcone《The Rise Of AI Coworkers》。未完整观看 |
| https://sozai.app/transcript/rise-of-ai-coworkers/ | 已核查 HTTP 200 | 第三方文字稿，已保存 `raw/lightcone-sozai.html` |
| https://aitinkerers.org/explore/topics/episodes/17-the-rise-of-ai-coworkers/transcript | 已核查 HTTP 200 | 另一份文字稿，已保存 `raw/lightcone-aitinkerers.html` |
| https://ulisten.ai/channels/y-combinator/grok-bot-what-changes-when-you-can-build-ai-teammates_JpJUHOe8bDo/transcript | HTTP 429 | 有部分内容，不作为主证据 |
| https://spoken.md/episode/the-rise-of-ai-coworkers-1000802343131 | 已抓取但正文被截断 / 需密钥 | 节目标注 2026-11-16；只用了开头可见部分核对说话人 |
| https://learnaivisually.com/interview-explained/tan-ugarte-ai-teammates | 已核查 HTTP 200 | 带说话人归属的整理，不替代原文字稿 |
| https://www.youtube.com/watch?v=Cmoh-yR-usA | 搜索命中，未作为主证据 | 标题含 Lauren Tan / Grokbot，未核对其是否完整独立演讲 |

## pstack 与代码

| URL | 状态 | 说明 |
|---|---|---|
| https://x.ai/bot/plugin/9717366 | 已核查 HTTP 200 | 「pstack for Grok Bot」插件页，已保存 `raw/pstack-plugin.html` |
| https://github.com/cursor/plugins/tree/main/pstack | curl 响应头 HTTP 200 | 官方仓库路径 |
| https://raw.githubusercontent.com/cursor/plugins/main/pstack/README.md | 已核查 HTTP 200 | 已保存 `raw/pstack-README.md`。开篇 “i'm poteto” |
| https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/poteto-mode/SKILL.md | 已核查 HTTP 200 | `raw/pstack-poteto-mode.md` |
| https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/create-verification-skill/SKILL.md | 已核查 HTTP 200 | `raw/pstack-create-verification.md` |
| https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/correct/SKILL.md | 已核查 HTTP 200 | `raw/pstack-correct.md` |
| https://github.com/cursor/plugins/pull/73 | 已下载 HTML（HTTP 200） | 「Add pstack plugin」；未在报告中当主引用 |
| GitHub commits API（path=pstack/README.md） | 已核查 | 近提交作者名 lauren，例如 2026-11-24 08:41（上海）的 /reframe |

## 本目录文件

- `REPORT.md`：给父端的完整中文回报
- `quotes_extracted.md`：关键原话摘录，便于核对
- `EVIDENCE.md`：本清单
- `raw/`：原始抓取件（转写、镜像、技能原文、部分失败页）

## 明确不采信或降权的来源

- `https://skills.tenten.co/en/docs/skills-atlas-lauren-tan-agent-trust`：二手整理，且把 GitHub 写成 `backnotprop`，与官方仓库不符；其中「15 个助手编制」未见一手证据
- `https://github.com/backnotprop/pstack`：不能当作她的官方仓库
- LinkedIn 搜索摘要中的 2026-08-19 长帖：内容方向与一手来源一致，但本次未打开原文，不逐字引用
