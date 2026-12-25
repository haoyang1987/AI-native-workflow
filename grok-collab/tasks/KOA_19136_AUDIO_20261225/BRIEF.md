# KOA_19136U01 军用卡车 · 成片 v1 配音效与 BGM（audio v1）

## 1. 最终目标
19136 军用卡车这条线用 UE 和现有完整资产复刻 KOA_19136U01 原片的军卡玩法节奏，产出可投放的 UE 素材，按「示意图 → layout → 成片 → 配音效与 BGM → 三尺寸」走。

浩洋 2026-12-25 12:11（北京时间）确认 layout v11 出成片；成片 v1 于 12:59 交付。浩洋随后看过成片，回复：
> 走配音吧

**本轮最终目标：** 在画面已定版的成片 v1 上，按帧级声音事件表重新配好**音效和 BGM**，交出 9:16 竖屏、带新音轨的成片，让浩洋直接听审。画面一帧不改。声音要和画面逐帧对上，BGM 节奏要强、风格要贴合末日军卡突围的战斗画面。

## 2. 规则（必须遵守）
- 2026-12-23 浩洋定：音效放在成片之后、出三尺寸之前；**只配音效和 BGM，不加人声配音**（不要旁白、配音、TTS、带歌词或人声喊叫的音乐）。
- 本轮**只出 9:16 竖屏**：1080×1920 高清主片 + 小于 20 MB 的 540×960 审看片。**不做三尺寸**，三尺寸等浩洋听审确认后再出。
- 视频流尽量直接 copy 复用 `final_v1` 主片画面（`-c:v copy`），不重新编码画面；交付时用视频流 MD5 证明与 `final_v1` 一致。540×960 审看片如需压到 20 MB 以下可以重编码画面，但内容、帧数必须一致。
- 不修改 `final_v1` 原目录，不重开 UE，不开任何 Unreal 进程。

## 3. 输入（全部只读）
成片目录：`D:\orca\playable-studio\ue_koa_19136_truck_final_v1_20261225\`

| 输入 | 路径（相对成片目录） | SHA-256 |
| --- | --- | --- |
| 高清主片 1080×1920，22.40 s，30 fps，672 帧，BT.709，AAC 48 kHz 双声道 | `review\KOA_19136U01_truck_final_v1_9x16.mp4` | `24ccecf8310275e97097450eceed074a3eefc45854cd2dbd1f052040ed435beb` |
| 审看片 540×960 | `review\KOA_19136U01_truck_final_v1_540x960.mp4` | `d23428035675f45e3a6e8676f3a2f31d1bdf7541708f776606e61eb766ffe912` |
| 帧级声音事件表，12,793 行数据 | `work\qc\final_v1\audio_events_final_v1.csv`（注意：不在 `review\` 下） | `a5f822f3bfa244897a6f39bc5cb758ec21b1236b95a5dc3306a01b5b571aa64d` |
| 事件表用法说明 | `work\qc\final_v1\audio_notes_final_v1.md` | — |
| 旧音轨与画面差异 | `work\qc\final_v1\audio_timing_by_frame.csv`、`audio_timing_windows.csv`、`audio_check_final_v1.json` | — |
| 成片报告 | `REPORT_final_v1.md` | — |
| 旧混音日志与旧音轨 | `work\audio\mix.json`、`work\audio\final_v4.m4a`、`work\audio\layout.wav` | — |
| v11 逐枪记录 | `work\qc\v11\check\shots_v11.csv` | — |

事件表用法：F000 起算，30 fps，48 kHz，每帧 1,600 个采样点，直接用 `sample_48k` 对齐。`pan` 按画面横坐标给出建议声像（左 −1、中央 0、右 +1）。同一击中会分成 `hit`、`contact_flash`、`knockback` 等多行，不要每行都叠一个独立声音。

开工时记录上表三个 SHA-256，结束时复核一致。

## 4. 关键时间点（已核对事件表）
| 帧 | 时间 | 画面 |
| --- | --- | --- |
| F000–009 | 0.00–0.33 s | 静止，没有开火。第一枪在 **F010**。旧音轨在这 10 帧里有 7 帧枪声起音，必须去掉 |
| F004–611 | — | 军卡出兵 47 批 87 人 |
| F026–546 | — | 障碍碎裂 15 次（旧轨只有整排清空的 5 次有声） |
| F074–418 | — | 过门倍增 11 次（本片的“升级/道具”节点）；旧轨 F082、F091、F099 没对齐，另有 11 帧多余过门声 |
| F300 | 10.00 s | 第一波红群冲锋；F300–344 共 144 枪，45 帧有开火，旧轨 14 帧缺同帧枪声 |
| F480–539 | 16.00–18.00 s | 共 186 枪，60 帧有开火，旧轨 23 帧缺同帧枪声；F510–539 旧枪声只在偶数帧起音 |
| F495 | 16.50 s | 第二波红群冲锋；F495–539 共 139 枪，旧轨 21 帧缺同帧枪声 |
| F638 | 21.27 s | 炸车（旧轨已同帧，可保留定位）；F640、F641 次级爆点，F640 车体消失 |
| F642 | 21.40 s | 最后一枪；命中持续到 F646 |
| F648 | 21.60 s | 开始结算 YOU LOSE（旧轨已同帧） |
| F671 | 22.37 s | 结束，全片 22.40 s |

全片 2,120 枪（对怪 1,849、拆障 271），513 帧有开火；旧轨只有 469 帧枪声起音，110 帧画面开火却没有同帧枪声，66 帧旧轨有枪声但画面没开火。命中 2,120 次，109 帧缺当帧命中起音。

## 5. 痛点一：音效逐帧对齐
- 按 `audio_events_final_v1.csv` 重新做音效分轨，**不要沿用旧音轨**。
- 开火：每个有开火的帧都要有同帧枪声起音；同一帧多枪可合并成一次起音，但密度要听得出枪数多少（枪多的帧更厚）。连续扫射段要有连续扫射感，不能隔帧漏枪。每个采样按自身起音点对齐到事件帧（先扣掉文件开头静音），偏差控制在 1 帧（约 33 ms）以内，目标 1 ms 级。
- F000–009 不得有任何枪声或命中声；F642 之后不得再有新枪声。
- 命中：对怪命中按命中帧配；拆障按 `wall_damage` 掉血和 `wall_break` 碎裂配，15 次碎裂都要有声。
- 过门倍增 11 次逐次同帧；出兵、下车落地可配轻声；近战带走蓝兵可少量点缀，不要盖住枪声。
- 炸车 F638（含 F640/F641 次级爆点）要有分量；结算 F648 配结算音。
- 声像可用 `pan`，但不要做得太偏导致手机外放听不清。
- 音效来源优先用 19431 已抽出的本地素材：`D:\orca\playable-studio\ue_final06_refugee_open_v4_audio_20261223\src_18228\`（M16 连续射击、爆炸、坦克开炮、击打、建筑升级、解锁收集等）和 `src_ue\`（UE 模板枪声、KOA Collapse/Explosion、K2 升级音等）；也可只读使用 KOA 游戏音效库 `Z:\KOA\KOA资源库\游戏音效\SFX\`。复制到本目录再用，原位置只读。

## 6. 痛点二：BGM 节奏更强、风格贴画面
19431 的教训：第一版 BGM 是 Python 合成的 140 BPM 鼓点，浩洋反馈「音效没什么问题，但 BGM 节奏不太强、风格和画面对不太上」；之后换成 `Z:\KOA\暂存\BGM\Gaming Music No Copyright\Cyberpunk Aggressive Industrial by Infraction [No Copyright Music]  Overnight.mp3`（候选 B）。本轮不要再用合成鼓点当主 BGM，也不要默认沿用 Overnight。

- 曲库：`Z:\KOA\暂存\BGM\Gaming Music No Copyright\`，367 首，文件名多带 No Copyright / Copyright Free，目录旁没有单独授权文件；只读，复制到本目录 `src\` 再用。`Z:\KOA\版权音乐\` 有「版权已过期，勿用」标记，**不要用**。
- 19431 当时的鼓点密度分析（低频击打次数/秒，仅供起点，需重新听感和频谱判断）：
  - Cinematic Dark Energising Military Sci-Fi Film Rock by Cold Cinema [No Copyright.mp3 — 9.23
  - Cinematic Military Trailer by Infraction [No Copyright Music]  Space Wars.mp3 — 8.89
  - Cinematic Metal DOOM by Cold Cinema [No Copyright Music]  Shooting.mp3 — 8.75
  - Epic Sci-Fi Military by Infraction [No Copyright Music]  War.m4a — 8.11
  - Epic Action Military by Infraction [No Copyright Music]  Battlefield.m4a — 7.49
  - Trailer Cinematic Battle by Infraction [No Copyright Music]  Attack.m4a — 8.60
  - 对比：Overnight 5.54，Machine Gun 5.25
- 从中（或曲库其他曲子）选出 **2 支**节奏更强、有末日守城 / 军卡突围压迫感和爽感的候选，确认没有人声或歌词。选段要让鼓点从开头就在，或在前 1 秒内进入；两波冲锋（F300、F495）处最好落在 BGM 的强拍或推进段；F638 炸车和 F648 结算处做收束或重音。
- **交付 A/B 两个审看混音版**：同一条音效分轨，分别配候选 A、候选 B 两支 BGM，供浩洋直接二选一。报告里写明推荐哪一版及理由。
- 混音：BGM 在枪声、命中、炸车时适当闪避，但不能被压到听不出节奏；枪声和炸车不能被 BGM 盖住。可参考 19431 的做法：BGM 分轨比音效分轨低约 2–6 LU，大音效处轻压 BGM 2–4 dB。

## 7. 响度与峰值
- 整片目标约 **−14 LUFS**（允许 ±1 LU），True Peak ≤ **−1 dBTP**。A/B 两版响度尽量一致（相差不超过 0.5 LU），方便公平比较。
- 旧音轨实测 −17.1 LUFS、真峰值 −3.8 dBFS，本轮会更响一些。
- 注意 AAC 编码后真峰值会回升（19431 曾回升到 −1.2 dBTP），封装后要复测，超标就整体降一点再封装。优先用线性增益加局部压峰，避免整体限制器把鼓点压扁。
- 音效、BGM 分轨和母带都存 WAV（48 kHz）。

## 8. 可复用的 19431 管线（只读参考）
- `D:\orca\playable-studio\ue_final06_refugee_open_v4_audio_20261223\`：`scripts\mix_audio.py`（按事件帧贴音效、起音对齐、声像、分轨输出）、`audio_manifest.md`（来源、对齐、响度、关键节点能量写法）、`逐发对照.csv`。
- `D:\orca\playable-studio\ue_final06_refugee_open_v4_audio_bgmB_20261223\`：`mix_bgmB.py`、`README_bgmB.md`（换 BGM、选段、闪避、局部压峰、视频流 copy 校验）。
- `D:\orca\playable-studio\export_19431U01_v4_bgmB_ratios_20261223\`：三尺寸导出，本轮不做，只作以后参考。
- 19431 的做法：画面直接复制，主版 AAC 192k，小版 AAC 128k；交付 sfx_stem、bgm_stem、premix、audio_track 四个 WAV。

## 9. 交付物（全部放在本目录 `D:\orca\playable-studio\ue_koa_19136_truck_audio_v1_20261225\`）
1. `review\KOA_19136U01_truck_audio_v1_A_9x16.mp4`、`review\KOA_19136U01_truck_audio_v1_B_9x16.mp4`：1080×1920 高清主片，视频流 copy 自 final_v1 主片，新音轨 AAC 48 kHz。
2. `review\KOA_19136U01_truck_audio_v1_A_540x960.mp4`、`review\KOA_19136U01_truck_audio_v1_B_540x960.mp4`：540×960 审看片，各小于 20 MB。
3. `stems\`：`sfx_stem.wav`，`bgm_stem_A.wav`、`bgm_stem_B.wav`，`audio_track_A.wav`、`audio_track_B.wav`。
4. `work\`：混音脚本、BGM 候选比较记录（曲名、来源路径、选段、BPM 或鼓点密度、无人声判断）、逐帧对齐自检（每个开火帧是否有同帧枪声起音、F000–009 是否无枪声、过门/碎裂/炸车/结算对齐）、响度与真峰值测量（含封装后）、视频流 MD5 对照。
5. `REPORT_audio_v1.md`：白话中文。写清交付文件、A/B 两支 BGM 分别是什么、推荐哪版和理由、音效对齐结果（对比旧轨的问题是否消除）、响度峰值、已知不足、需要浩洋听审决定的事。
6. `review\SHA256SUMS.txt`。
7. `review\EXIT.txt`：首行单独一行 `result=PASS` 或 `result=FAIL`（或 PARTIAL / ASK），并附各交付文件路径与 SHA-256。外层 runner 读取的是 `review\EXIT.txt`。对齐未达标、响度或峰值超标、画面被改动时不得报 PASS。
8. 结束通知由外层 runner 在 Codex 退出后调用 `notify_exit.py`，Codex 不用自己发通知。

## 10. 禁止事项
- 不改、不删、不移动 `final_v1` 目录及更早版本目录的文件；不写 NAS `Z:\`；不上传、不外发。
- 不重开 UE，不打断公司 PC 上其他正在运行的会话或进程（包括素材规律库阶段 0）。
- 不加人声，不出三尺寸。
