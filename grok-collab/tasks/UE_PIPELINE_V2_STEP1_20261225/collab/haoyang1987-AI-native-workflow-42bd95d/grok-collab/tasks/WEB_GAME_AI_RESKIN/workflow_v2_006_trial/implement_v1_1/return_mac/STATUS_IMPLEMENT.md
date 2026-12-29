# 006「裂巷救援」IMPLEMENT 交接

**FAIL，已停止实现，交回制作线修订并重新冻结。** 冻结 v1.1 的投砖升级地贴在开局前三秒被南端墙完全遮挡，冲突于创意方案 III.2 的首屏可读性要求。[创意方案 III.2](CREATIVE_PLAN.md#三首屏前-3-秒可读性玩家第一眼应该看懂什么) · [技术说明 §3、§7](TECH_PLAN.md)

## 实测

投砖地贴中心为 (X=−2.15, Z=6.35) m，半径 0.65 m。南端墙顶为 2.40 m，北面 Z=7.79 m。用实际提交给 Three.js 渲染器的 43° 正交相机，取开局中立输入 tick 0–180，每个相机帧采样 49 条射线。8,869 个地贴采样点均在取景范围内，8,869 条射线的首个可见实体均为南端墙。Rapier 对 25 条射线的抽查也全部命中该墙。

按同一相机方向计算，整个地贴向南回投时，在墙北面最高为 1.96696 m，仍低于墙顶 0.43304 m。在墙南面最高也仅 2.35861 m。逐帧跟随沿中轴平移，保留光轴方向和遮挡关系。地贴标签由 HUD 合成，地贴实体的可见性由射线命中确认。[逐帧几何记录](evidence/opening/geometry.json) · [实际运行参数](evidence/opening/runtime.json)

首帧和挥手帧来自同一场景和活动相机。取证使用 Three.js SVGRenderer 软件渲染，预览有色彩、叠绘和字体缺字，浏览器 WebGL 与手操未完成验证。两位首屏角色全身最南分别为 Z=−0.77188 m 和 −0.74631 m，胶囊均为 Z≈−0.79500 m。门洞内轮廓与首屏构图的整体验收仍待完成。[首帧](evidence/opening/frame-000.png) · [挥手帧](evidence/opening/frame-036.png)

## 交接

当前目录保留停止时的程序化模型、Three.js / Rapier 0.19.3 源码与首屏取证。通过同一入口实跑 180 个 1/60 秒中立 tick。撞击、升级、归营和逐局重播仍待完整核验。本机复核遮挡可运行 `node scripts/opening.mjs`。[取证脚本](scripts/opening.mjs) · [输入记录](evidence/opening/input.jsonl) · [玩法快照](evidence/opening/gameplay.json)

请制作线针对投砖升级地贴的首屏可见性修订技术说明并重新冻结。冻结登记、v1.1 技术说明、创意方案和 CONFIG 快照的原始字节 SHA256 已复算一致，37 个运行键的规范化 SHA256 也一致。当前会话 HEADER 为 `gpt-6.2-sol` / `max` / `default`。[回执](EXIT_IMPLEMENT.json)
