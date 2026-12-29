# Neon vs Carbon 笔记：最小证据（只读）

读取时间：2026-11-24 18:48–18:56（Asia/Shanghai）。未改模型偏好，未登录，未执行文中步骤。

## 来源

- 短链：https://xhslink.cn/o/6LqVtEvHMG5
- 笔记：https://www.xiaohongshu.com/discovery/item/6afee97c000000002b019fa5（本环境 302 至 https://www.rednote.com/discovery/item/6afee97c000000002b019fa5）
- 作者：ki；发布 2026-11-19 20:20，更新 20:26（Asia/Shanghai）；抓取时赞 55、收藏 12、分享 17、评论 13（SSR 仅加载 5 条一级）
- 笔记给出的榜单入口：https://octathlon.wendystars.com/leaderboard/ （该路径现仅提示前往新地址）
- 现用总榜：https://octathlon.wendystars.com/decathlon/leaderboard/
- 官方仓库：https://github.com/Wendystar0628/AI-All-Round-Bench
- 现网数据（updated 2026-11-23）：https://octathlon.wendystars.com/decathlon/data/models.json 、tasks.json 、scores.json
- 平台说明：仓库 README.md；计分细则：专题/十项全能/README.md

笔记正文有完整分数叙述和榜单链接；12 张配图已存 `images/`。图 0–10 为 2026.11.19、25 模型的榜单截图，图 11 是 Gemini 4 选型界面（与分数无关）。平台英译标题把「基米」误译成 Kimi，原文指的是 Gemini。

## 核过的数字（与 11.19 截图、11.23 现网一致）

在「AI十项全能·定时挑战赛」上：

- Gemini 4 Neon（effort xhigh，Antigravity CLI，tested 2026-11-19）：总分 70.6，总榜第 3
- Gemini 4 Carbon（effort high，Antigravity CLI，tested 2026-11-13）：总分 59.4，总榜第 8
- 分差 11.2，与笔记一致
- GPT 6.2 Astra（xhigh，Codex，tested 2026-11-18）：84.0，总榜第 1，笔记也写了
- Neon 空间推理（鲁班锁）99.4 第 1；系统架构（操作系统嵌套）79.7 第 1

10 类等权（各 10%）下 Neon vs Carbon：数学 68.8/54.2，性能优化 63.8/49.4，算法对抗 69.0/52.2，空间 99.4/80.5，几何建模 24.5/6.4，交互 75.6/70.7，游戏 75.4/72.1，物理 70.1/57.4，视觉 79.8/76.1，系统 79.7/75.3。形式化证明两题都是 75.0。订阅折算开销 Neon ¥33.2 / 约 4.41 亿 token，Carbon ¥22.5 / 约 1.60 亿 token。

现网已扩到 27 个模型（截图时 25，后增 GLM-5.4、Doubao-Seed-2.1-pro）；Neon/Carbon/Astra 总分名次未变。

## 评测是什么、限制是什么

第三方公开的编程智能体限时挑战，不是 Artificial Analysis。13 题、限时 60–100 分钟，一题一新会话，无人答疑、到时中止，不开子代理；测的是「模型 + 其智能体」。7 道标准题由程序计分，6 道主动设计题由 GPT 6.1 Sol 与 Claude Opus 5.5 按分项打分后逐项平均。规则、题面和分数均公开，不宜无根据称为野榜；但也不是官方全能评测，不能单凭它断言「更接近真实项目开发」。

Google 文档口径：Carbon 最高档是 high（无 xhigh），Neon 最高档是 xhigh。榜单是各自最高档，不是同一思考预算。

## 标题与使用场景的错位

- 「登顶冠军」不成立：总榜冠军是 Astra；Neon 只是第 3，在已测的 Gemini 4 里最高（Hydrogen xhigh 为 56.6，低于 Carbon）。
- 「暴打 Carbon」只对总分和部分标准题成立，不是项项碾压。
- 「把 Claude 全系压在身下」只对总分成立（Fable 68.5 仍低于 Neon）。物理、视觉、交互、几何等类别 Claude 更高。
- 榜单跑的是 Antigravity CLI + Neon xhigh，不是网页版 Gemini。用户当前是网页 4 Neon「思考高（超级详尽）」；「超级详尽」是否等于 xhigh，本页无法认定。因此这篇不能直接当作用户现用设置的对比结果。

不确定：站点 about/faq 的 content JSON 对外 404，说明正文改从仓库 README 与数据 JSON 核对，未逐字保存 about 页渲染正文；参测.json 里 tested 为空，测试日期以站点 models.json 为准；评论未全部加载。
