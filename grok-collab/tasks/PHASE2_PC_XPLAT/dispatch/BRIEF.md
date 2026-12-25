# BRIEF · PHASE2_PC_XPLAT · 公司 PC 跨平台适配（单阶段）

## 目标一句话
在公司 PC 上为 `feat/phase2-factoryctl-tri-engine@f97a01c` 补齐 NVENC/QSV/libx264 编码探测、PC 本地 OCR、跨平台审批 Token，并跑通 preflight-check 与 factoryctl 端到端验收；本阶段不推送、不做 Phase 3。

## 课题定位与完整目标
三引擎生产工厂：Jarvis=全局控制面；Gemini=创意与审美；公司 PC 上的 Codex=默认工程工厂；Mac 仅热备与已完成 Phase 0–2 参照。最终目标是让公司 PC 能跑同一套 factoryctl 与视频工厂，而不依赖 VideoToolbox、Apple Vision、macOS LocalAuthentication。

## 最终要达成的目标
本阶段结束后，公司 PC 上：
1) 编码：实际探测到可用的 h264_nvenc / h264_qsv / libx264（硬件优先，否则 libx264），并写入 preflight/视频路径；不得硬编码第三方 App 自带 ffmpeg。
2) OCR：本机可离线运行的替代方案替换 Swift Vision / Apple Vision，有实测样例输出。
3) 审批 Token：跨平台一次性人类签发、默认 staging-only；无绕过人工审批的后门；不真实投放。
4) `preflight-check` 与 `factoryctl submit/status/artifacts/approve/cancel` 端到端可跑，同 key 不重复开工；approve 仅测试 Token，不调用 `adclaw-cli material push`。

## 当前版本与包/CONFIG 锁 SHA
- 仓库：`C:\Users\Administrator\phase2_pc\AI-native-workflow`
- 分支：`feat/phase2-factoryctl-tri-engine`
- HEAD 锁：`f97a01c038caee91d89f2ba3be7a4284d8e2cd0e`（启动前复核；不对则停）
- 规则主本：`/workspace/tasks/_rules/AGENTS.md` SHA256 `e9de024be2dd8955c6673be903170a786776b05123eb6641e1eb0b11a4c6fde4`
- 规则快照（本 dispatch）：`C:\Users\Administrator\phase2_pc\dispatch\_rules\AGENTS.md`（同 SHA，只读）
- 移交摘录：`C:\Users\Administrator\phase2_pc\HANDOVER_t1711.md` SHA256 `9b9409b6595429c8a81d4fbfba95b8939c8e3df9b1f6704749009afe886d2a84`
- 本机：RTX 3060；ffmpeg/ffprobe 在 WinGet Links；node v24.20.0；Python 3.12.10

## 冻结项与禁改项
- 不改 `/workspace/tasks/_rules/AGENTS.md` 及其他规则主本；不改 Mac Phase 0 清理事项。
- 不推送 GitHub、不改 `main`、不 force；PC 无 GitHub 凭据；提交仅可留本地分支。
- 不开始 Phase 3；不做真实上传/提交素材/发布（C14）；禁止 `adclaw-cli material push`。
- 不硬编码第三方 App 私有 ffmpeg；不生成可绕过人工审批的后门。
- 不把大资产经 Box 分片 ZIP 搬运；产物留本机。
- 本阶段只改跨平台适配相关代码与本机验收证据；无关重构、Skill 清理、MCP 瘦身不做。

## 硬门与验收
交付合格标准：
- 三项适配各有本机实测证据（命令输出或报告文件 + SHA256）。
- `preflight-check` 有命令输出证据。
- factoryctl：`submit` / `status` / `artifacts` / `approve`(测试 Token) / `cancel` 端到端有输出；同 idempotency key 二次 submit 不重复开工。
- `EXIT_XPLAT.json`：`result` + `evidence[]`（path+SHA256）；runner 校验通过；不得假 PASS（C8/C9）。

必须检查项：编码探测须实际尝试编码（不能只看 `-encoders` 列表）；OCR 离线可跑；approve 默认 staging-only。
可选改进项：把探测结果固化进文档/README 短注（非阻塞）。
谁能决定：硬门未过不得 PASS；需拍板用 ask 块交回 Jarvis。

## 浩洋最新原话（仍生效）
- 从 `f97a01c` 拉取该分支，先补齐 PC 跨平台适配（NVENC/QSV/libx264 编码探测、PC 本地 OCR、跨平台审批 Token），跑通 preflight-check 与 factoryctl 端到端验收后推送分支，再推进 Phase 3。
- 18:18 移交书：公司 PC 拉取后仅需补齐这 3 项跨平台抽象；控制面为 Grok Bot + 本地 factoryctl；投放永久人审，终点 Staging。
- 本轮由派活岗明确：本阶段不要推送；推送与 Phase 3 等跨平台验收通过后再做。

## 当前一步与下一步
当前一步（本会话唯一阶段）：在仓库目录实现并实测三项跨平台抽象 → 跑通 preflight-check 与 factoryctl 五命令验收 → 写 STATUS（简体中文 UTF-8）与 `EXIT_XPLAT.json`（证据路径+SHA）。
下一步（本会话不做）：验收 PASS 后由 Jarvis/浩洋处理推送；再开 Phase 3。

## 已知软注
- PC 非交互 GitHub 失败，代码来自 git bundle，非 .tgz/分片 ZIP。
- 已知 Apple 绑定点：`packages/preflight/preflight-check`（h264_videotoolbox）、`packages/video-studio/render.mjs`/`audio.mjs`、`packages/workflow-tools/media/{qa.py,vision.swift,matrix.py}`、`packages/factoryctl/owner-presence.swift`（LocalAuthentication）。
- `admission.py` 默认找 `~/.local/bin/preflight-check`；Windows 需保证 PATH/安装布局与探测一致。
- hop=1；新会话不 resume；满载不降级。

## 截止时间
建议截止：`2026-12-08 20:15 Asia/Shanghai`。以 HEADER_OK 后 1.5 小时为准（若 HEADER 晚于 18:45，按 HEADER_OK+1.5h）。

## 路径与产物
- Dispatch Root：`C:\Users\Administrator\phase2_pc\dispatch`
- 仓库 cwd 工作目标：`C:\Users\Administrator\phase2_pc\AI-native-workflow`
- STATUS：`C:\Users\Administrator\phase2_pc\dispatch\STATUS.md`
- EXIT：`C:\Users\Administrator\phase2_pc\dispatch\EXIT_XPLAT.json`
- 证据建议目录：`C:\Users\Administrator\phase2_pc\dispatch\evidence\`
- 只读 AGENTS §6 + 本 BRIEF + 快照规则；不要读 TASK 历史（除本 BRIEF 指定）。
- hop=1
