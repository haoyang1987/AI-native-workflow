# STITCH 阶段状态

结论：STITCH 阶段通过（PASS）；指定官方校验器返回 VALIDATION PASS。

会话：01a1d0ab-be05-71d3-bc79-b0525fc38f0d
阶段：STITCH；hop=1。
更新时间：2026-11-13T00:57:06.121978+08:00。

## 事实

- 已按 RG1 → RG2 顺序使用 ffmpeg stream copy 拼接。成片为 out\K2_007A01_full_0-26.mp4。
- ffprobe 确认成片 26.000 秒、780 帧、30fps、720×900、H.264 High、无音轨。
- 逐帧解码 SHA256 比对全部一致：零起算帧 0–479 对应 RG1，480–779 对应 RG2。成片帧时间戳连续，无新增帧或丢帧。
- 16.000 秒为同一镜头的连续接缝；camera_cut_count=0。未加入淡入淡出或叠化。
- 已查看 qa\seam_contact.png，覆盖零起算帧 475–484（15.8333–16.1333 秒），未见黑帧或闪帧。标签为简体中文。
- 官方 G5 脚本已执行一次：可见 ffplay 窗口、静音、1.0 倍速、无跳播；首尾截图墙钟间隔 26.167018 秒，记录 780 帧，报告丢帧为 0。silent_playback.performed=true。首尾窗口截图已查看。
- 母版 assembled 与 modules 的前后 SHA 均等于锁值；W\ref 的两份源片副本及 RG1\out、RG2\out 的两份原片在拼接前、拼接后和收尾时 SHA 均等于锁值。详见 qa\base_sha_before.json、qa\base_sha_after.json、qa\stitch_seams.json。
- 成片 SHA256：2a1c82f0b319922c5ab62d8c0ac9abb04fae84901a1ab2cfb5561d486d05c169。
- 本阶段未启动 Blender、未打开或保存任何 .blend、未重渲、未重新执行碰撞检查；未修改 RUNNING.lock，未上传、发布或对外发送消息。

- 官方校验器于 2026-11-13T00:57:22+08:00 返回 VALIDATION PASS；已列出的证据 SHA、成片规格、G5、冻结文件和只读工程树检查全部通过。校验记录为 EXIT_STITCH.validation.json。

## 假设

- 无新增制作假设。两段源片的已核收状态、camera_cut_count=0 的镜头定义及原有碰撞结论均按本轮 BRIEF 冻结，本阶段只验证拼接与交付规格。

## 待验证

- 无。本阶段要求的拼接、规格、接缝、G5 与文件保全检查均已完成。
