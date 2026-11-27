# BRIEF · K2_007A01 拼片 STITCH（0–26s 全片，16s 连续接缝、不切镜）
- 日期：2026-11-13（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6.1-sol，reasoning effort=max，speed=default（priority 禁开）——按清单拼接+规格自检（AGENTS §6.1 第 3 条）
- 截止时间：自 HEADER_OK 起 60 分钟（Asia/Shanghai）。派活岗只建该时刻一次性兜底例程，禁止周期看守；到点无 EXIT 一对一报 Jarvis，例程自删、不续期。开工后立刻报 HEADER_OK 时刻给 Jarvis，由 Jarvis 建该例程。
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_007A01_stitch`（新目录）。禁止写入 layout_l2 / layout_l3 / greybox_g1 / greybox_g2 / rerender_rg1 / rerender_rg2 旧树。
- 流程 skill：`codex-dispatch`；本阶段是 ffmpeg 拼接与规格门，不启 Blender、不抢 MCP、不调用 Seedance。
- 启动条件：无本任务 RUNNING.lock。本阶段不使用 MCP，可与其他任务的 Blender 并行；不得自起 Blender，也不得杀其他任务进程。

## 1. 目标一句话
浩洋 2026-11-13 00:42 批「把 0–26 秒拼成一条」。把已核收的 RG1（0–16s）与 RG2（16–26s）两段灰模片拼成一条 0–26s 全片。16s 是同一条沿路跟拍镜头的连续接缝，不是切镜。只拼接、不重渲、不改母版、不开 26s 之后、不开 Seedance。

## 2. 输入锁（SHA256 全长，拷入后先核，任一不对就停）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（本阶段只核、不打开、不写）：assembled 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 已核只读源片（禁止改 RG1/RG2 工程树与成片；拷入 `W\ref\` 后先核 SHA 再拼）：
  - RG1 `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\out\K2_007A01_rg1_S01-S04.mp4` = 8f3a4aed5adb31d9c5972aa3cee10f5039addd772a9e9e6db58efc6904b333bf（16.000s / 480 帧 / 30fps / 720×900 / H.264 High / 无音轨）
  - RG2 `C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg2\out\K2_007A01_rg2_S05-S06.mp4` = 0ee243796a9e2d4dd8bfdec131b2e64534f02be861a643aa1718b44d3d852c61（10.000s / 300 帧 / 30fps / 720×900 / H.264 High / 无音轨）
- 已核只读勿覆盖：EXIT_RG1 = 6ce55548de41547ad55526e63dc22c1eee4fa849bd0cd713ffe9a0ab45906699；EXIT_RG2 = b61b25b7c559cd4bd35d52f93904b808f111e792b07dee6c1f491173bb6f75ef；RG1 工作副本 c7c796e05353c1f546da7c7b0acf9af71e917a8b01950e4e92f5620e2aa001d0；RG2 工作副本 f5b286bb8123a8df76e6d87086dd4c8118ac78fa3f32813e4962e6b2e4750174
- 参考片（只对照，不进入拼接）：`C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg1\ref\1614_20260917-150825.mp4` 或同等副本 = 2bcd92ac3923ec8585099c152d9ae6d2967934519b8fdefaa20bcc72b65fa79f
- 规则：AGENTS.md 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc（只读 §6）；K2.md 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 只拼接已核两段，禁止重渲、禁止为「接上」新造连接动线、补帧或淡入淡出。16.000s 是连续镜头接缝（camera_cut_count 仍为 0），不要做成切镜。
- 不改、不覆盖 RG1/RG2 的 blend / EXIT / STATUS / mp4 / 俯视 / 对照图；不打开、不回写母版；不写 layout_l2 / layout_l3 / greybox_g1 / greybox_g2。
- 不渲 26s 之后；不开 Seedance；不上传、不发布、不对外发消息（C14）；不开 006 G2_PHYS。
- 不启 Blender、不连 MCP（127.0.0.1:9876）；不杀任何进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。

## 4. 硬门与验收（EXIT 机器门）
- 拼接顺序固定：RG1 → RG2。优先同参数 stream copy（两段均为 H.264 High、30fps、720×900、无音轨）；仅在 copy 无法对齐时才重编码，且必须仍为 H.264 High、30fps、720×900、无音轨、无淡入淡出。
- 产物规格：`out\K2_007A01_full_0-26.mp4`，26.000s、780 帧、30fps、720×900、H.264、无音轨。接缝：16.000s（0-index 帧 0–479 为 RG1，帧 480–779 为 RG2，对应场景帧 1–480 与 481–780）。
- 写出 `qa\ffprobe_full.json` 与 `qa\stitch_seams.json`（记录 16.000s 接缝的时间戳与帧号，并确认两份源片 SHA 拼接前后未变）。再出一张接缝联系表 `qa\seam_contact.png`（至少含 15.9s 附近与 16.0s 附近数帧，确认无闪帧、无黑场）。
- 本阶段不重跑穿插检查（两段已各自 hits=0）。
- G5 实时静音回放为硬项：对全片用 ffplay（可见窗口、静音、1.0x、不跳播），墙钟 ≥26.0s，写 `qa\g5_playback.json`；环境拒绝就如实写 FAIL，不得用解码或连帧图冒充，不开 Fin-only。
- 开工前、收尾后核母版 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`（须仍等于锁值）。
- STATUS.md 简体中文 UTF-8，事实/假设/待验证分开写，回读无 `?` 乱码；session 写本轮真实会话 id，不要写 unknown。
- EXIT：`W\EXIT_STITCH.json` = {result PASS|FAIL, session, stage:"STITCH", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，须含：全片 mp4、ffprobe、seams、seam_contact、g5_playback、两份源片（证明 SHA 未变）、base_sha_before/after、STATUS 各一项。合法 JSON 一次写成（UTF-8 无 BOM）。runner 覆写前先备份；校验文件存在、SHA 一致、mtime 晚于本会话开始、母版前后 SHA=锁值、两份源片 SHA 未变、全片为 26.0s±0.08 / 780 帧 / 30fps / 720×900 / 无音轨、g5 performed=true；任一不符写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-13 00:42（Grok 选择卡）：「把 0–26 秒拼成一条」
- 2026-11-12 23:51（回 RG2 成片）：「看上去还行」
- 2026-11-12 16:21（Grok 选择卡）：按现版 L3 开 G1、G2 重渲。
- 2026-11-12 14:21：「007 的 G1 和 G2 一起改：镜头改成沿路往深处跟拍，尸潮铺满路面并贴到小队跟前」

## 6. 当前一步 / 下一步
- 当前：runner 阶段 STITCH（单会话）：建 W → 拷入两段源片并核 SHA → 按连续接缝拼接 → ffprobe / seams / 接缝联系表 / G5 自检 → 核母版与源片未变 → STATUS + EXIT。
- 下一步：素材制作收 EXIT → 证据拷回 box `/workspace/tasks/K2_007A01/greybox_full/`（勿写入 rerender_rg1/、rerender_rg2/ 及其他旧树）→ 报 Jarvis。通过后交浩洋看全片。不开 26s 之后 / Seedance / 006 G2_PHYS，除非浩洋另说。中间过程不向浩洋或 K2 群发。

## 7. 已知软注
- RG1/RG2 已记录软注本阶段不返工：非实体门板锚点可能短暂遮挡队员；S06 尸潮比参考略近；小屏下门、武器文字偏淡；C18 无走路 action，用位移加起伏；净空数字是算法保守下界。
- 接近 1.5 小时或约 150 次调用须在完整子交付处收尾，不续旧会话；未完成不得写 PASS，产物不齐禁 Fin-only。
