# Codex 执行移交总指令书（Phase 0 → Phase 3 · 适配 Grok Bot 主控制平面架构）
来源：浩洋 2026-12-08 18:18 t1711u。以下为要点摘录，供公司 PC 本轮使用。

## 权责（文中写明 2026-12-08 用户确认）
- 全局主控制平面 = Grok Bot（Jarvis）：意图受理、跨机路由（默认公司 PC；Mac 仅满载/离线容灾与 iOS/WebKit 专属复核）、预算与状态、Staging 接触表与人类审批 Token、ROI 复盘。不再承担创意撰写、策划定案与审美裁判。
- 首席创意与多模态审美 = Gemini。无头 agy 遇地区限制时 fail-closed 标 AESTHETIC_GATE_SKIPPED，由已鉴权 Antigravity 桌面会话或人工 Staging 接手。
- 主力工程与生产工厂 = 公司 PC 上的 Codex。Mac 为热备与已完成 Phase 0–2 基准的参照机。
- Phase 0–2 代码与文档已在 haoyang1987/AI-native-workflow（main / feat/phase1-playable-studio-core / feat/phase2-factoryctl-tri-engine）。
- 公司 PC 拉取分支后仅需补齐 3 项跨平台抽象：
  1. FFmpeg NVENC/QSV/libx264 替代 VideoToolbox
  2. 跨平台本地 OCR 替代 Apple Vision
  3. 跨平台审批 Token 替代 macOS LocalAuthentication
  然后承接后续开发、Blender 资产编译、视频工厂与 Phase 3。
- 控制面收敛为 Grok Bot + 本地薄幂等 factoryctl（SQLite WAL）。

## factoryctl
- submit --contract --key：校验 Schema + <2s Preflight，幂等写入 SQLite WAL，立即返回 job_id；同 key 不重复开工。上限 <200ms。
- status <job_id>：<500B 状态 JSON。上限 <100ms。
- artifacts <job_id>：READY_FOR_REVIEW.json 与轻量 staging 接触表路径。上限 <100ms。禁止 40MB 分片 ZIP 经 Box 搬运。
- approve <batch_id> --token：仅校验人类一次性审批 Token。默认 --staging-only。
- cancel <job_id>：安全中止。

## 硬红线（与本轮相关）
- 不硬编码第三方 App 私有 ffmpeg。
- 0-Port 优先，不无差别放通 127.0.0.1。
- 保留 Tier-1 Rapier 逃生舱。
- 投放物料严禁自动 adclaw-cli material push，终点停在 Staging。
- 不直接 git worktree remove --force，不 rm 技能。本轮不要做 Mac Phase 0 清理。

## Phase 3
- 本地 SQLite/JSONL 实体库：Project → 4D Tag → Spec → Artifact → QA → Staging → Cohort_ROI。
- 同预算同定向 A/B 须单独投放授权。本轮 Phase 3 只建库与回灌骨架，不真实投放、不 push 物料、不编造 ROI。
