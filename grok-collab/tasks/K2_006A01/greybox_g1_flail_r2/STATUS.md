# K2_006A01 灰模链球 G1_FLAIL_r2

阶段结果：PASS。本轮交付止于 G5；官方校验随后运行，以 EXIT_G1_FLAIL_r2.validation.json 为准。
session：01a1d5f0-f940-7b82-bba3-521837043812（已核本轮 HEADER）；hop=2。宿主 PID 24304，runner PID 31084。

## 本轮完成

仅修改本 r2 工作复制件的链球表达。起始 SHA 为 3ad2ac9b571f0cf181189b59293a002b5a73c6cf2080002a43cc7e7582387c23，已在修改前核对。旧父级链球对象隐藏存档、未删除；刚体缓存清理和父级处理分开执行，每步宿主均正常响应。本轮没有宿主访问违规或连接重置。

12节连续可见链，固定几何链长1.92米；单球直径1.04米、质量3千克，每节链0.2千克。身体连接的可见手柄长0.8米，手柄运动学驱动；握持端FIXED，余下12处HINGE，摆角±10度。球与链无位置关键帧。链形有铰链稳定化限制，完整参数见 flail_setup.json。

约3.43–3.47秒（F104–F105）斜向下扫中授权墙段上沿，F106保留原可见碎墙展开时刻。F102→F103球竖直速度约-2.944米/秒，F103→F104减至-0.272米/秒，F105→F106向上回弹约5.823米/秒。仅授权三组墙段进入碎裂时序，其余墙与地面保留刚体碰撞。

英雄路线、C18根动作、成片相机及核查的原碎墙动作与开工曲线一致。成片为斜俯视PERSP跟拍；俯视验收使用独立ORTHO相机。灰模材质无ImageTexture。

## 验证结果

- 270帧、11个角色胶囊对42个静态固体网格逐帧BVH检查，hits=0；动态链球/碎块和地面不进入角色墙门家具穿插BVH。授权墙段从F106退出静态检查。
- 最小保守余量0.000214152米：F1，K2G1_Skeleton_06_Body 对 DESK_WORK.002。对近边界项将轴线采样细化至0.00025米并减去半步长，未缩小碰撞体或移动角色。
- Bullet点缓存已烘焙1–270帧；13个动态链球对象逐帧重放，最大位置与旋转误差均0。内部关节最大数值误差0.010950457米，驱动端随帧更新最大差0.0666459米，见最终场景审计；链几何长度没有动画变化。
- MP4：9.000秒 / 270帧 / 30fps / 800×1000 / H.264 High / yuv420p / 无音轨。
- G5：指定脚本一次完成，Asia/Shanghai 2026-11-14T01:52:10.833913+08:00 至 2026-11-14T01:52:20.008513+08:00，首尾墙钟9.1746秒，270帧日志、丢帧0、1.0倍速、静音、无跳播、无-autoexit；真实PNG截图已回读。ffplay PID 46432 正常关闭，退出码0，未terminate或kill。
- G5脚本前后SHA均336c3e384fa9877146b3b8b2b4ffb65b2608d3bc0ede3f452aee6eb846536458。

## 观察与待核收

接触表现为墙段上沿的斜向下扫击；独立静帧审阅认为更接近擦压上沿。动作弧线、连续链、大球、接触后回弹及碎墙可辨；打击力度是否符合浩洋偏好，待Jarvis抽查与浩洋审看。保留了原F106碎裂/碎块释放时序，未新增自动断裂触发器。参考真实焦段与精确内参待验证。

母版assembled与modules前后SHA均符合冻结值。未读取TASK或旧会话历史；未修改r1、旧G1_PHYS、G2/G3、STITCH或其他项目；未触碰RUNNING.lock；未改CONFIG或用户config；未上传、发布、开Seedance或渲染9秒之后。本阶段成品与证据留在r2，交派活岗位核收。

## 文件及SHA256

- 全片视频：`out/K2_006A01_g1_flail_L7.mp4`
  SHA256：`493ded7df5b940d10173a3c3bf37a8abd0ade8a12ab56bc16d86a551ccac7a50`
- flail_setup：`qa/flail_setup.json`
  SHA256：`aeacb0281936e87ccf9621fe8164642bbe2557a315f515935aba814607416e2d`
- flail_bake：`qa/flail_bake.json`
  SHA256：`a37543d6cb2638b333e3c9e058823ed9c2549c5dea7a57d0aae208082f8f25ad`
- 穿插摘要：`qa/K2_006A01_g1_flail_collision_summary.json`
  SHA256：`bd7af0ea7f3cdcab887cfbbd65d2f944e35ed1c217478f516fd281749c0cda41`
- 穿插逐帧：`qa/K2_006A01_g1_flail_collision_frames.csv`
  SHA256：`aa61dddb6077d611f4c704c2d266bdbf631b2acf3c02650a5368b4f936cb2b48`
- 俯视S01：`out/K2_006A01_g1_flail_top_S01.png`
  SHA256：`cb63d147ded7de2f4c6ce595d29a6936ebe58dcbc8d902c566c37582510c22f5`
- 俯视S02：`out/K2_006A01_g1_flail_top_S02.png`
  SHA256：`e63877ba06a8f8acea3d09bbc02fe603338862ae1fec0e2bde0370fe7fa6c48f`
- 俯视S03：`out/K2_006A01_g1_flail_top_S03.png`
  SHA256：`f5975127d937dd7fc11c888ef7b7a18e125bc2f0a52ec59253d0e8ee829cf9c9`
- 俯视总览：`out/K2_006A01_g1_flail_top_overview.png`
  SHA256：`349f34882c2e82474109e42850e873a43663d55cb635592ba9c56f15f4ab7fb5`
- 并排S01：`out/compare/K2_006A01_g1_flail_S01_sidebyside.png`
  SHA256：`bf71f7159639784fb72eb9d59d6990106d2914d26966f12344b4d3c14d8fbd87`
- 并排S02：`out/compare/K2_006A01_g1_flail_S02_sidebyside.png`
  SHA256：`901efba65c3a591733c6d97a6bb40e95b7cc60c23c308576c65297142182c59c`
- 并排S03：`out/compare/K2_006A01_g1_flail_S03_sidebyside.png`
  SHA256：`bcf9309dba17c1eb01fbd1bd62cfa92f02807e3672a35b332edfa984c9dc0e21`
- greybox_review：`qa/greybox_review.json`
  SHA256：`3727218601dd57eadf87357f85cc83141e4a490f090611389d9c001cefc7736c`
- camera_vs_ref：`qa/camera_vs_ref.json`
  SHA256：`10047a9211c820bd9e22562248d81eda07cf5f9d2572eef4f1464e314413e910`
- g5_playback：`qa/g5_playback.json`
  SHA256：`ad62592efe2e3c6687239d6a29de6aa44403cddb34d47bde9229327ff69b75f8`
- g5_start：`qa/g5_playback/start.png`
  SHA256：`211e93f17ab185e1fbef7a00c99723c7b153f72af47f8c412e703101fcd06d1b`
- g5_end：`qa/g5_playback/end.png`
  SHA256：`23200b427f065e242666a1af4991e0088b8c4b16f4a4f32e5e73b1481cb9dabc`
- 工作复制件：`work/K2_006A01_greybox_g1_flail.blend`
  SHA256：`d0c042943e6b75f41995e60ef2d16b1a6f2e351f26605e30d1b60bd03e7c1ab2`
- 母文件开工前 SHA：`qa/base_sha_before.json`
  SHA256：`b4d2d7d41198588c4357d5a6c29b6909452bdcf73e62d6534744ce7f27fcbf32`
- 母文件收尾后 SHA：`qa/base_sha_after.json`
  SHA256：`1159246b408f8b8071a2c8e88316ac2fa85e84f5d79ce98cc40caca908ffcca9`
- 最终场景审计：`qa/final_scene_audit.json`
  SHA256：`42fe3a7fcceedaec4129b6f2a97d93d925aaa46a87e162be319a0e38f992ac8f`
- 成片规格：`qa/video_probe.json`
  SHA256：`a951cd72a13e8ee9ad8564a09a1e4916e97b5eab57bcb1d064b6814abc0e231c`
- 最终物理轨迹：`qa/flail_trajectory_final.json`
  SHA256：`521bb7351ace918635d73dd6d5242713cb74f8eee360f4264d2811971c5d733b`
- 成片小屏联系表：`qa/film_contact.jpg`
  SHA256：`b45da52bb7cc1cc4eddb64d4a3073c005bcecaf150d744cfb60b297cfcd9cc0c`
- 独立图像审阅：`qa/independent_visual_review.json`
  SHA256：`7fe75474e71424e1ec259110a8856809968ba685adc3fa38482f9f9480b0a8d1`
- 缓存清理步骤：`qa/cache_cleanup_step.json`
  SHA256：`b0d2753c407a12d391e318cb8f844c417a33b60c6ed38719f0aaf3e70a8b8df9`
- 父级清理步骤：`qa/parent_chain_cleanup_step.json`
  SHA256：`8d63956ffb8cb9423ed598a07fcf97e3b8b562ce99d8a007ca05e11ce0f646ff`
