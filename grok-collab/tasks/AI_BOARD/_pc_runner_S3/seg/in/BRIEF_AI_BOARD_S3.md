# BRIEF · AI_BOARD S3「分段当前步 + RUNNING* 锁」
> 写于 2026-11-05 11:35 Asia/Shanghai｜Web前端开发岗｜依据 TASK 10:08/10:18/11:21 + Jarvis 11:24 线上改动｜家里 PC Haoyang（bf0da956…）｜目录 `ai_board_s3`｜gpt-6-astra max / default（禁 priority）｜hop=1｜**本轮不启 Codex**

## 口径
- 10:08：taskboard 不再作目标；每卡分段 **布局图待审 → Codex制作 → EXIT自测 → 创意审 → 等浩洋实拖/拍板**；停留时长+下一步谁动；推不出标「未知」。
- 10:18：生成器读 `RUNNING*.lock`。11:21：开 S3，**不部署**。
- 11:24 Jarvis：线上 `s2/render_cards.py` 把 data.json 的 `card_link`（必须 `tasks/<ID>/TASK.md`）渲染为 `build/tasks/<ID>/TASK.html` 并把链接改 `.html`；`refresh.sh` 已接入。S3 必须兼容，**不改线上脚本**。

## 底座（只读）
- `in/gen_board_s2.py`、`in/refresh_ref.sh`（=线上 refresh.sh 现版 sha256 `d0140074…`）、`in/render_cards.py`（现版 sha256 `af9a6099…`）只读参考。
- 规格增量：`in/workbench_S3_spec.md`；冲突以 TASK 为准。

## 本阶段（一会话）
**A `out_S3/gen_board.py`**（扩 s2，不改 in/）：读全部 `RUNNING*.lock`（兼容 state/status/phase/heartbeat/mtime）；`pipeline_step`/`dwell_min`/`next_actor`/`runs[]`；schema=**3**；**删除**顶层 `taskboard`。每卡 `card_link` **必须**写成 `tasks/<ID>/TASK.md`（供 render_cards 消费）。
**B 反例自测**≥：缺 EXIT；锁残留>90min；waiting_ask；capacity_retry；STATUS↔EXIT 冲突；未知；多 RUNNING_*；无 taskboard 键；**card_link 格式非法**；**缺 TASK.html（render 后）**。
**C `out_S3/index.html`**：当前步+停留+谁动；外链0；无派活；不部署。

## 硬门（runner 重算 SHA）
- EXIT 首行 `S3 PASS`|`S3 FAIL` + evidence；禁写 runner EXIT/锁/zip（冒写→`runner_exit_written_by_codex`）。
- **render_cards**：gate 在临时目录跑 `in/render_cards.py <tmpdir>`（只读脚本）；处理后每卡 `card_link` 须为 `tasks/<ID>/TASK.html` 且文件存在；格式不对或缺 html → FAIL。

## 执行
- 锁 `RUNNING_AI_BOARD_S3.lock`；不碰 ECHO 两锁；`main()`+`_runner_exec/ai_board_S3/`；trap `wrapper_aborted`；满载 600s×36；满载重开且 out 已有产物跳过早杀；超时 170min。设计 Skill **不强制**。

## 禁止
部署/改线上 refresh 与 render_cards/改 s2 生成器/push/priority。

## 当前/下一步/软注
- 当前：BRIEF+runner 修订待 Jarvis 再审，未起
- 下一步：批后启 → EXIT → Jarvis 核 → 浩洋看过再部署
- 软注：卡链接打不开问题已由 11:24 render_cards 修，S3 数据须产出合规 card_link
