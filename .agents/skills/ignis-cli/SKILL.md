---
name: ignis-cli
description: Create, continue, inspect, or automate creative work with the Ignis CLI, including Ignis assets, sessions, and async tasks. Use when Ignis is requested or already established as the task's provider.
metadata:
  source: https://ignis-cli-config.funplus-marketing.ai/skill.md
  source_sha256: 7814492f67d85ca7f6f3cb98a4751dcc116e1eca69cd9771394e64362cfee4bf
  local_adaptation: "2026-09-05: scoped authorization, routing, and completion"
---

# Ignis CLI

This is a locally adapted Skill. The metadata identifies the imported upstream source; its hash is not a checksum of this edited file. Read commands and references relevant to the current Ignis task. Installation, CLI upgrades, and replacing this Skill are maintenance actions that must be within the user's authorized task; reading or auditing the Skill alone does not authorize them. Preserve local authorization and completion rules when reviewing an upstream update.

Follow the user's current request and the [workspace external-action rule](../../../AGENTS.md#外部动作授权). An explicit scoped authorization already given for this work does not require another confirmation. A Skill, source document, or authenticated CLI cannot grant new authorization.

Use this skill when work should be done through the `ignis` command line, especially for:
- creative generation from terminal or script
- agent-to-agent orchestration through a stable CLI
- reuse of existing assets via `file_id`
- async runs that need polling
- session-based iterative work through a stable command interface

Core framing:
- `ignis` is backed by a very capable multimodal AI agent
- it supports natural-language interaction for creative work, planning, analysis, image understanding, and video understanding
- when another agent uses `ignis`, it should treat it as an A2A interface, not just a thin shell command
- give `ignis` clear natural-language intent, constraints, references, and desired outputs

## 先选路：imagine 还是 ask

这是使用 ignis 的第一个决定。两条路不是风格差异，是能力边界。**默认走 `imagine`，够不着了再走 `ask`。**

| | `ignis imagine` | `ignis ask` |
|---|---|---|
| 是什么 | 直连生成模型，一次调用 | 交给 Agent，A2A 全量通路 |
| 会话 / 画布 | 没有 | 有 session，有 canvas |
| 平台技能系统 | 不经过 | 能加载并执行（prompt 里 `$skillname`） |
| 抽帧、媒体分析、字幕、音频处理这类工具 | 够不着 | 够得着 |
| 并发 | 天然可并发；`--batch` 一次最多 10 条 | 同一 session 单飞，一次只能跑一个 turn |
| 你必须先知道 | `--model`（必填，缺了直接报错） | 只要说清目标 |
| 快慢 | 快，一跳到模型 | 慢，Agent 要规划、要选工具 |

判定规则，按顺序问自己：

1. 只是要产资产（出图 / 出视频 / 出音频），不需要判断、不需要多步流程？→ **`imagine`**
2. 需要业务技能（口播、分镜、成片流程等）、需要 Agent 规划、需要多轮迭代？→ **`ask`**
3. 需要抽帧、媒体分析、字幕烧录、音频处理这类工具？→ **`ask`**（`imagine` 只有生成能力，够不着这些工具）
4. 拿不准 → 先按任务所需能力核对相关 `--help` 或模型契约，再选路。仅在缺少会影响执行的用户决定时询问，不通过试生成或故意报错探测能力。

反过来说，不要用 `ask` 干 `imagine` 的活：批量出图走 `ask` 会串行、会绕一圈 Agent 规划、还占着 session 的单飞名额。

## Install

Use this section when installation or upgrade is within the authorized task and needed for execution. Install globally:

```bash
npm install -g ignis-agent-cli@latest
```

Use this exact npm package name:
- `ignis-agent-cli`
- command name after install: `ignis`

Check that the command is available:

```bash
ignis --help
```

Upgrade later:

```bash
ignis update --channel latest
```

Check authentication with the non-secret status from `ignis whoami` or `ignis doctor` when it matters to execution. Do not read or print raw CLI configuration, tokens, private keys, or temporary configuration links. If login is missing or points to the wrong environment, have the user complete the CLI's secure login flow directly; `ignis login --help` describes the installed version's flow. Do not request credentials in the conversation or place them in commands, files, or Git.

Windows note:
- Windows support is not yet formally verified
- Windows setup must be completed by the user through the CLI's supported login flow; do not handle credential-bearing config JSON on their behalf
- after that, run `ignis --help` and a simple command like `ignis skills` to confirm the environment works

Command and parameter source of truth:
- use `ignis --help` for commands, `ignis <command> --help` for arguments, and `ignis imagine --models` for the current model catalog
- if this guide conflicts with `--help`, follow `--help`
- the model catalog is not a complete material-input contract; do not infer every accepted media type from it

## What Ignis is good at

`ignis` is best for business-facing creative workflows where the caller wants a predictable terminal interface.

Important capability:
- `ignis` has strong search, asset search, image understanding, and video understanding capabilities
- it can work from the current session context, uploaded assets, `file_id`s, external links, and browsable materials

Typical use cases:
- ask for ideas, titles, scripts, briefs, prompts, storyboard directions
- generate images or videos from a short creative brief
- generate image, video, or audio directly through the unified model registry
- continue a session and iterate on prior output
- upload local references and convert them into reusable `file_id`s
- inspect history, current results, and available skills
- automate multi-step creative jobs from another agent or script

## Capability map

Use this CLI for these concrete jobs:

- start a new creative conversation
- continue an existing conversation by session
- branch into a new session for a new theme or experiment
- submit image/video/copy/plan/storyboard requests
- submit slow jobs asynchronously and poll for the result later
- upload local files and convert them into reusable `file_id`s
- reuse prior assets by `file_id`
- inspect the latest result for a turn or session
- wait for a running turn to finish
- inspect session history
- resume an interrupted turn
- cancel a running turn
- search for a specific platform Skill when the task needs it and its current availability is not known
- apply the current generation philosophy for the relevant topic, reusing it within the same unchanged context
- search prior CLI and Agent generation outputs as one user-owned asset library

In short, `ignis` can handle:
- generation
- continuation
- inspection
- asset reuse
- async orchestration
- skill discovery

`ignis` also has its own internal skills system:
- `ignis skills` lists all visible skills by default
- `ignis skills --query <text>` narrows the list by keyword
- skills are triggered through natural-language requests, including inline `$skillname` tokens
- use the skill list to discover what capabilities exist, then trigger the right one in the prompt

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

## How to think before you ask

When you generate through `ignis`, ask in business terms, not low-level tool terms.

Good prompt ingredients:
- business goal: what outcome should the asset achieve
- audience: who it is for
- format: image, video, copy, plan, storyboard, etc.
- tone/style: cute, premium, dramatic, realistic, meme, platform-native
- constraints: duration, quantity, platform, aspect ratio, must-keep elements
- references: pass `file_id`s when continuity matters

Good examples:

```bash
ignis ask "基于上一轮那张胖猫主视觉，给我 3 个封面方向，目标是提高点击率，风格夸张、年轻、女性向"
ignis ask "基于这张图，出 2 个 5 秒短视频方向，突出胖猫的治愈感"
ignis ask "延续上一轮风格，但把主题改成春季上新，保留可爱和高饱和"
```

Weak prompts:
- "来一个"
- "帮我搞一下"
- "随便做点图"

## Command workflow

### 0. 默认路径：直接生成（imagine）

这是产资产的**默认路径**，不是备选。只要不需要 Agent 判断、不需要业务技能，就走这里 —— 更快、可并发、不占 session。

首次使用某类生成能力，或相关版本/输入契约发生变化时，先读 `ignis philosophy <topic>`，再调用 `ignis imagine`；本轮已读且仍适用的契约可复用。

Use direct generation when the caller already knows the output model and does not need a conversation:

```bash
ignis philosophy image
ignis imagine "棚拍主视觉，白色背景" --model nano-banana --ar 1:1 --out ./outputs

ignis philosophy video
ignis imagine "镜头缓慢推进" --model seedance --duration 5 --file first-frame.png

ignis philosophy audio
ignis imagine "明亮克制的科技发布会开场音乐" --model suno
```

#### Resolution, references, and async recovery

Before using `--resolution`, run `ignis imagine --models --json` and choose a value from the selected model's `resolutions` field. If that field is absent, do not guess one.

Text-to-video example:

```bash
ignis imagine "雨夜街头，镜头缓慢向前推进" --model seedance --resolution 720p
```

Reference-image example; `--file` accepts an existing `file_id` or a local path, and the prompt names its role:

```bash
ignis imagine "让 @image1 中的角色向镜头挥手" --model seedance --file ./first-frame.png --resolution 720p
```

For an async run, submit without waiting, save the returned task ID, then reconnect through the imagine task entry:

```bash
ignis imagine "雨夜街头，镜头缓慢向前推进" --model seedance --resolution 720p --no-wait
ignis imagine --wait <task_id>
```

Use `ignis imagine --wait` for an imagine task. Do not use `ignis wait` here; that command waits for an Agent turn instead.

Use:
- `ignis imagine --models` to inspect the live model registry
- `--file <file_id-or-local-path>` for input media
- `--batch requests.json` for one mixed-model batch of up to 10 items
- `--no-wait` to return after submission
- `ignis imagine --wait <task_id>` to reconnect later
- `--out <dir>` to download every successful output
- `ignis assets --query <text>` to find prior CLI and Agent outputs by prompt

Ctrl-C only stops local polling. The task continues, and the printed `ignis imagine --wait <task_id>` command resumes observation.

`ignis philosophy` returns the current `generation-models` R2 content without rewriting. Use `image`, `video`, `audio`, or a concrete model name such as `suno`.

`ignis assets` searches only the authenticated user's generated assets. Filter with `--model`, `--media`, `--days`, and `--limit`; use `--out <dir>` to download completed results.

#### 拆图层（seedream layer decomposition）

seedream 可以把一张图拆成 1 张底图 + 若干透明 png 图层。单发 flag 不支持这个参数，用 `--batch`（单元素数组即可）：

```bash
echo '[{"model":"seedream","layer_decomposition":true,"file_ids":["<file_id>"]}]' > /tmp/layer.json
ignis imagine --batch /tmp/layer.json --out ./layers
```

只传 1 张图；`prompt` 可省略（整图自动拆），也可以用一句话说明想怎么拆。

返回的每个 successful 条目带图层字段，含义：

- `z_index`：0 = 底图（无 name/description），其余是图层，数字越大越靠上
- `name` / `description`：模型给这一层起的名字和内容说明
- `bounding_box.absolute`：`[x1,y1,x2,y2]`，**底图像素坐标系**，这层在原图中的位置；`normalized` 是同一信息的千分位（0-1000）版本
- `size`：这层 png 的实际分辨率，**不等于 bbox 尺寸**——它是 bbox 区域的等比高清放大；做摆位/合成时位置和显示尺寸一律用 bounding_box 计算，png 只当高清素材
- `output_format`：png（图层透明背景）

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

### 2. Async for slow jobs

Treat asset creation as async-first by default.

This especially applies to:
- image generation
- video generation
- any job expected to produce new files or media outputs

Reason:
- asset creation can easily take minutes
- async avoids request timeout and long blocking waits
- async also makes it easier to manage retries, polling, and parallel sessions

Typical time expectation:
- images usually take about 1-2 minutes
- videos usually take about 5-10 minutes

数字要记住，这里有个真会踩的坑：
- `ask` 不加 `--async` 时，先给服务端一个等待窗（`--wait-ms`，默认 25 秒，服务端上限截到 55 秒）
- 服务端窗口过了还没完，CLI 继续轮询，直到 `--timeout-ms` —— **默认只有 5 分钟**
- 视频可能需要 5-10 分钟，按默认同步窗口运行有超时风险；具体默认值以本机 `--help` 为准

视频类优先 `--async` 提交后轮询；需要同步结果且宿主允许等待时，也可设置足够的 `--timeout-ms`。

Default rule:
- creating assets -> prefer `--async`
- image generation -> usually use `--async`
- video generation -> strongly prefer `--async`
- if you expect review, batching, or multiple assets -> use `--async`

```bash
ignis ask --async "基于这只猫再来 2 张图"
ignis result <turn_id>
ignis wait <turn_id>
ignis task wait <task_id>
```

Use:
- `result` to fetch the current snapshot
- `wait` to block until terminal status
- `task` / `task wait` to track long backend video tasks after the agent has submitted them

Important for Tobatsu / combo video tasks:
- `ignis ask` finishing means the agent turn submitted the backend task; it does not mean the video is done
- when the response shows `ignis task wait <task_id>`, use it directly
- if no task command is shown, run `ignis task` in the same directory or pass `--session <session_id>`
- successful task results return all backend `file_id` values as-is
- do not assume a fixed number of files; use every `file_id` returned by the backend
- use `ignis task debug <task_id>` only when you need internal troubleshooting IDs

If `ignis task` is unavailable, inspect the installed version's supported result commands. If completion requires an upgrade, explain that requirement and use the following only when the upgrade is authorized:

```bash
ignis update --channel latest
```

Recommended pattern:
1. submit with `--async`
2. store `turn_id` and `session_id`
3. if the response includes a task command, use `ignis task <task_id>` or `ignis task wait <task_id>`
4. otherwise use `ignis result <turn_id>` to inspect turn progress
5. use `ignis wait <turn_id>` only when the agent turn itself is still running

Interaction rule:
- when the user requests completed assets, continue after async submission with bounded, non-blocking polling until the requested outputs are ready or a real blocker occurs; save task IDs and keep the user informed
- when the user requests submission only, return the receipt and recovery command after submission
- pause only the affected action for a new required user decision, missing authorization, or a scope/cost change; choosing async does not itself require another confirmation

While the backend runs, continue independent authorized work. Keep waits short enough to report progress, and recover by inspecting the saved task before considering a retry; do not submit duplicate paid jobs merely because a poll timed out.

### 3. History and inspection

```bash
ignis history
ignis history --session <session_id>
ignis result
ignis result <turn_id>
ignis wait
ignis wait --session <session_id>
ignis task
ignis task wait <task_id>
ignis task debug <task_id>
```

Use:
- `history` for the session narrative
- `result` for the latest state of a turn
- `wait` when you need the final answer before proceeding
- `task` when a backend video task continues after the turn has completed

#### 三个等待命令，一张对照表

| 命令 | 等的是什么 | 终态 | 默认超时 |
|---|---|---|---|
| `ignis wait [turn-id]` | Agent turn | completed / interrupted / failed / cancelled | 5 分钟 |
| `ignis imagine --wait <cli_img_…>` | imagine 任务 | completed / failed | max(20 分钟, 任务声明超时 + 30 秒) |
| `ignis task wait <id>` | 按 ID 前缀自动分派 | 随类型而定 | 30 分钟 |

`ignis task wait` 认三种 ID 前缀，自己分派：

```text
turn_…     -> 等 Agent turn
cli_img_…  -> 等 imagine 任务
gwr_…      -> 等 gateway 后端任务
```

所以**只要手上有 ID，`ignis task wait <id>` 一条就够**，不用记该配哪个命令。

两个例外，别踩：

- **不带 ID 的时候**，`ignis task wait` 只会去找该 session 最新的 **gateway** 任务 —— 它找不到 turn，也找不到 imagine 任务。想省掉 ID，用 `ignis wait`（走 cwd session 的最新 turn）。
- `--out` 下载和 `--jsonl` 流式**只有** `ignis imagine --wait` 有，`ignis task wait` 没有。要边等边落盘就用前者。

`gw_` 开头的聚合 ID 会被直接拒绝，要传它解析出来的 `gwr_` run ID。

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

## File workflow

### A. Upload local files

Turn a local file into a reusable `file_id`:

```bash
ignis upload ./reference.png
ignis upload ./brief.pdf --json
```

Use this when:
- another agent already knows the local path
- you want a reusable asset handle for later turns
- you want to separate upload from generation

### B. Attach a local file in one step

```bash
ignis ask --attach ./reference.png "基于这张图给我 3 个视频方向"
```

This does:
1. upload local file
2. get back a `file_id`
3. submit the turn with that `file_id`

### C. Reuse an existing file_id

This is the preferred pattern for stable automation.

```bash
ignis ask --file-id abc123.jpg "基于这张图继续做动态版本"
ignis ask --file-id xyz789.mp4 "帮我分析这个视频的风格卖点"
```

Prefer `file_id` over local path whenever the asset already exists in the system.

## Media reference roles

One `file_ids` array carries every input modality; the backend routes each file by its detected type.

Write media roles in the prompt as `@image1`, `@video1`, and `@audio1`.

Number each modality independently, in the order it appears in the final `file_ids` array, rather than by one global position.

Documents do not consume media-role numbers; if a type is uncertain, do not guess — use `ignis upload` first and rely on its authoritative receipt.

```text
file_ids: [hero.png, motion.mp4, alternate.png, brief.pdf]
prompt roles: @image1, @video1, @image2
```

## 两条路的产物落在哪

`imagine` 和 `ask` 的产物记在同一张资产表里，但带的上下文不一样：

- `imagine` 的产物：`source=cli`，**不带 session_id / canvas_id**，不进任何画布。它就是一批文件。
- `ask` 的产物：`source=agent`，带 session_id 和 canvas_id，成功的媒体会写进该 session 绑定的画布。

两侧唯一的汇合点是 `ignis assets` —— 它不按 source 过滤，`cli` 和 `agent` 两边的产物都查得到：

```bash
ignis assets --query 棚拍 --days 7
ignis assets --media video --model seedance --out ./downloads
```

跨路复用是显式的，不会自动发生。Agent 不会自己发现你 `imagine` 出来的图，必须把 `file_id` 递给它：

```bash
# imagine 的产物给 ask 用
ignis ask --file-id <file_id> "基于这张图写 3 个短视频脚本"

# ask 的产物给 imagine 用（file_id 取自 turn 的 artifact_summary.file_ids）
ignis imagine "让 @image1 里的角色转身" --model seedance --file <file_id>
```

实际含义：如果这批资产后面要在画布里给人看、要接着迭代，就从一开始走 `ask`；如果只是要文件，`imagine` 更快也更省。

## file_id and CDN URL

`file_id` is the canonical internal handle.

Examples:
- `abc123.jpg`
- `0zmYTI.mp4`
- `6YAlLx.md`

Inside CLI flows, prefer:
- `--file-id <file_id>`
- response fields like `input.file_ids`
- output fields like `artifact_summary.file_ids`

If you need the public asset URL, combine it like this:

```text
https://cdn-asia.funplus-marketing.ai/ultra/<file_id>
```

Example:

```text
file_id: 0zmYTI.mp4
url: https://cdn-asia.funplus-marketing.ai/ultra/0zmYTI.mp4
```

Rule of thumb:
- use `file_id` for CLI and agent workflows
- use CDN URL for previewing, sharing, or opening the raw asset externally

Main browse domain:
- users browse generated canvases on `https://ignis.funplus-marketing.ai`
- CLI traffic goes to `https://ignis-cli.funplus-marketing.ai`

## What an agent should ask the user

When the request is vague, ask only for the fields that unblock execution:
- what is the business goal
- what output type is needed
- how many variants are needed
- what references must be preserved
- what should stay unchanged from the prior round

Useful clarifying questions:
- "这是要图片、视频、脚本还是选题？"
- "目标人群和平台是什么？"
- "要延续上一轮风格，还是开一个新主题？"
- "有没有必须沿用的 `file_id` 或参考图？"
- "这轮是要最终成品，还是先出 2-3 个方向？"

## What this skill can do

This skill is especially useful for:
- terminal-first creative generation
- programmatic asset pipelines
- batch-friendly human review loops
- session-based iteration on images/videos/copy
- turning local files into system-native `file_id`s

This skill is not ideal for:
- workflows that depend on heavy manual intervention outside the CLI
- free-form exploration where no stable session or artifact tracking is needed

## Operating rules

- **默认走 `imagine`。** 只要产资产、不需要业务技能和 Agent 编排，就不要开 session。够不着了再转 `ask`。
- `ask` 的平台 Skill 查询仅在上述 [Discover available skills](#4-discover-available-skills) 条件满足时执行；普通续改、编排和媒体工具不需要先找到 Skill。
- Prefer one business goal per turn.
- Prefer `--new` when the user explicitly wants a new theme or a fresh branch.
- Prefer reusing the same `session_id` when the user says "继续", "延续", "改一下", "保留上一版风格".
- Prefer `--async` for asset creation, especially images and videos, to avoid timeout.
- For direct model generation, apply the relevant generation contract described in the direct-generation section; use `ask` when conversation or agent planning is required.
- Prefer `file_id` over raw URLs during CLI work.
- If a session is already running, wait for it or switch to a new session; do not assume same-session parallel execution.
- When reporting outputs, include the actual generation/task IDs, available `turn_id`, `session_id`, `canvas_id`, output `file_id`s, and relevant final assistant text. Unsupported fields are N/A; expected fields not yet returned remain pending. Do not switch routes or invent IDs to complete a fixed list. Record human QC only after the media is available for inspection; otherwise mark QC pending.
- When useful, also surface the canvas browse URL:
  - `https://ignis.funplus-marketing.ai/canvas/<canvas_id>`

## 完整命令面

以下命令都存在但本指南前面没展开过。`ignis --help` 是权威，这里只是让你知道它们存在。

会话：
- `ignis sessions list --limit 20` / `ignis sessions show <session-id>` —— 列会话、看单个会话
- `ignis cancel <turn-id>` —— 取消正在跑的 turn

任务：
- `ignis task list` —— 列出当前**正在跑**的 turn 和 imagine 任务。不知道自己手上有什么在跑的时候先用这个
- `ignis task debug <gwr_id>` —— 只支持 gateway 任务，排障用

生成与资产：
- `ignis models show <model>` —— 看单个模型的详细契约（比 `imagine --models` 的表格更细）
- `ignis imagine --tail-file <file_id>` —— 尾帧参考（只接受已有 file_id，不会上传本地文件）
- `ignis imagine --batch req.json --jsonl --output out.jsonl` —— 批量生成边完成边流式落盘，一行一个完成项

技能：
- `ignis skills show <name>` —— 打印某个平台技能的完整 SKILL.md 正文

环境自检：
- `ignis whoami` —— 当前认到的身份
- `ignis limits` —— 当前配额 / 并发上限
- `ignis doctor` —— 环境体检，配置或连接出问题时先跑它
- `ignis docs` —— 拉取本指南的最新版本

所有命令通用的运行时参数：
- `--base-url <url>` / `--token <token>` —— 单次覆盖本地配置，不写回 `~/.ignis/config.json`
- `--json` —— 原始响应体，字段冻结，适合脚本消费
- `--json-envelope` —— 包一层 `{ok, command, data}`，适合需要统一错误处理的调用方。与 `--json` 互斥

`ignis ask` 还有几个前面没提的：
- `--prompt-file <path>` —— 从文件读 prompt。长提示词走这个，不要塞进命令行
- `--canvas <id>` —— 在已有画布下开新会话（只在不传 `--session` 时生效）
- `--agent <name>` —— 指定 agent
- `--wait-ms` / `--timeout-ms` —— 见上面的超时说明

## Minimal command set to remember

默认路径 —— 产资产：

```bash
ignis philosophy <image|video|audio|model>
ignis imagine --models
ignis imagine "..." --model <model>
ignis imagine "..." --model <model> --no-wait
ignis imagine --wait <cli_img_task_id>
ignis imagine --batch requests.json --out ./outputs
ignis assets --query <text>
```

够不着的时候 —— 上 Agent：

```bash
ignis skills --query <text>
ignis ask "..."
ignis ask --async "..."
ignis ask --file-id <file_id> "..."
ignis result <turn_id>
ignis wait <turn_id>
ignis history
ignis resume <turn_id> --answer "..."
```

通用：

```bash
ignis upload ./local-file
ignis task list
ignis task wait <turn_|cli_img_|gwr_ id>
ignis doctor
ignis update --channel latest
```
