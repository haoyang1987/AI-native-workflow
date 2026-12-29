# KOA_19136U01 军用卡车 · 成片 V4 配音效与 BGM（audio v4）

任务编号（通知用）：UE_KOA_19136_TRUCK_AUDIO_V4_20261225
工作目录：`D:\orca\playable-studio\ue_koa_19136_truck_audio_v4_20261225\`

## 1. 最终目标
浩洋 2026-12-25 18:24（北京时间）确认 **19136 V4 画面定稿**（原话：「这版定稿吧」）。按流程，成片之后、出三尺寸之前配音效与 BGM。

**本轮最终目标：** 在已定稿的 V4 无声主片上，按 V4 自带的帧级声音事件表配好**音效和 BGM**，交出 **B（主推）和 C（备选）两个 9:16 带声音版本**，让浩洋直接对比听审。画面一帧不改。声音要和画面逐帧对上；BGM 节奏要强、风格要贴合末日军卡突围的战斗画面。

## 2. 规则（必须遵守）
- 2026-12-23 浩洋定：音效放在成片之后、出三尺寸之前；**只配音效和 BGM，不加人声配音**（不要旁白、配音、TTS、带歌词或人声喊叫的音乐）。
- 本轮**只出 9:16 竖屏**：1080×1920 高清主片 + 轻量审看片。**不做三尺寸**，三尺寸等浩洋确认音效和 BGM 后再出。
- **高清主片的视频流必须从 V4 无声主片直接 copy（`-c:v copy`）**，不重新编码画面；时长 38.000 s、1,140 帧、30 fps、BT.709 与定稿 V4 完全一致。交付时用视频流 MD5（或逐包哈希）证明与 V4 主片一致。
- 轻量审看片为了压到 **15 MB 以下**可以重编码画面（540×960 或 720×1280），但内容、帧数（1,140）、时长必须一致。
- **不开 Unreal Engine**，不启动任何 Unreal 进程，不碰 `D:\K2_AssetLib\_queue\ue.lock`。
- V4 无声主片所在目录 `ue_koa_19136_truck_final_v4_20261225\`、audio v1 目录 `ue_koa_19136_truck_audio_v1_20261225\` 以及所有历史目录**只读**；所有产物只写在本目录内。不写 NAS `Z:\`；不上传、不外发。

## 3. 输入（全部只读）
| 输入 | 路径 | SHA-256 |
| --- | --- | --- |
| V4 无声主片 1080×1920，38.000 s，30 fps，1,140 帧，H.264 BT.709，无音轨 | `D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225\review\KOA_19136U01_truck_final_v4_9x16.mp4` | `e45db27ed3c2e284e5ec634d2b534660293002e69bf7abcf6deaa9f7cbccee21` |
| V4 帧级声音事件表，13,858 行数据 | `D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225\work\qc\final_v4\audio_events_final_v4.csv` | `c2b90c92ba5d6135789b73ac815aae4ea1e10bdba1d8a3506fbfde703fd6cb98` |
| V4 事件统计与特殊帧 | `...\ue_koa_19136_truck_final_v4_20261225\work\qc\final_v4\audio_check_final_v4.json` | — |
| V4 关键时间表（V3→V4 帧对照） | `...\ue_koa_19136_truck_final_v4_20261225\work\qc\final_v4\timing.csv` | — |
| V4 成片报告（含两只拳击骷髅全部攻击表） | `...\ue_koa_19136_truck_final_v4_20261225\REPORT_final_v4.md` | — |
| V4 拳击逐人测量 | `...\ue_koa_19136_truck_final_v4_20261225\work\qc\final_v4\boxing_measured.json` | — |
| audio v1 参考（做法、脚本、BGM 比较） | `D:\orca\playable-studio\ue_koa_19136_truck_audio_v1_20261225\`：`REPORT_audio_v1.md`、`work\`（`effects.py`、`mix.py`、`check_events.py`、`check_media.py`、`check_sync.py`、`check_voice.py`、`selection.py`、`BGM_compare.md`、`mix_B.json`、`sources.json`）、`src\`（已复制的音效与 BGM 候选，含 `Space.mp3`）、`stems\` | — |
| 浩洋已选定的 BGM B：Infraction《Space Wars》 | `D:\orca\playable-studio\ue_koa_19136_truck_audio_v1_20261225\src\Space.mp3`（原曲 `Z:\KOA\暂存\BGM\Gaming Music No Copyright\Cinematic Military Trailer by Infraction [No Copyright Music]  Space Wars.mp3`，SHA-256 `5c594ab0ac960bffda3fff4c3ebe4f120355657e2a77f6fb6bfb4500fbad5cea`） | — |

（上表 SHA-256 以实际文件为准：开工时自行计算并记录 V4 主片与事件表的 SHA-256，与上表核对，结束时复核一致。）

**直接使用 V4 自己的事件表** `audio_events_final_v4.csv`，不要拿 v1/v2/v3 的事件表代替（V4 把第 5 批 ×20 增援挪到了 F675 出车、F720 过门，并新增了拳击骷髅出拳与蓝兵击飞事件）。

事件表用法（沿用 v1 说明）：F000 起算，30 fps，48 kHz，每帧 1,600 个采样点，直接用 `sample_48k` 对齐。`pan` 按画面横坐标给出建议声像（左 −1、中央 0、右 +1）。同一击中会分成 `hit`、`contact_flash`、`knockback`、`peak`、`landing` 等多行，不要每行都叠一个独立声音。拳击骷髅用 `elite_attack` 定位起手，`elite_impact` 与 `blue_knockback` 同帧，`blue_apex`、`blue_land` 对应最高点和落地，按 `sid` 与 `hit_frame` 配对，避免把同一拳重复加重。

## 4. V4 关键时间点（来自 timing.csv 与 audio_check_final_v4.json）
| 帧 | 时间 | 画面 |
| --- | --- | --- |
| F000 | 0.00 s | 两只拳击骷髅前排出现 |
| F005 | 0.17 s | 事件表中第一枪（以事件表实际为准） |
| F024–933 | — | 障碍/箱体碎裂 14 次（wall_break） |
| F033 / F246 / F301 | 1.10 / 8.20 / 10.03 s | 左路清箱、右路破箱 |
| F069 | 2.30 s | 首过 ×99；F157（5.23 s）首过 ×20 |
| F069–720 | — | 过门倍增 11 次：F069、086、104、120、157、187、387、519、529、566、720 |
| F083 起 | 2.77 s | 拳击骷髅第一次命中蓝兵并击飞；全片 32 次蓝兵被击飞（左 17、右 15），另有 F886 打中门、F1008 / F1014 打军卡 |
| F362 | 12.07 s | 第一波冲锋 |
| F593 | 19.77 s | 齐射 |
| F675 / F720 | 22.50 / 24.00 s | 第 5 批 ×20 增援出车 / 过门（V4 修复点） |
| F723 | 24.10 s | 第二波合围 |
| F886 / F893 | 29.53 / 29.77 s | 中门受撞 / 中门砸地 |
| F934 | 31.13 s | 只剩最后一箱 |
| F1009 | 33.63 s | 事件表中最后一枪（以事件表实际为准） |
| F1014 | 33.80 s | 炸车及警报（F1017、F1020 次级爆点；F1014–1022 红屏） |
| F1028 | 34.27 s | 车体退场 |
| F1050–1139 | 35.00–37.97 s | 结算 DEFEAT / TRY AGAIN（90 帧） |

事件类型计数：fire 2,429、hit 2,429、wall_damage 580、wall_break 14、gate 11、elite_attack 35、elite_impact 35、blue_knockback 32、blue_apex 32、blue_land 32、spawn 45、deploy_land 83、melee 672、truck_move 9、truck_stop 6、wave 2、explosion 1、explosion_fx 2、alarm 1、result 1 等。

## 5. 音效：逐帧对齐（沿用 audio v1 做法）
- 按 `audio_events_final_v4.csv` 重新做音效分轨。可以复用 audio v1 的 `work\effects.py` 等脚本（复制到本目录再改），但事件必须来自 V4 表。
- 开火：每个有开火的帧都要有同帧枪声起音；同一帧多枪可合并成一次起音，但密度要听得出枪数多少。连续扫射段要有连续扫射感，不能隔帧漏枪。每个采样按自身起音点对齐到事件帧（先扣掉文件开头静音），偏差控制在 1 帧以内，目标 1 ms 级。第一枪之前、最后一枪之后不得有多余枪声。
- 命中：对怪命中按命中帧配；拆障按 `wall_damage` 掉血和 `wall_break` 碎裂配，14 次碎裂都要有声。
- 过门倍增 11 次逐次同帧（提示音/whoosh）；出兵、下车落地可配轻声；近战可少量点缀，不要盖住枪声。
- 军卡：`truck_move` / `truck_stop` 配引擎/行驶声，音量低于枪声。
- **拳击骷髅（V4 新增重点）**：32 次对蓝兵出拳，每次在 `elite_impact` 帧配清楚的重拳击打声，被击飞的蓝兵可在 `blue_land` 落地帧配轻落地声；F886 打门、F1008/F1014 打军卡配相应撞击声。`elite_attack` 起手可配轻挥拳风声，不要和命中声重复加重。
- 中门受撞 F886、砸地 F893 要有分量；炸车 F1014（含 F1017/F1020 次级爆点、警报）要有分量；结算 F1050 配结算音。
- 声像可用 `pan`，但不要做得太偏导致手机外放听不清。
- 音效来源优先用 audio v1 已复制的 `src\`，以及 19431 抽出的 `D:\orca\playable-studio\ue_final06_refugee_open_v4_audio_20261223\src_18228\`、`src_ue\`；也可只读使用 `Z:\KOA\KOA资源库\游戏音效\SFX\`。复制到本目录再用，原位置只读。

## 6. BGM：两版对比
- **版本 B（主推）**：沿用浩洋在 audio v1 听审后选定的 **Infraction《Space Wars》**。audio v1 的 B 取原曲 68.520–90.920 秒（22.4 秒）。本片 38.0 秒，需要把《Space Wars》干净地改编/续接/循环/编排到 38.0 秒的战斗弧线：开头 1 秒内进入重拍；两波冲锋 F362（12.07 s）、F723（24.10 s）附近最好落在强拍或推进段；F886 撞门、F1014 炸车处做重音；F1050 结算前后收束。续接或循环处不能有明显断裂、重复感或突兀跳切。不要换成别的曲子。
- **版本 C（备选）**：另选 **1 支**节奏强、有战斗感的高能 BGM，来自本地免版权曲库 `Z:\KOA\暂存\BGM\Gaming Music No Copyright\`（只读，复制到本目录 `src\` 再用）或 audio v1 `src\` 里已有候选，确认没有人声或歌词。`Z:\KOA\版权音乐\` 标有「版权已过期，勿用」，**不要用**。不要用 Python 合成鼓点当主 BGM。audio v1 的候选 A《Shooting》可作为候选之一，但以贴合 38 秒 V4 画面为准。
- B、C 共用同一条音效分轨，只换 BGM，方便公平比较。
- 混音：BGM 在枪声、命中、重拳、炸车时适当闪避，但不能被压到听不出节奏；枪声、重拳和炸车不能被 BGM 盖住。可参考 audio v1：BGM 分轨比音效分轨低约 2–6 LU，大音效处轻压 BGM 2–4 dB。
- 19431 的教训：浩洋反馈过「BGM 节奏不太强、风格和画面对不太上」，选曲和选段时注意。

## 7. 响度与峰值
- 两版整片目标 **−14.0 LUFS（±0.5 LU）**，True Peak **≤ −1.5 dBTP**。B、C 两版响度相差不超过 0.5 LU。
- AAC 编码后真峰值可能回升，封装后必须复测高清与审看片，超标就整体降一点再封装。优先线性增益加局部压峰，避免整体限制器把鼓点压扁。
- 音轨 AAC 48 kHz 双声道，高清约 192 kb/s。
- 音效、BGM 分轨和母带都存 WAV（48 kHz）。

## 8. 交付物（全部放在本目录 `D:\orca\playable-studio\ue_koa_19136_truck_audio_v4_20261225\`）
1. `review\KOA_19136U01_truck_audio_v4_B_9x16.mp4`、`review\KOA_19136U01_truck_audio_v4_C_9x16.mp4`：1080×1920 高清主片，视频流 copy 自 V4 无声主片，新音轨 AAC 48 kHz 约 192 kb/s。
2. `review\KOA_19136U01_truck_audio_v4_B_540x960.mp4`、`review\KOA_19136U01_truck_audio_v4_C_540x960.mp4`（或 720×1280）：轻量审看片，**各小于 15 MB**。
3. `stems\`：`sfx_stem.wav`，`bgm_stem_B.wav`、`bgm_stem_C.wav`，`audio_track_B.wav`、`audio_track_C.wav`。
4. `work\`：混音脚本、BGM 选段与改编记录（曲名、来源路径、选段、续接/循环方式、BPM 或鼓点密度、无人声判断）、逐帧对齐自检（每个开火帧是否有同帧枪声起音、过门/碎裂/重拳击飞/撞门/炸车/结算对齐）、响度与真峰值测量（含封装后）、视频流 MD5 对照、开工与结束输入哈希。
5. 可选 `review\BC.html`：B/C 对比听审页（参考 audio v1 的 `review\AB.html`）。
6. `REPORT_audio_v4.md`：白话中文。写清交付文件、B/C 两支 BGM 分别是什么、B 的改编方式、音效对齐结果（尤其拳击骷髅 32 次出拳与击飞）、响度峰值、已知不足、需要浩洋听审决定的事。
7. `review\SHA256SUMS.txt`。
8. `review\EXIT.txt`：**单独一行** `result=PASS` 或 `result=FAIL` 或 `result=ASK`，并附各交付文件路径与 SHA-256。外层 runner 读取的是 `review\EXIT.txt` 的 result 行。对齐未达标、响度或峰值超标、画面被改动时不得报 PASS。
9. 结束通知由外层 runner 在 Codex 退出后调用 `notify_exit.py`，Codex 不用自己发通知。

## 9. 禁止事项
- 不改、不删、不移动 V4 目录及任何历史目录的文件；不写 NAS `Z:\`；不上传、不外发。
- 不开 UE，不碰 `D:\K2_AssetLib\_queue\ue.lock`，不打断公司 PC 上其他正在运行的会话或进程。
- 不加人声，不出三尺寸。
- 不要对 `D:\` 做全盘递归搜索；需要的历史目录都在 `D:\orca\playable-studio\` 下。

## 完成记录
- 结束时间：2026-12-25 19:08:07（北京时间），EXIT 写入时间。
- 结果：PASS。
- 交付路径：公司 PC `D:\orca\playable-studio\ue_koa_19136_truck_audio_v4_20261225\`。报告 `REPORT_audio_v4.md`；听审页 `review\BC.html`；B/C 轻量审看片 `review\KOA_19136U01_truck_audio_v4_B_540x960.mp4`、`review\KOA_19136U01_truck_audio_v4_C_540x960.mp4`；高清主片 `review\KOA_19136U01_truck_audio_v4_B_9x16.mp4`、`review\KOA_19136U01_truck_audio_v4_C_9x16.mp4`。
- 待浩洋看：B/C 两版 9:16 听审。画面、音效和时长相同，只换配乐。报告建议先听 B（Infraction《Space Wars》），再对比 C（Cold Cinema《Shooting》），决定保留 B 还是改用 C。建议对比 12.07 秒第一波冲锋、24.10 秒合围，以及 26.8 秒起的连续击飞、撞门、炸车到结算。视频稍后补发。
