# K2_007A01 L2 状态

- 阶段：L2 分镜布局图；结果：自检通过，待外部 runner 复核。
- 会话：unknown（本会话未提供可读取的 session id）。
- 母版前 SHA：assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297；modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399。
- 母版后 SHA：`qa/base_sha_after.json` 已记录，assembled/modules 仍与锁值一致；母版目录未写入。
- 工作复制件：`work/K2_007A01_layout_l2_copy.blend`；复制件内新增 `ROAD_NORTH_TILE_02` 及 `K2_L2_*` 临时灰模/2D 占位。

## 产物

- 总览：`out/K2_007A01_layout_overview.png`。
- 分镜图：`out/K2_007A01_layout_S01.png` 至 `out/K2_007A01_layout_S10.png`。
- 分镜表：`out/K2_007A01_shotlist.json`。
- tile 说明：`out/K2_007A01_tile_note.md`。
- 参考抽帧：`ref/frames_007/frame_001.jpg` 至 `frame_051.jpg`（1fps，覆盖 0–50s）。

## 占位清单

- 加人门：`K2_L2_GATE_ADD_01`、`K2_L2_GATE_ADD_02`。
- 武器图标：`K2_L2_WEAPON_ICON_01`、`K2_L2_WEAPON_ICON_02`。
- 尸潮方向/纵深：`K2_L2_HORDE_ZONE`。
- Boss 区：`K2_L2_BOSS_ZONE`。
- CTA：`K2_L2_CTA_ZONE`。
- 第二段道路：`ROAD_NORTH_TILE_02`，复制件临时灰模。

## 事实 / 假设 / 待验证

- 事实：参考片元数据为 50.83s、1525 帧、30fps、720×900；0–26s 为直线后撤段，26–50.83s 为 Boss 段；母版真实对象名已用于图例和 shotlist。
- 假设：总有效长度约 40m；第二 tile 有效延伸约 6.5m；尸潮可见实例约 200–380；x=14 与 x=26 为候选接缝。
- 待验证：镜头是否出台阶；正式门/武器触发器、尸潮实例化、Boss/CTA 正式模块和连续相机时序。

## 限制

- 本阶段只到布局图；未渲视频、未开灰模成片、未开 Seedance、未上传/发布。
