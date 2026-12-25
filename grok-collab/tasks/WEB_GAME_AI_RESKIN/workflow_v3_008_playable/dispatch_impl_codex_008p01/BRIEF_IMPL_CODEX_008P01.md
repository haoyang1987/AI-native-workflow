# BRIEF · K2_008P01 实现（三引擎工厂 · Codex 工程）
- 编号：K2_008P01｜阶段：IMPL_CODEX（做出可运行正式包，本机 Staging）
- 执行机：公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）；全新会话，禁止 `--resume`
- 档位：`gpt-6.2-astra` / ultra / default，priority 不开
- 沙箱：`danger-full-access`（须能本机自测；勿用会阻断自测的 workspace-write）
- 日期：2026-12-08 Asia/Shanghai｜hop：1
- 截止：自 HEADER_OK 起 90 分钟（约 1.5 小时）；例程由派活岗登记，本 BRIEF 写明口径

## 课题定位与最终做成什么样

网页版「数字门跑酷」原型玩法验证母版：第三人称高机位、直线街道向前跑射、选数字门、武器/ATTACK UP 第二成长轴；可选巨人与失败尾钩做成页面开关，不冻成唯一默认。对齐主参考 KOA_18888U01 的形式方向。玩家实拖时可完整摇杆控制（摇杆随触点浮现）；页面有可调设置（节奏、数值、操控、速度、形式开关）；保留录制接口但不编造【脚本待补】分镜。终点：本机 Staging 可运行正式包，交给浩洋实拖。不是投放包，不是换皮变体 ember/frost/sunset。

## 当前一步

1. 在独立仓库 `C:\Users\Administrator\k2_008p01\AI-native-workflow`（基线 HEAD `f97a01c038caee91d89f2ba3be7a4284d8e2cd0e`）上，**强制复用** `packages/playable-core`、`packages/asset-pack`、`packages/playable-verify` 实现 K2_008P01 玩法包。
2. 物理默认 Tier-0 确定性 2.5D；不要强制 Three.js + Rapier。视觉与物理分离、单一固定步长、可接管可重播。
3. 第八节建议数值全部未冻：仅作页面可调起始默认，交付说明标明未冻，不得写成已批准 CONFIG。
4. 硬 QA / 自测通过后交正式包；若本机能跑 Gemini 审美门就跑，不能跑则 STATUS 明确写 `AESTHETIC_GATE_SKIPPED`，审美门不挡交可运行包。
5. 写 `STATUS.md`（简体中文 UTF-8）与 `EXIT_IMPL.json`（result/session/stage/evidence 含路径+SHA256），证据落在 dispatch 目录。

## 输入（只读）

- 创意案 MD：`materials/CREATIVE_PLAN.md` SHA256 `dd7f2403649018aff0d2887edf23b925a0924dcb43fd0c5961f983fb162e9567`
- 创意案 HTML：`materials/CREATIVE_PLAN.html` SHA256 `6802693c15c30bd8fcee99adae3ad34f1e37ba5f21b1a2adc472db7f3d791595`
- 上游创意已由 Gemini 改稿完成：**不要重写创意案，不要再开 Gemini 创意**。
- 规则：`_rules/AGENTS.md`（摘录，只读 §6 相关）+ 本 BRIEF + skill 口径 `codex-dispatch` / `phaser-playable-release` 的出包证据要求。
- 不读 TASK 历史（除本 BRIEF 指定节）；不把 006/007 玩法、冻结数值或实现会话当起点。007 共享内核可复用，玩法不要照搬后撤叠兵。

## 禁改项 / 红线

1. 禁止改动或进入 `C:\Users\Administrator\phase2_pc\AI-native-workflow`（另一会话正在改工厂；锁与未提交改动均勿碰）。
2. 禁止 `adclaw-cli material push`、任何真实投放账户写入。
3. 禁止付费云端视频生成（含 Ignis）。
4. 禁止合并到 `main`、禁止 `--force` 强推、禁止删改旧历史备份目录。
5. 禁止上传公司原片/抽帧到外部 AI。
6. 禁止把 factoryctl 换皮变体（ember/frost/sunset）当成 008 完成。
7. 不要改 Box 端 `/workspace/tasks/_rules/AGENTS.md`。
8. 录屏规格与渠道体积红线只提醒，不挡出包。

## 自主决断（不必 ask）

编码器/依赖选型细节、临时目录、包内文件布局、QA 失败时的代码自修、页面设置面板字段命名、Tier-0 物理细节——自行决定并写进 STATUS。

## 必须 ask 才可做（写 ask 块停）

合并 main；付费云端生成；真实投放写入 / material push；删改旧备份或强推。

## 产物清单

- 可运行正式包（建议单文件 HTML 或明确启动方式），路径写入 STATUS；浩洋须能实拖，不只截图。
- `STATUS.md`：中文；含包路径/SHA、基线 HEAD、复用的 packages、自测结果、未冻数值声明、`AESTHETIC_GATE_*`、是否碰到 phase2 树（应为否）。
- `EXIT_IMPL.json`：`result` PASS|FAIL，`session`，`stage=IMPL`，`evidence` 每项 check/path/sha256。
- 建议 evidence checks：`creative_plan_sha`、`repo_head_baseline`、`playable_package`、`selftest_or_verify`、`STATUS.md`；若跑审美门则加对应项，否则 STATUS 标 skip。

## 停止条件

- HEADER 模型/档位不符 → runner 失败，不静默降档。
- 满载 → 同档重试，不降级（由 runner）。
- 需要红线内操作 → ask 块，不得擅自做。
- 本阶段以可运行正式包 + EXIT 机器门为收口；不要周期性 sleep/轮询外部进程。
