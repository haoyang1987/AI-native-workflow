# K2_007A01 · SEAM_R1 · hop 2

官方 STITCH EXIT 为 **PASS**，灰模 G5 三项通过。正式全片共 1525 帧，50.833333 秒。项目工作目录内交付，待收口岗拷贝至 `/workspace/tasks/K2_007A01/greybox_seam_r1/`，再交 Jarvis 抽查。

会话 `01a2264b-3225-7262-a15f-51d6b54a93f5`，公司 PC BJQJPC-0853。Blender 5.2.4 LTS 复用本任务后台宿主，PID 63020，runner PID 46108。开工 12 项 SHA 全部相符。S07 于 2026-11-29T16:14:08.017949+08:00 单独过门，随后正式拼接。

## 成片与冻结区段

| 成片 | 规格 | SHA256 |
| --- | --- | --- |
| `out/K2_007A01_v0_full_seam_r1.mp4` | 1525 帧 / 50.833333 秒 / 30 fps / 720×900 / H.264 / 无音轨 | `f9ceeb5f178069db3f1ceb0b4179d81d746b4b89ccc885c354e34cd5d1e8070a` |
| `out/K2_007A01_v0_S07_seam_r1.mp4` | 180 帧 / 6.000000 秒 / 30 fps / 720×900 / H.264 / 无音轨 | `45915ec71b3c0eeb3de58282cc3e0cef46de44848496e1c0d5d06ede11b06709` |

全片第 1–780 帧流拷自冻结前半，第 781–960 帧逐包取自已过门的新 S07，第 961–1525 帧流拷自锁定 RG6 的 6.000 秒起点。逐帧复算 1525 个压缩包和 1525 张解码画面，差异均为 0。两种解码器的 1525 帧 NV12 像素校验也全部一致。

## 接缝与运动

- 第 780 到 781 帧，两侧沿用前半的武器门模型、文字、位置和朝向。尸潮前沿的道路 X 坐标第 99 百分位由 5.442 米接到 5.448 米。首帧巨怪躯干、长肢和关节均在画幅之外。
- 开场按冻结前半的角色位置对齐，武器门逐步收下，近门个体留出通行余量，巨怪在原机位跟拍中入画。第 862 帧起沿用 RG6 原动作。第 960 帧与 RG6 同帧像素相同，至第 961 帧的画面变化与锁定原片一致。
- 180 帧实测穿插 **0 次**。最小余量 **0.051120 米**，第 781 帧，`horde.3136` 与 `SEAM_R1_左武器门`。活体越过主角线 0 次；最小活体中心线间距 0.666 米。
- 第 781–859 帧，同一批左右翼角色平均分别向路中收进 0.376 米和 0.389 米。1265 个移除个体均在受击后 5 帧消失。存活未受击个体中，每帧沿前压方向移动超过 5 毫米的平均占比为 98.59%，单帧后退超过 5 毫米的最高占比为 0.068%。
- S07 逐帧机位矩阵及镜头焦距相对锁定工程的最大差为 0。工作场景使用灰阶材质，材质审计中图像贴图节点数为 0。

## G5

全片在独立桌面用 ffplay 静音、1.0 倍速播放，288×360 窗口走完 1525 帧，掉帧计数为 0。已核小屏窗口留帧、全片关键帧联系表和两处接缝并排图。三个检查结果均为 PASS。播放在公司 PC 完成。

制作线硬门未通过数为 0，未结 ASK 为 0。盒上收件与 Jarvis 抽查由收口岗办理。

## 核验文件

路径相对于工作目录。每项 SHA256 都来自本轮新产物。

| 检查 | 路径 | SHA256 |
| --- | --- | --- |
| 正式全片 | `out/K2_007A01_v0_full_seam_r1.mp4` | `f9ceeb5f178069db3f1ceb0b4179d81d746b4b89ccc885c354e34cd5d1e8070a` |
| 已过门的新 S07 | `out/K2_007A01_v0_S07_seam_r1.mp4` | `45915ec71b3c0eeb3de58282cc3e0cef46de44848496e1c0d5d06ede11b06709` |
| 可编辑工作副本 | `work/K2_007A01_seam_r1.blend` | `112b9f0735b29bf3d5c79023d21b8d78364c81d4ca7e5355e34a5cba9fac1d22` |
| 开工全量输入 SHA | `qa/hop2/base_sha_before.json` | `97450e403817b2a78a87614784f5d5ff0c14a2fd8e12bf75da42c1c530f64bdf` |
| 出片后输入 SHA | `qa/hop2/base_sha_after.json` | `43b3cdeab636282c81c2d1eefed600f1acd3848c798843196353d998aa5357fc` |
| 执行机、会话与官方宿主 | `qa/hop2/production_host.json` | `dbff640fb7b5bbe2a0f83a9a008ccecbbadd79d38c38765e606b72beff0d15ba` |
| Blender 后台渲染日志 | `logs/hop2/blender_s07.log` | `50a391646786b1a4c90bd3ffee15901c55f2d5b4ca0e2f66abcf556dba93344f` |
| Blender 最终渲染范围 | `qa/hop2/render_final_result.json` | `1d17de1268cf08950a80cc297bcdc3493a2ee0965f0efa6c595ff41cfb1af12f` |
| 接缝段先行验收 | `qa/hop2/S07_GATE.json` | `1d6aacad5808363acb2023906af417cb0c135d90ca6d88211e05ca91ddef8d64` |
| S07 视频规格 | `qa/hop2/ffprobe_S07.json` | `3603533b83915510166e184e16b0fa5816a93c2a4995cdb059c3800b6dfa778c` |
| 全片视频规格 | `qa/hop2/ffprobe_full.json` | `b4103973531acd155c3691a35f5324b14e0e186367e66dde73137a5e38e8eb3f` |
| 闭合参考帧与编码交接 | `qa/hop2/S07_codec.json` | `7cc5bd114bd4416e0715596e6821ded3f7eeaaf7781429477c6a9d544d1b7f13` |
| 冻结片段流拷及逐帧解码汇总 | `qa/hop2/STITCH_provenance.json` | `0d0b9c052e3ce18dddacf433a5903948e4730496a684cdc01e3de1c09b85b39c` |
| 全片逐帧双 SHA 表 | `qa/hop2/full_frame_provenance.csv` | `30fc223888c83fa6282ecf4a2801fc96c283fd7b2e7a45c1c0ae0deb2e92d4b8` |
| 软件与 D3D11 硬解比对 | `qa/hop2/hardware_decode.json` | `622e285955e01c9dae29c69fe100d1845ceda005f1dc7a4d708bbc1a19c67e87` |
| S07 穿插、主角线、向心位移及相机锁 | `qa/hop2/S07_collision_summary.json` | `8b0fd2689d85233922b43fe477e1f38150f23be85365c879c3d56b152af2aa8b` |
| 180 帧碰撞与动线明细 | `qa/hop2/S07_collision_frames.csv` | `a9a7fe2016561e4eece9c37699ccacb157a06d1a0527de8924ac13dc10c20384` |
| 前排受击移除与后排前压 | `qa/hop2/S07_motion.json` | `5b83730a0514f41093cfbbb6a365470046e286271cfb6927586fbce1d966d5f6` |
| S07 俯视动线 | `qa/hop2/S07_topview.png` | `5c58a33e5b9cdf64f55b622e7e9c8f2b2783126727cd2315c9f45f36d1e54216` |
| 首帧武器门投影和巨怪边界 | `qa/hop2/opening_geometry.json` | `ac9efe4aae194e4532ceef05065185fe61c167c5c968c526b351f4156e0b869d` |
| 尸潮距离、灰阶材质与轨迹取样 | `qa/hop2/shot_evidence.json` | `4faaf9558af5b2d23614277f427c17344515ce70d0a7b8a3504c44a9be068c60` |
| 冻结机位与镜头参数 | `qa/hop2/camera_shots.csv` | `2a014c8935f8776600a25df1704fbe19045494e7d9caa22bf5d56f1aee44b0a2` |
| 第 781 帧修复对照 | `qa/hop2/S07_opening_reference.png` | `53602be98944f7ab29042b150f74842219adcf9261f7ec83cc44042391ac4381` |
| 26 秒接缝两侧 | `qa/hop2/S07_seam_26s.png` | `629a06b32cc4917e4f35edd6a3fcaabd402f99fe30552a0a874e84c3627a6767` |
| 32 秒接缝两侧 | `qa/hop2/S07_seam_32s.png` | `d9acc9cd49aac4cf1c79dad1b1b073bc785bdeaaab88d46c19a52e68124b1f42` |
| 正式全片两切点对照 | `qa/hop2/full_cut_comparison.png` | `8ab6a9a0fa656117127a830e84d5a469898e1aa4df0000428975aee257f36b0b` |
| 接缝相邻帧及 RG6 同帧差值 | `qa/hop2/S07_seam_image_metrics.json` | `049a6ad02bb941fca866afe764c1f2a18fe2ec3490c776cfc7e4b19fe3146436` |
| S07 静音播放记录 | `qa/hop2/ffplay_s07.json` | `eeb551ccb3cf97ed2e7131a89b8a9288fdb961b712b963d3d581308d1f443a12` |
| S07 实际小屏窗口 | `qa/hop2/ffplay_s07_private_window.png` | `38b27aca92d1b5b744a74a6985a93c02e08287115422735878c4cc44217dc633` |
| S07 联系表 | `qa/hop2/S07_contact.png` | `178c97179b4797eb48cf1497bbb1cd202c0a88ecd82f74c5fa25e81ed1e19a0e` |
| S07 观感复核 | `qa/hop2/S07_visual_review.json` | `bb9ea407c7f7661d275df9a6280e4d8586a709dddc48e3fc6e68ad24bdb596ec` |
| G5 三项 | `qa/greybox_review.json` | `ada7fd5e305c5f11e407ac38e038fa810aed2670a8fa10aab64b6d5f4ad86841` |
| 全片静音播放记录 | `qa/hop2/ffplay_full.json` | `d1b27fb8972baa7e63cb79e243b8a4b2971b88ecd878dcdff9b8ea6fe989b4bf` |
| 全片 ffplay 日志 | `logs/hop2/ffplay_full.log` | `2475dd0dfc1181705622041ec688c181ec23095e5e4aa2652b374fa74ff6cb6f` |
| 全片实际小屏窗口留帧 | `qa/hop2/ffplay_full_private_window.png` | `f1ee47659a2eda4725533d8eb256ab3149b04471e4aac4c2a52eeedaac89f56b` |
| G5 全片关键帧 | `qa/hop2/G5_full_contact.png` | `b60f105a545bd0105fbd5a984063836f26c4b6336de3460885a95cf90be9b726` |
| 全片 S07–S10 参考对照 | `qa/hop2/full_shot_reference.png` | `478bd342ca62d6d6122cdffbddad8ebc8527e3e0be36a623d88263bf0eeb9130` |
