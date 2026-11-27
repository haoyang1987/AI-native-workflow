# 006 v0.3 · Mac 正式核验

**FAIL。按 BRIEF 的验收标准，006 v0.3 不能判为「能玩」。** 同一冻结包在 Mac 桌面 Chrome 已跑通三房救援、双资源返营、升球和升仓棚。两次持续走过砖地贴都触发了仓棚升级，各扣 8 砖，未满足「路过不误扣」。

## 桌面实玩证据

第二次实玩用回放将角色送到基地两块地贴之间。回放在第 1544 步结束，此时角色持有 12 金币、8 砖，铁球一级。随后只在桌面 Chrome 持续按 D 2.35 秒，角色从砖圈左边走到右边。局内 00:25 显示「玩家接管」，00:27 显示「仓棚升阶」。出圈时面板由 8/8 砖变为 0/12 砖，金币仍为 12。[穿行前原图](evidence_verify_mac/retry_walk_before.jpg) · [穿行后原图](evidence_verify_mac/retry_walk_after.jpg) · [原生按键与窗口记录](evidence_verify_mac/retry_desktop_walk.json)

第一次实玩从另一处持续按 D 1.77 秒，同样扣了 8 砖。同输入物理复算中，角色以 2.25 m/s 横穿砖圈，在圈内第 42 步（0.70 秒）结算，第 1941 步离圈。金币圈在这份样本中提示空间不足，金币未扣。[首次穿行前](evidence_verify_mac/06_transit_before.jpg) · [首次穿行后](evidence_verify_mac/07_transit_after.jpg) · [逐步输入与速度](evidence_verify_mac/pad_crossing_trace.json)

## 其余核验项

| 项目 | 已有证据支持的结论 |
|---|---|
| 启动与输入 | 可见桌面 Chrome 从本机 4176 服务打开冻结 BUILD。WebGL 使用 Apple M1 Pro / ANGLE Metal 硬件加速。鼠标拖动及原生按键可接管。[桌面操作](evidence_verify_mac/desktop_observations.json) · [GPU](evidence_verify_mac/desktop_gpu.json) |
| 三房救援与成长 | 首次实玩手动打通纵向 A、B、C 三房。3 人跟随时获救仍为 0/3，随后切换自动返营，带回 18 金币、8 砖，3 人落位后计为 3/3。同趟花 10 金币升二级球、8 砖升一座仓棚，仓棚拔高，容量从 8 升到 12。另一局达三级球、满阶仓棚及容量 16。[C 房](evidence_verify_mac/03_field_C.jpg) · [返营升球](evidence_verify_mac/04_rescued_ball_L2.jpg) · [升仓棚](evidence_verify_mac/05_warehouse_after.jpg) · [满级画面](evidence_verify_mac/08_level3_auto_base.jpg) |
| 房内目标、通行与碰撞 | 每房 4 墙、2 普通骷髅、1 难民，共 12 墙、6 骷髅和 3 难民。包内固定步测试清掉全部目标，墙角测试记录 0 次穿越。桌面手动用最大球往返于已打通的基地至 C 房路线。[C 房去程](evidence_verify_mac/09a_level3_C.jpg) · [回程](evidence_verify_mac/09_level3_completion.jpg) · [物理测试](evidence_verify_mac/logic_physics.stdout.json) |
| 固定步、重播与球体 | 手动、自动、回放共用 `{x,z,swing}`，每步 1/60 秒，同输入回放终态一致。握把锚点到球心约束总长为 2.16 m，三档半径实测约 0.340、0.425、0.510 m，质量均约 2.800 kg。[源码与参数](evidence_verify_mac/config_comparison.json) · [桌面回放终态](evidence_verify_mac/10_pad_replay_completed.jpg) |
| 首 3 秒 | 首屏同时介绍甩球、救人、升球与仓棚。连续输入样本在第 188 步首次破墙（约 3.13 秒）。新玩家能否在首 3 秒只读懂甩球破墙尚未验证。[首屏](evidence_verify_mac/01_base.jpg) · [步数记录](evidence_verify_mac/pad_crossing_trace.json) |
| 配置与版本 | 43 个可比字段全部相符，3 项快照专用说明及 38 项运行配置独有参数详见比对表。本会话复核批准快照、验收附件、ZIP、5 个指定文件的 SHA-256，以及 ZIP 与 app 全部 28 个文件的逐字节一致性。[配置比对](evidence_verify_mac/config_comparison.json) · [本次复核记录](evidence_verify_mac/r3_evidence_review.json) |

本报告使用 VERIFY_MAC、hop=1 内前两次正式桌面实玩的证据。本会话复核两张决定结论的原图及两份回执所列的 21、29 项证据，未另开一局。BUILD 为 `006-v0.3-5e9a02611304cdf9`，按 FAIL 结束本阶段。[首次回执](evidence_verify_mac/first_attempt/EXIT_VERIFY_MAC.json) · [第二次回执](evidence_verify_mac/second_attempt/EXIT_VERIFY_MAC.json) · [本次会话头](HEADER_VERIFY_MAC.json)
