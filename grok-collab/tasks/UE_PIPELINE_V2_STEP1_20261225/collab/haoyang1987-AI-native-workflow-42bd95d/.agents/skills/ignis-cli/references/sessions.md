## Core mental model

There are four objects you should keep straight:

- `session_id`
  The conversation container. Reuse this when you want continuity.
- `turn_id`
  One execution attempt inside a session.
- `file_id`
  The canonical asset handle. Prefer this over raw URLs inside CLI flows.
- `canvas_id`
  The web canvas bound to the session. One session maps to one canvas.

Recommended mental model:

```text
ignis upload -> file_id
ignis ask    -> session_id + turn_id
ignis result -> current turn snapshot
ignis wait   -> wait for terminal result
ignis history -> session history
ignis philosophy -> authoritative generation guidance
ignis imagine -> direct image/video/audio task
ignis assets -> searchable CLI + Agent generation assets
```

Canvas rule:
- one `session_id` is bound to one `canvas_id`
- the canvas is the stable web surface for browsing that session's outputs
- if you know the `canvas_id`, the user can open it directly in the browser

Canvas URL pattern:

```text
https://ignis.funplus-marketing.ai/canvas/<canvas_id>
```

Example:

```text
canvas_id: 824577ba-cdd3-4125-bd41-4938132400b2
url: https://ignis.funplus-marketing.ai/canvas/824577ba-cdd3-4125-bd41-4938132400b2
```

## Session behavior

Ignis is stateless per process, but it is not stateless per conversation.

Conversation continuity is maintained by:
- server-side `session_id`
- local cwd -> `session_id` mapping in `~/.ignis/config.json`

Important rules:
- if you run `ignis ask` with no `--session` and no `--new`, it reuses the current directory's saved session
- `ignis ask --session <session_id>` explicitly targets one known session
- `ignis ask --new ...` creates a fresh session and updates the current directory's default session binding
- `ignis history`, `ignis result`, and `ignis wait` with no explicit session/turn will use the current directory's saved session

Practical guidance:
- use the same session when the user says "继续", "延续", "改一下", "保留上一版风格"
- use `--new` when the user explicitly wants a clean branch, a new topic, or a separate experiment
- use `--session <session_id>` when you must return to an older session without changing your intent
- remember that continuing the same session also means continuing the same web canvas

Testing warning:
- `--new` does not delete the old session
- but it does change the current directory's default session pointer
- if you are only testing, be careful not to accidentally switch the user's default working session

## Conversation management

Treat session management as part of the job.

Use these rules:

- one topic / one thread of iteration / one active line of thought -> one `session`
- a materially different direction -> new session
- a refinement of the same direction -> same session
- parallel work -> separate sessions

Recommended strategy:
- if the user wants several variations of the same idea, first try to batch them into one turn
- if the user wants truly separate directions, create separate sessions
- if you are juggling multiple long-running jobs, keep track of the `session_id` and `turn_id` for each one explicitly

Good patterns:

```bash
ignis ask "同一主题给我 4 张不同构图的图"
ignis ask --new "方向 A：可爱治愈风"
ignis ask --new "方向 B：电影感史诗风"
ignis ask --session <session_A> "继续第一条"
ignis ask --session <session_B> "继续第二条"
```

Practical advice for agents:
- do not spray many small asks into one session when one batched ask would do
- do not assume the cwd default session is always the one you want
- when handling multiple conversations, prefer explicit `--session <session_id>`
- when testing, avoid accidentally stealing the current directory's default session unless that is intentional

Multi-window workflow is valid:
- window A can continue `session_A`
- window B can continue `session_B`
- this is the correct way to parallelize conversations, because one session itself is single-flight

### 1. 需要 Agent 的时候：ask（A2A 全量通路）

`ask` 是能力最全的一条路 —— 平台技能、全部后端工具、会话、画布都在这边。代价是慢、串行、要绕一圈 Agent 规划。

所以只在 `imagine` 够不着的时候用它：涉及业务技能（口播、分镜、成片流程）、需要多步编排、需要抽帧 / 媒体分析 / 字幕 / 音频处理这类工具、或者需要多轮迭代。

```bash
ignis ask "帮我写 5 个标题"
ignis ask "延续上一轮，把第 2 个展开成脚本"
ignis ask --new "开一个新主题，做宠物品牌广告方向"
ignis ask --session <session_id> "继续这条会话"
```

Guidance:
- no flag: reuse the current directory's session
- `--new`: start a new session
- `--session`: explicitly continue a known session

### 4. Discover available skills

For a task that requires a specific platform Skill whose availability is not yet known, start with `ignis skills --query <text>`. Use a full list only when the user asks for an inventory or targeted discovery cannot locate the capability.

```bash
ignis skills
ignis skills --query video
ignis skills --json
```

Use:
- `ignis skills` to list all available skills
- `ignis skills --query <text>` to narrow by topic or workflow
- `ignis skills --json` when another agent or script needs structured output

How skills are used:
- `ignis skills` is for discovery and inspection
- once you know the right skill, trigger it in the user message with `$skillname`
- plain natural-language requests can also activate the right skill when the intent is clear

**CLI 只能看技能，不能执行技能。** 这一点直接决定了选路：

- `ignis skills` / `ignis skills show` 读到的是平台技能库的只读投影 —— 和 Agent 用的是同一套技能
- 但触发执行的唯一入口是 `ignis ask` 的 prompt（`$skillname` 或意图明确的自然语言），由 Agent 侧加载并跑
- `ignis imagine` **完全不经过技能系统**

需要特定平台业务 Skill 且尚未确认其可用性时，先 `ignis skills --query <关键词>`，确认后用 `ask` 触发。会话续改、画布、多步编排和媒体工具也可直接走 `ask`，不以找到业务 Skill 为前提；本轮已确认的能力无需重复查询。仅直接产资产且不需要这些能力时走 `imagine`。

Typical follow-up flow:

```bash
ignis skills --query storyboard
ignis ask "$storyboard-prompts 给我 3 个分镜方向"
ignis ask "帮我做 3 个分镜方向，偏短视频口播结构"
```

### 5. Interrupts

If a turn asks a follow-up question, you can resume it:

```bash
ignis resume <turn_id> --answer "选第 2 个"
```

Current CLI behavior is also compatible with direct continuation:
- if a session has a pending interrupt and you send a new `ask`
- the pending interrupt is auto-cancelled
- the new user message continues execution

Use explicit `resume` when the question really needs a structured answer.

### 6. Concurrency rule

One session is single-flight.

That means:
- one session can only process one active turn at a time
- if the same session is already running, a new `ask` on that same session will be rejected as busy
- if you need true parallel work, use a different session, usually via `--new`

Practical consequence:
- do not submit a second slow image/video job into the same session while the first is still running
- if the user wants several assets from the same direction, prefer one batched ask such as "出 4 张图" or "出 2 个视频方向"
- if the user wants multiple long-running jobs in parallel, split them into separate sessions
