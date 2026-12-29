# K2_007A01 · RG6 · G5

当前一步已完成。通过本会话 G5 制作自检，未解决失败数 failures=0，未结 ASK=0。下一步由本 runner 校验 EXIT 与证据，供派活岗核收。止于 G5。

## 已核事实

- 会话 01a220d7-8c28-7160-b917-4939d3ee58ae，hop=2，runner PID 61196。HEADER_OK 为 gpt-6.2-astra / ultra，启动参数 service_tier=default。官方可搬版 Blender 5.2.4 LTS 后台载入本 W，MCP 绑定 127.0.0.1:9876。
- 入场工作副本 SHA256 a608ae64e2d1911f31e26c4a669ea439a16cc44a73ec3740a071033fe38073da。两次各 24 项只读输入匹配。assembled 前后均为 9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297，modules 前后均为 17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399。
- 已核评审说明原件 raw/GEMINI_REVIEW_RG5.md，12080 字节，SHA256 f28d56de8147a48dad59855535d43520fefffd1a2de126b74bbffa559e51448d。正式回复 raw/gemini_review_rg5_20261127/FULL_REPLY.md，186 行，SHA256 87730de2982dd297cd92cbc77442c036d3f6299fa32db655301496de5fd736e3。
- F781–1525 共 745 帧，30 fps，720×900，H.264 / yuv420p，单视频流。首 PTS 为 0，末帧 PTS 为 24.800 秒，排他终点 745/30 秒。MP4 moov 前置。
- 交接使用 PERSP 透视机位，F781 位置、旋转、镜头差均为 0。唯一切镜 F1455。站立人数 7→5→2→0，减员 F1083、F1175、F1393。F781 尸潮实例数 4441，其变换与 RG5 相同。0–26 秒及宣传棚冻结签名相同。F781 与宣传棚 71 帧共 72 次无损画面对照，有 72 帧逐像素全同。
- 墙门家具逐帧胶囊检查 745 帧，hits=0，horde_wall_hits=0。最小余量 0.081446 m，F781，尸潮实例[1676] 对 K2_L3_道路护栏_-2_22.23。
- 共 2114708 个存活对象帧越线检查，violations=0。战场胶囊前缘最小余量 0.399974 m；计入硬切后镜外战场的全段最小余量 0.230382 m。
- 观感 A，两翼及中后排收向在场队员。观感 B，F1401–1454，巨怪躯干外侧标线近端以外，左翼平均每帧 0.0→18.3 个，右翼 4.0→31.8 个。同刻画面及逐条标线均已保存。变化为 RG5→RG6。
- 观感 C，核对 2313 次原定开火、受击缩矮、前排消失。相同后排 ID 的 673 个连续帧段中，整群停止 0，整群倒退 0，后排负道路位移对象帧 0。F1357–1399 巨怪周围中路个体向两侧分流，存活个体逐帧最小道路位移 0.000130 m。
- 静音可见 ffplay 1.0× 全段播放 29.178 秒，解码 745 帧，showinfo PTS 连续，退出码 0。小屏尺寸 360×450。已核关键帧联系表、各镜同刻对照与播放截图。灰模 Image Texture 数 0，彩色材质数 0。

## 分侧运动

统计基于连续存活持久 ID。横移指切向分量大于径向分量，包含贴线挤密、转向与绕行。另附近景窗净位移及净位移与总路程之比。诊断数量不作新阈值。

| 来源 | 对象帧 | 朝主角投影合计 m | 停步 | 负投影 | 横移 |
|---|---:|---:|---:|---:|---:|
| 中路 | 910020 | 44610.806 | 2 | 1048 | 32891 |
| 左翼 | 530630 | 26434.710 | 0 | 106 | 9380 |
| 右翼 | 518529 | 26360.160 | 0 | 213 | 9710 |

## 软注与待验证

实测中存在个体短暂负投影和切向运动，统计已保留。21.5–22.433 秒黑框遮住中路前沿，画面观感只判外露两翼。31.8 mm 为既有反推值，C18 缺走路 action。片源兼容参数、小屏播放已核，实体手机端播放待验。未采用额外验收阈值。

## 证据路径与 SHA256

工作树根目录 C:\Users\Administrator\k2_replica\K2_007A01_rerender_rg6。

- H.264 灰模成片　out\K2_007A01_v0_rg6_S07-S10.mp4　e514d241d51f56fcd4bc4c39512dc9fce7470fb4fd4d6b25b8beede0cb05a7f9
- RG6 可编辑工作副本　work\K2_007A01_rerender_rg6.blend　604f8211f606f8e18186d7c94e66f8eee4e672e288e15c4e6c91aaf3e987ea43
- 源副本起点　qa\src_copy_sha_before.json　3663eed0e1c666fb3497ffdba2f6d0cb27d521ba48c9459d2ad1881e81db44e3
- 开工底座　qa\base_sha_before.json　308019fafa46c7111c9731f868ec6317c2b1ae77eb1d94edc03667e1aa535024
- 收尾底座　qa\base_sha_after.json　308019fafa46c7111c9731f868ec6317c2b1ae77eb1d94edc03667e1aa535024
- 开工 24 项输入　qa\input_locks_before.json　c43a58c2caa9a5bc19dd08aed4b0e636031f6021684a90c439133e4758d01304
- 收尾 24 项输入　qa\input_locks_after.json　ae8fd5a9c379beae32aa7c8ebc14ba01d55a5edaf7ea608e15ddc114d79c6fd6
- 本地 MCP 绑定　qa\mcp_listen_check.json　b54011a1407cd85554d1a07092d34a96fda7ed4f3d874b533b4ca698a19bf7b8
- 关键帧开渲记录　qa\preview_review.json　ea2f130cea09428b6385abc24749ce4f4f925b52edfaeba312c2a3d78524017c
- 同帧预览　qa\rg6_visual_pair.jpg　2638f4fc73bfe99bb4c14dd584ac1ac3e0ec7ccfe1d6ef0e19e3722b13663fca
- 镜头与交接　qa\camera_vs_l4.json　ba2a4f65fa7a74a53178f1e63a901e466afa2dc0f2002b42e1b0d98f6bc834c2
- 人数与初始尸潮　qa\squad_vs_l4.json　192ab04ba214e36eb7ec079792b2c6d50f7c937668bdaa8521cc7e442eb6f60e
- 巨怪、首段与宣传棚　qa\boss_cta_vs_l4.json　b5b4442ae547d5bca7d2dbab0bfbcdfc2fe567b80b9dc2a97a40f07805698d4f
- RG5 冻结签名　qa\frozen_rg5_signature.json　f52b5b43f4dd25ca43d8fbee1d8412220fe49e7a437601bd92975d2a081ba6fc
- RG6 冻结签名　qa\frozen_rg6_signature.json　f52b5b43f4dd25ca43d8fbee1d8412220fe49e7a437601bd92975d2a081ba6fc
- 墙门家具碰撞　qa\K2_007A01_rg6_collision_summary.json　06bf427bd5c885aaeeb82236ddcfb596cf8ffcf23a1b7a798d61ea172378ee0c
- 逐帧胶囊 BVH　qa\K2_007A01_rg6_collision_per_frame.csv　4c815bbc300e100653a75a12874992ab44542c7dd1ec3483aac57a2bce1631dd
- 不过线　qa\horde_no_overtake_stats.json　4783ad6f83ba18b4f321977bfbe08b002088eea363b6062fe16b8c323d5aa1ff
- 逐帧不过线　qa\no_overtake_per_frame.csv　63d54302314632b0943155c55d4d57da83880ac3486721ac42721acd1c7007fe
- 逐对象不过线　qa\no_overtake_per_object.csv　3ce14dcf437985d27ea6e4a1e165a1079ecde1cf5b2a04549833edb622aefbba
- 分侧朝向主角　qa\horde_charge_toward_heroes_stats.json　d8b2cb8d3ecda5b036b9a9a8c7b8ef0bbebff7e7c307a8cf6a3b04082df6e336
- 逐对象帧的投影与方向　qa\charge_per_actor_frame.csv　fe72a879fa0f7d78091c5e88f834993173e99252c0df362b52e5cf0c26480c64
- 跨时段净位移　qa\window_tracks.json　abbf87c7ee6a9d20894ab8f19d5487f16f8f38e1a4e603e5bb55196d8fb71e7a
- 连续个体对照　qa\window_tracks_per_id.csv　bde39b9c1b693f39eff1fe5b21a299f1412d7164d115af257c1da1d7cd162c8c
- 外侧斑马线同刻对照　qa\crosswalk_comparison.json　21010a28356496bec9151c51cbcc0e85dbdd6768b8f61a786286884c6901d70e
- 逐条标线占用　qa\crosswalk_by_stripe.csv　1689eda482b8bd2d8f039bb8bad1000af0f0d0533bfe742eb8d501b3dc82842a
- 落地过程　qa\landing_motion.json　5fbc394717a72293440da30c88b5be540c0865f32f78a81b6b78643626ac1fda
- 落地轨迹明细　qa\landing_motion.csv　0637c14ce6785f640e0786abd46748506b89681a43ab915f0db0cfec47b4a858
- 合围画面复核　qa\horde_encircle_review.json　f4cc6c0765b9da1ab1148c962ee40f5934c9d81e5a45aa30e882cde146392dd3
- 前排受击消失　qa\horde_front_elim_events.json　3e8b9e0c0bc056973b7f9d8f79d04365eeae5f4177db0aa51564f0a79ac77f94
- 前排受击同 ID 镜头　qa\front_elim_visual.jpg　4edde85a4dab9a603e1df4fece78b55c26920316861d3e3ef5ac23852b50f732
- 后排持续前压　qa\horde_rear_advance_stats.json　0ed17b15377782a0cd60bdb357a0cf32883b9e5955a0db50cddfc83ef0d0b329
- 后排逐帧　qa\rear_advance_per_frame.csv　10134107bf2ad3b05850f5bd9e6b603394567553b256a78ea3d6da945af9334b
- 无贴图灰模　qa\grey_materials.json　d2fee457ce4f13621702f43d4439c1c9492409f52fa0707fd06345ea0dedb7ce
- ffprobe　qa\ffprobe.json　6c2e594cb06ff6f89c7ffde369ec0733415dba184df3f9e133fc02e37c42bf8d
- 逐帧 PTS 与手机兼容封装　qa\media_stream_proof.json　6797494f22f2b70a24dd08cfa001b454a3b875c7a68f6594ef157f37c8d513c0
- G5 三项　qa\greybox_review.json　1aea40f109ae4342b793a5b5c8edd51ef9f73675adac44a27b3aa520a56bdae2
- 小屏联系表　qa\greybox_contact_sheet.jpg　8735fd278500d95255cb6a610999f02ce13f970ca9dffcaf3e3442134f1b09e6
- G5 可见全长播放　qa\g5_playback.json　1a4ee3a31188dd35e309d490381ace06fb441c3fd2769da0ae4b82cc5ae386a6
- 俯视总览　out\K2_007A01_rg6_top_overview.png　419d60341828c85527c0c4aa7baccb1720b0653af509111deb576ef03ef9655b
- 静音小屏回放截图联系表　qa\playback_contact.jpg　c03344c5a4e5d100eab805737896c5c93a3f747eba42800337d599b01cfa822c
- S07 俯视动线　out\K2_007A01_rg6_top_S07.png　2e233f6b897b89aa1a1fea75a760c2cd19946c7150080f555963c783d393f47c
- S07 RG5 同刻对照　out\compare\K2_007A01_rg6_S07_sidebyside.png　aa2913f4ab545f27671229cd179d72b82c5ad0e752b87891ccacaba89da523e8
- S08 俯视动线　out\K2_007A01_rg6_top_S08.png　4a9921b94d2f6fcebf5d9e18955958f1cdb6105c7df86b8ef8cce0f613fcde6b
- S08 RG5 同刻对照　out\compare\K2_007A01_rg6_S08_sidebyside.png　c1dc3d82f496927cc380a20f9ba28277cd6bd3813bca1be06a9dbe2af0d6e6a1
- S09 俯视动线　out\K2_007A01_rg6_top_S09.png　288aceedc2eda87fc63867afa0d2ce0953778708433501fe5cea6b7e0c291292
- S09 RG5 同刻对照　out\compare\K2_007A01_rg6_S09_sidebyside.png　fd3c5ade4bb3a0b4c0688199d1edad65bcba1d01b7d183caa79d68de4ad686ea
- S10 俯视动线　out\K2_007A01_rg6_top_S10.png　3a6280afecec9cdd1d6f58bfaa6e25bde177587110bfb631b8dfb3481c31ee1f
- S10 RG5 同刻对照　out\compare\K2_007A01_rg6_S10_sidebyside.png　f7de4a998605c3f69e58893dc459a5f4496dd0d630769a827bd86cf85f6fe9e6
- ffplay 可见画面 10　qa\playback\ffplay_010.png　7979a19196d62f0256c1ac24fde0980a624339bfeb850002c974df614f44017d
- ffplay 可见画面 140　qa\playback\ffplay_140.png　f690233316fa36eb0631acca81a2a67f1007ca396ab3f64ce39dc308abf800e1
- ffplay 可见画面 300　qa\playback\ffplay_300.png　14275fbae12d00232549e34a98c13a8bf684be8cdcb3c30613416bf25cbbb626
- ffplay 可见画面 401　qa\playback\ffplay_401.png　277a84abdf6aa69f60cb73223051c41ec33ae2ddabcaff6b7a5fbb98a1332c2e
- ffplay 可见画面 511　qa\playback\ffplay_511.png　bca2f78ea8dac839f43c4200a414c76528d10fc2886c68f7bb3171d6578ea306
- ffplay 可见画面 650　qa\playback\ffplay_650.png　7dc875455d28b79a1dd4dc1fec16b1f49dccd766195215c83c84394e198cdede
- ffplay 可见画面 700　qa\playback\ffplay_700.png　72f8edb3932e7f2be087f9ca823761c2d190843aadebce0a787c74cecb0676c8
- ffplay 可见画面 742　qa\playback\ffplay_742.png　945d8a58070a61f22bc61b9ba072f093f6144644543b2ba840b3f12aad6d6ee8
