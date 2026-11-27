**006 v0.4 比例改动已完成，`MODIFY_V04 / hop=1` 米制核验通过。** 两张同尺对照图已备好，供父端转 Jarvis 审阅。

| 世界米制 | v0.3 | v0.4 |
|---|---:|---:|
| 英雄身高，Idle 首帧含发 | 1.966 m | 1.966 m |
| 房墙顶 | 1.65 m | 1.80 m，两皮大砌石加压顶，视觉与碰撞齐平 |
| 三间房的牌楼顶 | 无 | 每座 2.94 m |
| 0 级仓棚屋顶上沿 | 2.21 m | 3.00 m |
| 营地街屋墙身 | 无 | 2.55 / 2.68 m，均无碰撞 |

仓棚显示与碰撞共用公式 `屋顶上沿 = 3.00 + 0.42 × 等级`，三档实测为 **3.00、3.42、3.84 m**。配置仅改了墙高；相机、K2 资产及 37 个已批运行键均已核对一致。

[英雄贴墙对照图](C:/Users/Administrator/codex-runs/006_gameplay_v04_scale/evidence_v04/plates/room_wall_comparison.png) · [营地仓棚旁对照图](C:/Users/Administrator/codex-runs/006_gameplay_v04_scale/evidence_v04/plates/camp_shed_comparison.png)

桌面 Chrome 的 GPU 子进程在首帧前退出，实拍为 0 帧。交付图由实际场景网格和 K2 首帧生成，桌面可玩性仍未验证。全程未触碰 Mac 核验包，未出包、未录屏。

[STATUS_MODIFY_V04.md](C:/Users/Administrator/codex-runs/006_gameplay_v04_scale/STATUS_MODIFY_V04.md) · [EXIT_MODIFY_V04.json](C:/Users/Administrator/codex-runs/006_gameplay_v04_scale/EXIT_MODIFY_V04.json)