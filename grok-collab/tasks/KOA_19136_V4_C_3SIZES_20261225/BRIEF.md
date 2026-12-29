# 19136 军卡成片 V4 · C 版配音（《Shooting》）· 出三尺寸并归档 E 盘

任务编号（通知用）：UE_KOA_19136_TRUCK_V4_C_3SIZES_20261225
工作目录：`D:\orca\playable-studio\ue_koa_19136_truck_sizes_v4_C_20261225\`

## 1. 浩洋原话
浩洋 2026-12-25 19:1x（北京时间）听过 19136 V4 配音 B / C 两版后选定：
> 改用 C 版《Shooting》，直接出三尺寸并归档 E 盘

即：19136 V4 配音定用 **C 版（Cold Cinema《Shooting》）**，随即出 9:16、16:9、1:1 三尺寸，并把三支高清主片归档到公司 PC `E:\成片素材\19136U01\`。

## 2. 最终目标
把已定稿的 **V4 画面 + C 版音轨** 做成 **9:16 1080×1920、16:9 1920×1080、1:1 1080×1080** 三个尺寸。三个尺寸内容、动作、镜头节奏、帧数（1,140）和时长（38.000 秒）一致，都带同一条 C 版音轨（音效 + 《Shooting》BGM，无人声）。完成后归档 E 盘并更新索引。

## 3. 规范依据（必须遵守）
- 浩洋 2026-12-17 给 12 号定的三尺寸规范：16:9 和 1:1 **必须在 UE 工程独立副本里按新画幅原生渲染，禁止拿 9:16 裁切、拉伸、加黑边或铺模糊背景**。
- 19136 上一次三尺寸（V1 B 版）就是这样做的，本轮**完全沿用它的做法、取景思路和交付格式**：`D:\orca\playable-studio\ue_koa_19136_truck_v1_3sizes_20261225\`（先读 `BRIEF.md`、`结果.md`、`EXIT.txt`，复用 `work\ratios\` 里的脚本：boot.py、setup.py、scene.py、shoot.py、final.py、final_lens.py、framed.py、encode.py、preview.py、motion.py 等）。
  - V1 做法摘要：横版和方版在本轮独立工程副本内用 UE 5.8.4 渲染；按逐帧记录驱动场内原有骨骼动作、车轮、武器、门牌和粒子特效；同一帧由两个 SceneCapture2D 相机分别按目标分辨率采集，直接编码 H.264、BT.709。保留原材质、65° 俯角和 TAA 8 采样。V1 横版水平视角约 33.47°，方版约 19.69°。门牌数字沿用门体上的立体字；血条、结算牌按各自画幅调整大小和位置。试拍时材质未加载的帧要排除，正式片只取同一轮连续采集的帧。
  - V1 相机参数记录：`work\run_163743\final_camera.json`、`evidence\timing_geometry.json`。V1 的取景可作为起点，但 V4 画面与 V1 不同（38 秒、两只拳击骷髅、绿色军卡等），须按 V4 实际画面重新核对三路门牌、血条、车身、枪口、拳击骷髅、爆炸和结算都在画幅内。
- 同类成品 19431U01 三尺寸：`D:\orca\playable-studio\export_19431U01_v4_bgmB_ratios_20261223\`，可参考。
- 画面在 UE 内完成，不用基础几何体拼，不整批染色，出图后不用 Python 补画。

## 4. 输入（全部只读）
| 输入 | 路径 | SHA-256 |
| --- | --- | --- |
| C 版 9:16 高清主片，1080×1920，30 fps，1,140 帧，38.000 秒，H.264 BT.709，AAC 48 kHz 双声道，−14.03 LUFS，−2.38 dBTP | `D:\orca\playable-studio\ue_koa_19136_truck_audio_v4_20261225\review\KOA_19136U01_truck_audio_v4_C_9x16.mp4` | `001d26dc74baf3489b1f03f4a7107cb7fbd1b8296f527e9b8a5af7af98285ec8` |
| C 版母带 WAV（备用核对） | `D:\orca\playable-studio\ue_koa_19136_truck_audio_v4_20261225\stems\audio_track_C.wav` | `d89846ea5f55670554e9f4b1b9f7494ebb1cab2ece862ce19a0acdd21ac96c34` |
| V4 无声主片 | `D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225\review\KOA_19136U01_truck_final_v4_9x16.mp4` | `e45db27ed3c2e284e5ec634d2b534660293002e69bf7abcf6deaa9f7cbccee21` |
| V4 UE 工程（约 9.8 GB） | `D:\orca\playable-studio\ue_koa_19136_truck_final_v4_20261225\work\Stage\Stage.uproject` | — |
| V4 成片脚本与逐帧记录 | `...\ue_koa_19136_truck_final_v4_20261225\work\scripts_final_v4\`、`work\qc\final_v4\`、`REPORT_final_v4.md` | — |
| V4 帧级声音事件表 | `...\ue_koa_19136_truck_final_v4_20261225\work\qc\final_v4\audio_events_final_v4.csv` | `c2b90c92ba5d6135789b73ac815aae4ea1e10bdba1d8a3506fbfde703fd6cb98` |

开工时自行计算并记录 C 版主片、C 版母带、V4 无声主片的 SHA-256 并与上表核对，结束时复核一致。

V4 关键时间点（F000 起算，30 fps）：F005 首枪；F069 首过 ×99；F362（12.07 s）第一波冲锋；F675 / F720 第 5 批 ×20 增援出车 / 过门；F723（24.10 s）第二波合围；F886 / F893 中门受撞 / 砸地；F1009 末枪；F1014（33.80 s）炸车；F1028 车体退场；F1050–1139（35.00–37.97 s）结算。

## 5. 三个尺寸
- **9:16 1080×1920**：把 C 版 9:16 高清主片**逐字节复制**为 `deliverables\KOA_19136U01_truck_audio_v4_C_9x16_1080x1920.mp4`，复制前后 SHA-256 都必须是 `001d26dc…5ec8`。不重编码、不重混。
- **16:9 1920×1080** 与 **1:1 1080×1080**：把 V4 工程复制到本目录 `work\` 作为独立副本，在副本里用 UE 按新画幅原生渲染，各 1,140 帧、30 fps、38.000 秒，H.264、BT.709。禁止从竖版裁切、拉伸、加边、铺背景或出图后补画。
- **声音**：16:9 和 1:1 的音轨**直接从 C 版 9:16 高清主片复制 AAC 流**（`-c:a copy`，或等效的逐包复制），从第 0 帧对齐，不重新编码音频、不改电平、不重混、不换 BGM。交付前逐包核对三支高清主片的 AAC 音频数据完全一致。
- 审看片（沿用 V1 格式，可选但建议）：`..._9x16_review_720x1280.mp4`、`..._16x9_review_1280x720.mp4`、`..._1x1_review_720x720.mp4`，等比缩小，音轨复制自各自主片。

## 6. 交付命名（本目录 `deliverables\`，沿用 V1 三尺寸命名格式）
- `KOA_19136U01_truck_audio_v4_C_9x16_1080x1920.mp4`
- `KOA_19136U01_truck_audio_v4_C_16x9_1920x1080.mp4`
- `KOA_19136U01_truck_audio_v4_C_1x1_1080x1080.mp4`
- 根目录 `三尺寸关键帧.jpg`：三画幅同帧对照，至少含开场、0:06、过门、0:12 第一波冲锋、0:19、两波冲锋/合围、0:30 撞门前后、炸车、结算。
- 根目录 `结果.md`（白话中文）、`EXIT.txt`（见第 9 节）、`SHA256SUMS.txt`。

## 7. 核验
- ffprobe：三支尺寸分别为 1080×1920、1920×1080、1080×1080；30 fps；1,140 帧；38.000 秒；H.264 BT.709；AAC 48 kHz 双声道。
- 全片解码通过；三支 AAC 音频数据完全一致；音画起点为 0；响度约 −14.0 LUFS、真峰值低于 −1 dBTP。
- 横版、方版与竖版同帧同步（参照 V1 的 motion 比对方法）。
- 查看对照图，确认横版、方版没有裁切、黑边、模糊背景、拉伸，关键元素不被裁掉。
- 历史目录（V4 成片、audio v4、V1 三尺寸等）未被修改。

## 8. 归档 E 盘（核验全部通过后才做）
- 目标目录 `E:\成片素材\19136U01\` 现有 3 个 V1 B 版文件：`KOA_19136U01_truck_audio_v1_B_16x9_1920x1080.mp4`、`KOA_19136U01_truck_audio_v1_B_1x1_1080x1080.mp4`、`KOA_19136U01_truck_audio_v1_B_9x16_1080x1920.mp4`。**这三个文件必须原样保留，不删、不改、不覆盖、不移动。**
- 以**副本**方式把三支 V4 C 版高清主片复制进 `E:\成片素材\19136U01\`（原目录 deliverables 保留）。若目标已存在同名文件，不要覆盖，停下写明。
- 复制后在 E 盘重新计算三支的 SHA-256，须与 deliverables 中一致。把三支的哈希另存为 `E:\成片素材\19136U01\SHA256SUMS_v4_C.txt`（不要改动或覆盖目录里其他已有文件）。
- 更新 `E:\成片素材\INDEX.md`：在「19136U01 · 军卡 V1 B 版三尺寸」一节之后新增一节「19136U01 · 军卡 V4 C 版三尺寸（终版，带音效 + 《Shooting》BGM，无人声）」，表格列出三个尺寸的文件名、分辨率、时长、字节数、SHA-256，并写明原目录、归档时间和浩洋选定 C 版的原话。保持文件原有编码（UTF-8）和格式，不改动其他小节内容。修改前先把 INDEX.md 备份一份到本工作目录 `evidence\INDEX.md.before`。
- 若任何核验不通过，不归档，EXIT 写 FAIL 并说明原因。

## 9. EXIT.txt
根目录 `EXIT.txt` 单独一行 `result=PASS` 或 `result=FAIL` 或 `result=ASK`，并附三支主片路径与 SHA-256、E 盘归档路径与 SHA-256 核对结果、INDEX 是否已更新。外层 runner 读取 `EXIT.txt` 的 result 行。

## 10. UE 占用
- 开 UE 前检查 `UnrealEditor*` 进程与 `D:\K2_AssetLib\_queue\ue.lock`。被其他任务占用时不抢占、不结束别人的 UE、不删改别人的锁、不循环等待；**不因等 UE 改用裁切**，此时 EXIT 写明原因。
- 空闲时创建 ue.lock，内容写明任务 `19136-v4-C-3sizes`、PID、时间；用完只释放自己持有的锁。

## 11. 禁止
- 不修改 `ue_koa_19136_truck_final_v4_20261225`、`ue_koa_19136_truck_audio_v4_20261225`、`ue_koa_19136_truck_v1_3sizes_20261225` 及任何历史目录。
- 不删除已有文件；不写 NAS `Z:\`；不叫号；不推 GitHub；不发飞书；不上传、不外发。
- 不要对 `D:\` 做全盘递归搜索。
- D 盘剩余约 53 GB，工程副本约 10 GB，注意空间；中间帧序列用完可在本目录内清理，但交付物和证据保留。

## 完成记录
- 结束时间：2026-12-25 20:02:09（北京时间），EXIT 写入时间。
- 结果：PASS。
- 交付路径：公司 PC 本轮目录 D:\orca\playable-studio\ue_koa_19136_truck_sizes_v4_C_20261225\。三支高清主片在 deliverables\，并已副本归档到 E:\成片素材\19136U01\：KOA_19136U01_truck_audio_v4_C_9x16_1080x1920.mp4、KOA_19136U01_truck_audio_v4_C_16x9_1920x1080.mp4、KOA_19136U01_truck_audio_v4_C_1x1_1080x1080.mp4。对照图 三尺寸关键帧.jpg，报告 结果.md。索引 E:\成片素材\INDEX.md 已更新。V1 B 版三支未改动。
- 待浩洋看：V4 C 版《Shooting》三尺寸成片和三尺寸关键帧对照。横版、方版为 UE 原生重渲，报告称未见黑边、拉伸或模糊铺底。报告写明未做真人原速通看、完整试听或手机及 Mac 实机验收。视频和对照图稍后补发。
