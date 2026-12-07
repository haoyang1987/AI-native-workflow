# K2_007P01 技术方案冻结记录

- 冻结时间：2026-12-01 17:02:21 Asia/Shanghai
- 冻结人：Jarvis 独立抽查后落笔
- 状态：技术方案已冻结；尚未开工实现；尚无已冻试玩 CONFIG 包或正式包

方案路径：`/workspace/tasks/WEB_GAME_AI_RESKIN/workflow_v3_007_playable/TECH_PLAN_007P01.md`  
SHA256 `919ffd39dc4a3f78bd92d48324010075a43d7b061b6596f67b54d7f58acfdcc1`（37818 字节）

配套：
- `STATUS_TECH_PLAN_007P01.md` SHA256 `25a53f90f9915edc4c54579d38ab0aac8d8999110a3372e58cf4bbb2cf7ddf7b`（5562）
- `EXIT_TECH_PLAN_007P01.json` SHA256 `8ca76ea02fab682ad806ba12303ba022eb209088b1c0effddb7d3f1691c55747`（7734），result=PASS，stage=`TECH_PLAN_007P01`，会话 `01a230bd-481b-7c31-83c9-cdb574cbe753`
- BRIEF 未改 SHA256 `2e7949a4f8272b65e6b2730f5bb43c2c948a87920d3cd5054f9dcfb0a16bb199`（8126）
- 创意案未改 SHA256 `7b75bc6a91fb7966cd6c6919eb7d429ee0c016bdfef3013f8aacb570b5463cb1`（20469）

抽查结论：§1 选定值均在 16:21 已批区间内；四类不纳入项已写明排除；已批栈 Three.js + Rapier、单一固定步长 1/60、视觉与物理分离与方案一致，无换栈；工作流 v3 §3.2 须钉死项在 §2–§11 均已写出；录屏分辨率与帧率仍未解冻，不作为当前交包硬门。官方 EXIT=PASS 只表示方案检查通过，不等于实机已验或已定稿。

选定值以方案 §1 为准：街宽 9.00 m，两侧各 2.50 m；英雄 1.75 m / 1.0×，普通骷髅 0.95×，Boss 3.60×、展臂 54%；相机正交斜俯视 52°，英雄距画面底 32%；开场 3.0 s 一变二，整局目标 38 s，团灭至 CTA 1.20 s；同屏小队上限 30，7 组节点（2 处武器），压境尸潮 48；Boss 首次下穿 30% 回至 82% 并变异。

实现须另开：公司 PC Codex 新会话（档位 `gpt-6.2-astra` / ultra / default），以及 Mac 上 Antigravity 官方新项目，共用本冻结方案，中间稿不互看。禁止 resume 会话 `01a230bd-481b-7c31-83c9-cdb574cbe753`。不得把未公开公司原片、灰模或工程上传外部服务。
