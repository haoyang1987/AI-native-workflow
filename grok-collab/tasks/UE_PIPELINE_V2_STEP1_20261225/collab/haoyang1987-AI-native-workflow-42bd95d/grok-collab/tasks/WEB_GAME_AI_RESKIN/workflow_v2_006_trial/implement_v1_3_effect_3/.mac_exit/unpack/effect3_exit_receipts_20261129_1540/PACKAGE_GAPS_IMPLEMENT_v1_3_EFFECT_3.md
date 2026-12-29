# 006 EFFECT_3 交包核证与缺口

[候选包](006_v1.3_effect_3_playable.zip)为 6,339,129 字节，SHA256 `08b70208d289247554ce55e853dffff2a9a376c4b0db187bffea5f8f806760f9`。包体 CRC、模块构建标识和 36 个本地服务路由已离线核对。[包检查](evidence/effect_3/packaged/package-offline.json)

## 1. 完整链弧

- 左侧直拖继续输出移动。圆划达到 45°、至少三次同向过程采样后，该指针转为原地挥击，松手或回摇杆中心解除。识别窗口为 450 ms，相邻采样间隔最多 170 ms，最小取样半径为原摇杆行程的 35%，半径允许变化 35%，小于 5° 的反向波动可继续累计，单次突转须小于 90°，回中界为 22%。包内内院样本在第 10 tick 识别圆划，脚点由 `(−0.525, −4.712)` 到 `(−0.789, −4.809)`，之后的平移为 0。记录的有效输入为 `x=0,z=0,swing=1`，松手后释放。
- 原地挥动时按真实球方位抬握点，让链在收拢后重新离身。抬升上限 0.35 m，启动渐入 12 tick，升降限速 1.92 m/s，抬升权重在握点领先球约 2 rad 时最大。朝向上以当前球体扫查半条链长 1.08 m，近处首先击中可破石墙时沿用原握把驱动，原有行进挥击也沿用该驱动。抬升通过同一个 Rapier 运动学握把、八段动态链和 CCD 球传力。视图用相同转角驱动髋、胸肩和交替支撑脚。抬手时胸肩反向侧倾最多 0.24 rad，右锁骨上抬修正最多 0.64 rad，右臂 IK 贴到同一个世界握点。球迹保留最近 20 个固定 tick 的实际位置，EFFECT_2 为 10 tick。

| 包内输入 | 从按下到首个完整链弧 | 完整弧内球心至英雄水平距离 |
| --- | ---: | ---: |
| A 内院靠长凳，左摇杆圆划 | 1.20 s | 0.94–1.81 m |
| B 房中线，右侧画圆 | 2.53 s | 0.91–1.53 m |
| B 房偏左，右侧画圆 | 1.48 s | 1.02–2.00 m |
| B 房偏右，右侧画圆 | 2.13 s | 0.92–1.84 m |

表中四次均由实际球心轨迹累积满一周。关闭手臂 IK 的抽样同时记录了躯干、髋和支撑脚转动。额外源码输入对照中，B 房更靠右的两处站位在约 4.30 s 和 6.63 s 完成首圈。前者在柱边形成较窄的弧，后者先真实砸开 B-right 再绕满。紧靠柱墙时，实际碰撞会打断部分挥弧。对标失败形态见 [内院圆划](r10_stills/sheet_joy_spin.jpg) 和 [入房甩弧](r10_stills/sheet_chain_arc.jpg)，新包离线逐 tick 轨迹见 [四处实测](evidence/effect_3/packaged/orbits.json) 和 [额外站位对照](evidence/effect_3/closeout-checks.json)。

## 2–4. 第 10 轮已成立效果的回归依据

- **握把发力**。沿用 EFFECT_2 的切向发力和球相位跟随，链节线性阻尼 0.80、角阻尼 8、软 CCD 预测 0 m。包内四条转圈轨迹的 K2 右手掌抽样均与物理握点相合。身体转动和着地脚的核证使用了现场加载的 K2 骨骼。[骨骼取样](evidence/effect_3/final-rig.json) · [第 10 轮发力及墙段对照](r10_stills/09_smash1_inner_wall_mid.png)
- **同一破口进房**。B-front 三条输入均由两次击中真实墙砖，在同 tick 同时过 `4 m/s` 和 `1.15 Ns`。六次有效撞击分别为中线 `(4.97, 17.60)`、`(8.60, 12.43)`，偏左 `(7.33, 26.18)`、`(5.06, 13.60)`，偏右 `(5.56, 1.23)`、`(10.81, 49.92)`，单位为 m/s 与 N·s。碰撞和破墙事件逐项对齐 EFFECT_2 同输入，破段移除当段实体并各产三个唯一砖 ID。三次胶囊完整越过 B-front 北面 `Z=−9.21 m`。另核 A-front 八条破前、破后路线。[B-front 事件与位置](evidence/effect_3/packaged/inner-wall-entry.json) · [第 10 轮进房对照](r10_stills/sheet_enter.jpg)
- **K2 默认外观**。包内实载 `SKL-0052` 和 A、B、C 三名 `CHR-0074`，两份 GLB 及内嵌纹理保留 EFFECT_2 原件。仓棚、牌楼、墙、铺地继续用冻结外壳和现有材质，资产实盘仍缺可独立入包的这四类成套网格。[默认模型加载](evidence/effect_3/packaged/default-skin.json) · [资产实盘](K2_ASSETS_RAW_INVENTORY_v1_3.md)

已批 CONFIG、冻结说明、尺度、布局、相机和三份旧包已复算。固定步为 1/60，Three.js 与 Rapier 沿用原入口。同输入演示、同皮重播和换肤重播在 11,597 tick 的状态摘要、事件与结算一致，终局含 12 段破墙、6 怪清除、3 人归营、满棚满球，金币余额 14，架存 16 砖。[复算清单](evidence/effect_3/closeout-checks.json) · [同输入对照](evidence/effect_3/packaged/comparison.json)

## 父端桌面核验

Mac 沙箱单次回环绑定返回 `[Errno 1] Operation not permitted`。本轮证据来自包内路由、同一固定步的真实 Rapier 解算和 Three.js 场景骨骼测量。父端用新 SHA 在桌面复核画面和拖动手感。现包沿用 `start.cmd` 与 `serve.py`，需 Python 3。交付前另做已约定的纯 ASCII CRLF `start.cmd` 与 PowerShell `serve.ps1` 启动器步骤。[端口记录](evidence/effect_3/loopback.json)
