# BRIEF · K2_006A01 拼片 STITCH（0–40s 全片，保留 9s / 24s 切镜；源片改用已核物理修订版）
- 日期：2026-11-13（北京时间）；hop=1；派活：Jarvis → 素材制作（Grok）；执行：公司 PC BJQJPC-0853 Codex
- 档位：gpt-6.1-sol，reasoning effort=max，speed=default（priority 禁开）——按清单拼接+规格自检（AGENTS §6.1 第 3 条）
- 截止：2026-11-14 00:15 Asia/Shanghai（自 HEADER_OK 起若更早到达也按约 1.5 小时收尾，到期不续）
- 工程目录 W=`C:\Users\Administrator\k2_replica\K2_006A01_stitch_phys`（新目录；不要复用可能残留旧灰模片的 `K2_006A01_stitch`）
- 流程 skill：`codex-dispatch`；本阶段是 ffmpeg 拼接与规格门，不启 Blender、不抢 MCP、不调用 Seedance。
- **启动条件：无本任务 RUNNING.lock。本阶段不使用 MCP / Blender；007 L4、KOA r3、SCN01 MCP r2 不在范围内，不得自开。不杀外来进程。**
- 旧 BRIEF 已备份为 `BRIEF_STITCH_v0_pre_phys.md.bak`（2026-11-12，源片是物理修订前的灰模，作废，不得使用其中 SHA）。

## 1. 目标一句话
浩洋 2026-11-12 09:24 定、并在 G1–G3 物理修订全门过后再执行：把已核收的 G1_PHYS / G2_PHYS / G3_PHYS 三段拼成 0–40s 全片，保留 9s、24s 两处已批准切镜。只拼接、不重渲、不改母版、不开 Seedance。

## 2. 版本与输入锁（SHA256 全长）
- 母版 M=`C:\Users\Administrator\k2_scn01\v3e_r9_build`（本阶段只核、不打开、不写）：assembled = 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules = 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
- 已核只读源片（禁止改各段工程树与成片；拷入 `W\ref\` 后先核 SHA 再拼）：
  - G1_PHYS `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_phys\out\K2_006A01_g1_phys_L7.mp4` = 80e3d7eefd240f2b9fa8b24a11d86195be183ce3fe0f1e820a5a8bf39a0b8823（9.000s / 270 帧 / 30fps / 800×1000 / H.264 High / 无音轨）
  - G2_PHYS `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2_phys\out\K2_006A01_g2_phys_L10.mp4` = 0c5b845c4734b3124ff7f6a1093a751d18b191153ad7127feb23922ebd682237（15.000s / 450 帧 / 30fps / 800×1000 / H.264 High / 无音轨）
  - G3_PHYS `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\K2_006A01_g3_phys_L11.mp4` = 043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a（16.000s / 480 帧 / 30fps / 800×1000 / H.264 High / 无音轨）
- 已核只读勿覆盖：
  - EXIT_G1_PHYS.json = db41eebb640054f05cb5fbf47adba8cb6e2fa798f39a41a3cd74fe0588f86f3c（PASS）；EXIT_G1_PHYS_G5.json = 58dc182cd86394d752f59f0e845a9a3d3cd40214b5067afde26e5c019688656c（PASS）
  - EXIT_G2_PHYS.json = dce5f537df70ad07aa657b315cb242d0b4731b76f81a36308fcecf0dc16e3d88（PASS）
  - EXIT_G3_PHYS.json = b7ccb1af4b3d85d4ac97cb283abf301263a342ec4ec00f05fe0c989a876e0fe4（原官方 FAIL，保留不改）；EXIT_G3_PHYS_G5.json = a9462731a52a3e9335d0c80dd1b358b1f15a250bb699459198a6072a29342d9f（PASS，validation debe6533baf01b05619679feb2be105a28d48ab7336c04ccf09eff3b8fe3b2ba）
  - G1 blend = 3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23；G2 blend = b0f288932903bc92e86982678b711ffafc108e2e4eb6f98e6b447f6c6fc66ece；G3 blend = 6287ef7918a1236900429972d95a8a5d3269974f8ee53ac253ad84512b92cb3c
- 参考片（只对照，不进入拼接）：原片 sha256 = 42b4b556de141650619f554216766f2009a2b0a81eb9759b12ba24e71797f671
- 规则：`W\_rules\AGENTS.md` 0b557dc3de500a39318b863997141d89a509b2423734806f58363bfa5723acfc（只读 §6）；`W\_rules\K2.md` 6e0eb753a21f6647ee2fbc77847f207b21dfcc562028434f976cd2dfc40c6505

## 3. 冻结项与禁改项
- 只拼接上面三份已核物理修订片，禁止重渲、禁止为「接上」新造连接动线或补帧。9s、24s 是已批准切镜（L7→L10、L10→L11），不是连续步行。
- 不改、不覆盖 G1/G2/G3（含 g3_phys_g5 拷贝）的 blend / EXIT / STATUS / mp4 / 俯视 / 对照图；不打开、不回写母版。
- 不调用 Seedance；不上传、不发布、不对外发消息（C14）。
- 不启 Blender、不连 MCP（127.0.0.1:9876）；不杀任何进程；会话内不 sleep/轮询；不改 `~/.codex/config.toml`。
- 007 L4、KOA r3 布局、SCN01 MCP r2 不在本会话范围内，不得自开。

## 4. 硬门与验收（EXIT 机器门）
- 拼接顺序固定：G1_PHYS → G2_PHYS → G3_PHYS。优先同参数 stream copy（三段均为 H.264 High、30fps、800×1000、无音轨）；仅在 copy 无法对齐时才重编码，且必须仍为 H.264 High、30fps、800×1000、无音轨、无淡入淡出。
- 产物规格：`out\K2_006A01_full_0-40.mp4`，40.000s、1200 帧、30fps、800×1000、H.264 High、无音轨。切镜时刻：9.000s（第 270 帧后，0-index 帧 0–269 为 G1，270–719 为 G2）、24.000s（帧 720–1199 为 G3）。
- 写出 `qa\ffprobe_full.json` 与 `qa\stitch_seams.json`（记录两处切镜的时间戳与帧号，并确认三份源片 SHA 拼接前后未变）。
- 本阶段不重跑穿插检查（三段已各自 hits=0），不重跑各段 G5。
- 开工前、收尾后核母版 SHA，写 `qa\base_sha_before.json` / `qa\base_sha_after.json`（须仍等于锁值）。
- STATUS 简体中文 UTF-8，写完回读，出现 `?` 乱码须重写。session 写本轮真实会话 id，不要写 unknown。
- EXIT：`W\EXIT_STITCH.json` = {result PASS|FAIL, session, stage:"STITCH", base_sha_before, base_sha_after, evidence:[{check,path,sha256}]}，须含：全片 mp4、ffprobe、seams、三份源片（证明 SHA 未变）、base_sha_before/after、STATUS 各一项。用合法 JSON 一次写成（UTF-8 无 BOM）。runner 校验须在覆写 EXIT 前先备份；复核文件存在、SHA 一致、mtime 晚于本会话开始、母版前后 SHA=锁值、三份源片 SHA 未变、全片为 40.0s±0.08 / 1200 帧 / 30fps / 800×1000 / 无音轨；任一不符改写 FAIL。
- 截止后由素材制作把证据拷回 box `/workspace/tasks/K2_006A01/greybox_full/`（勿写入 greybox_g1_phys/、greybox_g2_phys/、greybox_g3_phys/ 及其 _g5 目录），再报 Jarvis。Jarvis 独立核收前不得宣称完成。

## 5. 浩洋最新原话（仍生效）
- 2026-11-12 09:24（Grok 选择卡）：「006 拼成 0–40 秒全片，保留 9 秒和 24 秒两处切镜」；「006 先不开 Seedance，我再看看灰模」
- 2026-11-13 16:41（Grok 选择卡）：「006 的 9–40 秒按同口径开改」（物理修订已过门，本阶段只拼接）
- 2026-11-11 23:49（私聊）：「那两个片子的布局我没什么太大问题，先继续推进吧，我先睡觉了」

## 6. 当前一步 / 下一步
- 当前：runner 阶段 STITCH（单会话）：建 W → 拷入三段物理修订源片并核 SHA → 按切镜拼接 → ffprobe / seams 自检 → 核母版与源片未变 → STATUS + EXIT。
- 下一步：素材制作收 EXIT 并拷回 box → 报 Jarvis。Jarvis 核过后再交浩洋看全片。不开 Seedance，不自开 007 L4 / KOA r3 / SCN01 MCP r2。中间过程不向浩洋或 K2 群发。

## 7. 已知软注
- 各段已记录的软注本阶段不返工。
- 接近 1.5 小时或约 150 次调用须在完整子交付处收尾，不续旧会话；未完成不得写 PASS，产物不齐禁 Fin-only。
