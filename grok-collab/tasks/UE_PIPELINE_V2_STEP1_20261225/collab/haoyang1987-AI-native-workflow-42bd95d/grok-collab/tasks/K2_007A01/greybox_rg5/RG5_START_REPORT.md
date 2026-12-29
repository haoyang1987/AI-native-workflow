# K2_007A01 RG5 启动报告

- 状态：已启动执行中，不是完成或 PASS。
- 公司 PC：Cursor 标签 BJQJPC-0853，现场计算机名 WIN-GBFB1H6D049（machineId `d812de87-cbd5-4df2-999c-d02ba6616ca1`）。
- W：`C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5`
- EXIT：`C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg5\EXIT_RG5.json`
- 新 session：`01a2087e-b17d-7d23-bc62-2fdadae911e8`（未续 RG3/RG4 旧会话）
- runner PID：53472（alive at HEADER snapshot）
- Codex cmd 宿主 PID：35612（alive at HEADER snapshot）
- 启动：2026-11-23 21:00:49 Asia/Shanghai
- HEADER_OK：2026-11-23 21:01:49 Asia/Shanghai
- 90 分钟截止：2026-11-23 22:31:49 Asia/Shanghai
- HEADER 实核：model=gpt-6.2-astra，effort=ultra，speed=not_in_header，expected=gpt-6.2-astra/ultra/default，result=HEADER_OK。default 由 launch / lock 交叉确认，未开 priority。不能声称 HEADER 本身显示 default。
- 满载同档重试：MaxTries=6，RetryWaitSec=600，当前 try=1/6。
- 授权 BRIEF SHA：`d0654e8eeb848742951d1b8a00659f03a2dc5cd8020ea7faf9f1eeffbbe63825`
- 授权 INPUT_LOCKS_RG5 SHA：`bf17d207c751629f20b03bcb94d418fcdab2086738ca78c9e2809dbfb207750c`
- 起点 RG4 工作副本 SHA：`cb1ebd8c89e57f177d507027913792b62346ae85f1586c53ada834f83cbf4e26`
- 派活方未自跑 Blender，未触碰 006 waiting_ask 锁或 r15 工作副本，未发群或飞书，不轮询、不自建周期例程。父端请建唯一截止兜底例程。
