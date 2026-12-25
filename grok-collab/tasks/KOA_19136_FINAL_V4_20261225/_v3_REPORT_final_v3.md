# 19136 军用卡车 · 成片 V3

**38.00 秒，1,140 帧，30 fps，两版均无音轨。** 军卡回到画面下部，保留 V2 的 53° 俯角和橄榄绿单色车漆。两只戴红拳套的 K2 骷髅带队，撞倒中门后追上军卡。炸车时距离 ×999 只差最后一箱，剩 4/64 血。末尾有 3 秒的 DEFEAT / TRY AGAIN。

[打开逐帧审看页](review/final_v3_review.html)　·　[25 帧时间线](review/final_v3_timeline.jpg)　·　[给配音的 CSV](work/qc/final_v3/audio_events_final_v3.csv)

| 交付 | 画面 | 大小 | 完整解码 |
| --- | --- | ---: | --- |
| [高清无声主片](review/KOA_19136U01_truck_final_v3_9x16.mp4) | 1080×1920 · H.264 · BT.709 | 390.28 MB | 1,140 帧，0 重复 |
| [手机审看片](review/KOA_19136U01_truck_final_v3_540x960.mp4) | 540×960 · H.264 · BT.709 | 18.37 MB | 1,140 帧，0 重复 |

## 按浩洋的意见改了什么

- **节奏**　从 19 秒延长到 38 秒。保留两波前压和右路连续破障，按新帧号在 UE 中逐帧求值。行走、跑步、拳击按实际时间推进，击飞和门落地仍有快速冲击。为了保持冲门时的火力，调整了一个动作顺序。V2 先过 ×99 再向尸潮开火，V3 的先遣兵从 F039 开始远射，F069 过 ×99，首次击中尸潮仍在过门之后的 F071。炸车到结算保留 1.20 秒，结算从 1.80 秒加到 3.00 秒。[V2 同节点对照](review/final_v3_vs_v2.jpg)
- **位置**　保持 12° 水平视场和 53° 俯角，沿画面竖直方向调整 UE 相机。按炸车前 1,014 帧实测，车身中心比 V2 平均下移 300.6 像素，相对 V1 的最大偏差 5.53 像素。保留原有推近，等宽投影相对 V1 平均放大 22.10%。[三版标线图](review/final_v3_position.jpg)　·　[V1 对照](review/final_v3_vs_v1.jpg)
- **引导与车漆**　从关卡移除食指、触点和带双向箭头的滑轨，清除相应轨道及声音事件。保留 SimpleApocalypse 的 SK_Veh_Armytruck、原图集和 MI_Truck_Final_V2。[开场](review/final_v3_hook.jpg)　·　[车漆和出兵](review/final_v3_paint.jpg)
- **拳击骷髅**　保留 V2 两名领队的出场、路线和波次，根据拳套宽度调整队间距。左侧在 F886 打中门柱，F1008 打到军卡，右侧在 F1014 补上一拳。仅在这三次实际出手时使用攻击片段。[拳击骷髅近景](review/final_v3_elite.jpg)
- **末段**　F886 撞门，F893 砸地。F933–1009 的右路每帧开火，F934 只剩最后一箱。为延长射击时间并保留同样的残血结果，末箱承受 120 发，每发扣 0.5 血，F1012 最后一次命中。F1014、1017、1020 三次爆点，红屏 F1014–1022，震屏 15 帧，轮胎、发动机、车牌和 14 块碎片飞出。车体在 F1028 退场。为避开下移的 ×999 和末箱，原结算牌与按钮在 UE 内同步下移 300 像素。[末箱](review/final_v3_right.jpg)　·　[炸车连续帧](review/final_v3_blast.jpg)　·　[结算](review/final_v3_result.jpg)

## V2 与 V3 时间对照

帧号从 0 起算。下表按 V3 的顺序排列。[下载节点表](work/qc/final_v3/timing.csv)

| 节点 | V2 | V3 |
| --- | ---: | ---: |
| [开场](review/final_v3_hook.jpg) | 0.00 s · F000 | 0.00 s · F000 |
| [左路清箱](review/final_v3_hook.jpg) | 0.53 s · F016 | 1.10 s · F033 |
| [先遣向红群开火](review/final_v3_hook.jpg) | 1.37 s · F041 | 1.30 s · F039 |
| [首过 ×99](review/final_v3_hook.jpg) | 1.13 s · F034 | 2.30 s · F069 |
| [首次击中红群](review/final_v3_hook.jpg) | 1.43 s · F043 | 2.37 s · F071 |
| [首过 ×20](review/final_v3_timeline.jpg) | 2.57 s · F077 | 5.23 s · F157 |
| [右路破箱](review/final_v3_timeline.jpg) | 4.03 s · F121 | 8.20 s · F246 |
| [右路破箱](review/final_v3_timeline.jpg) | 4.93 s · F148 | 10.03 s · F301 |
| [第一波冲锋](review/final_v3_elite.jpg) | 5.93 s · F178 | 12.07 s · F362 |
| [×99 再增援](review/final_v3_timeline.jpg) | 8.67 s · F260 | 17.63 s · F529 |
| [齐射](review/final_v3_volley.jpg) | 9.70 s · F291 | 19.77 s · F593 |
| [第二波合围](review/final_v3_elite.jpg) | 11.83 s · F355 | 24.10 s · F723 |
| [中门受撞](review/final_v3_breach.jpg) | 14.50 s · F435 | 29.53 s · F886 |
| [中门砸地](review/final_v3_breach.jpg) | 14.73 s · F442 | 29.77 s · F893 |
| [最后一箱](review/final_v3_right.jpg) | 15.30 s · F459 | 31.13 s · F934 |
| [末箱 4/64](review/final_v3_right.jpg) | 16.57 s · F497 | 33.73 s · F1012 |
| [炸车及警报](review/final_v3_blast.jpg) | 16.60 s · F498 | 33.80 s · F1014 |
| [车体退场](review/final_v3_blast.jpg) | 17.07 s · F512 | 34.27 s · F1028 |
| [结算](review/final_v3_result.jpg) | 17.20 s · F516 | 35.00 s · F1050 |
| [末帧](review/final_v3_result.jpg) | 18.97 s · F569 | 37.97 s · F1139 |

## 构图复核

Y 从画面顶端向下计，画高为 1,920 像素。对齐战斗进度后，对车轴根节点和车身包围盒中心分别投影。V1 列把相同车体放回 65° 的原相机计算，V2 列取上一版的实测投影，V3 用每帧实际相机和车体位置。车体退场后不再计位置。[逐帧数据](work/qc/final_v3/measured_battle.csv)

| 炸车前均值 | V1 | V2 | V3 |
| --- | ---: | ---: | ---: |
| 车身中心 Y | 1615.9 | 1315.4 | 1616.0 |
| 车轴根节点 Y | 1634.1 | 1352.9 | 1650.5 |

另从解码后的高清画面取道路下部绿色车漆像素，以每帧纵坐标中位数交叉复核，平均 Y 为 1626.0 像素。该值受车窗、阴影和乘员遮挡影响。按本轮要求，军卡回到了底部四分之一的区域，投放页面的底部文案可能遮住车身。[解码后车漆记录](work/qc/final_v3/decoded_paint.csv)

## 资产和工程

[UE 工程](work/Stage/Stage.uproject)　·　[L_Truck_Final_V3](work/Stage/Content/Layout19136/L_Truck_Final_V3.umap)　·　[LS_Truck_Final_V3](work/Stage/Content/Layout19136/LS_Truck_Final_V3.uasset)

从本地 Final_V2 关卡及序列另存，沿用原地编、石板路、三路门和骨骼角色。枪火、命中及爆炸用原工程粒子，结算使用 V2 的 Impact 字形与 ModularRuins_B 磨损、锈蚀材质。UE 5.8.4 采用 SceneCapture2D、TAA 8、关闭纹理流送，采集 1080×2298，取上方 1,920 行。只在编码时裁切、缩放与转换色彩。UE 编辑器逐帧预览 Cascade 可执行 `import truck19136_final_v3 as preview` 和 `preview.start()`。

- K2 索引唯一命中 K-CHR-0093，源自 P0023 的 `/Game/-FML/AN/第一个BOSS/` 和 `/Game/Mat/Boss/`。索引原标为“有缺口”。实际“待机”文件是骨骼网格，没有单独待机动画。走、攻击、死亡01 均为同一原骨架上的有效动画，本片只用行走和出拳。UE 检查了 157 个骨骼节点及各动画的骨骼位移。保留原 MI_Boss、M_Boss、两张 1024×1024 的颜色和法线贴图，不改色。初次检查骨架时，UE 异步加载中的两张贴图只返回了 32×32，已等编译完成、重新核对全分辨率后再采集。[索引](work/qc/final_v3/p0023_index.json)　·　[原文件哈希](work/qc/final_v3/p0023_copy.json)　·　[动画采样](work/qc/final_v3/box_probe.json)　·　[正式采集前材质](work/qc/final_v3/box_material.json)
- 原网格参考高度约 232.1 cm，已扣除包围盒用于可见性检查的 1.5 倍放大。左侧等比 1.3054 倍，右侧 1.2537 倍，参考身高约 303 和 291 cm。初次加载时发现攻击通知引用的“螳螂冲刺”及其资源未随模型一起带入，已按原路径补齐。除 10 个角色文件外，又带入 27 个特效相关文件，保留项目中 43 个同路径共用资源。UE 复核了 80 个游戏内资源，硬依赖缺失为 0。正式画面按骨骼和碰撞点采集，没有额外触发冲刺通知。[完整引用检查](work/qc/final_v3/box_dependencies.json)　·　[出拳范围与缩放](work/qc/final_v3/box_scale.json)

UE 启动命令沿用工程的 Text3D 禁用设置。旧地图 NewWorld1 的比例数字组件有加载警告，本片的三道倍率门和结算牌均在成片中核对可见。

## 射击、受击和成片检查

- [序列回读](work/qc/final_v3/sequence_check.json)确认 6,994 个绑定可定位，6,706 个骨骼角色等比缩放。770 支枪挂在手部 aaaa。2,429 个单帧开火动作与实际射击逐个匹配。枪口与发射粒子的最大距离 0.055 cm，接触点与粒子的最大距离 0.055 cm。[关卡和原材质](work/qc/final_v3/world_check.json)
- 两波前压在 F362 和 F723。检查两段交火区间 F362–452、F692–812，蓝兵分别对尸潮开火 119、155 次，区间内每帧都有射击。全片相邻开火之间最长空隙为 9 帧。1,849 次小怪命中均对应接触火光、腾空、落地和退场。连续可见的未受击小怪与蓝兵分别检查 3,017,810、166,087 次前移，未见停步或倒退。密集齐射仍有前后排相互遮挡，抽帧可分辨双方轮廓。[战斗检查](work/qc/final_v3/capture_check.json)　·　[齐射](review/final_v3_volley.jpg)　·　[撞门](review/final_v3_breach.jpg)
- 两版均完整解码，逐帧时间戳连续，帧哈希无重复。统一缩到 270×480 后平均每通道绝对差 5.74/255。从小版解码画面核对了 9 帧警报及全部 90 帧结算。Chrome 自动检查了 20 个节点、逐帧、清晰度切换和高清 1 倍播放到末帧，浏览器报告丢帧 0 帧。已检查关键帧及连续帧图，尚未由真人全速通看或手机真机验收。[解码](work/qc/final_v3/media_final_v3.json)　·　[画面统计](work/qc/final_v3/frame_stats.json)　·　[警报与结算](work/qc/final_v3/decoded_ui.json)　·　[播放器](work/qc/final_v3/player.json)

## 下一步配音

只用本版主片和 [audio_events_final_v3.csv](work/qc/final_v3/audio_events_final_v3.csv)。表内 13,730 条实采事件，F000 对应 0 秒，48 kHz 下每帧 1,600 个采样。按 `shot_row` 配对开火与命中，按 `pan` 取声像。488 条锚点在画外，已标记 `in_frame=0`。

- 一发打中小怪时，`hit` 和 `contact_flash` 可用同一声。单帧最多 11 枪，可合成连续扫射。障碍碎裂与最后一发命中也应避免重复加重。
- `elite_attack` 为起手，`elite_impact` 为触点。F886 同步撞门，F1008 先打中军卡，F1014 另一拳叠警报与主爆，注意区分主次。F1050 起留 3 秒给失败结算。没有滑动引导音，也没有 ×999 成功音。[事件统计](work/qc/final_v3/audio_check_final_v3.json)

## 文件保护

[开工记录](work/qc/final_v3/protected_before.json)和[结束复核](work/qc/final_v3/protected_after.json)逐项一致。指定范围包括成片 V1、布局 v11、配音 V1、成片 V2 的 32、21、9、41 个文件，以及副本内 23 个旧文件。UE 已退出并释放本任务持有的锁。交付物仅保存在本目录。

[逐项核验](work/qc/final_v3/review_check.json)　·　[文件清单](review/SHA256SUMS.txt)　·　[交付回执](review/EXIT.txt)
