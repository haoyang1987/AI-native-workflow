# 制作通则 · 视频、试玩及灰模

只在制作相关任务加载。以下 C 编号兼容旧引用，授权与证据统一按 [AGENTS §2、§3](AGENTS.md)。版本、基线、坐标和单次例外留在任务卡。

## 从一份规格派生交付件

- C1–C3　沿用项目编号（如 `K2_`、`NEO_`），视频 A、试玩 P。文件名用 `编号_v版本[_变量][_渠道或尺寸]`。改包升版本，定稿后改变动线、节奏或玩法再升序号。旧包保留。
- C4　做归因实验时一版只变一类变量，分别记录对照和判据。同一根因的关联修复可以同版处理，保留可回退差异及各项验证，不能改变冻结范围。
- C10　经浩洋明确批准后，解冻 CONFIG，只改已批数值，记录每项旧值和新值，再冻结并重算 SHA256。Jarvis 记入任务卡。未动数值的版本对照基线哈希。
- C11　初版和布局改变先走 [layout-first](skills/layout-first/SKILL.md)。纯显示层小版复用条件也在该技能。
- C12　复刻按共享仓 `main` 的 `playable_reference_workflow/` 主本，试玩读 `playable_reference_dismantle_reverse_workflow_v1.md`，视频读 `playable_ad_video_understanding_blender_seedance_workflow_v1.md`。结构化拆解一次，区分观察与假设。创意、玩法、镜头、输入、反馈、测试可共用事实，各自的冻结与授权独立。
- C13　早期关注方向、可读性和冻结约束。灯光微差、描边等细节在成片交付前集中处理。探索先做代表样，入选后按需扩展。已要求全量的规格逐件交付、逐件质检。
- C16–C18　Blender、示意图、对比图与规格图交 Codex 执行。Grok 侧只协调，不代跑。优先查公司 PC 的 UE 和美术资产索引，按场景、角色、动画等分类，核来源及使用权。源工程只读，入库用副本，库中缺失再按授权补充。

## 按交付类型选流程

| 类型 | 执行与验收 |
| --- | --- |
| C5、C6　Phaser 产品试玩包 | [v1.1 精灵规范](PLAYABLE_COMMON_RULES_v1.1.html) 与 [出包技能](skills/phaser-playable-release/SKILL.md)。非 Phaser 在途产品包的适用例外写入卡片 |
| C22　新玩法 demo | [原型制作](PLAYABLE_DEMO_WORKFLOW.md)。已批 Three.js + Rapier，按验收目标决定是否有独立对照，不套用精灵像素门槛 |
| C7、C21　视频 | [阶段评审](skills/video-gate-review/SKILL.md)。关键帧先过创意再全渲，交浩洋的视频附 H.264 |
| C20　Blender 灰模交付 | [灰模核对](skills/blender-greybox-delivery/SKILL.md)。逐帧穿插为零，附俯视动线叠加图，止于本轮已授权范围 |

项目长期限制按 [K2](K2.md) 或 [NEO](NEO.md)。当轮锁定底板、镜头、布局、关键帧数量和出包范围优先，不继承已归档任务的值。
