# STATUS · mcp_pilot_r1c 收结果

- 生成时间：2026-11-04 06:12 Asia/Shanghai（例程收结果覆盖写）
- 结论先行：**r1c 链成功结束（CHAIN_DONE），SELFCHECK_MCP=PASS；MCP 与原脚本穿插 hits 均为 0、动线一致（CONSISTENT）；母版 assembled SHA 未变（9D32328B…F8D297）；本轮未动进程/未改母版/未重跑链。**

## 1. 各段 rc

| 段 | rc | 时间（日志原文） | 证据 |
|---|---|---|---|
| CHAIN_START r1c | — | 2026/11/03 18:57:37.19 | `logs\chain_mcp.log` |
| PHASE_M r1c | **0** | 2026/11/04 5:15:56.85 | `chain_mcp.log`；`logs\PHASE_M_DONE.flag` = PASS |
| PHASE_C r1c | **0** | 2026/11/04 5:30:47.91 | `chain_mcp.log`；`logs\PHASE_C_DONE.flag` = PASS |
| CHAIN_DONE r1c | rc_M=0 rc_C=0 | 2026/11/04 5:30:47.93 | `chain_mcp.log` |

历史对照（非本轮）：r1b 两次均 FAIL（rc_M=-1 操作员中止；rc_M=1），已跳过。

SELFCHECK：`SELFCHECK_MCP.json` / `.txt` generated_at=2026-11-04T05:28:12+08:00，**OVERALL=PASS**（10/10 项 PASS）。

## 2. 穿插数（MCP vs 原脚本）

胶囊逐帧碰撞（300 帧，r=0.35m，h=1.7m）：

| 来源 | hits | tight | min_clearance_m | overall |
|---|---|---|---|---|
| MCP（`qa\mcp_collision_summary.json`） | **0** | 0 | 0.260001 | true |
| 原脚本参照（`qa\ref_collision_summary.json`） | **0** | 0 | 0.2600006103515625 | true |
| 基线 W0 promote（compare 内 baseline） | **0** | 0 | 0.2600006103515625 | — |

`compare_mcp_vs_script.json`：`hit_count_mismatch_count=0`，`hits_equal=true`，`max_abs_delta_min_clearance_m=0.0`（逐帧 CSV 与 ref/baseline 均一致）。

补充（非胶囊 hits，AABB 中线投影）：`ref_overlay_crossing_check.json` / compare.`ref_overlay_crossing` 记 solid_crossings=1（`SITE_PERIMETER_WALL`），compare 判为围墙 AABB 记账效应，与逐帧胶囊 hits=0 分离；`verdict=CONSISTENT`。

## 3. 动线对比结论

- **verdict=CONSISTENT**（`qa\compare_mcp_vs_script.json`）
- 路线点：MCP vs ref 300 帧，`max_abs_delta_m=0.0`，起终点相等
- 俯视图：plan / path_overlay / route 三张 PNG，MCP vs ref **像素完全一致**（changed_pixel_count=0）
- 路径：起点 (26.6, 12.0) → 终点 (35.0, 12.0)，长度 ≈8.40m
- 与旧 W0 r1 path overlay：有 1516 像素差（bbox 靠近路径终点），符合文档记载的终点 0.2m 偏移（旧 35.2 → 现 35.0），非 MCP/脚本分歧

## 4. 稳定性问题

`qa\mcp_stability.json`：`failures=0 timeouts=0 cancellations=0 reconnects=0 host_restarts=0`；19 次 MCP 调用均 ok；仅 127.0.0.1:9876；telemetry 关闭证据齐全。

曾出现、已绕过的问题（非失败收尾）：

1. **local_wrapper**：首次聚合写因 JSON 超命令行长度触发 Windows CreateProcess os error 206 → 改分块 MCP 写临时 JSON 再本地组装
2. **reference_runner**：参照脚本首次因 Material.use_nodes 弃用警告被 PowerShell 截断 → 去掉弃用访问后 rerun rc=0
3. **host_log**：更早探针日志有 WinError 10054；本会话 19 次调用正常、宿主 PID 158340 未重启

`problems_summary`：「No MCP failures, timeouts, cancellations, reconnects, or host restarts in this session.」收结果时监听已停（SELFCHECK loopback_only：current_listeners=none；host_exit reason=stop_file running=False）。

## 5. 母版未变证据

期望 assembled：`9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297`（简称 9D32328B…F8D297）

1. **文件实测 SHA256**（本例程只读 Get-FileHash）：
   - 母版 `C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend` → `9D32328B6C68C8A09E7B6B36D3581D5CC3A88DB9826C6D19E51CA07FEFD8D297`
   - 工作复制件 `...\mcp_pilot_r1\work\K2_SCN01_assembled_v3e_r9_mcp_copy.blend` → 同 SHA（未 save）
2. **SELFCHECK 原文摘录**：
   - `mother_unchanged=PASS assembled=9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297 modules=17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399`
   - `copy_not_saved=PASS copy=9d32328b…d297 start=9d32328b…d297 mother=9d32328b…d297`
   - `readonly_dirs_untouched=PASS snapshot_files=170 current_files=170 diffs=0`
3. **pilot_input_sha.json**（链启动时）：`mother_assembled=9D32328B…F8D297`，`copy_assembled_sha_at_start` 同值

## 6. 关键产物路径与 SHA

### SELFCHECK / 汇总

| 路径 | SHA256 |
|---|---|
| `C:\Users\Administrator\k2_scn01\mcp_pilot_r1\SELFCHECK_MCP.json` | DBC798B811A792E7C8D9EE65AC8AA958BA98F306F32D137C584BB44D6E3A50AC |
| `C:\Users\Administrator\k2_scn01\mcp_pilot_r1\SELFCHECK_MCP.txt` | 2119A622ED93B7A2176AE929E6F0960AA8451F8CF514E13AB1944F3CEFE3BC55 |
| `C:\Users\Administrator\k2_scn01\mcp_pilot_r1\SHA256SUMS_MCP.txt` | ACB336ED512F9729329A5971EF616C1ACB01ABB735BD1718E5E5D88FC636970C |

### qa 穿插 / 动线 / 对比 / 稳定 / 监听（SHA 取自 SHA256SUMS_MCP.txt）

| 相对路径 | SHA256 |
|---|---|
| `qa\compare_mcp_vs_script.json` | 0db838f203ccbca692311c919db54369720dd339e5c9ba8a226d6af663d3ecad |
| `qa\mcp_collision_summary.json` | 20dda29b5f6a03adf3935977fc959643bbb6e96af63494ed649807c4757f5672 |
| `qa\mcp_collision_frame_report.csv` | 5eea3d4ddd4df101ebdf9335da97f2eaf1b9267a2b4e517554519cb93d448ad1 |
| `qa\ref_collision_summary.json` | 709454bd114cb0c3824b59ccc4a8bb7c4091b23d1d07039d8a25546f8464104b |
| `qa\ref_collision_frame_report.csv` | 5eea3d4ddd4df101ebdf9335da97f2eaf1b9267a2b4e517554519cb93d448ad1 |
| `qa\ref_overlay_crossing_check.json` | 757dbc1de7d16ba0aafff98a9fb62a5f493fe9da4d6cb644b09b011ff1567649 |
| `qa\ref_vs_baseline_compare.json` | 942d5148c7ac2af473d2c64e04fdd11d9cf621fd3f4475865f9ad3da55104bdf |
| `qa\mcp_path_overlay_topdown.png` | 3e17f726976a5ac94c2a70709cad478accdf94d7f3a224257235bc00bad16852 |
| `qa\mcp_plan_topdown.png` | 1d317f3048844da5cd9d47fbe1e8b6bbf221da6342246d181cc8c8cc5a8765d9 |
| `qa\mcp_route_topdown.png` | deeb98ba557d3567b1f9e60cb778a73e0f946e2916fa6614bb4310bd7778dd7f |
| `qa\mcp_route_points.json` | c2fa4662402b17aed4690f44d661d671cd9f8c1c5496dc44762cffccf4b62de3 |
| `qa\ref_path_overlay_topdown.png` | 58430159e9fec75ec20c2a0c905747f5e96d1af8ebc6211c8291c03a32697ac0 |
| `qa\ref_plan_topdown.png` | 4aafb729a20ab180987fa68651dec14f6f9428606261309bcea9848f063d80e3 |
| `qa\ref_route_topdown.png` | 1333b0091a75b6a81f198b1e7037751ebabf1cafba284e15aa10e39e6222d385 |
| `qa\ref_route_points.json` | 22b90084dc2873012f5400bffeac0dceb17564b3d35762bd84ceb85bbb4bcd13 |
| `qa\overlay_diff.png` | 362edaa0b49c8f527064b0255b92ba2a57e958cf64637a3dd717e729835e0390 |
| `qa\mcp_stability.json` | 7e74dba94389a9e061538f939359aff10922d301163daf4c4e7ea30837725369 |
| `qa\mcp_listen_check.json` | 304448f7a1e688ef42d727f5731caceb0d8650538c86754275c173e58534e79a |
| `qa\mcp_calls.jsonl` | f218a5d5d7e83e646b1111187893e435bab1a196d9dc2730d09131db42723799 |
| `qa\mcp_smoke.json` | bdaacc55b2199e1c7d5fff1f5ef00e7bc6ec13a03fb99b6272ae1b5acdf40736 |
| `qa\pilot_input_sha.json` | 8489cc4af03d4e26c063592822763e4b4c346fcaf802c0267900813431e330a5 |
| `qa\readonly_snapshot_before.json` | 9c34414011e6ab4058dca29744a7e7034caf55717c58f0c867bc852aefff650a |

另有分块临时件 `qa\_mcp_collision_chunk_*.json`（001–006 与 01–06），见 `SHA256SUMS_MCP.txt`。

### 日志

- `logs\chain_mcp.log`（CHAIN_DONE 已核实）
- `logs\codex_M_exec.log` / `codex_C_exec.log` / `codex_M_try.log` / `codex_C_try.log`
- `logs\mcp_host_20261103_185741.log`(+.err)、`pre_M.out.log`、`ref_audit.log`、`waiter.log`

## 7. 缺失项

- 无阻断缺失：SELFCHECK required_checked=8 / ref_files=8 / missing=0；关键对比图与 JSON 齐全。
- 本 STATUS 覆盖写前若有旧 STATUS.md，以本 r1c 收结果版为准。
- 未另读 Codex exec 全文逐行核对（rc 以 chain_mcp.log + PHASE_*_DONE.flag + SELFCHECK 为准）。

## 8. 本轮动作边界

只读收集 + 写本 `STATUS.md`；**未**启动/停止/杀进程；**未**改 blend/母版/assembled；**未**重跑 Blender/Codex/链。
