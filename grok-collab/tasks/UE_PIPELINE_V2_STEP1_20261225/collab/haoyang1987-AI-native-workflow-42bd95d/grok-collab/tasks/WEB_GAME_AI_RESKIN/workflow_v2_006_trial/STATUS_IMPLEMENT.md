# 006 工作流 v2 试跑 · IMPLEMENT 状态

**FAIL（冻结契约冲突，停在开工核对）**  
会话 `01a21db6-078a-7231-a7a1-d6140ac3fc99`  
阶段 `IMPLEMENT`，技术说明 `v1.0`

## 阻塞项

创意方案第 III 章第 4 项和技术说明第 3 节要求首屏从牌楼门洞辨认 A 房里的骷髅和待救者动作。技术说明第 3、4、7 节同时规定了门洞、完整前墙和实际相机。这些条件组合后没有通向 A 房内部的门洞视线。

- 牌楼门洞在 `Z=0`，净宽 3.00 m，梁下净高 2.30 m。A 房完整前墙在 `Z=−2.00`，覆盖 `X∈[−3.31,3.31]`，墙顶 2.40 m。见 `TECH_PLAN.md` 第 42、44–48、58 行。
- 相机从南向北下视，偏移 `(0,16,16)`，正交、俯角 45°。门洞内任一视线保持同一 X，每向北 1 m 下降 1 m。它在前墙中心线的高度为 `Y(−2)=Y(0)−2.00≤0.30 m`。`Y≥0` 时落在实墙内，`Y<0` 时已被地面截断。见 `TECH_PLAN.md` 第 90 行。
- 门洞视线最远只能到 `Z=−2.30` 的地面。两只骷髅和待救者的出生点分别在 `Z=−4.00`、`−4.80` 和 `−5.90`。指向这些地面锚点的射线在距地 4.00、4.80、5.90 m 穿过 `Z=0`，均高于门洞。见 `TECH_PLAN.md` 第 46 行及 `CREATIVE_PLAN.md` 第 50 行。

## 本机输入核对

| 文件 | 重算 SHA256 |
| --- | --- |
| `FREEZE_TECH_PLAN.md` | `13864f8db0b81494c31fcd132518b12bb513571cfb89671d4498ce4734b87d1b` |
| `TECH_PLAN.md` | `dff4ab1ff77a386a364d55d05719f931c5a0733a7d80183b1052dcca29ac3630` |
| `CREATIVE_PLAN.md` | `931f0ae9557ff55f69cece32a6c522283f6137ab98b784dda690af881f055a6f` |
| `inputs/CONFIG_APPROVED_SNAPSHOT.json` | `90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e` |
| `rules/PLAYABLE_DEMO_WORKFLOW.md` | `dfac7e31571e4c60d7f9c4b6994d8efd81b948c35afd4fe6efcb62184e5f8a7a` |
| `TRIAL_KICKOFF.md` | `b0048d4a8d211e5fd0292c24241c9e7fdc00122de4b57e78d084d9f8b7a0303a` |
| `APPROVED_RUNTIME_KEYS.md` | `619258ea53bedafe74ee8c0d5e094d3d51c5d71bc3446d95f7fae946bcd18e71` |
| `rules/AGENTS_SECTION6.md` | `ab5228150dcbe2a620ba8a189bb0e08a5a54e3463a4122c8f99b1f2f120c6c54` |

各文件 SHA256 与 BRIEF 一致。快照排除三项备注后，按规定规范化得到 37 键，SHA256 为 `6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`，与已批子集一致。

## 交回制作线

请制作线协调首屏透过门洞辨认目标的效果要求与冻结布局、相机契约，修订技术说明并重新登记冻结。本阶段只完成冻结核对，未开始垂直切片实现或运行验证。无对照图、试跑录屏或实拖结论。

`EXIT_IMPLEMENT.json` 为本会话的失败回执，官方结果由 runner 校验后写定。
