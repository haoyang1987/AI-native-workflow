# BRIEF · K2_008P01 预设方案（三引擎 · Codex 工程）
- 编号：K2_008P01｜阶段：PRESETS（在可运行包上增加头部素材预设，出 v1.1.0）
- 执行机：公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）；全新会话，禁止 `--resume`
- 档位：`gpt-6.2-astra` / ultra / default，priority 不开
- 沙箱：`danger-full-access`（须能本机自测）
- 日期：2026-12-08 Asia/Shanghai｜hop：1
- 截止：自 HEADER_OK 起 90 分钟（约 1.5 小时）

## 课题定位与最终做成什么样

在已交 v1.0.0《潮岸突围》试玩页上，把我们看到的头部产品在跑的头部素材做成**可直接播放、也可调整**的预设方案。浩洋原话：页面里增加预设；调整方式仍走今天确认的三引擎流程（Jarvis 调度交包；创意审美归 Gemini；工程在公司 PC Codex；复用共享试玩内核；有可运行正式包就交实拖）。

## 当前一步

1. 工作仓库仅限 `C:\Users\Administrator\k2_008p01\AI-native-workflow`。本阶段起始 HEAD 必须为 `dbdf988bab2689434712e36fb5f191f524a15bff`（v1.0.0 实现提交）。可在此树上继续本地提交，**不要**碰 `C:\Users\Administrator\phase2_pc\`。
2. 强制复用 `packages/playable-core`、`packages/asset-pack`、`packages/playable-verify`；只改 `examples/k2-008p01/`（及为预设必需的最小共享内核改动，若真需要须写进 STATUS）。
3. 按 `materials/PRESET_SPEC.md` 实现预设按钮与差异化开局；点预设 = 载入该起始设置并**自动演示播放**；演示可接管；载入后仍可改页面可调项。
4. 保留「早门扩编」「先跑打 · 巨人关」。第八节数值仍全部未冻。
5. 产出 `Staging/K2_008P01_v1.1.0.html`（不得覆盖 v1.0.0）。硬 QA/自测后交包；审美能跑就跑，否则 STATUS 写 `AESTHETIC_GATE_SKIPPED`。
6. 写 `STATUS.md`（简体中文 UTF-8）与 `EXIT_PRESETS.json`（result/session/stage/evidence 含路径+全长 SHA256）。

## 输入（只读）

- 预设规格：`materials/PRESET_SPEC.md`
- Gemini 状态：`materials/GEMINI_STATUS.md`（本轮跳过，原因已写）
- 去敏笔记：`materials/KOA_18888U01_NOTES_FROM_FRAMES.md`、`materials/lastwar_gate_refs_20261017.md`
- 创意案（勿重写）：`materials/CREATIVE_PLAN.md` / `.html`（若本目录 materials 有副本则核 SHA；无则只读仓库外勿改）
- 规则：`_rules/AGENTS.md`（摘录）+ 本 BRIEF + codex-dispatch 口径
- 不读 TASK 历史（除本 BRIEF）；不要把 phase2 或其它包当起点

## 禁改项 / 红线

1. 禁止进入或改动 `C:\Users\Administrator\phase2_pc\`（含其 AI-native-workflow）。
2. 禁止 `adclaw-cli material push`、真实投放写入。
3. 禁止付费云端视频生成。
4. 禁止合并 `main`、`--force`、删改旧历史备份；禁止覆盖 `K2_008P01_v1.0.0.html`。
5. 禁止上传公司原片/抽帧到外部 AI。
6. 禁止用 factoryctl 换皮变体（ember/frost/sunset）冒充完成。
7. 不要改 Box 端 `/workspace/tasks/_rules/AGENTS.md`。
8. 录屏规格与渠道体积只提醒，不挡出包。

## 自主决断（不必 ask）

预设按钮布局/文案（须能对应参考）、为差异化做的最小 schema/sim/HUD 扩展、QA 失败自修、证据文件命名、本地 git commit 说明。

## 必须 ask 才可做

合并 main；付费云端生成；真实投放 / material push；删旧备份或强推。

## 产物清单

- `Staging/K2_008P01_v1.1.0.html`（可运行；浩洋能实拖）
- `STATUS.md`：中文；包路径/SHA；每个预设对应哪条参考；自测（选中/自动播放/调参/接管）；Gemini 是否参与；`AESTHETIC_GATE_*`；是否碰到 phase2（应为否）；未冻声明
- `EXIT_PRESETS.json`：`result` PASS|FAIL，`session`，`stage=PRESETS`，`evidence` 每项 check/path/sha256
- 建议 evidence：`playable_package`（v1.1.0）、`STATUS.md`、`selftest_or_verify`、`repo_head_baseline`、`preset_spec_sha`；旧包 v1.0.0 仍存在的核验可写一项

## 停止条件

- HEADER 模型/档位不符 → runner 失败，不静默降档
- 满载 → 同档重试，不降级（runner）
- 红线操作 → ask 块
- 以可运行 v1.1.0 + EXIT 机器门收口；不要 sleep/wait 轮询
