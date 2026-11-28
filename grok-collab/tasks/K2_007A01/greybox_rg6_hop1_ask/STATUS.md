# K2_007A01 · RG6

**当前一步为 ASK。** 开工前核验 24 项输入，23 项 SHA256 匹配，1 项缺少可读取的文件。运动修改、出片及 G5 尚未执行。

## 待派活岗处理

请将输入锁所列 /workspace/tasks/K2_007A01/GEMINI_REVIEW_RG5.md 的原文件放入本工作树 raw\GEMINI_REVIEW_RG5.md，或提供本机可读的原件路径。所缺项是当时的评审说明。正式评审回复已核实。后续制作须由派活岗另行派发，本次 ASK 不触发重试。

## 现场核验

- 新会话 01a21faa-8829-74a3-882a-73268b8c21d4，hop=1。HEADER_OK 为 2026-11-28 09:00:59 +08:00。启动档位 gpt-6.2-astra / ultra / default。
- 正式评审 raw\gemini_review_rg5_20261127\FULL_REPLY.md 共 186 行，SHA256 为 87730de2982dd297cd92cbc77442c036d3f6299fa32db655301496de5fd736e3。
- 所缺评审说明的锁定 SHA256 为 f28d56de8147a48dad59855535d43520fefffd1a2de126b74bbffa559e51448d。本机查找位置及其余输入的逐项实测值见下方核验记录。
- RG5 起点 work\K2_007A01_rerender_rg6.blend 在开工前及本次收尾的 SHA256 均为 a608ae64e2d1911f31e26c4a669ea439a16cc44a73ec3740a071033fe38073da。
- 母版 assembled 开工前 SHA256 为 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297，modules 为 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399。
- 现场启动前 9876 无监听，Blender 进程数为 0。按工作树启动脚本运行官方可搬版 Blender 5.2.4 LTS，使用 --background --factory-startup。压缩包 SHA256 为 bbd78f8931dc940444da4ff2983374930f9f5c092ae0e330588e9760bb9d967c。宿主 PID 28624 仅监听 127.0.0.1:9876，已通过本树停止标记正常退出。
- 已编写 RG6 验收脚本。PowerShell 语法检查通过，隔离空交付样例返回 FAIL、退出码 1。完整输入与成片的正向验收未执行。

## 交付状态

- 输入门 failures=1（MISSING）。本次未写入工作副本。G5 未执行，无成片实测规格、碰撞数、越线数、分侧冲击统计或视觉判定。
- 目标成片为第 781–1525 帧，共 745 帧，30 fps、720×900、H.264/yuv420p、无音轨。三面合围、前排消灭与后排前压均待制作和实测。
- 既有软注包括 31.8 mm 为反推值、C18 无走路 action、末战场段中央受黑框遮挡。本轮没有新增观感结论。

## 本轮文件及 SHA256

- qa\input_locks_before.json  c0e0e10af7019d35d69bf53c202981de12bc18d78920b71056715ec0901b6003
- qa\base_sha_before.json  308019fafa46c7111c9731f868ec6317c2b1ae77eb1d94edc03667e1aa535024
- qa\src_copy_sha_before.json  c08d2361990a6515b562952a8f30dddfe43cba30fc3534805b7798ae3823ccd8
- _runner\validate_rg6.ps1  458a58423596a3116f9e1bf04dea88ad821e976e1ba366dd94034d8e810587ab
- qa\mcp_listen_check.json  72d2243a1fa258529c719b175e37f95ff7d0c7dd812b9e948cf1393bd84fc7bd
- _mcp\state\host_ready.json  6749c438f0d2c827e0b61dd8fa7270dfbed0c5e649c2c98efb6b526c5997206e
- _mcp\state\host_exit.json  03ad6b7c7250b6a60b03c57530236af3984d0b76a7d8f38b365c181cfe2cc4f4
- logs\start_host_rg6.log  63abc5f32489de7d902a7a20d82c0fb392106fd92bcb5e7edaa0254cb11d86a9
