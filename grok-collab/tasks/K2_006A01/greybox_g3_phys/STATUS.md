# K2_006A01 G3_PHYS 状态

结果：FAIL。灰模成片与物理、穿插、镜头技术证据已生成，G5 指定脚本未完成结束截图，当前不得视为阶段核收通过。

- session：01a1d495-2825-7cf1-bef7-dd49dc2db98a
- session 来源：本次 CODEX_SESSION_ID 与 CODEX_THREAD_ID，非旧 G2_PHYS 会话。
- stage：G3_PHYS；root hop=1，独立审阅子任务 hop=2。
- 范围：参考时间轴 24–40 秒，S07–S09，Blender 721–1200 帧。
- 成片：out\K2_006A01_g3_phys_L11.mp4，16.0 秒，480 帧，30fps，800×1000，H.264，无音轨。
- 成片 SHA256：043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a
- 工作 blend：work\K2_006A01_greybox_g3_phys.blend
- 工作 blend 最终 SHA256：6287ef7918a1236900429972d95a8a5d3269974f8ee53ac253ad84512b92cb3c
- 工作复制件起始 SHA256：b0f288932903bc92e86982678b711ffafc108e2e4eb6f98e6b447f6c6fc66ece，改动前实测匹配。

## 已完成与证据

新建独立场景 K2_G3_PHYS_S07_S09，保留原 Scene 与 K2_G2_PHYS_S04_S06，不改已核收0–24秒动画。24秒按L10→L11切镜，不创建连接步行动线；未渲24秒之前，未拼旧片。

成片使用斜俯视透视跟拍，48mm、向下俯角47.745度，英雄偏画面下方；独立ORTHO仅用于俯视验收图。证据：qa\camera_vs_ref.json、qa\camera_visual_review.json、out\compare 三张并排图。

22件已批墙门仅各砸一次：S07为058、059、060、061、DOOR_SINGLE_INST_002、054；S08新增055、066、056、057、065、064、042；S09新增043、044、045、046、063、047、048、049、050。全部位于所属镜头时间窗。DOOR_SINGLE_INST_001不砸。跨镜重复列出的054、002、042、064、065保持破碎。002在命中前补完整无贴图灰色门扇，不使用空门洞代替。

先显示完整源墙门，再由261块灰色刚体碎块崩开、碰撞和落地。Bullet 5子步、12求解迭代，短促运动学冲量后释放动态，随后烘焙逐帧矩阵以保证重放；原始轨迹保留qa\bullet_trajectories.json.gz。22件目标均实测球头接触，均有下落超过0.2m及地面高度碎块；部分上层碎块落在家具或其他碎块上，未把它们误写成落地。最后10帧253块位移小于0.08m，其余仍有少量碰撞运动。证据：qa\physics_events.json、physics_bake_summary.json、physics_replay_check.json。

双头链球从本工作复制件中G2_DoubleHeadFlail_Placeholder层级复制，保留两个球头；未用单头改名，未用旧G2/G3同名近似物。为覆盖冻结动线两侧目标，对链长和转角作逐次命中动画，接触距离由实际球头与目标网格测得。英雄和4个骷髅均沿用已载入C18网格。骷髅是单凸包简化刚体击退，不是关节布娃娃。

穿插：5个角色×480帧，共2400条记录，hits=0，保守采样胶囊最小余量0.025014m，F1138，G3_Skeleton_C18_4→G3_CABINET_FILE.002。每帧用胶囊轴25点与墙、门、家具三角网格BVH做最近距离及内部奇偶射线检查，并扣半采样间距。已砸墙从静态固体集退出，动态碎块不进入该BVH；碎块仍与地面、完整目标碎块和未砸墙家具发生刚体碰撞。证据：qa\K2_006A01_g3_phys_collision_summary.json及逐帧CSV。

冻结XY路线保持原值。为穿插为零，059、060、066的命中提前到本镜许可窗口内；末段F1184–1194沿路沿抬高Z共0.24m，未改变XY端点或创建跨楼连接。其余路径无局部XY微调。

C18已查D:\K2_AssetLib\INDEX.csv及本树work\assets\C18。破碎、救援、桶源条目无已导出可直接导入格式，使用灰模碎块和灰色救援标记。S09桶/链爆炸只留G3_BarrelChainExplosion_Anchor，不做正式爆炸、不新增砸对象。提取车辆保留R9_VEHICLE_INST_04，锚点(-2,13)；移至北侧道路仍待验证，未替换。材质无ImageTexture，无贴图灰阶。证据：qa\c18_asset_search.json。

## G5失败事实

严格运行ref\run_live_playback.py，脚本未修改，尝试1次。ffplay参数含-an -volume 0 -sync video -noframedrop -autoexit，实际可见窗口、静音、1.0倍、无跳播。日志记录480帧，末帧PTS15.966667秒，末次媒体钟15.97秒，启动后墙钟16.417879秒。

脚本要求媒体钟达到16.0秒且首截图之后再经过16.0秒才采末图；16秒成片自动退出先发生，抛出“实时回放及结束截图完成前，ffplay stderr 已关闭”。因此qa\g5_playback.json保持result=FAIL、silent_playback.performed=false，qa\g5_playback\end.png缺失。没有用解码帧或联系表冒充结束截图，没有改官方脚本或伪造通过。

ffplay PID30132已退出，exit_code=0；未使用terminate或kill。收尾时一次性检查该PID不存在，本任务新起的Python/ffmpeg/ffplay无残留；宿主Blender由runner管理，未杀任何其他任务进程。没有触碰RUNNING.lock。

G5有一个失败硬门，表现为performed=false和end.png缺失。EXIT仍列足28个check，其中27个文件存在，g5_end明确缺失，不提供虚假SHA。完整原因见qa\g5_failure_analysis.json。后续需修订并确认官方回放脚本结束采集时序后补跑；本阶段不得进入后续生成或拼片。

## 视觉软注与待验证

已查看三镜并排图、关键帧联系表、小屏联系表及G5首截图。两边同为斜俯视，但母版警局房间形状与参考规则牢房不同；碎块更大、堆积更密；S09约36秒下半身局部遮挡，上身和双头链球仍可辨。英雄高度约10.6%–11.7%，不是逐像素拟合。救援是锚点灰模，骷髅为4个简化刚体，未制作参考的完整人群与正式FX。

母版assembled与modules前后SHA在qa\base_sha_before.json和qa\base_sha_after.json复核。未写母版、旧工程树、007、KOA、SCN01或STITCH，未改CONFIG或Codex配置，未上传、发布或调用Seedance。官方校验结果以EXIT_G3_PHYS.validation.json为准，runner finally再次校验覆写该文件属于预期。
