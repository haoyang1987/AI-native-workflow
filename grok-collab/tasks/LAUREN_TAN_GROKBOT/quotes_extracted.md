# 关键摘录（供核对，非全文）

时间均已换算为 Asia/Shanghai（UTC+8）。机器转写中的明显识别错误会在引用处注明。

## 身份（X API，2026-11-25 核对）

- 账号：@poteto（user id 2832427459）
- 显示名：lauren
- 简介：grok @bot at @SpaceXSI. react compiler core team, prev cursor, meta, netflix
- 认证：verified / blue；affiliation：SpaceX Super Intelligence（@SpaceXSI）
- 关注者（查询当日）：334,415

## X 原帖摘录

### 2026-09-21 23:01（上海） https://x.com/poteto/status/2102050467505430555

> here's how i shipped 2,500 PRs last month to production
>
> this was originally supposed to be for Cursor Compile in London. i couldn't make it since i was livestreaming for Grok @Bot Galaxy so i'm making it available for free here on X! watch it on 2x speed, i talk slowly

附 38 分 02 秒视频（2282s）。注意：帖文写 2,500，第三方文字稿开场作 2,000；11 月演讲又自称 3,000。均为其自述，未经独立审计。

### 2026-07-19 01:10（上海） https://x.com/poteto/status/2078527882499150286

> organic architecture
> good codebases have always had strong foundations and constraints. these files go here. this kind of code goes there. the codebase is held together either by catering to the lowest common denominator developer using conventional frameworks and languages, or by strict adherence to a style guide enforced by code review.
>
> the arrival of an infinite number of monkeys armed with keyboards have obsoleted the latter. codebases designed for agents need hard constraints so that even the dumbest agent (and pilot) can contribute meaningfully. the chaos must be tamed.
>
> refactoring your codebase and choosing a tech stack with strong type systems/compiler diagnostics has far greater impact than AGENTS.md and tweaking your skills. hard constraints and well thought out architecture guide agents to do the right thing by default. the best rules are in your code.
>
> invest accordingly.

### 2026-08-21 05:08（上海） https://x.com/poteto/status/2090546476464451907

> every team needs a gardener. someone quietly watching the stream of PRs flowing into your codebase, noticing the smells: the third isRecord this week, the lint suppressions creeping like ivy across your carefully planned garden. a steady hand tending the weeds that would engulf it in slop if left unchecked.
>
> with careful grooming it stays a garden. every weed you pull becomes a rule, so it can't grow back. without that, it's just whatever grew.

### 2026-08-29 03:04（上海） https://x.com/poteto/status/2093414407196012990

> if you're new to using pstack, don't forget to run /create-verification-skill! it creates a high quality verification skill for your apps, which is the most important part of creating an agent loop you can trust.
>
> you can also get grok @bot or a cursor automation to run /maintain-verification skill on a daily basis so your verification skill stays sharp

### 2026-09-01 00:09（上海） https://x.com/poteto/status/2094457600259842065

> I'm writing a guide to pstack! Here's part one.

文章标题：The Complete Guide to pstack Pt. 1。官方文章体已由 X API 返回；镜像 https://teapawt.org/poteto/article/2094457600259842065 HTTP 200。

### 2026-11-15 02:36（上海） https://x.com/poteto/status/2121673563489140863

> my AIE talk is up! come hear how the grok @bot team ships so quickly without compromise on quality
>
> https://youtu.be/O_zcc6Xl12g

### 2026-11-18 03:30（上海） https://x.com/poteto/status/2122774297840398639

> grok @bot is both a great teammate and also a personal assistant! the more context you give it through connectors, the more powerful and capable it becomes
>
> try giving bot your most ambitious tasks. ask it to help you save money, help you find new customers/clients, and handle your workflows from end to end. you will find that bot will pay for itself many times over
>
> the best way to do this is to use voice dictation and just talk for 10 minutes telling it everything it needs to know about your workflows. walk bot through it like you would if you hired someone, and you’re onboarding them
>
> just before you send the message, ask it to restate it back to you in its own words to confirm it got what you said right.
>
> if there are specific tools/apps you use, mention that in your monologue, and bot will ask to connect to them. you can also ask bot to save its own skills so it can repeat your workflows exactly how you like it!

### 2026-11-24 08:50（上海） https://x.com/poteto/status/2125029185379008573

> you can only prompt what you can imagine
>
> try the new /reframe skill in pstack - for when you know what you want but are struggling to communicate it. works great with /sharpen!
>
> https://x.ai/bot/plugin/9717366

## AI Engineer CODE 2026 官方机器转写摘录

来源：https://ai.engineer/api/code/reading-download/transcripts/lauren-tan.md
演讲页：https://ai.engineer/code/2026/talks/lauren-tan
直播源：https://www.youtube.com/watch?v=ZZ19zhYnDKY （时段约 1:01:02–1:18:38）
独立剪辑：https://www.youtube.com/watch?v=O_zcc6Xl12g
日期：2026-11-11（会议 Day 1）

注意：官方稿是机器转写，存在 Grabbot/graphbot/Grathbot、ploy crust、agents.mmd、lit rules、pros 等识别错误。下面在明显处用方括号标注。

01:02:06–01:02:11：I did something crazy last month and I shipped 3,000 [ploy crust → pull requests] to production.

01:02:56–01:03:03：Not blind trust, but investing in your agents environment so you can trust that your agents are going to do the right thing.

01:03:27–01:04:20：So this inverse pyramid is how I think about where to spend time on your agents environment. The first two layers are deterministic. So using your code itself. So things like good API design, architecture, refactoring or using lint rules, type systems, compilers or you know different kinds of testing. … Verification, both runtime and formal, are great tools to layer on … And then finally, you want to layer with a little bit of [pros → prose]. So things like rules, skills, [agents.mmd → AGENTS.md], things that require judgment.

01:04:37–01:04:48：So whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your [agents.mmd → AGENTS.md] because it's far more reproducible when it's in code and it lets you trust it more.

01:05:45–01:06:11：…the job of being a software engineer is kind of becoming like gardening because code is the biggest input for agents. It means that any workarounds, [anti-atterns → antipatterns], deprecated code … is now likely to be just copied by the next agent since it looks like the established pattern in your codebase…

01:06:50–01:07:32：And one such lesson is that anything that requires nuance to use well often leads to slop. … classic example is … use effect in React … so our solution has been to just ban it in product code … and effectively this problem has now been categorically eliminated and we never need to catch that during code review again.

01:14:56–01:15:51：So, on the [graphbot → Grok Bot] team, our velocity is taking off and rapidly increasing. And last month, our team shipped a ridiculous 11,000 pull requests to production… And we cut a new stable version about once a day. … But actually, the number of PRs that get reverted has actually gotten lower on a relative basis and is steady at about half a percent.

01:16:58–01:17:10：…if your inner coding loop produces slop, then automating that loop just produces more slop and you need to throw more and more and more tokens at the problem, which we all know is very expensive.

01:17:31–01:18:16：And when you're ready, [Grabbot → Grok Bot] is a great way to build that outer loop. We have tons of connectors, routines that can kick off cursor cloud agents and projects which let you orchestrate hundreds or even thousands of agents. And as a quick example, whenever we cut a new release now, [Grockbot → Grok Bot] will automatically spin up a new cursor project for us that will fuzz the entire application, the entire build, and it will find bugs by running the app and using it like a real user. And then it's going to open fix PRs for each of those bugs that it finds and it's going to automerge it as crazy as that sounds. And that's because our codebase is good enough that pull requests tend to just be good by default. And most product code that we land no longer really requires deep human review.

## 「How I Shipped 2000 PRs」第三方文字稿摘录

来源页：https://www.textpurr.com/transcript/how-i-shipped-2000-prs-last-month-trusting-ai-agentsgrok-botlauren-tan
对应原视频：https://www.youtube.com/watch?v=NjoZoUm85x0 以及她本人 X 帖中的 38 分钟视频。
本调研未完整观看该视频，只基于公开文字稿与帖文。文字稿将开场数字记为 2,000。

00:00:01：Hi, my name's Lauren. You might know me as potato on X, and I work on Grok Bot at xAI.

00:00:56–00:01:21：…I'm not a fan of the term "software factory." I like the analogy of a Michelin kitchen better… even though with agents we're not cooking the individual components that go into the product anymore, we're still responsible for the final outcome and thinking about our kitchen setup. Right? Because depending on how you set up your line cooks, your sous chefs… dishwashers, and the ratio of line cooks to dishwashers…

00:03:52：…what if my agent could actually run the application itself and take the traces for me, understand the traces, find the hotspots, and basically hill climb to better performance in our application automatically?

00:04:32：…I am the bottleneck, and I need to be able to take all of the knowledge that I have as an engineer and impart them into my team of agents so that I didn't need to be the blocker for everything.

00:08:37–00:09:18：When I joined Cursor… the first skill that I built was a skill called ControlGlass, which is a verification skill that teaches the agent how to run the application and take traces… through the Chrome DevTools Protocol. … the control or verification skill really has two components to it. The first part is obviously a CLI. You want your agent to be able to reproducibly run the application and collect traces and collect empirical evidence…

00:10:15–00:10:54：Another thing that's also really important is this idea of a feature map. … We started using these control skills within Cursor, and then we quickly realized that a Slack report would come in and a user would post a very vague screenshot… And the agents using our control skills had just no idea. … And so, I had this idea to create something called a feature map… It essentially is a form of materialized memory: how exactly does your application wo[rk]…

00:32:33–00:34:01：I think Grok Bot and Cursor play an interesting role together, where Grok Bot is really great at providing what I call the outer loop. You can connect Grok Bot to lots of different connectors—like Slack, Datadog, Sentry, PlanetScale… If you connect these tools to Grok Bot and you start having your Grok Bots auto-kick off things like cloud agents… I think you can set up this personal mission-control kitchen for yourself through Grok Bot—things like Grok Bot routines which let you subscribe to Slack threads and Sentry alerts that let you kick off things automatically.

00:36:45–00:37:09：I definitely recommend thinking about it in this order: you either invest the time to make that pattern categorically impossible through your codebase, architecture, and data structures; or you start looking at things like static analysis; and then you layer that on with rules, BugBot, and skills.

## pstack 指南镜像摘录（她本人文章 Pt. 1）

镜像：https://teapawt.org/poteto/article/2094457600259842065 （HTTP 200）
对应 X：https://x.com/poteto/status/2094457600259842065 （2026-09-01 00:09 上海）

关于 Grok Bot 作协调者、Cloud Agent 做执行：

> In Grok @Bot, I would prompt something like:
> spawn a cloud agent to use /poteto-mode to build . use /control-app to verify your changes and show me a video and screenshots as proof
>
> The minor difference here is that in Grok @Bot you tell your bot to spawn a cloud agent instead of doing the work itself. The main reason I prefer to do this is because it frees up your bot to do other things and keeps its context window clean. In that sense, I think of my bots more as coordinators who manage and supervise cloud agents.

关于例程自动复现反馈：

> When you're happy with your verification skill, you can put them inside of Grok @Bot routines, or Cursor Automations. … if you pipe in user feedback into Slack… you can have your bots listen to every report and automatically try to reproduce them with a cloud agent. If your verification skill and Feature Map is good enough, you may even then decide to auto-fix issues as well.

## Lightcone 访谈中可核对、且明确归属 Lauren 的句子

第三方文字稿（未完整观看视频）：
- https://sozai.app/transcript/rise-of-ai-coworkers/ （HTTP 200）
- 归属性整理：https://learnaivisually.com/interview-explained/tan-ugarte-ai-teammates
YouTube：https://www.youtube.com/watch?v=y1-9yeYLJUo
spoken.md 将节目日期写为 2026-11-16；learnaivisually 写 2026-11-14。精确上线时刻未从 YouTube 页独立核对。

约 15:22（SozAI 稿，Speaker 未始终分人，但该句与 LearnAI Visually 明确归于 Lauren Tan 相符）：

> It's as if you were to onboard an employee who has no EQ and like no like social awareness of the room. Just the models weren't trained that way. The harness wasn't built that way. And so I think the this next era of AI will be, you know, these bots really need to learn those things and we need to teach that at the product level, at the harness level, at the model level.

约 46:05（同样由 LearnAI Visually 归于 Lauren）：

> from the engineering point of view uh I like to think of this as you know your your code base is a form of memory

注意：营销机器人自带广告预算、以 bot 而非 chat 为工作单元等，在可核对稿中主要是 Roman Ugarte 的陈述，不应记成 Lauren 的个人方法。

## pstack /correct 技能（官方仓库，她本人持续提交）

https://raw.githubusercontent.com/cursor/plugins/main/pstack/skills/correct/SKILL.md
GitHub 提交作者名 lauren，例如 2026-11-24T00:41:29Z「feat(pstack): have /reframe list the problems…」

> Find the mistakes agents keep repeating in this repo and make each one impossible. Try architecture first, then types, then a lint whose error names the fix, then a test, and write docs last.
>
> Write docs or agent rules last, only for judgment calls. Nothing fails when an agent skips them.
