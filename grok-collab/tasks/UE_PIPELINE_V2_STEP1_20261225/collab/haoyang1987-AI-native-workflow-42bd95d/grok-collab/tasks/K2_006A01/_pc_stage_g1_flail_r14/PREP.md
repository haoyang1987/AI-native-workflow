# r14 准备记录（只落笔，不启动）

时间：2026-11-23 11:56 Asia/Shanghai
状态：approved_waiting_007。禁止本轮启动/占宿主/改工程/改 waiting_ask 锁/建 routine/轮询。

## 路径与 SHA
- BRIEF：`/workspace/tasks/K2_006A01/BRIEF_G1_FLAIL_r14.md` SHA256=42616beed5c334767d1ab9d451226420a82222f3ff2c48e83d754eb4560cc90c
- 输入锁：`/workspace/tasks/K2_006A01/_pc_stage_g1_flail_r14/INPUT_LOCKS_r14.json` SHA256=7476c42b806fe9fc59819386da72146aa6d10695fc600a75496665af83e7427f
- 起点工作副本：86ac8612dd276e859da6eca91cb12b2e29bdb5de4408bec1645515c72a03b3cb（r13 未改，等同冻结 r12）
- 拟 W：`C:\Users\Administrator\k2_replica\K2_006A01_greybox_g1_flail_r14`
- r13 waiting_ask 锁未改：e0a20dbbdbb45623e5c33eac8c732f9976faac441e8d2d7348d14f76e2a86c96
- TASK 主本（本轮落笔后）：`/workspace/tasks/K2_006A01/TASK.md` SHA256=4c70440865cbc01945104549678e4eafa8edc478f1f6ae171b98fc702269ff82

## 停止条件
- 007 RG4 未释放或 9876 仍占用：不得启动
- 超出已批主墙迎球面 Y / 背面不动 / 墙厚 0.710253 m：ASK 停
- 原矩阵、胶囊、接触后才碎、碎块贴合及其它原门任一失败：不得放宽、不得用失败版出片
- FAIL/ASK 不自动 r15
