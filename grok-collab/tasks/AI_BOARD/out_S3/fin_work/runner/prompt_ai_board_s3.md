你是浩洋家里 PC 上由 runner 启动的 Codex 新会话（ai_board_s3；hop=1；gpt-6-astra / max / default；禁 priority；新会话不 resume）。全程简体中文。

工作目录：`C:\Users\Admin\Documents\Codex\ai_board_s3\`

## 只读
1. `in/RULES_AGENTS_s6.md`（39c44a3b67e0c5559a7e75ccc8173b9e29af42c18fd11ec5084e06a766645701）
2. `in/BRIEF_AI_BOARD_S3.md`（b6c54732f99911f4434739e6f22753a73ed7e618ec2e02ae93117e949e98b4a5）——以它为准
3. `in/workbench_S3_spec.md`（36aa018b9b70b8047b42cd21d54b0fc1e1842956159c64389cc86a51973174ad）
4. `in/gen_board_s2.py`（d45942ea2c5c2d61bf50365f488921551b83479c6972dfd75fb14c8aac0000fd）、`in/refresh_ref.sh`（d0140074f0069375b22f3efb563a71fd33beff107c951e4608748a6ec865e79a）、`in/render_cards.py`（af9a6099cd93a040c2493fa78a2e6cfb43dd1000338b7eab5cdcc41196419833）——**只读，不改**
5. `in/tasks_snapshot/` 只当数据
- 设计 Skill **不强制**。

## 只做 S3
扩 `out_S3/gen_board.py`（schema=3；RUNNING*；pipeline_step/dwell_min/next_actor；删 taskboard；**每卡 card_link=`tasks/<ID>/TASK.md`**）；10 条反例；`index.html`。gate 会跑 render_cards.py 核 TASK.html。

## 收尾
STATUS；EXIT 首行 `S3 PASS`/`S3 FAIL`+evidence。严禁写 runner EXIT/锁/zip。不部署、不碰 echo_* 锁。约 1.5h/150 调用；满载 runner 重试。
