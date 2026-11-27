# BRIEF · K2_006A01 拼片 STITCH（0–40s 全片，保留 9s / 24s 切镜）
- 日期：2026-11-12（北京时间）；hop=1；派活：素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6.1-sol，reasoning effort=max，speed=default（priority 禁开）——按清单拼接+规格自检（AGENTS §6.1 第 3 条）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_006A01_stitch`
- 流程 skill：`codex-dispatch`；本阶段是 ffmpeg 拼接与规格门，不启 Blender、不抢 MCP、不调用 Seedance。
- **启动条件：无本任务 RUNNING.lock。本阶段不使用 MCP，可与 007 灰模 G1 并行；不得自起 Blender，也不得打断 007 的 MCP 宿主。**

## 1. 目标一句话
浩洋 2026-11-12 09:24 定：把已核收的 G1/G2/G3 三段灰模片拼成 0–40s 全片，保留 9s、24s 两处已批准切镜。只拼接、不重渲、不改母版、不开 Seedance。

## 2. 版本与输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（本阶段只核、不打开、不写）：assembled = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 已核只读源片（禁止改 G1/G2/G3 工程树与成片；拷入 `W\ref\` 后先核 SHA 再拼）：
  - G1 `greybox_g1\K2_006A01_g1_L7.mp4` = 045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7（9.000s / 270 帧 / 30fps / 800×1000）
  - G2 `greybox_g2\out\K2_006A01_g2_L10.mp4` = 1b8ad5b70aad47d21e104c292d07461db89392d15869214ab0391c46a27323cb（15.000s / 450 帧 / 30fps / 800×1000）
  - G3 `greybox_g3\out\K2_006A01_g3_L11.mp4` = fbf5f9fdfa4264e39f94048e7efb1d2246937e208c8f028e46053ed61b947afd（16.000s / 480 帧 / 30fps / 800×1000）
- 已核只读勿覆盖：EXIT_G1.json = cc7ec20af0d001b8f249311b5587e25ec63b73624e51454174b8d5df5ba78399；EXIT_G2.json = 169591213c57f3169b11e9df77e3efd7a5ef3eeab4b265c0034cf3abf552c767；EXIT_G3.json = 1ec02b3b5a6f0b9afbd79dfc3839bc7423ba51878b609a51b1379bf001f344c0；G1 blend = c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3；G2 blend = cc1dc6758047debbaf0f1a4b5b0bf5784d3a7cadb140ea357e223518eb8e0991；G3 blend = f2b31dcec0883848ee4249d606869601a952d8ca76fddb0c64e51f1c23b02313
- 参考片（只对照，不进入拼接）：`W\ref\1614_3588154883786494088.mp4` = 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671
- 规则：`W\_rules\AGENTS.md` c6db5437b9d7e352ad645b02c955117a49f3becb401ac77393315c29797cb974（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 只拼接已核三段，禁止重渲、禁止为「接上」新造连接动线或补帧。9s、24s 是已批准切镜（L7→L10、L10→L11），不是连续步行。
- 不改、不覆盖 G1/G2/G3 的 blend / EXIT / STATUS / mp4 / 俯视 / 对照图；不打开、不回写母版。
- 不调用 Seedance；不上传、不发布、不对外发消息（C14）。
- 不启 Blender、不连 MCP（127.0.0.1:9876 留给 007 G1）；不杀任何进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。
- 007 灰模不在本会话范围内。

## 4. 硬门与验收（EXIT 机器门）
- 拼接顺序固定：G1 → G2 → G3。优先同参数 stream copy（三段均为 H.264、30fps、800×1000、无音轨）；仅在 copy 无法对齐时才重编码，且必须仍为 H.264 High、30fps、800×1000、无音轨、无淡入淡出。
- 产物规格：`out\K2_006A01_full_0-40.mp4`，40.000s、1200 帧、30fps、800×1000、H.264、无音轨。切镜时刻：9.000s（第 270 帧后，0-index 帧 0–269 为 G1，270–719 为 G2）、24.000s（帧 720–1199 为 G3）。
- 写出 `qa\ffprobe_full.json` 与 `qa\stitch_seams.json`（记录两处切镜的时间戳与帧号，并确认源片 SHA 拼接前后未变）。
- 本阶段不重跑穿插检查（三段已各自 hits=0）。
- 开工前、收尾后核母版 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`（须仍等于锁值）。
- STATUS 简体中文 UTF-8，写完回读，出现 `?` 乱码须重写。session 写本轮真实会话 id，不要写 unknown。
- EXIT：`W\EXIT_STITCH.json` = {result PASS|FAIL, session, stage:"STITCH", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，须含：全片 mp4、ffprobe、seams、三份源片（证明 SHA 未变）、base_sha_before/after、STATUS 各一项。用合法 JSON 一次写成（UTF-8 无 BOM）。runner 校验须在覆写 EXIT 前先备份；复核文件存在、SHA 一致、mtime 晚于本会话开始、母版前后 SHA=锁值、三份源片 SHA 未变、全片为 40.0s±0.08 / 1200 帧 / 30fps / 800×1000 / 无音轨；任一不符改写 FAIL。

## 5. 浩洋最新原话（仍生效）
- 2026-11-12 09:24（Grok 选择卡）：「006 拼成 0–40 秒全片，保留 9 秒和 24 秒两处切镜」；「006 先不开 Seedance，我再看看灰模」
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」
- 2026-11-11 15:45（K2 群）：「尝试用blender我们搭的场景母版和MCP复刻这两条素材」

## 6. 当前一步 / 下一步
- 当前：runner 阶段 STITCH（单会话）：建 W → 拷入三段源片并核 SHA → 按切镜拼接 → ffprobe / seams 自检 → 核母版与源片未变 → STATUS + EXIT。
- 下一步：素材制作收 EXIT → 回传 box `/workspace/tasks/K2_006A01/greybox_full/`（勿写入 greybox_g1/、greybox_g2/、greybox_g3/）→ 报 Jarvis。通过后交浩洋看全片。不开 Seedance，除非浩洋另说。

## 7. 已知软注
- G3 最小净空 0.024622 m（frame 1145）与俯视标注偏密是已记录软注，本阶段不返工。
- 接近 1.5 小时或约 150 次调用须在完整子交付处收尾，不续旧会话；未完成不得写 PASS，产物不齐禁 Fin-only。
