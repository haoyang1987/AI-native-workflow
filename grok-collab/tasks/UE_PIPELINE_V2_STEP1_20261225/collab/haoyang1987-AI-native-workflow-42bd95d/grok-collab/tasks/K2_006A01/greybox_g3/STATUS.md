结论：G3 灰模交付通过官方 validator，碰撞门已通过。

会话：01a1cc25-2857-7c82-a52f-060e7914f41d
阶段：G3；范围：L11，24–40 秒，S07–S09；停止点：G5；Seedance：未调用。

规格：16.0 秒；480 帧；30 fps；800×1000；H.264；无音频；内容只包含 24–40 秒 L11 段，不拼接 G1/G2。

碰撞：逐帧检查 480 帧；BVH 实体 175 个；capsule 半径 0.14 m；hits=0；最小净空 0.024622 m；逐帧 CSV 已写出。

镜头参数：S07 起点 frame 721，camera=(10.0,22.5,24.0)，ORTHO scale=15.0；S08 起点 frame 841，camera=(8.0,24.5,24.0)，scale=14.0；S09 起点 frame 991，camera=(6.0,23.5,26.0)，scale=16.0。24 秒为 L10→L11 切镜，未改动 24 秒前动画。

资产命中与缺口：命中 G2 双头链球占位 K2G2_DoubleHeadFlail_Placeholder；命中 R9_VEHICLE_INST_04，pickup_xy=[-2.0,13.0]；英雄、骷髅、幸存者复用工作副本资产。救援标记使用无贴图灰模占位；完整碎片/爆炸特效未制作；皮卡是否移动到北侧道路仍待验证。

事实：只隐藏 shotlist 列出的 WALL_STR_2M_INST_0xx 与 DOOR_SINGLE_INST_002；同镜/相邻镜重复对象在较早时刻隐藏并保持隐藏；所有材质图像纹理节点数为 0；母版与 G1/G2 只读锁在前后均未变化。
假设：警局楼板与局部房间布局沿批准 layout_r1；S09 继续使用西侧提取点。
待验证：最终皮卡朝向/北侧道路位置；Seedance 替换后的完整碎片与爆炸表现；正式成片级风格和镜头微调。

失败计数：0（MCP 期间有早期可恢复脚本错误，均未写入工作副本并已由后续成功调用覆盖；最终门禁数据为 hits=0、480 帧、16.0 秒）。

输出与 SHA256：
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\out\K2_006A01_g3_L11.mp4
  SHA256: fbf5f9fdfa4264e39f94048e7efb1d2246937e208c8f028e46053ed61b947afd
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\qa\K2_006A01_g3_collision_summary.json
  SHA256: 11db50bb4576fb8178f30e39b687f4b0ffdeb6ab979a51b787b467064a5609bc
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\qa\K2_006A01_g3_collision_per_frame.csv
  SHA256: 8cdf766facda8574dd8c79d810eea704107a9d4c03bd8939034e1e35f7777646
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\out\K2_006A01_g3_top_S07.png
  SHA256: 51a3d8654678b8b7f7ed01fdb83630dee3dd14f9d24e5cb960dd2749be07e023
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\out\K2_006A01_g3_top_S08.png
  SHA256: 4966f4499d913f08613f393d9e63db0d60087ac3677190cb182066f8342534ed
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\out\K2_006A01_g3_top_S09.png
  SHA256: 3576973dfb4343314b367931effa3901065d2439a8f5b2fc4ac38f0f07c92b12
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\out\K2_006A01_g3_top_overview.png
  SHA256: ebd1d3aafaed9e4ad9d7f23202746e4579ae21d57e9e3af4d8f2ef27c0f1f01c
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\out\compare\K2_006A01_g3_S07_sidebyside.png
  SHA256: c0ff846d5fcf157f0be2292c65662333f80267fdb89b1e07c0e4fd1f4e48abbb
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\out\compare\K2_006A01_g3_S08_sidebyside.png
  SHA256: c3d54f52bf9c92a9a21ec8427a2ded04cdc1c680e05523ebba2162fd895c2e90
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\out\compare\K2_006A01_g3_S09_sidebyside.png
  SHA256: 8fcc2261c345345f7058a90e1176e7bb0b768617220a701beb95186d0f33af00
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\qa\greybox_review.json
  SHA256: 21c5e399bb14930d1e873473ae8b5d2890f1803fd13c28c203a1ef240f0a530b
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\qa\camera_parameter_table.json
  SHA256: c0cac70a8590fce9e00a900ef6ff8d426e8d1bc67076a211a814f17fc4fbbfbe
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\work\K2_006A01_greybox_g3.blend
  SHA256: f2b31dcec0883848ee4249d606869601a952d8ca76fddb0c64e51f1c23b02313
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\qa\base_sha_before.json
  SHA256: 9333ebcca73f39d0d4466132dcbad1c07133bd9e42976d92b76c250a7d598a52
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\qa\base_sha_after.json
  SHA256: 187ad93502eef7f8a8d14e9b5b5480185d89f5f899b48a102fa73686fe841971
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3\qa\mcp_calls.jsonl
  SHA256: a76484c00904fdd1e3fa99542a07107ecbe7f450dbf0ea3b2acd5cc504fbb6f8
