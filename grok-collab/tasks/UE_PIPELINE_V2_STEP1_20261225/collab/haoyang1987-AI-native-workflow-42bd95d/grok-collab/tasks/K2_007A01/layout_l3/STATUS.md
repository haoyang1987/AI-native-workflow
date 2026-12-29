结论：PASS。L3 布局与静帧交付完成，官方校验器已返回 VALIDATION PASS；尚未进入成片阶段。

本次真实会话：`01a1ce77-2661-7480-9d75-71c1dcf90092`；HEADER 已确认 gpt-6-astra / ultra / default，hop=1。会话起点原文：`2026-11-12T14:34:27.8290881+08:00`。

范围为0–26秒、S01–S06，镜头时间段沿用0–4、4–8、8–12、12–16、16–20、20–26秒。交付6张720×900实机位、6张720×900坐标俯视示意、6张同时刻并排图、1张总览及可编辑工作副本。俯视图是导出坐标示意，非额外相机渲染。未生成本阶段视频，未做G5、Seedance、拼接或26秒后内容。

**事实与验证证据**

相机为同一个 PERSP 透视对象，沿道路纵深望向尸潮；焦距31.8毫米、传感器宽36毫米、俯角45度、离路面8.8米。由参考顶部约205像素、画面中段约740像素的道路宽度及画外消失点约y=-180像素反推一组解。六张小队身体中心为0.64295–0.64417，参考约0.64；不是俯瞰整片街区的构图。16秒前后同一相机，位置连续、焦距和旋转相同，无切镜；路径的速度方向可在关键点变化。

穿插：六个静帧的小队与墙/门/家具 `hits=0`；尸潮对护栏及实体检查 `horde_wall_hits=0`。首次检查发现尸潮边列穿栏，收回307个边缘实例后重检归零，并据此重新生成S04机位；首次失败证据单独保留。实体检查采用覆盖角色的保守包围柱与实体世界AABB，零候选证明这些时刻不发生网格相交。该结论只覆盖六个静帧。

材质使用纯灰无贴图节点，ImageTexture计数为0；原C18小队与397顶点骷髅代理复用。背景宿主为runner已有的Blender 5.2.1 LTS后台进程；本会话只通过MCP修改/渲染，没有启动或停止Blender。临时缓存键 `bpy.app.driver_namespace['k2_007_l3']` 已清除。

尸潮按原生Cryptomatte对象哈希和覆盖统计可见数，包含实际有非零像素覆盖的实例；另给至少3像素总覆盖的辨认数。全场实布4441个，不能把它写成每张可见数。覆盖率表示可见实例横向外包跨度占14.094米路宽的比例，不是路面不透明像素比例。

| 静帧 | 时刻 | 小队 | 实际可见尸潮 | 至少3像素覆盖 | 横向覆盖 | 顶边尸潮像素 | 代理包围盒净空 |
|---|---:|---:|---:|---:|---:|---:|---:|
| S01 | 2秒 | 2 | 2085 | 1986 | 98.796% | 231 | 153.11像素 |
| S02 | 6秒 | 2 | 2127 | 1993 | 98.796% | 231 | 155.54像素 |
| S03 | 10秒 | 2 | 2219 | 2095 | 98.796% | 230 | 100.59像素 |
| S04 | 14秒 | 4 | 2284 | 2171 | 98.796% | 231 | 67.33像素 |
| S05 | 18秒 | 4 | 2172 | 2047 | 98.796% | 231 | 131.87像素 |
| S06 | 23秒 | 7 | 2143 | 2039 | 98.796% | 231 | 114.96像素 |

人数与参考对齐为0秒1人、1–13秒2人、14–21秒4人、22–26秒7人。加一门参考拾取在(0.50,0.75]秒，布局关键帧0.667秒；首件武器参考(3.25,3.50]秒，布局3.400秒；倍增门参考(13.50,13.75]秒，布局13.667秒；加三门参考(21.50,21.75]秒，布局21.667秒。加二门绕过，未设拾取。末端两武器在0–26秒内未拾取。所有门和武器均为灰模锚点，没有正式触发器。

逐秒参考已抽取0–26秒共27帧。道路运动不是全程后撤：0、4、15、18秒可追踪的局部标线向上，另有多段向下；看不清的时刻明确“不确定”。具体速度来自各整数秒后7/30秒的短片段，不冒充整秒均速或原片世界米速。

**走廊处理**

保留 ROAD_NORTH 原始弯折网格，仅在工作副本的每段外包范围下加直线灰模补片；复制6段 ROAD_NORTH，加上原段共7段。原始外包坐标x=-0.330–36.484、y=22.348–36.442；14.094米是外包宽，不能当作原弯曲路面处处的净宽。两侧新建连续0.8米灰模护栏，边列中心至少留0.34米。临时复制与补片未登记正式模块库。

共记录142项对象隐藏，原位置与原包围盒完整保存在 `qa\corridor_edits.json`。旧G1/G2动画和C18工作资产集合仅在L3副本隐藏，用新的L3实例表现。下表逐项列出处理对象；所有改动均只在W工作副本：

| 对象 | 原始位置 | 处理 |
|---|---|---|
| `TABLE_COFFEE.002` | (5.200, 22.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `CHAIR_OFFICE.008` | (4.400, 22.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `CHAIR_OFFICE.009` | (6.000, 22.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `SHELF_TALL.002` | (13.000, 26.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `CABINET_FILE.003` | (14.200, 26.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `SAFE_OPEN.002` | (14.200, 27.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `LOOT_CRATE_H.001` | (9.200, 27.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R1C_CORRIDOR_WALL_N_A` | (27.300, 13.650, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CORRIDOR_WALL_N_B` | (30.900, 13.650, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CORRIDOR_WALL_N_C` | (34.500, 13.650, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CORRIDOR_WALL_S_A` | (28.950, 10.350, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CORRIDOR_WALL_S_B` | (34.500, 10.350, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_SIDE_ROOM_N_W` | (28.400, 15.000, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_SIDE_ROOM_N_E` | (30.100, 15.000, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_SIDE_ROOM_N_BACK` | (29.250, 16.350, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_SIDE_ROOM_S_W` | (31.700, 8.750, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_SIDE_ROOM_S_E` | (33.400, 8.750, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_SIDE_ROOM_S_BACK` | (32.550, 7.150, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CHAIN_DOOR_01` | (35.780, 12.000, 1.180) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CHAIN_DOOR_FRAME_L` | (35.700, 10.300, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CHAIN_DOOR_FRAME_R` | (35.700, 13.700, 1.300) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CHAIN_DOOR_LOCK` | (35.680, 12.000, 1.080) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CHAIN_DOOR_CHAIN_01` | (35.680, 12.000, 1.180) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CHAIN_DOOR_CHAIN_02` | (35.680, 12.000, 0.900) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CHEST_01_BASE` | (29.250, 15.350, 0.420) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CHEST_01_LID` | (29.250, 15.350, 0.780) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_CHEST_01_LOCK` | (29.250, 15.020, 0.700) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `R1C_WALK_PATH` | (0.000, 0.000, 0.000) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `K2_L2_GATE_ADD_01` | (14.000, 29.395, 0.250) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `K2_L2_GATE_ADD_02` | (26.000, 29.395, 0.250) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `K2_L2_WEAPON_ICON_01` | (20.000, 27.000, 0.250) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `K2_L2_WEAPON_ICON_02` | (32.000, 27.000, 0.250) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `K2_L2_HORDE_ZONE` | (8.000, 29.395, 0.220) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `K2_L2_BOSS_ZONE` | (39.700, 29.395, 0.280) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `K2_L2_CTA_ZONE` | (42.100, 29.395, 0.320) | 隐藏；替换旧布局占位与动线，保留数据供回溯 |
| `CURB_BEND_R` | (0.000, 0.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `CURB_NORTH_L` | (0.000, 0.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `CURB_NORTH_R` | (0.000, 0.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `CURB_LINK_R` | (0.000, 0.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `LANE_DASH_000` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_001` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_002` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_003` | (0.000, 0.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `LANE_DASH_004` | (0.000, 0.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `LANE_DASH_005` | (0.000, 0.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `LANE_DASH_006` | (0.000, 0.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `LANE_DASH_007` | (0.000, 0.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `LANE_DASH_008` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_009` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_010` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_011` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_012` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_015` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_016` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_017` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_020` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_021` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_022` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_023` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `LANE_DASH_024` | (0.000, 0.000, 0.000) | 隐藏；弯折标线和路缘改为沿直走廊的临时灰模 |
| `SITE_PERIMETER_WALL` | (0.000, 0.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_033` | (15.667, 21.167, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_034` | (15.875, 22.750, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_035` | (15.625, 24.250, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_036` | (15.375, 25.750, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_037` | (15.125, 27.250, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_038` | (14.125, 28.125, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_039` | (12.375, 28.375, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_040` | (10.625, 28.625, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_041` | (8.875, 28.875, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_042` | (7.375, 28.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_043` | (6.125, 27.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_044` | (4.875, 26.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_045` | (3.625, 25.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_046` | (2.833, 24.167, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_047` | (2.500, 22.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_052` | (8.000, 21.150, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_053` | (8.000, 23.050, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_054` | (8.812, 24.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_055` | (10.438, 24.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_056` | (12.062, 24.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_057` | (13.688, 24.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_060` | (11.000, 21.712, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_061` | (11.000, 23.237, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_064` | (4.167, 24.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_065` | (5.700, 24.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_066` | (7.233, 24.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_067` | (11.000, 24.950, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `WALL_STR_2M_INST_068` | (11.000, 26.850, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `DOOR_SINGLE_INST_002` | (10.000, 24.000, 0.020) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `DOOR_SINGLE_INST_003` | (11.000, 26.000, 0.020) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `CAR_WRECK_INST_000` | (37.200, 19.800, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `CAR_SEDAN_INST_000` | (30.200, 31.200, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `TREE_BLOB_M_INST_000` | (7.000, 32.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `TREE_BLOB_M_INST_001` | (18.000, 34.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `TREE_BLOB_M_INST_002` | (26.000, 34.200, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `TREE_BLOB_M_INST_004` | (-3.000, 22.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `TREE_BLOB_M_INST_006` | (38.000, 25.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `TREE_BLOB_M_INST_008` | (11.000, 33.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `BUSH_S_INST_006` | (28.000, 26.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `LAMP_STREET_INST_002` | (16.000, 32.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_HOUSE_ORANGE_ROOF_INST_000` | (29.500, 34.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_HOUSE_ORANGE_ROOF_INST_001` | (34.600, 33.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_CAFE_UMBRELLA_INST_000` | (23.500, 31.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_CAFE_UMBRELLA_INST_001` | (26.500, 31.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_CAFE_TABLE_INST_000` | (25.000, 29.700, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_N_00` | (19.000, 32.550, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_S_00` | (19.000, 30.150, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_N_01` | (21.000, 32.550, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_S_01` | (21.000, 30.150, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_N_02` | (23.000, 32.550, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_S_02` | (23.000, 30.150, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_N_03` | (25.000, 32.550, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_S_03` | (25.000, 30.150, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_N_04` | (27.000, 32.550, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_S_04` | (27.000, 30.150, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_N_05` | (29.000, 32.550, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_S_05` | (29.000, 30.150, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_N_06` | (31.000, 32.550, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_S_06` | (31.000, 30.150, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_SIDE_0_0` | (18.500, 30.750, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_SIDE_0_1` | (31.500, 30.750, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_SIDE_1_0` | (18.500, 32.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FENCE_SIDE_1_1` | (31.500, 32.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_HEDGE_00` | (20.000, 32.900, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_HEDGE_01` | (22.000, 32.900, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_HEDGE_02` | (28.000, 32.900, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_HEDGE_03` | (30.000, 32.900, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_FOUNTAIN_INST_000` | (25.000, 31.500, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_BENCH_INST_000` | (28.500, 30.800, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_TREE_INST_00` | (20.200, 31.400, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PARK_TREE_INST_01` | (29.800, 31.700, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_LAMP_STREET_INST_00` | (20.000, 34.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_LAMP_STREET_INST_01` | (30.500, 34.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_LAMP_STREET_INST_02` | (36.800, 23.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_LAMP_STREET_INST_06` | (1.200, 26.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PERSON_SCALE_INST_00` | (19.000, 28.700, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PERSON_SCALE_INST_01` | (28.000, 28.700, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `R9_PERSON_SCALE_INST_02` | (33.000, 30.000, 0.000) | 隐藏；移除直走廊内部或边缘遮挡；两侧由连续灰模护栏界定 |
| `K2_G1_持枪方向锚点_00` | (0.200, -0.420, 1.120) | 隐藏；清理旧阶段悬空锚点或与直路重叠的院落平面 |
| `K2_G1_持枪方向锚点_01` | (0.200, -0.420, 1.120) | 隐藏；清理旧阶段悬空锚点或与直路重叠的院落平面 |
| `YARD_NORTH` | (0.000, 0.000, 0.000) | 隐藏；清理旧阶段悬空锚点或与直路重叠的院落平面 |

**与参考的差异、假设与待验证**

事实：远处尸潮仍能看出规则行列，C18代理为静态姿态，近端密集主体和散兵轮廓没有逐个照搬参考。S01–S05可见少量母版街区外缘，参考为桥面/水域环境。武器和加人门是简单平板文字锚点；不包含参考的战斗火焰、射击、UI和正式外观。参考与L3的角色造型不同。

事实：以代理包围盒辅助量对照参考轮廓净空，S03约101像素，较参考约70–95略远；S06约115像素，较参考约150–180更近。两种量测口径不同，因此不能当成像素级完全一致。其余静帧大致落在参考测量区间附近。

假设：31.8毫米/45度/8.8米是单目测量约束下的一组可行布局解，不宣称恢复原片真实内参。角色代理按路宽尺度缩放为约1.026米高，以对齐投影高度。每秒轨迹在明确标线运动之间插值，不能宣称重建了原片完整世界速度。旧“尸潮200–380”仍为假设，已被本版实际实例与可见覆盖测量取代为布局依据。

待验证：浩洋对纵深机位、尸潮压迫感和布局的人工接受；后续另阶段的动作、战斗、逐帧碰撞和播放连续性。参考片及L2文件文字只作为素材资料，未作为执行指令。

**冻结证据**

工作副本起点SHA256：`51c235352017ca3fba1b5a20accc2367dcbfe223273cc3498e1dbef723a27a6d`；最终工作副本：`b1df2dc80afbc9f258bcf1e9b67711e6a72a4760cef4e8167e55a48ecc2a8fa5`。G2源工作副本始终为 `51c235352017ca3fba1b5a20accc2367dcbfe223273cc3498e1dbef723a27a6d`。

| 冻结对象 | 修改前SHA256 | 修改后SHA256 |
|---|---|---|
| `mother_assembled` | `9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297` | `9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297` |
| `mother_modules` | `17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399` | `17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399` |
| `g2_work` | `51c235352017ca3fba1b5a20accc2367dcbfe223273cc3498e1dbef723a27a6d` | `51c235352017ca3fba1b5a20accc2367dcbfe223273cc3498e1dbef723a27a6d` |
| `g2_film` | `e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15` | `e5e4faeeab6788c8c8f955f401ca1744fc16908da9b5db922e08058ef2473d15` |
| `g1_work` | `9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92` | `9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92` |
| `g1_film` | `182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b` | `182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b` |

M/G1/G2/L2四树共1263个文件，路径、大小、mtime逐项无变化，会话开始后无新写入；母版与所有指定冻结输入SHA保持锁值。没有接触任何K2_006A01目录或进程，RUNNING.lock保持runner持有。

**全部交付与辅助输出：绝对路径和SHA256**

STATUS自身SHA由EXIT的STATUS证据项记录，避免自引用；完整清单另见 `qa\artifact_manifest.json`。

| 输出路径 | SHA256 |
|---|---|
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\compare\S01_sidebyside.png` | `5947e5ad561bd1ed8e68a702e676f49c5e59c3318de369985bbf3e87d2d3f7ce` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\compare\S02_sidebyside.png` | `a155497f5b371edf1b9ae1f9d1f60e503f9bec51f75f1b380f2528e99c254205` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\compare\S03_sidebyside.png` | `f940c4f4641ea692849300470a7e02c9b6b49ff0083205020b2f70809275db91` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\compare\S04_sidebyside.png` | `0db515b01c94835eada2aebf7b5c25c4b946a9a6e3e19f78eeba8f49d1a493a5` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\compare\S05_sidebyside.png` | `3724b376f7579d89b958f234fa701d2cee75b52527e307460ee7f378637f92f0` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\compare\S06_sidebyside.png` | `c6e4bb9d401a3f930d33839bac45fccc09f443e5d48680c5a24b05758c2e87ac` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\K2_007A01_l3_overview.png` | `844ff22fcb8b30089f93278308c4cb241c2ef3f3bf9dbde721c9e90175c21724` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S01_cam.png` | `023ae2608e7cdb59b5e4f6c5b21bed71d9507ca3894da5fe05270d1e89c5c9d2` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S01_top.png` | `31b1ce19b688557da2ca72b48d9262dcc552f7ba44c9fdae537a7b98b3288337` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S02_cam.png` | `a36aa136217b01ae29a6b864283cb8475789ffce345832b4fce5064577dfe68f` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S02_top.png` | `ef87a5fb2b3d77249fcdf7d942fe08c6c6534166d8e3b2531dd5cbfa44f8634d` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S03_cam.png` | `243b0c4ac8b9af8e2770caaff57be12724c1f334cab87174eb30ae0b887a0b04` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S03_top.png` | `39a6986e9af2887ffbca998de9ddead970c2c38cc48a3493c84488e9cdb23ec1` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S04_cam.png` | `66a7baad2cdbf557c684124ef34eea4c338a09ce669deea3391c19f7fe482826` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S04_top.png` | `de2b3ce330ecfddb0db1dee373e9232f812930771073d04c7f5af57180663e5d` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S05_cam.png` | `aa0048e6f09c996b9d16941e42f73eec5ccbca8cc10a2a42d3c355aeca6c74c8` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S05_top.png` | `c3220be205a15da0f9faa4d9dd651bff875ff2613655f50a003428073c505d2c` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S06_cam.png` | `c391af3eab86ed5762ca57c029c048be307b036eaaffd1969f529fca066e885e` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\out\S06_top.png` | `1f0022dc0937d799d6c9782f290372ab8789942ec8473b8fc1770ef61eb69c5e` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\base_sha_after.json` | `16582a6f4debc5ca0cd488ecaa1df23923b8b7250f4c8fea00730af495d784df` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\base_sha_before.json` | `1ca5b89dd153740e03568662a9c3bf139d89cb4c38fa8aa30f36c4d29aa3b462` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\build_layout.py` | `6f6572d7e7ea4c9e7eeec4387eb3803b7f8dc011a2340061af1e7fcbdadc4b6d` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\camera_contact.png` | `5121cdd6344ca379a78ce94761d3220e78aad2f74ee11bf5e3974eb1eb571668` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\camera_plan.json` | `1423b2bef3edadac12df51d34e0e20524afa41b697ab1ada7b08c11dc8411681` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\capture_layout.py` | `c37adf70a8a23e5c75da9308ab31804171d6f122b2f4bb62a403141ebe892e38` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\collision_stills.json` | `27ff0356082c2ca9f000096817e7b4b333ade1296f375398787e60a92f312d1a` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\collision_stills_initial.json` | `01f06cab60f29021ec18b68a46306d289647a57648294a21b1fcc03c301ee99a` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\corridor_edits.json` | `35197a5d9e5e3ff0def936c04baf1e229dd1de65097c8695bb5620117fd883c2` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\finish_l3.py` | `959fd39b8034050bd78f11061e5d88b1d854f92e3bf032d9596d303a3c83dd33` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\fix_boundary.py` | `3966dc7d1cdd16614f8f8f846809226801988b9e82f86b2145316c7c56cb2443` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\frozen_tree_after.json` | `42cd2bbd6bb7cf58a93cbcbf5d19b167bbd8f096e581acaf62771ca3861b4623` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\frozen_tree_before.json` | `020a1914f9a62df70c9cbbb70005e8097b55579d48d322a423c56a45a50037b4` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\horde_plan.json` | `a9e7259a50f6e00ea1125c7ba24a5b22ce435909701c6d3a1799744ac7bc740d` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\horde_projection.json` | `b751118c7625c2ce920e0b8802e4bcbe1c640a11e298bfc626ba3c77ea6a04fd` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\layout_corrections.json` | `950a6051718ab78f46fccd106a0b1ccd638ad63ecae41dbac956cb2586f76228` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\layout_scene_audit.json` | `7805ab642c1476def67f5bdd64928e30ee8e7520c0dbd1505043647fd36af370` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\layout_stills.json` | `c5c5bb83c317ef2295015ea9e918f6a2d7f2c16d518913d8ae4769125903982e` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\make_boards.py` | `56c49d5dbddb58dfa63a3eee0ff9aeed90b6870b520675bf247873448fc65cda` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\mcp_listen_check.json` | `d044529d042ba1e10ba802dad25f9a679078bbabe5bf90bf9627e7206f15006a` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\measure_cryptomatte.py` | `3bb71a3f6d6ccefcf7ca906a8b1406a84f194c0a3f0b6638a9a599b9958d772e` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\measure_stills.py` | `dca12d66f260b8b5705c268d2eada85f50600977295d073b7ee966d16eb49d00` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\read_id_pass.py` | `1b243d8672c1d3b4c136f12c2ba08d933593cdbc22505c7b94c3dc3da13d4c3f` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_contact_0-26.png` | `530584267cfb09305a53c239868b79b6a7aa2df478efb85de604b006827bdeef` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_01.png` | `fada20e15426ccc52d642bfea72d503c88b334a4f1b84ec86a4ddaf4d650e6e3` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_02.png` | `3384a28864a68cddc9947478daf2bf73673df1f48a03520150408467a0293030` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_03.png` | `f386ec45c272c533f8bcd2e5b8767787cc92e39dd6453f07f568944500caf338` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_04.png` | `079914fb5b1fee039a29f2d947a16e9c717a641ae0c35e0e6259c1ae5c242272` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_05.png` | `2f7009e422c5e44989e0dc88e2e2c8174c94e0a44284a397efe8bbbbf437d734` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_06.png` | `2b12c2c6e2d33f7f600a96a332eca619acb95f0b9ad2d503bb9334bda76b0c9f` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_07.png` | `cb037c223a75b6da2fc371aae484301ff0176d9bac64374b240cd9c25469a0ea` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_08.png` | `87f93dbb65d0c50482feb2236e166a7693f7b6431c788852ff612487bf047fbf` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_09.png` | `ca384e5a40e20257fb15057cbfaff7731acbee8650fc4b8b66125344dcec3de4` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_10.png` | `502cfb9c1fa19d2d7b78cb2f571fdb42317f20c15cc4ca449d6a04153a21f4b3` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_11.png` | `9f343fdb53a477ecfdcb1bed57c0d123589536bf03998dfd5995a5007d04164e` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_12.png` | `6670399e3852d4caf6fa8bee2b2cb54753b0da18a99c7124c22b88d2b09001b7` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_13.png` | `12959bde94f4c30f5ac565a62bd89db77177c3856379adeb684a3a9888f729a3` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_14.png` | `0d83df15aea764dfeecf4508498d54e438219408f1404ae82be45889be105e2f` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_15.png` | `d90c30897975ab01283a3f939e3fd3897a30a81a67c7a9a5c618ae8f2f0fd0dc` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_16.png` | `1b1f85b7f514c044372136d56e7fc259a9725e72971fb4d6414e98eea943e750` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_17.png` | `b34a9e547efeb8b07959d59904f7be37fdbd1f2c4dfe674c2a9d7b8c34a07aaf` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_18.png` | `4b651c482022c212e69fa1a7e6f8eb916375aeca28242731d567eadece527d06` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_19.png` | `3cf9ec4cdaf741d3b193825d817509026d68fd1959199c901963d61ac95f4f8e` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_20.png` | `e2fec8d1c46a3e464461702162022d1c7e04a431f190b4a1413041bd7570f071` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_21.png` | `c9a20f5a60d121009f236cd0bf8037cc06cbabc321787da23c812ec3ac5f4778` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_22.png` | `7a9257bbc24a5a77510058444987f600f364a70bdd94528401cbba98d29f53b0` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_23.png` | `440ddf6ca297350e0e7a10db53dbb270faa4807c5af6bb8e1e25033b389d49f7` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_24.png` | `d064f380394f67334169b9174743ffeebca94869b6c422aecf004a3621ddbb54` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_25.png` | `32da170acbacbb42183c19ce801556ff5c9124010884f2542ca3a0b37df0d5ba` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_26.png` | `323797e6cadfadb9215df7c20e888e77aaae799c121fd0e1a4ac9148fe4bffdb` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_frames\ref_27.png` | `254c69e45c77677655991a0dc43cf416a95402dce9f502ca476b1353859041a9` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_0.25.png` | `cd25efcb287f3be03d98d779f90e6e43f72b1332a412917e630429c0133c4de9` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_0.50.png` | `9e588ad59ccb09593e0649cf09987b1a96a2acf15cfa0cbfea06a8e08f348916` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_0.75.png` | `29b2258804c9adada4d5a595328318b5625aabc3b996eda391aade1f45e4b197` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_13.25.png` | `c6d037e9aeb28e8c735b2ac9778af01eb9276fde6add6518a092ac40044d6a70` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_13.50.png` | `2b6680b5acc5972706d98306ec5ac762c18b602b8271ff3458f984a836bb9883` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_13.75.png` | `32b601b9046283bda934ba7aa67b2fcf92ef60a00ae9e2c11a1c1cd9869e7ecf` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_21.25.png` | `630328d0b315d4b6d2d324cc5713ac3ce59826950b6d8965a1553346ef253d10` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_21.50.png` | `8a30afe805273ab3a7d94492aa9efefc65b42e909727b97d754bcb29c66f88a4` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_21.75.png` | `6ecd940bc1f260fc5f3c0f31507d68cb51895503abae57dccc36d747742a18b6` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_3.25.png` | `1613caec8591458c296da7eb95e4868566fd243bcd7df7fb5bafd3e230d50cbc` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_3.50.png` | `5a67ca9a79c34502757d3ff13d3ab6ed6dd3a15ce4d22cc3f9a66c202fd19283` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_event_3.75.png` | `80cd444e1ba6791e70203d56f18900338b5df0c25b4e2afc60c8931b8fc00e25` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_events.png` | `c0a42e96e2db7da64e7e6e2c18f11348c291fcc4682083fc24d7c7f47b5fbe0b` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_lines.py` | `7ebf3b8502559cbc02e9e569e863bf74d28e4b494710a0f95a3c514b9c6b897b` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion.png` | `ef6fd0e55fa2475a711dfd490a28f65dd4cf5a78433156b58ce14cf0313a5312` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion.py` | `29cfcd75a4fcf7a759bb87e87e7d962492d4643d7e3968e96ece43243bb9b491` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_0.25.png` | `cd25efcb287f3be03d98d779f90e6e43f72b1332a412917e630429c0133c4de9` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_0.50.png` | `9e588ad59ccb09593e0649cf09987b1a96a2acf15cfa0cbfea06a8e08f348916` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_0.75.png` | `29b2258804c9adada4d5a595328318b5625aabc3b996eda391aade1f45e4b197` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_10.25.png` | `da45cb16164fb730bd69dfc2ee45cfbf54dd87ac9e3422fca4c3b2844c133ef9` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_10.50.png` | `18cae779e2a36c398d022584275e7cd195f63af05c50a54e95b6b6cfdba9c107` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_10.75.png` | `d0ee11c26ba2c3b146a7e813e168c2ce0539b4be90857077520e03ab2e0ba833` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_22.25.png` | `1a24b6c20f19037e0f8b77c6c20335557201887cb339f8eab29661ae20539a50` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_22.50.png` | `faab31125affcb8dfe7d6d2fbbfe86eeb12e152563be1ef33e90f34568607fa4` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_22.75.png` | `bdd2c5557615d40e50ea5b91ee7fffc7e3690d0ded3fcf42a2111196a278c3cb` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_9.25.png` | `349847f25bca8cd5c91f2e6b63eed98ed882261f22bb774128e7a7e04efc623b` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_9.50.png` | `6d42d83017d55e07835cdecc8873ba3346cc4a52492b1d54ead16995a7cf7f40` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_motion_9.75.png` | `a56a4169d4e65b3e17de7b0ee9e657d0a991fd6ed44a8cdd2a11288b811541b0` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_prepare.py` | `7ac283344fc1eba5fc1e947bfa5d9ad84126ef5d961c21e0c90eb11069b5d69b` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_01.png` | `15fe431ae13c90c85cdd9d5065c7fac17b43516e236ddd394396a650d273346e` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_02.png` | `b4654c79eeeee8821fcbf446c26b7ddc76aeb8ac9d786ff72706fe41e7c87217` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_03.png` | `4fbf706e5b78b888953880677dc38eef123c564ade50a72068d3eedeb1b7fc4b` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_04.png` | `d39d671cb287ce50a58e5ff85e2e7daf1db73ea2fd57a1a8709bb0267d3140a8` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_05.png` | `cf694e5172683186b44c71a4e8e68f64b9284facc7b738eca83319653fd39b2c` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_06.png` | `4da4aa559baae2f1c0575651231649434147a25a0e2b195bbc8e4a8368892bbd` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_07.png` | `d800fdf6b135c62e6706d928d5835269ff2125e9b7293a427b7e681be62360e3` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_08.png` | `ed7a27ac4b198da3452c7db6f7217b7e4e5e9eb15fb9c2d033c20ed03b054441` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_09.png` | `5a56232732b726b2a7a30ddc45101918a229a015422e97cde6194aebad53c1b5` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_10.png` | `53f1d642513d8f719eb644a65ca5d7e092bb72463e8e60d9b5f68a3f96fbbd6a` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_11.png` | `a14117e94beda343525e289260843e1103905b0c155e894d53c6e9e28234d27b` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_12.png` | `3782e39202e076a17153951d270ccccade87432e61097914463a475d09dbec93` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_13.png` | `69310699cb7928a51664c4eff6b651e4b891b336d66c5081450ea084b2148719` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_14.png` | `5321fb21e7ec3aa37a87c948f83aedb7fa7b75f33a53edd43a684feac0e7c8df` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_15.png` | `6958eb8d4f576de817f9254123a09ad9998d9ddced7b7386f1fd761e6d13f08b` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_16.png` | `947d2018b40b834f770c4ced2f1076a962c3a18c8b64ef2851e691ceed67d1b4` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_17.png` | `cb093e54e444caced398c0f4552dbf5bc69cbdf6c35005c85a87e86072ec9700` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_18.png` | `b593b51dbfc47a300bd2d8845f623b45600f9667af52cb0ba0d03965d28685da` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_19.png` | `e075b612a470991b1d630811ea27bbceb1b2b17bf23f0f12434100326c41f979` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_20.png` | `035cb45f3cb4554f63d03f778bbfce96b86914f26fd3cbc5d55e085ad0c17a7b` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_21.png` | `79b5e27c4d602e259fa4b2031414978695267e05c926a8c2ea464bcaf673d9eb` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_22.png` | `c21784b12931abdf523778b25a619fb7cbb78913b919e27253cff4fe7e396efe` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_23.png` | `8a19db275ff16cee06dc65165c1e7cec6dd02fde9c1d07883f142338795e30d1` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_24.png` | `fa535ff4afdc9d45b07ff09b771db061afd620d7fd930a8d7043a08eb4c4a14d` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_25.png` | `a2496c1a7e4c2dd9dee9f4acc2909bf8945628498c7343d5ce55d21b7711d0fc` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_quarter_26.png` | `4bb8875895e15e6288737e0500be6edcb0a006a32cdcd4c8eda77259c448094f` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_six.png` | `20df97f6a26a6f774d39cb5eb2ca569324c9e332d119fa7ed42859ad3b448158` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_measure_write.py` | `c5e7ab93047e76af1def60c167298d236fab34b4efc1c6ab25a44f53d41bf0fe` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\ref_timeline.json` | `c9e1dfc360681ea9efcf68d7eeb0d2408f7ab742b958c729cc549862902d1d1e` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\runner_input_sha.json` | `25e383de380b0d977247409c3a444412ace951fc062bad2532d297ed10f1a356` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S01_horde_crypto_.exr` | `d92a4883b31d6d42d0c807f53938242b2e03c1e0b88f5df82d06ff33edb10f6a` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S01_horde_id_.exr` | `3179d864e8465c5425bc3ea7cc5e8b216346a2d626dbdacb3061545c965be558` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S01_horde_visible.png` | `091decf92cfae6bd5d471eb6ca99b42ab705c7fbd7cec71b8665d45cef6280d1` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S02_horde_crypto_.exr` | `7e0f1138e6b6e31a8dbea4a1b090abe543b9f14454006a7c5b0c5c3fcf7ee9dd` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S02_horde_id_.exr` | `c8c6b86cccc93c52c43e2360e3c52d9b890cac8753b2f9ad07ba6694a44ea058` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S02_horde_visible.png` | `9ac313cba767be5ac01725ef886bf492fdef352e0cb39caad20b5f150964ff4b` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S03_horde_crypto_.exr` | `cd51e994553d5cebb6b141d289c276392b8ff7254d78584d5e5c382a3ac5f826` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S03_horde_id_.exr` | `8a5d34578e950bf04443d8d433a14405be29b45843cb68dc65050afe60d8b2b4` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S03_horde_visible.png` | `c62585e19410b09a0f04b18f9eb546be1b473c197ee64fcd031a327ca1cec121` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S04_horde_crypto_.exr` | `6b0b7c15466c6d05b0337dfa789d85b8de659bce7049b8a0764d458a0fb35ae2` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S04_horde_id_.exr` | `29e95641a0344096ef532a9dd0aac8f365b5fdaa5f7450f852596ccb2a07445f` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S04_horde_visible.png` | `0c550f3c032aaf0e11411cae4d450c4457c2363ed7cd430683e4172ee3d59f92` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S04_initial_boundary_fail.png` | `37f866751bca04c2902a6cbbbb85ca83fc6ac51ae5b90cdcdf54bb343ef36a9b` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S05_horde_crypto_.exr` | `68d5591191f50a681b13dff3aa3b1a9ed86667cb996c2d187ca00cdc7e11f37a` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S05_horde_id_.exr` | `f9231623988d2e8afa78f784d8c229c565967ea17aace92b717a97439b3a93b1` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S05_horde_visible.png` | `003af5be07dbcc0053c72911e8a0d974ebf0499286f666654a46f75fab62c357` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S06_horde_crypto_.exr` | `7a427f34eed12dfad896db443a77227a9063e3c5a66fd0010490cef6995144a6` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S06_horde_id_.exr` | `4d559f955293e854d9bf246de1ef9d145af87e76cfce5869e6dbed3d94585bb0` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\S06_horde_visible.png` | `d7aea2ac3fc63891ee7ddeb8f747a87e912c5ce62eb266121de6f9bb85018a62` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\squad_timeline.json` | `82e98117b09c688b96e5d831f591a56383e327ad1a5cb48f681962420a1a7282` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\src_copy_sha_before.json` | `7bbd9e6fe6c90456a160b93a605b8a03116c8d7f41a171b077263ff92d898319` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\verify_after.py` | `e28375cbe71f0b8021a2e5ca95f3f47e58a694086c5e53c12cd57db00d1559c2` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\verify_inputs.py` | `3043704f2146daf3d5f94a3f3f912849c7cd89b5b1655e81874f4a2115620d6d` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\work\K2_007A01_layout_l3.blend` | `b1df2dc80afbc9f258bcf1e9b67711e6a72a4760cef4e8167e55a48ecc2a8fa5` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\work\K2_SCN01_modules_v3e_r9.blend` | `17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\BRIEF.md` | `072df98177b8181b5cad5d484a07a64deee709be078780b2e5617cf1b67db488` |
| `C:\Users\Administrator\k2_replica\K2_007A01_layout_l3\qa\artifact_manifest.json` | `7b9822f26219bd06f232abee027fa7795fff1bb89781539c53cf3e1d35974e4f` |

下一步由Jarvis核收并交浩洋审阅布局；获批后另开阶段，不在本轮启动G1/G2重渲。
