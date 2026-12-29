你是浩洋家里 PC（Haoyang）上由串行 runner 启动的 Codex 新会话（会话 incb025_layout；档位 gpt-6.1-sol / reasoning max / default，未开 priority/fast；新会话，不 resume）。全程简体中文（C19）。

工作目录：C:\Users\Admin\Documents\Codex\incb025_layout\（Git Bash 路径 /c/Users/Admin/Documents/Codex/incb025_layout/）

1. 只读并严格执行本目录任务书 `CODEX_TASK_INC_B_v0.2.5_layout.md`（sha256 a06eb617bf3bc790f1f16f9804d5097a2f4ffdd7a73382c21afa79f881ade56b），以及它指定的 `in/BRIEF_INC_B_v0.2.5.md`（**实文件 sha256 1cf61d6c2e6e83f72ff35ed24f9ac02fce3c5d5832bb31ff6291c0d314cfd4e9**；任务书 §6 表内旧 sha 已过期，以实文件与 `in/SHA256SUMS` 为准，并在 STATUS 记）、`in/CREATIVE_r2_20261103.md`（规格以它为准）、`in/layout-first_SKILL.md`。不读 TASK.md。输入 sha256 见 `in/SHA256SUMS`（runner 已在启动前核过，你按任务书 §0.1 再核一次）。
2. 关于任务书 §0.2 的 RUNNING.lock：本目录的 `RUNNING.lock` 由本 runner 持有（stage=incb025_layout，pid 为 runner 进程），就是你这一会话的锁，**不算「别的会话在跑」**。不要新建、改写或删除它，runner 结束时会删；在 STATUS 里写一句「锁由 runner 持有」。
3. 关于 EXIT：按任务书 §5 自检全过后由你自己写 `out/EXIT_incb025_layout.flag`（会话 id 读不到写「待补」）。runner 之后另写 `runner/EXIT_runner_incb025_layout.flag` 并打包 `box_sync_incb025_layout.zip`，你不用管。
4. 环境事实（家里 PC）：中文字体优先 `C:\Windows\Fonts\msyh.ttc`（微软雅黑），退路 `msyhbd.ttc` / `simhei.ttf` / `simsun.ttc`；在 STATUS 写实际用的字体。python 3.12 + Pillow 13.0.0 可用；PNG 尺寸用 Pillow/`python` 读，无 `sips`。沙箱无网络，不要装包。路径可用正斜杠或 Windows 路径。
5. 本阶段只出图：720×1280 三段 PNG（+选做合图）+ `out/incb025_layout_coords.json` + `out/STATUS_incb025_layout.md` + `out/EXIT_incb025_layout.flag`。**不改任何游戏包/工程/CONFIG/`in/` 文件**；不 commit/push/上传/发布/发消息（C14）；不碰公司 PC / Mac；不在会话里 sleep/轮询。单会话约 1.5h / 150 次调用内收尾，超了按任务书写 STATUS 交接后退出。
6. 昨夜 Mac 同档满载 36/36 FAIL；本轮在家里 PC 重开。满载由 runner 同档 600s 重试，你无需自行重试。
