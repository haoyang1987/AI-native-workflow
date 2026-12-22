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
