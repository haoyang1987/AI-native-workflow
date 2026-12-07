# K2_007A01 SEAM_R1 hop=2 截止核收（2026-11-29 17:24:12 Asia/Shanghai）

- 核收时刻：2026-11-29 17:27–17:35 Asia/Shanghai（例程 17:27:42 触发；截止 17:24:12）。执行机=公司 PC BJQJPC-0853。未解锁、未抢前台、未走 Mac、未用家里电脑。未 resume 01a2264b / 01a22570 / 01a2255e 及更早名单。未自动重开 FAIL/ASK。未改已通过的 0–26s，未开上色。过程未发给浩洋。
- 正式交付目录：`/workspace/tasks/K2_007A01/greybox_seam_r1/`
- 本趟收据：`/workspace/tasks/K2_007A01/hop2_seam_r1_20261129/deadline_audit_1728/`
- 盒上复算明细：`BOX_REHASH.json`

## 结论（供 Jarvis 抽查后决定是否交浩洋）

官方会话已于截止前写完 EXIT 与全片，runner 已退出。制作线自报 STITCH=PASS、G5 三项=PASS、硬门失败 0、未结 ASK 0，全片已在。但 runner 校验把官方 EXIT 写成 `result=FAIL`（`EXIT_SEAM_R1.runner_gate.json` verdict=FAIL）。本岗未把 runner FAIL 自动当成制作失败，也未自行重开；请 Jarvis 抽查全片与接缝对照后裁定是否交浩洋。

门禁失败看起来像校验脚本认路/工作目录问题，不是成片缺失：gate 报缺的 7 项里，全片、`STATUS.md`、工作副本、`qa\\greybox_review.json` 在 gate 时刻之前就已经存在；`qa\\ffprobe.json` 与 `qa\\base_sha_after.json` 从未出现在该旧路径（本轮写在 `qa/hop2/`）。盒上对 EXIT 所列 38 项证据全部复算，**38/38 SHA256 相符，0 缺失、0 不一致**。盒上独立 ffprobe 与 EXIT 规格一致。

## 1. 会话与进程（现场 17:32:26 Asia/Shanghai）

- 会话 `01a2264b-3225-7262-a15f-51d6b54a93f5`（hop=2 全新会话）**已结束**，不是仍在跑。
- HEADER_OK 记录的 PID 全部不在：runner 46108、wrapper 43772、codex 58396、code-mode-host 63148、MCP 65752/54876、python 15156/25876、Blender 63020 均为 DEAD。
- `127.0.0.1:9876` 已空（无监听）。
- LogonUI 66460 仍在（自 2026-11-27 22:07:13），控制台仍锁屏。本趟未解锁、未点 UI。
- 现场另有桌面 Codex app-server 等无关进程，未触碰。

## 2. 官方 EXIT 与 runner 校验

| 文件 | 字节 | SHA256 | 说明 |
| --- | --- | --- | --- |
| `EXIT_SEAM_R1.json.prev_gate_20261129_161937858` | 9414 | `8b1cc422a351888f5cb4d5d5435d604b111c1df99d20eb3dbcf88f5064af40ef` | 16:19:17 写出，**result=PASS**，无 runner_gate_failures |
| `EXIT_SEAM_R1.json` | 14091 | `9e9b93d6864476928f24a140cbbab113b492b17019552d8902c8c6c192d8e0b2` | 16:19:37 被 runner 改写为 **result=FAIL**，仍保留 official_stitch_exit=PASS、g5=PASS |
| `EXIT_SEAM_R1.runner_gate.json` | 612 | `9885b9f22a129ba8d8f0f9abb66bd82ae808ec8a65baa7039c31b65f3fa92463` | 16:19:37，verdict=FAIL |
| `STATUS.md` | 7781 | `e4a97d6399a13b754d558c3e27c56193f4fe6030025ab1c5db5f0d5ea6a40488` | 16:19:17，UTF-8 中文正常 |
| `logs/RUNNER_SEAM_R1_DONE.flag` | 45 | `4722922d507f45b7bb57ea22159a5d34d67f5f60ab97cd50097230daa73bb63e` | `rc=0 exit=FAIL at=2026-11-29T16:19:37+08:00` |
| `logs/VALIDATE.out.log` | 365 | `86361d22472723085505ce77e7bec224a93adf72fc51459801051cfdd27d393b` | 见下 |
| `logs/runner_stdout_hop2.log` | 732 | `2170883755548ac195621f536b7ac86c1e6331a1082664b7600bae1f775b4992` | TRY 1/6，CODEX_EXIT 0，RUNNER_DONE rc=0 exit=FAIL |

VALIDATE.out.log 原文：

`RUNNER_GATE FAIL missing required evidence out\\K2_007A01_v0_full_seam_r1.mp4; missing required evidence qa\\ffprobe.json; missing required evidence qa\\base_sha_before.json; missing required evidence qa\\base_sha_after.json; missing required evidence qa\\greybox_review.json; missing required evidence STATUS.md; missing required evidence work\\K2_007A01_seam_r1.blend`

对照现场时间戳（均早于 16:19:37）：

- 全片 `out\\K2_007A01_v0_full_seam_r1.mp4` mtime **16:14:17**，32,423,725 字节，现场与盒上 SHA 均为 `f9ceeb5f178069db3f1ceb0b4179d81d746b4b89ccc885c354e34cd5d1e8070a`
- `STATUS.md` mtime **16:19:17**（与预改写 EXIT 同时）
- 工作副本 mtime **16:17:49**，64,545,159 字节，SHA `112b9f0735b29bf3d5c79023d21b8d78364c81d4ca7e5355e34a5cba9fac1d22`
- `qa\\greybox_review.json` mtime **16:19:17**，SHA `ada7fd5e305c5f11e407ac38e038fa810aed2670a8fa10aab64b6d5f4ad86841`
- `qa\\ffprobe.json`：**不存在**（本轮为 `qa/hop2/ffprobe_full.json` / `ffprobe_S07.json`）
- `qa\\base_sha_after.json`：**不存在**（本轮为 `qa/hop2/base_sha_after.json`）
- `qa\\base_sha_before.json`：存在但是 hop1 预检文件（11:57:29，SHA `87ccddac0976cd5236432b11e20ca2b001260387f35def3eac2989a7869fde06`）；本轮开工 SHA 在 `qa/hop2/base_sha_before.json`

没有新的 `ASK_SEAM_R1.json`（仅 hop1 的 `prev_ASK_SEAM_R1.json`）。

## 3. 全片与规格（盒上独立 ffprobe）

- 全片 `/workspace/tasks/K2_007A01/greybox_seam_r1/out/K2_007A01_v0_full_seam_r1.mp4`
  - SHA256 `f9ceeb5f178069db3f1ceb0b4179d81d746b4b89ccc885c354e34cd5d1e8070a`
  - 1525 帧 / 50.833333 秒 / 30 fps / 720×900 / H.264 / 仅 1 路视频、无音轨 / 32,423,725 字节
- 新 S07 `.../out/K2_007A01_v0_S07_seam_r1.mp4`
  - SHA256 `45915ec71b3c0eeb3de58282cc3e0cef46de44848496e1c0d5d06ede11b06709`
  - 180 帧 / 6.000000 秒 / 30 fps / 720×900 / H.264 / 无音轨 / 10,975,555 字节
- S07_GATE 16:14:08 PASS；G5 `qa/greybox_review.json` 16:19:17 PASS（三项：静音完整播放 1525 帧掉帧 0、小屏 288×360、关键帧联系表）
- STITCH 声明：前 780 帧流拷冻结 0–26s（SHA 仍 `2a1c82f0…`），781–960 取自已过门新 S07，961–1525 流拷 RG6 自 6.000s 起（RG6 SHA 仍 `e514d241…`）
- 冻结输入在公司 PC raw 上复算未变：0–26s `2a1c82f0b319922c5ab62d8c0ac9abb04fae84901a1ab2cfb5561d486d05c169`；RG6 成片 `e514d241d51f56fcd4bc4c39512dc9fce7470fb4fd4d6b25b8beede0cb05a7f9`
- BRIEF_SEAM_R1.md 仍 `18ef07171ec1101bd2b372daabffa1c1c5ddbec2238d04239ffa40657ce74916`（10540）；INPUT_LOCKS 仍 `046d541d7019213c02606538b4fec084c157907ff7027c173cf6bc63f5a92a62`（4481）

制作线自报（未由本岗目视抽查，留给 Jarvis）：穿插 0；活体过主角线 0；S07 两翼收口；第 960 帧与 RG6 同帧像素相同。抽查建议优先看：

- 全片本身
- `qa/hop2/S07_seam_26s.png`、`S07_seam_32s.png`、`full_cut_comparison.png`
- `qa/hop2/G5_full_contact.png`、`ffplay_full_private_window.png`、`S07_contact.png`、`S07_topview.png`

## 4. 锁

- 公司 PC 当前 **没有** `RUNNING.lock`（仅保留 hop1 归档 `RUNNING.lock.bak_20261129_seam_r1_hop1_waiting_ask`，588 字节，mtime 11:58:19，未改）。本岗未重建锁。
- 盒上 `/workspace/tasks/K2_007A01/RUNNING.lock` 仍是 15:55 HEADER_OK 的 running/hop=2 快照（3906 字节，SHA `bd1f812bf7fe4d468352ebb72ce9dcbbb2c317ee2a7d68892e04bf41d90aad79`）。本岗未改盒锁、未改 TASK.md，留给 Jarvis 落笔。

## 5. 本岗未做 / 请 Jarvis 做

- 未目视抽查全片，未联系浩洋，未发飞书，未解锁，未 resume，未自动重开。
- 请 Jarvis 抽查全片与接缝对照，裁定 runner_gate FAIL 是否只是认路问题，再决定是否把全片交浩洋。
- 本例程一次性截止核收，交回后删除，不续期、不改成周期性看守。
