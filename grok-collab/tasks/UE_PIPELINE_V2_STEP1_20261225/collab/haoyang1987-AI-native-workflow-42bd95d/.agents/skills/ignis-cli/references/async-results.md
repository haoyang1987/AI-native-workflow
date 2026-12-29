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
