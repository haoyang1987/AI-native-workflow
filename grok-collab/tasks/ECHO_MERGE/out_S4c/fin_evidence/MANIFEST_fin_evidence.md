# MANIFEST · S4c Fin evidence 落盘
- 时间：2026-11-05 12:45:59 Asia/Shanghai
- 原 EXIT：`/workspace/tasks/ECHO_MERGE/out_S4c/EXIT_runner_echo_S4c.flag`（**未改**）
- EXIT evidence 行只列路径，无单项 sha256；`zip_sha256`=6f498515cd4f24e6ac76eac97e0d839a92eb285237c611e137026180702e3448
- out_S4c zip 重算：`6f498515cd4f24e6ac76eac97e0d839a92eb285237c611e137026180702e3448` → 与 EXIT zip_sha256 一致

| # | 原路径 | 新路径 | SHA256 | 与 EXIT | 备注 |
|---|---|---|---|---|---|
| 1 | `/tmp/s4c_fin_root/echo_merge/EXIT_ECHO_MERGE_S4c.flag` | `/workspace/tasks/ECHO_MERGE/out_S4c/fin_evidence/EXIT_ECHO_MERGE_S4c.flag` | `2c236922f80c6e17acc09ec4e3e60c2b13e1945dde718f9e662b68dde46d4edb` | EXIT仅列路径未写单项SHA；拷贝后原/新SHA一致 | present=True bytes=2014 |
| 2 | `/tmp/s4c_fin_root/echo_merge/STATUS_ECHO_MERGE_S4c.md` | `/workspace/tasks/ECHO_MERGE/out_S4c/fin_evidence/STATUS_ECHO_MERGE_S4c.md` | `d6fd86f96c03731fec1b18686641bb8ce9b01c4bcf112b9156c016bb286eeb4f` | EXIT仅列路径未写单项SHA；拷贝后原/新SHA一致 | present=True bytes=4595 |
| 3 | `/tmp/s4c_fin_root/echo_merge/runner/logs/gate_full_echo_S4c.log` | `/workspace/tasks/ECHO_MERGE/out_S4c/fin_evidence/gate_full_echo_S4c.log` | `8f5fbf071a3b4b8a8f093ceea052f0c65493e9efaef7fce5347a3ab68f9840bd` | EXIT仅列路径未写单项SHA；拷贝后原/新SHA一致 | present=True bytes=596 |
| 4 | `/tmp/s4c_fin_root/echo_merge/runner/logs/node_test_after_echo_S4c.txt` | `/workspace/tasks/ECHO_MERGE/out_S4c/fin_evidence/node_test_after_echo_S4c.txt` | `16ef80780aacfdcb1b987a114e9fd5627fd50d24b0b735d5276b4517fcaddc54` | EXIT仅列路径未写单项SHA；拷贝后原/新SHA一致 | present=True bytes=1814 |
| 5 | `/tmp/s4c_fin_root/echo_merge/STATUS_runner_echo_S4c_fin.md` | `/workspace/tasks/ECHO_MERGE/out_S4c/fin_evidence/STATUS_runner_echo_S4c_fin.md` | `89b86127d22c21db6edf28a4e9d540ee160131e6478deefce20159643e93da09` | EXIT仅列路径未写单项SHA；拷贝后原/新SHA一致 | present=True bytes=3247 |
| 6 | `/tmp/s4c_fin_root/echo_merge/runner/logs/echo_S4c.fin.log` | `/workspace/tasks/ECHO_MERGE/out_S4c/fin_evidence/echo_S4c.fin.log` | `0654867943d573bffc4bbe8e8c349fecb6c046fca00b0eadd565fd39b952e3cf` | EXIT仅列路径未写单项SHA；拷贝后原/新SHA一致 | present=True bytes=1139 |

## 与 out_S4c/ 根目录已有副本比对
- `EXIT_ECHO_MERGE_S4c.flag` vs fin_evidence：一致 (`2c236922f80c6e17…`)
- `STATUS_ECHO_MERGE_S4c.md` vs fin_evidence：一致 (`d6fd86f96c03731f…`)
- `gate_full_echo_S4c.log` vs fin_evidence：一致 (`8f5fbf071a3b4b8a…`)
- `node_test_after_echo_S4c.txt` vs fin_evidence：一致 (`16ef80780aacfdcb…`)
- `STATUS_runner_echo_S4c_fin.md` vs fin_evidence：一致 (`89b86127d22c21db…`)
- `echo_S4c.fin.log` vs fin_evidence：一致 (`0654867943d573bf…`)
