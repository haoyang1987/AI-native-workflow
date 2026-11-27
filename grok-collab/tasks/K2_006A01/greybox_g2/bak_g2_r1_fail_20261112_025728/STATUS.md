# K2_006A01 灰模 G2 状态
结论：G2（L10，9–24 秒，S04–S06）已完成并通过本阶段机器门。H.264 片段、逐帧穿插检查、俯视动线、镜头对照和 G5 review 均已生成；母版与 G1 只读锁在前后保持一致，工作副本已保存。
会话：01a1cbc3-a448-7071-89bc-248609622149
阶段：G2；范围：L10，S04–S06；未渲染 L11，未拼接 0–24 秒，未调用 Seedance。
规格：15.0 秒；450 帧；30 fps；800×1000；H.264；无音频。
穿插：逐帧 BVHTree 最近距离检查 271–720 共 450 帧，hits=0，最小净空 0.358 m。
失败计数：0（交付门失败为 0；3 次 MCP 设置/兼容错误已处理，未改变最终场景）。

## 输出与 SHA256

- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\K2_006A01_g2_L10.mp4 — 1b8ad5b70aad47d21e104c292d07461db89392d15869214ab0391c46a27323cb
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\qa\K2_006A01_g2_collision_summary.json — cbad016b518c7d957deeaccf198e27b15ec9cdca9d278311d2772bdc3d933288
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\qa\K2_006A01_g2_collision_per_frame.csv — 50be5e942b1e9b93386a888730bbb00f79b6fe423d06bc3a6cefc8b74ebdde10
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\K2_006A01_g2_top_S04.png — d04b2eb28e4c6cfedb269c34f57b7c1b64cf5ad8be0c29ffd336e9538bb619ca
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\K2_006A01_g2_top_S05.png — 65290f008417d5d85513986fd526396d024bb999f784cbfa6960baaf212ce36f
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\K2_006A01_g2_top_S06.png — 4b9df37805f5544828a09645e279885f509dd18f3978d1348ef196ffcd78cbae
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\K2_006A01_g2_top_overview.png — 4d692fb35947e1e2897caf62715076a5c5abc91f79892818aa3f7e757da9fd44
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\compare\K2_006A01_g2_S04_sidebyside.png — ea0adb88692d3f5c3b84f5bdb0e9d01c904fa2cd261e716d3a8e369248cf30b6
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\compare\K2_006A01_g2_S05_sidebyside.png — a859af529c9c9d61d5b7a7bb1209e7d747f87c91c27a09b81fef6577e52f22fd
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\out\compare\K2_006A01_g2_S06_sidebyside.png — c9273ed506cb7fac9422c2a719b2a34994699854a6193db45f7b1f0579ed6bf8
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\qa\greybox_review.json — c81fde6e9d4a61f98e9ce0cedf19105861669324a414e7a498165ecef861e2d1
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\work\K2_006A01_greybox_g2.blend — cc1dc6758047debbaf0f1a4b5b0bf5784d3a7cadb140ea357e223518eb8e0991
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\qa\base_sha_before.json — 261d0df389f523c013d9980a1b7fa4ce64f7f1aa84d24ca4291ab46990b2b1a3
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\qa\base_sha_after.json — 9bd720a146f919632c2e2c79563f851afbfea1cd9332f11b87dbf10a538eba40
- C:\Users\Administrator\k2_replica\K2_006A01_greybox_g2\qa\mcp_calls.jsonl — 37ac5dacdf37823772cadc8363fb4149f5853d884304adb60adf81daf06c5bce

## 哈希锁

- qa/base_sha_before.json：全部 17 项与锁值一致，overall_match=true。
- qa/base_sha_after.json：母版 M、G1 blend、G1 mp4、G1 EXIT 与所有锁定 ref 仍与锁值一致；仅允许变更的 G2 工作副本从起始 SHA c3f165efa71221a7d5f5846c23b965216292531010b311a44a6003e344b6d2e3 变为收尾 SHA cc1dc6758047debbaf0f1a4b5b0bf5784d3a7cadb140ea357e223518eb8e0991。

## 资产

- 事实：在 work\assets\assets\C18 查到英雄/骷髅等复用资产；按文件名检索没有双头链球或双头链球锤。
- 事实：未把 G1 单头道具改名；已创建 K2G2_DoubleHeadFlail_Placeholder，由灰材质手柄、双链段和双球头组成。
- 事实：S06 继续使用 R9_VEHICLE_INST_01，位置 [39.0, 20.5]；R9_VEHICLE_INST_00 未替换。

## 镜头参数

| 分镜 | 帧窗 | 相机中心/高度 | 正交尺度 | 动向 |
|---|---:|---|---:|---|
| S04 | 271–390 | (28.5,11.0,22) → (29.2,11.7,22) | 12 | 东北 |
| S05 | 391–540 | (31.0,13.5,22) → (31.7,14.2,22) | 12 | 北 |
| S06 | 541–720 | (35.0,13.5,24) → (35.8,14.2,24) | 13 | 东南 |

## 关键帧接触表

- S04：英雄 [27.0,9.5] → [29.0,11.2]；R1C_CORRIDOR_WALL_S_A 在帧 346 切除。
- S05：英雄 [29.0,11.2] → [30.8,15.0]；R1C_SIDE_ROOM_N_E 在帧 435、R1C_CORRIDOR_WALL_N_B 在帧 495 切除。
- S06：英雄 [30.8,15.0] → [36.2,12.0]；R1C_CORRIDOR_WALL_N_C 在帧 585，链门/两段链/锁在帧 645 切除。

## 已知事项

### 事实

- 9 秒接缝按切镜处理：S03 末 [18.5,10.5]，S04 首 [27.0,9.5]，未造跨实体连接路。
- 所有新建材质无 ImageTexture；L10 既有灰材质节点为 Principled/Output。
- 俯视图路径仅穿过所属分镜允许砸墙对象；S06 皮卡朝向未改。

### 假设

- 胶囊半径按灰模英雄宽度取 0.24 m；碰撞门以逐帧 BVHTree 最近距离和净空判定。
- 镜头在分镜边界采用局部关键帧切换，段内按批准 move_dir 做小幅平移。

### 待验证

- R9_VEHICLE_INST_00 朝向是否更符合参考片，留待后续评审；本阶段按指令保持 R9_VEHICLE_INST_01。
- 双头链球为灰模占位，正式资产/碎片/特效由后续阶段决定。

## 交付边界

- 本阶段止于 G5；未调用 Seedance，未上传、发布或对外发送。

