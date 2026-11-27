# G1_FLAIL_r8 阶段状态

结果：ASK。hop=1。session：01a1e415-9c29-73c0-868e-607b72f2ad3e。记录时间：2026-11-16T19:40:03.084202+08:00。

本轮已完成 4.1 修复和 4.2 复验；因已批布局冻结，未将站位位移提案改入场景。整体未通过，不是 PASS。未启动 4.3 家具视觉修复、0–9s 全片渲染或 G5 实时回放，未创建本轮验收成片，未自动开 r9。

4.1：约 3 mm 正净空来自隐藏墙碎片代理的表面；其前表面 Y=7.00600004196167，可见墙表面 Y=7.0，差约 6 mm。F104 可见球网格仍有 0.00086212158203125 m 正间隙；F105／3.4666666667s 可见球网格与墙三角面相交，支撑点净空 -0.00051116943359375 m。释放帧由真实命中下一帧推导为 F106／3.5s，并经重新烘焙复核；没有恢复按固定时间自动碎的兜底。margin 数值吻合不是 Bullet 内部原因的独立证明，本轮未改 margin。证据：qa/wall_impact.json、qa/wall_geometry_before.json、qa/wall_geometry_after_bake.json。

4.2：从既有冻结 r6 验证脚本恢复原胶囊定义；英雄半径取现有 collision_radius_m=0.14，其他角色半径取原 Body+Head 世界径向包络，端点与阈值 -1e-6 m 保持原样。270 帧已全部实测，hits=23，revalidation_completed=true；23 次均为 K2G1_Skeleton_06→DESK_WORK.002 的 F1–F23，最小净空 -0.004722254322414132 m。该结果不是主角穿墙的23帧旧问题。可见主角 K2G1_ASSET_hero_对象001 对未碎授权墙的独立 BVH 检查为0相交帧；三源墙在真实触球后释放，F131–F153已不再是未碎墙。证据：qa/K2_006A01_g1_flail_collision_summary.json、qa/K2_006A01_g1_flail_collision_frames.csv、qa/hero_wall_mesh_overlap.json、qa/capsule_definition_provenance.json。

待浩洋决策：本轮明确要求“禁改已批布局”，故须先批准仅解冻 K2G1_Skeleton_06 站位X。最小已测方案为20.400→20.393 m；保持原胶囊与阈值，270帧数值试算无命中，最小余量0.00015546302353344754 m。备选20.400→20.390 m，试算余量0.0022884462776439907 m。两个方案都未应用；实际场景仍保留23次命中，不以试算替代验收。证据：qa/layout_unfreeze_proposal.json。runner另存ASK并管理锁，本会话不改RUNNING.lock。

持久化：本轮场景修改仅为授权墙组件按真实接触释放的可见性、运动学键和诊断属性。链长、主角路线、墙位、球尺寸、物理数值以及其余几何/动画的冻结快照比较均无变化。重新烘焙270帧并保存重开：270个磁盘缓存文件SHA相同，171个刚体×270帧状态SHA相同，persistent_disk_cache_verification_completed=true，saved_work_reopen_verified=true。证据：qa/flail_bake.json、qa/cache_before_reopen.json、qa/cache_after_reopen.json、qa/wall_change_scope.json。

手部与相机：hand_attachment=true，grip_parent=GP_HeroRig/Wrist_R，shot_length_changed=false，ball_location_keyframes=false；成片相机数据仍为oblique_perspective_follow／PERSP，is_straight_down_ortho=false。未声称完成本轮并排图、全片视觉检查或G5。证据：qa/flail_setup.json、qa/camera_vs_ref.json。

工作文件：work/K2_006A01_greybox_g1_flail.blend
SHA256：e9e717bd8b35231f536c25387e13265c94fa780d7432833a923801a47432be68
起始工作文件SHA256：78b11bea815866381f9209848211c01e75a4ff2ec270f745b5eef0581bd103ab
初始工程和磁盘缓存备份：qa/backups/K2_006A01_greybox_g1_flail_input.blend.bak、qa/inherited_cache_backup/
母版assembled前后SHA256：9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297
母版modules前后SHA256：17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399
冻结回放脚本SHA256：bdd27e85c106d27ec3e324b6603f089cfd3cb3b43258f0e629c5e97f5c6281df；本轮未运行。

未读取TASK或旧会话历史，未续旧会话，未启动第二个Blender，未写入旧轮目录，未上传、发布或运行Seedance。宿主为官方5.2.4，pid=37416。官方校验结果以 EXIT_G1_FLAIL_r8.validation.json 为准；本轮ASK不能晋级PASS，runner finally再次校验属预期。

后续：由runner发送本轮ASK；批准后由Jarvis更新BRIEF，用全新会话按批准范围执行，不自动开始下一轮。
