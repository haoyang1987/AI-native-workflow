# COLOR_R1 重抽 90 分钟截止核收 · 2026-11-30 14:35 Asia/Shanghai

一次性例程 `k2-007a01-color-r1` 到点核收。结论：FAIL/ASK（账户额度/余额），不是画幅拒绝，也不是仍在排队生成。本审计未向浩洋发过程消息，未新开 COLOR_R2，未 resume 灰模会话，未在 Blender 换皮。

## 现场

- 盒上与 Mac `out/` 均无 `K2_007A01_v0_color_r1.mp4`，也无合格 4:5 第 1 段。
- 仍只有已否决 3:4 片（SHA 与 13:01 记录一致，不得当 last_frame、不得拼全片）：
  - `5fFDjX.mp4` SHA `17b0a09f3a188b2f33337d6efbc897f5cf90c95faae6638fa217c1de7b7b5287`，834×1112，12.000s，24fps，288 帧
  - `D0mTyD.mp4` SHA `5db63da348166d1fac3b591d0790fee072456492d101c817dea501a3bdfecd97`，834×1112，3.000s，24fps
  - `XR6C3v.mp4` SHA `a0831f1536c9bf475be5b7698edc0ba24d0978343516bdc8512b17f2f902e265`，834×1112，15.104s，24fps
- 底片 SHA 仍为 `f9ceeb5f178069db3f1ceb0b4179d81d746b4b89ccc885c354e34cd5d1e8070a`
- 盒上 `RUNNING.lock.json` / TASK.md 仍停在 13:01–13:03 的 `seg01_regen_4x5_queued`，此后无交回。此锁已过时。

## Mac Ignis 实况（HaoyangMacBook Pro，14:35 只读）

- 工作目录：`/Users/zhaohaoyang/Documents/Codex/2026-11-30/K2_007A01_color_r1/`
- turn `turn_149e2c07-d47b-40f5-9426-c49f9874e3e2` session `session_31fc26f2-a277-4461-8c81-5862b093cc52` status=completed
- `ignis wait` 于 2026-11-30 13:06:39 CST 以 exit 0 结束（见 `ignis_wait_seg01_regen_4x5.exit`）；14:35 无 ignis/wait 进程
- 证据已从 Mac 拷回：`logs/ignis_wait_seg01_regen_4x5.json`
- artifacts 为空。`unified-utils` 连续两次（13:01:43 与 13:04:05 UTC+8 起调用，分别于 13:04:00 / 13:06:33 返回）同一错误原文：
  `task_failed — Account quota/balance issue detected. RETRY_STRATEGY: Retry the same generation request immediately without any changes - this is likely a temporary quota restoration issue.`
- 两次请求均为 `type=any2video`、`models=[ultra-seedance-2-omni]`、`aspect_ratio=4:5`、`width=720`、`height=900`、`duration=15`、`return_last_frame=true`。不是接口拒绝 4:5。未改成 3:4/9:16，未开第 2 段，未碰已否决三片。
- 账号：`haoyang.zhao@funplus.com`（Ignis 0.12.3 / omni-video-swap）

## 建议父端（不要由本例程再开一轮）

1. 盒锁与 TASK.md 应改记为 FAIL/ASK（额度），不要再写成 queued。
2. 额度/余额需浩洋确认恢复后，再叫醒素材制作用同一份 4:5 请求重发；不要新开 COLOR_R2，不要把旧 3:4 片裁成 4:5。
3. 过程不要发给浩洋；只有额度恢复这件事需要他拍板或处理时再问。
