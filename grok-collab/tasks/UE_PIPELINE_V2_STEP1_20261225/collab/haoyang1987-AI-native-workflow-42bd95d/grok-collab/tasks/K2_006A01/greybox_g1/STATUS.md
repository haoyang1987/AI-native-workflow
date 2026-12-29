# K2_006A01 灰模 G1

结论：G1 已完成并通过本阶段机器门。L7 0–9 秒、S01–S03 已在工作复制件上完成灰模动画与 EEVEE 渲染；H.264 片段为 9.0 秒、270 帧、30 fps、800×1000，无音轨。逐帧 BVH 胶囊碰撞 `hits=0`，最小净空 `0.060001 m`。母版与锁定参考输入前后 SHA 全部一致。已止于 G5，未调用 Seedance、未上传、未发布。

## 交付规格与证据

- 片段：`out\\K2_006A01_g1_L7.mp4`；H.264、9.0 s、270 帧、30 fps、800×1000、无音轨。
- 碰撞：`qa\\K2_006A01_g1_collision_summary.json` 与逐帧 CSV；方法为世界坐标 `BVHTree.FromPolygons` 最近距离，胶囊半径 `0.14 m`；仅 S02 的三个破墙对象在允许时间窗口内豁免。
- 俯视动线：S01、S02、S03 与本段总览；路径只穿过 S02 标记的 `WALL_BREACH_3M_INST_000`、`WALL_BREACH_DEBRIS_INST_000`、`BREACH_FRAME_INST_000`。
- 镜头参数：见 `qa\\camera_parameters.json`；三镜均为正下方 ORTHO，遵循 shotlist 的位置、视高和比例。
- G5 review：静音播放 PASS，小屏缩略图 PASS，关键帧联系表 PASS；见 `qa\\greybox_review.json`。

## 资产库与缺口

- C18 命中：已复制并载入 `CHR-0001_zhujiao_Rig` hero 与 `CHR-0004_kulou01` 骷髅资产；文件位于 `work\\assets\\C18`，并已移除 ImageTexture 节点、统一灰模材质。
- 链球：C18 未找到 exact chain-ball；使用无贴图灰模单头链球占位。
- 幸存者：C18 只有待 UE 导出的 UASSET，未找到可直接用于 Blender 的 FBX/BLEND；使用无贴图灰模幸存者占位。

## 事实 / 假设 / 待验证

- 事实：布局坐标、英雄起止、幸存者点位、S02 可砸墙对象、相机参数均来自 `ref\\K2_006A01_shotlist.json`；母版未写入；所有灰模材质无 ImageTexture；`bpy.app.background=True`，最终已删除 `bpy.app.driver_namespace['k2_g1']`。
- 假设：C18 hero 与骷髅导入资产在灰模阶段代表正式角色外形；链球和幸存者占位的比例与画面识别度满足 G1 预览门。
- 待验证：正式资产替换后的外观、碎墙粒子与救援动作、与参考片的最终视觉相似度，留到后续成片/人工验收；本阶段不延伸到 L10/L11。

## 失败与门禁

- 失败次数：3 次早期 Blender 5.2 脚本兼容性错误（Action API、`ortho_scale` 属性、FFMPEG 枚举）已修正；最终渲染、碰撞、编码和文件核验通过。
- `collisions.hits=0`；`greybox_review.failures_count=0`；母版前后 `all_locks_match=true`。

## 母版 SHA（前 / 后）

- assembled：前 `9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297`；后 `9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297`。
- modules：前 `17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399`；后 `17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399`。
- `qa\\base_sha_before.json` 与 `qa\\base_sha_after.json` 记录了工作复制件和全部锁定参考输入的完整 SHA256。

## 输出路径与 SHA256

- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\out\K2_006A01_g1_L7.mp4` SHA256 `045c162b59936ea0d7e3dc4c4cc1b2c68d22147675232b0bca62fd68ac0df7c7`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\qa\K2_006A01_g1_collision_summary.json` SHA256 `569b7192d8f5c0fed3b2ff50155ab41141c557317d3fc858bcff25e91aef391c`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\qa\K2_006A01_g1_collision_per_frame.csv` SHA256 `43dbd3d09bd8346e4196ff52113cc2c277b8795505960a923a3f3a6a2c714c92`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\out\K2_006A01_g1_top_S01.png` SHA256 `7dd588a098864315aa73c407879a4f2ab81c6bd52d31226d06aa6dc3619d3687`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\out\K2_006A01_g1_top_S02.png` SHA256 `fa179463da3a0a8d6f29530f9093f4bd803ff2250b8f5d07b8b12197cb5f47da`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\out\K2_006A01_g1_top_S03.png` SHA256 `1ea19c498ba30f4adc9b926d8cdaa1d6c82f31a5d1d445fd36f79b7cc29becd6`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\out\K2_006A01_g1_top_overview.png` SHA256 `a27d55bd72f90cb4716084aa94a23fcd3e34e2c6d48b15e6454e9564fb424256`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\out\compare\K2_006A01_g1_S01_sidebyside.png` SHA256 `25848baba7305ba58d12e738849ef2bd42d23d5eddec479a15d2d0806704a81a`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\out\compare\K2_006A01_g1_S02_sidebyside.png` SHA256 `6f971a076a6fe08661eeb0d4dfbafdd41906cb35f4473e2025d00f4b249f1b86`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\out\compare\K2_006A01_g1_S03_sidebyside.png` SHA256 `b86dce5df3805309528b84b870e66dbb3a0e45713901ebfb6b160d839e3731c8`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\qa\greybox_review.json` SHA256 `b6c35947ef453ade44897bdd903ce71f35524befd0d6a7f4057c66b6fb54e1af`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\qa\camera_parameters.json` SHA256 `a6d93843447c8fd52e2f3f71254f1855df186ce7e7467a64b0b7702505018304`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\qa\frames_manifest.json` SHA256 `ffbfce97bb4a11c1adf4c699d7ed6b17b369a1dea703efc1c4699df677663992`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\qa\assets_copy_manifest.json` SHA256 `53cadde717a2819407561da44eab66347e296ae5ac5ea9c839282ea382917553`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\qa\small_screen_preview.png` SHA256 `ae286e8b91105652ad8dfb63126f324c6574e56d9cb1621a2163ea9aaca7adcb`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\qa\mcp_calls.jsonl` SHA256 `517eb0b5463847ea76ae74b72cc96529ec7102c86d35ce1d20ea9635f53be0d6`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\qa\base_sha_before.json` SHA256 `eeff5aa307abac74f9af03dce50c2a78236b6c74f151ef50e56e7b3555f7be73`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\qa\base_sha_after.json` SHA256 `058c17a1764095adbaf42c238f16763fee820a0fdc4d6c6c15e2ae5e1dbf2788`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\K2_006A01_greybox_g1.blend` SHA256 `c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\assets\C18\CHR-0001_zhujiao_Rig.blend` SHA256 `ff7f0abccca3e9ef8da7fd45a0c53685c16c2cb0d0cea87b30bb318eb4a6f03a`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\assets\C18\CHR-0001_zhujiao_Rig_skeleton.fbx` SHA256 `154fce0e2ed0eea75f177d6a5033e7ecd5ac477c9e1c395bd1da30e3d556dc47`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\assets\C18\CHR-0004_kulou01.blend` SHA256 `f01e397140390c82c69a27180143aecd858423f8569c8796381a76a9ee68c4f5`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\assets\C18\CHR-0004_kulou01_skeleton.fbx` SHA256 `52e963bd15ec75be5ee8cf9863cdbb7888a0f8e1f116bdce1fdd85fc59af8e8f`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\assets\C18\CHR-0005_kulou02.blend` SHA256 `dbcf40587879b1d3fb1bb78f30ebedf5ea7b2b291d9e179836b42cfd57d9d4ce`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\assets\C18\CHR-0005_kulou02_skeleton.fbx` SHA256 `cb9143257431a93c3aea09ac1887eeb5a9c715dd02fbad59385835ff2799aaf5`
- `C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1\work\assets\C18\CHR-0010_Model_basketball_leader_monster.blend` SHA256 `bdddc0d75cb3d6446a54dba80c6e63d392c4f0c2ac8840df834119c1dcd442ad`

`STATUS.md` 自身 SHA 由最后的 `EXIT_G1.json` 证据项记录；`EXIT_G1.json` 按要求作为本会话最后写入文件。
