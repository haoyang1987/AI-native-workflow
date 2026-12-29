# COLOR_R1 第 1 段 4:5 重抽 90 分钟截止核收 · 2026-12-01 16:37 Asia/Shanghai

一次性例程「007上色第1段4:5重抽截止」（id `007-1-4-5`）到点核收。结论：**FAIL/ASK（接口拒绝 4:5）**。不是仍在排队或生成中，也不是账户额度/余额不足。本审计未向浩洋发过程消息，未自行重试，未新开 COLOR_R2，未开后三段，未 resume 灰模会话，未把已否决 3:4 片当 last_frame、未拼全片、未裁成 4:5。

## 裁定

- 本轮同一轮重抽（turn `turn_3c5f6d66-7955-4adb-bdc1-aa2b6d5c4aaf`）已于 2026-12-01 14:57:34 Asia/Shanghai 以 status=completed / exit 0 结束，artifacts 为空，无合格 4:5 成片。
- 额度检查已通过；失败发生在参数校验。官方原文：

`task_failed — the parameter ratio specified in the request is not valid for model -seedance-2-0 in r2v; received: "4:5" Request id: 02179610823149730d072d337ea6fcc7bbfbe2f0c485be29454ea`

原始 tool_result：

`{"data": {"error": "task_failed", "message": "the parameter ratio specified in the request is not valid for model -seedance-2-0 in r2v; received: \"4:5\" Request id: 02179610823149730d072d337ea6fcc7bbfbe2f0c485be29454ea", "ok": false}, "model": "unified-utils", "type": "tool_result"}`

- 请求为 type=any2video、models=[ultra-seedance-2-omni]、aspect_ratio=4:5、width=720、height=900、duration=15、return_last_frame=true。账号 `haoyang.zhao@funplus.com`，Ignis 0.12.3。一次调用即失败（14:56:17 发起，14:57:27 返回）。
- 建议父端：不要叫醒素材制作去重发同一份 4:5 请求（接口已明确拒 4:5）。先由 Jarvis 决定下一步（换合法且等于 4:5 的写法、或另定画幅策略）；未做出决定前不要开后三段，不要新开 COLOR_R2。过程不要发给浩洋；这不是必须浩洋本人处理的额度/权限问题。
- 盒上 `RUNNING.lock.json` 仍停在 14:56 的 `seg01_regen_4x5_queued` / ask_status=queued，已过时，应由父端改记为 FAIL/ASK（拒 4:5），不要再写成 queued。

## 现场（盒上与 Mac 交叉核对）

- 盒上与 Mac `out/` 均无 `K2_007A01_v0_color_r1.mp4`，也无任何新的 720×900（4:5）或同比例更高清晰度第 1 段。2026-12-01 14:56 之后无新 mp4。
- 仍只有已否决 3:4 片（SHA 与 2026-11-30 13:01 / 14:35 记录一致；盒上与 Mac 一致；不得当 last_frame、不得拼全片、不裁成 4:5）：
  - `5fFDjX.mp4` SHA `17b0a09f3a188b2f33337d6efbc897f5cf90c95faae6638fa217c1de7b7b5287`，834×1112，12.000s，24fps，288 帧
  - `D0mTyD.mp4` SHA `5db63da348166d1fac3b591d0790fee072456492d101c817dea501a3bdfecd97`，834×1112，3.000s，24fps，72 帧
  - `XR6C3v.mp4` SHA `a0831f1536c9bf475be5b7698edc0ba24d0978343516bdc8512b17f2f902e265`，834×1112，15.104s（流 15.041667s），24fps，361 帧
- 底片 SHA 仍为 `f9ceeb5f178069db3f1ceb0b4179d81d746b4b89ccc885c354e34cd5d1e8070a`（盒上 `color_r1/plate/` 与 Mac plate 一致）。
- 提交 ask JSON SHA 仍为 `fcc632cdfce6f5e4af4b8c48b1e4e511813e154c8a28604b51772df56558de5a`（与锁内 ask_json_sha256 一致）。
- 盒锁 SHA `fd012b902b6f3eca35b42eb4ada8b7fa76eb6c60dec3aeb2a27cf9f8bc4dce53`（2919 字节，仍为 queued 快照）。

## Mac Ignis 实况（HaoyangMacBook Pro 只读，16:36–16:37 Asia/Shanghai）

- 工作目录：`/Users/zhaohaoyang/Documents/Codex/2026-11-30/K2_007A01_color_r1/`
- 当时无 ignis 进程。
- turn `turn_3c5f6d66-7955-4adb-bdc1-aa2b6d5c4aaf` / session `session_31fc26f2-a277-4461-8c81-5862b093cc52` / canvas `ff14c6be-00f0-45af-8e67-c078a59e7d49` status=completed。
- `ignis wait` 已于 2026-12-01 14:57:34 CST 以 exit 0 结束（见 `ignis_wait_seg01_regen_4x5_20261201.exit`）。16:37 再跑 `ignis result` 得到同一份 JSON。
- artifacts 为空。Agent 交回称未改 adaptive/3:4/9:16，未碰已否决三片，未开第 2 段；并列出三个待 Jarvis 决定的选项（adaptive+像素、另给接口认的 4:5 写法、放宽允许 3:4）。本例程不替父端拍板，也不重试。

## 证据（已拷回盒上）

- `/workspace/tasks/K2_007A01/color_r1/logs/ignis_result_seg01_regen_4x5_20261201.json` SHA `d127c6f1d885c4eeb56a87e80d101c416e9f98f53c6bdefeec47fab98a548c0e`（10321 字节）
- `/workspace/tasks/K2_007A01/color_r1/logs/ignis_wait_seg01_regen_4x5_20261201.json` 与上一份字节完全相同，同一 SHA
- `/workspace/tasks/K2_007A01/color_r1/logs/ignis_wait_seg01_regen_4x5_20261201.exit` SHA `cc14d1232f0e392934dcbd6f541cb4537abc37ae5b1a94e3da82f66dd86f696e`（31 字节；内容：`2026-12-01 14:57:34 CST` / `exit=0`）
- 提交记录：`logs/ignis_ask_seg01_regen_4x5_20261201.json` SHA `fcc632cdfce6f5e4af4b8c48b1e4e511813e154c8a28604b51772df56558de5a`

