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
