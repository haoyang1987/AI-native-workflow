# 已批运行键说明（37 个子集）

- 来源快照：`inputs/CONFIG_APPROVED_SNAPSHOT.json`
- 快照 SHA256：`90f61c67fe504c87a9a97a12175599a48a90c1f75df4ec43c38de57ec270862e`
- 37 键子集 SHA256：`6692bf2eeac58582bce9ae276c38056c47527b664e3a574d97722a8a1259a096`
- 规范化：UTF-8 JSON，键递归排序，不转义 Unicode，无空白
- 快照中不计入本子集的备注键：`limits`、`not_runtime_config`、`technical_values_to_determine_inside_approved_bounds`
- 本阶段不得改这些键，也不得在技术说明里把它们写成待改值

| 键 | 已批值 |
|---|---|
| `approval_attachment_sha256` | "6c33a3b99d4f387011d025bbbd3a904d1a8c329371c838ea624b4173564c9ee7" |
| `ball_mass_kg_per_level` | [2.8,2.8,2.8] |
| `ball_radii_m` | [0.34,0.425,0.51] |
| `ball_upgrade_coin_costs` | [10,12] |
| `base_old_values` | {"hero_speed_mps":2.25,"ball_speed_gate_mps":4,"old_wall_impulse_gate_Ns":1.15,"gravity_y":-12,"solver_iterations":8,"max_ccd_substeps":2,"ball_ccd":true} |
| `base_player_damage_prohibition` | false |
| `brick_capacities` | [8,12,16] |
| `brick_deposit` | "可部分交付至本级所缺；不一次跨级；满级拒收" |
| `brick_per_wall_unit` | 3 |
| `coin_per_skeleton` | 6 |
| `coin_purchase` | "足额原子购买一次入圈一级；不足/空间不够/满级不扣" |
| `death_drop_system` | false |
| `debris_lateral_displacement_target_m` | [0.15,0.45] |
| `debris_pickable_after_seconds` | 0.4 |
| `debris_settle_target_seconds` | 0.6 |
| `effective_chain_length_m` | 2.16 |
| `effective_chain_measure` | "handBody握把锚点→ballBody球心的串联总有效约束长，不含手臂reach/球半径；节数待技术验证" |
| `encumbrance_speed_penalty` | false |
| `engine` | "Three.js + Rapier 0.19.3" |
| `fixed_dt_seconds` | 0.016666666666666666 |
| `follower_distance_m` | 0.83 |
| `freeze_existing_baselines` | true |
| `input_fields` | ["x","z","swing"] |
| `pad_confirmation_seconds` | 0.7 |
| `pickup_radius_m` | 0.65 |
| `player_hp_system` | false |
| `refugees_per_room` | 1 |
| `rescue_count_requires_base_arrival` | true |
| `rescue_trigger_radius_m` | 1.1 |
| `rooms` | 3 |
| `skeletons_per_room` | 2 |
| `task` | "T-3" |
| `unique_wall_units` | 12 |
| `version` | "006-v0.3" |
| `visible_brick_layers_max` | 6 |
| `warehouse_count` | 1 |
| `warehouse_upgrade_brick_costs` | [8,12] |

## 不在这 37 键内、但仍冻结的定稿量

以下来自开工说明与 `MEASUREMENTS_V05_BRICK.md`（SHA256 `2326b6a1993baebc29da49469aaae4f493c58bd6a65ee9c1633a9cc16a9f9186`），本轮一律不动：

- 墙顶 2.40 m；仓棚 0/1/2 级顶 3.00 / 3.42 / 3.84 m；牌楼梁顶 2.94 m
- 墙石、落地可收集砖、背运砖统一 0.561×0.362×0.420 m；6 皮、石高 0.362、皮距 0.380、压顶 0.120
- `camera_width` 10.8；角色缩放不动（量测：英雄 Idle 首帧脚底到含发头顶 1.966 m）
- 链长 2.16 m、球半径 0.34→0.425→0.51 m、质量暂留 2.80 kg 已含在上表

本说明不是授权改值，也不是实现工程。
