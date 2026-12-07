# BRIEF_COLOR_R1 · K2_007A01 按现版全片开上色

授权：2026-11-30 10:35 Asia/Shanghai 浩洋回答选择卡 t1599s7391「修好的 007 全片看完后，下一步怎么做？」原话「可以开上色」。

## 目标

对已通过的 SEAM_R1 灰模全片做 Seedance 正式资产替换（上色），不改已通过的布局、运动、镜头、时序和玩法因果。本轮只出一版可看的上色全片，交给 Jarvis 抽查后发给浩洋。不要在 Blender 里换正式皮。

## 冻结底片（只读，不得改写）

- 盒上原件：`/workspace/tasks/K2_007A01/greybox_seam_r1/out/K2_007A01_v0_full_seam_r1.mp4`
- 本轮只读副本：`/workspace/tasks/K2_007A01/color_r1/plate/K2_007A01_v0_full_seam_r1.mp4`
- SHA256 `f9ceeb5f178069db3f1ceb0b4179d81d746b4b89ccc885c354e34cd5d1e8070a`（32423725 字节；1525 帧 / 50.833333 秒 / 30 fps / 720×900 / H.264 / 无音轨）
- 结构：0–779 帧为已通过的 0–26s；780–959 帧为新 S07；960 帧起为已通过的 RG6 后半段
- Mac 工作副本（拷过去后须复核同一 SHA）：`/Users/zhaohaoyang/Documents/Codex/2026-11-30/K2_007A01_color_r1/plate/K2_007A01_v0_full_seam_r1.mp4`

## 机台与工具

- 在 Mac（HaoyangMacBook Pro，machineId `1c4e281f-300d-4b31-ae1e-6f044a08cd59`）用已登录的 Ignis CLI（`omni-video-swap` / Seedance）做替换。
- 不要用公司 PC BJQJPC-0853（006 正在这台做桌面核验，007 上色不抢这台）。
- 不要用家里电脑。不要 resume `01a2264b`、`01a22570`、`01a2255e` 及 007 其他禁 resume 会话。不要重开 Blender 改灰模或在 Blender 里换皮。
- 若要用 Codex，只排进 Mac 上已有、浩洋能在对话列表里看到的会话；不要用他看不见的后台会话当主入口，不要排到公司 PC。

## 做法

灰模全片已由浩洋看过并批准开上色，不必再走 P0–P5，也不必重出灰模 G5。按视频生产线 `playable_ad_video_understanding_blender_seedance_workflow_v1.md` 的 P6「资产替换」优先，需要时再按 P7 叠 UI/CTA。技术方案尽量简单，不要设过多审核门。

1. 工作目录新建：Mac `/Users/zhaohaoyang/Documents/Codex/2026-11-30/K2_007A01_color_r1/`，盒上对应 `/workspace/tasks/K2_007A01/color_r1/`。不要覆盖 `greybox_seam_r1` 原件。
2. 分段：优先按 26 秒接缝分成两段（0–26s 与 26s 至片尾），两段都短于 30 秒。若当前工具单次上限仍是 15 秒，再在镜头切点内拆，且不要把 26 秒接缝切在段中间。拼回后 26 秒与 32 秒接缝须连续。
3. 提示只跟相机与运动；勿抄灰模姿势、灰材质或占位比例。保持场景布局、对象数量与身份、运动路径与方向、事件时间、镜头轴线、画幅完全一致。不要新增或删除物体，不改变路线、胜负或交互状态。文字、数字、UI、CTA 不让生成模型重绘，有需要则放到合成层后叠。
4. 正式资产参考 K2 美术（角色与建筑）。建筑比例须与原 K2 美术一致，对照 `汇总渲染.blend` / `新设计主城效果.blend` 的既有资产（公司 PC 源在 `C:\Users\Administrator\playable_k2\k2_assets_raw\`，只读取参考图或渲染，不要为取图去抢前台或解锁，也不要把这些资产塞进 Blender 场景）。禁止用 K1 独立投放素材当地形。
5. 基线规范：`/workspace/reports/seedance_greyscale_topview_流程_素材制作.md`。
6. 输出：上色全片 `K2_007A01_v0_color_r1.mp4`（9:16；尽量保持 30 fps、720×900 或同比例更高清晰度，须注明规格），独立 SHA，不要覆盖底片。附简短 STATUS：分段切点、所用模型与工具版本、各段是否成功、建筑比例自检、失败样本路径。把官方 EXIT 或等价机器证据一并交回。
7. 一次交回 Jarvis。不要自己发给浩洋，不要发过程消息，不要自建例程。HEADER_OK 或同等开工证明交回后，由 Jarvis 建唯一的 90 分钟截止一次性例程。FAIL/ASK 不要自行再开下一轮。

不改已通过的灰模运动与布局。本卡不派 006 的活。
