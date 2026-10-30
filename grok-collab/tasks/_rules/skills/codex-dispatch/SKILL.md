---
name: codex-dispatch
description: Grok 岗位把任何执行活（改包、Blender、出图、探针、批量导出）交给公司 PC / Mac 上的 Codex 时用：选档、上锁、写 BRIEF、runner 跑、收结果。
---
# Codex 派活（草稿 v0，2026-10-30）
> 规则依据：AGENTS §6.1 第 1–6 条与「分层规则文件」、§6.2、§6.3 C14/C16/C19、§4.2。
> 归纳自：PC runner 进度文件（如 `/workspace/playable/wos1/STATUS_INC_B_v0.2.1_progress.md`）、KOA_18149U01 r2.1 STATUS（会话分段）、各卡「满载每 600s 重试」记录。
> 占位符：`<编号>` `<阶段>` `<会话id>` `<runner目录>` `<EXIT文件>` `<档位>`。

## 步骤
### 1. 选档（§6.1 第 3 条）
| 活 | 档 |
|---|---|
| 规划方案、视觉判断门、原因不明的返工、修穿墙等要重新设计的 | astra ultra |
| 其余需要 astra 的 | astra max |
| 核 SHA、截图、自测、按清单小修、同 brief 重渲、参数改动 | 6.1 sol max 或 6.1 terra max |
- 速度：priority 一律不开，只用 default（2026-10-30 18:01 浩洋定）。
- 拿不准归哪档 → 报 Jarvis 定，写进 BRIEF。

### 2. 查锁、上锁（§6.1 第 4 条）
- 动作：看 `/workspace/tasks/<编号>/RUNNING.lock`（以及 PC 上 runner 的 wrapper PID 是否还活）。
- 通过：无锁 → 写 `RUNNING.lock`：`<会话id>`、开始时间（Asia/Shanghai）、`<阶段>`、执行机。
- 失败：有锁且进程活 → 不开第二份，等结果；锁在但进程已死 → 锁 90 分钟无心跳（2026-10-30 18:01 浩洋定） → 记一行到 STATUS 后清锁重开（README §9-7）。

### 3. 备 BRIEF / prompt
- 输入：Jarvis 写好的 BRIEF（固定栏目见 §6.1「分层规则文件」）。
- 动作：本次 prompt 只写一个阶段（改 / 出包 / 自检 分开，§6.1 第 2 条）；附产物清单、STATUS 路径、`<EXIT文件>` 名；写明「只读 AGENTS §6 + 项目规则 + BRIEF + 本流程 skill，不读 TASK 历史（除 BRIEF 指定节）」；写明禁改项（CONFIG 锁、母版不回写、不覆盖旧包）与「不得真实上传/提交/发布」（C14）。
- 通过：prompt 不超出 BRIEF 范围。
- 失败：BRIEF 缺栏或与 TASK 冲突 → 先请 Jarvis 修 BRIEF（以 TASK 为准）。

### 4. runner 启动
- 动作：preflight：核 CONFIG/底座 SHA、记脚本 SHA、旧 EXIT 改名 `prev_`；启动后核会话头（模型 = `<档位>`、推理强度）。长活（Blender 渲染、截图、打包、bot 跑局）由 runner 一次跑完写结果文件，再唤醒 Codex（§6.1 第 1 条）。
- 通过：HEADER 核对通过；进度文件写清工程目录、runner 目录、PID、怎么重启。
- 失败：满载 → 同档每 10 分钟重试，不降级（§6.2）；Blender 不改手工自跑（C16）。

### 5. 等待（不轮询）
- 动作：Codex 不在会话里 wait/sleep；Grok 岗位不反复追问进度（§6.1 第 1、5 条），等 EXIT 唤醒。
- 失败：长时间无 EXIT → 看 runner 日志判断卡死，再报 Jarvis；不偷偷重启。

### 6. 会话分段
- 动作：单会话约 1.5 小时或约 150 次调用就收尾：更新 BRIEF「当前一步/下一步/软注」，开新会话接（§6.1 第 2 条），不续旧长会话。
- 通过：新会话只靠 BRIEF 能接上。

### 7. 收结果、解锁、报一次
- 动作：读 `<EXIT文件>` 与 STATUS（只读需要的部分，大文件不整份读，§6.1）；核 STATUS 为中文 UTF-8（C19）；删 `RUNNING.lock`；Grok 岗位一次报 Jarvis（§6.1 第 5 条）。
- 通过：EXIT PASS + STATUS 证据齐 → 进对应流程下一步（出包 / 灰模交付）。
- 失败：EXIT FAIL → 按 FAIL 项开下一会话修，不交下游门。
