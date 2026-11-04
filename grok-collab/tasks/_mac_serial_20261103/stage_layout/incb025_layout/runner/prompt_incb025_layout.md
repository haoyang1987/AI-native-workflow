你是浩洋 Mac 上由串行 runner 启动的 Codex 新会话（会话 incb025_layout；档位 gpt-6.1-sol / reasoning max / default，未开 priority/fast；新会话，不 resume）。全程简体中文（C19）。

工作目录：/Users/zhaohaoyang/Documents/Codex/incb025_layout/

1. 只读并严格执行本目录任务书 `CODEX_TASK_INC_B_v0.2.5_layout.md`（sha256 563f789e05e0e2bddde42ca17482feec0e787955ab4e2d96f11cc163e6f358f6），以及它指定的 `in/BRIEF_INC_B_v0.2.5.md`、`in/CREATIVE_r2_20261103.md`（规格以它为准）、`in/layout-first_SKILL.md`。不读 TASK.md。输入 sha256 见 `in/SHA256SUMS`（runner 已在启动前核过，你按任务书 §0.1 再核一次）。
2. 关于任务书 §0.2 的 RUNNING.lock：本目录的 `RUNNING.lock` 由本 runner 持有（stage=incb025_layout，pid 为 runner 进程），就是你这一会话的锁，**不算「别的会话在跑」**。不要新建、改写或删除它，runner 结束时会删；在 STATUS 里写一句「锁由 runner 持有」。
3. 关于 EXIT：按任务书 §5 自检全过后由你自己写 `out/EXIT_incb025_layout.flag`（会话 id 读不到写「待补」）。runner 之后另写 `runner/EXIT_runner_incb025_layout.flag` 并打包 `box_sync_incb025_layout.zip`，你不用管。
4. 环境事实：`/System/Library/Fonts/PingFang.ttc` 本机**不存在**；`/System/Library/Fonts/Hiragino Sans GB.ttc` 存在。python3 3.9.6 + Pillow 11.3.0 可用；`sips` 可读 PNG 尺寸。沙箱无网络，不要装包。
5. 禁止：改任何游戏包/工程/CONFIG/`in/` 文件；commit/push/上传/发布/发消息（C14）；不碰公司 PC；不在会话里 sleep/轮询。单会话约 1.5h / 150 次调用内收尾，超了按任务书写 STATUS 交接后退出。
