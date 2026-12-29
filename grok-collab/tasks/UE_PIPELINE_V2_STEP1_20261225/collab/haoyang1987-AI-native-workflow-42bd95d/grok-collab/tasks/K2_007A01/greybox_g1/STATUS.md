结论：PASS。G1_r2 的 G5 完整可见本地播放器实时静音回放已完成，官方校验器已返回 VALIDATION PASS。

阶段：G1_r2；本轮会话：`01a1cdb0-ed28-7ce3-a1af-302a55bfdf1d`；hop=2；时间：Asia/Shanghai。
原 G1 会话 `01a1cd63-aa7c-7803-829b-23ebe248bf1a` 的 FAIL 保留，原因 `g5_silent_playback_unverified`；原 EXIT_G1.json 未改写。

播放器：ffplay。静音参数：`-an -volume 0`。按 1.0 倍速从头播放，未跳转；完整成功回放 1 次。
播放器命令：
```text
C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffplay.exe -loglevel info -stats -an -sn -volume 0 -sync video -noframedrop -vf showinfo -window_title "K2 G5 realtime silent playback r2" -left 80 -top 70 -x 720 -y 900 C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\K2_007A01_g1_S01-S04.mp4
```

起播截图时间：2026-11-12T11:05:10.522655+08:00；结束截图时间：2026-11-12T11:05:26.710650+08:00；起止墙钟跨度：16.187995 秒。
播放器启动时间：2026-11-12T11:05:10.067069+08:00；启动至结束取证耗时：16.801380 秒。起播截图媒体进度 0.12 秒；片尾截图在媒体时钟 16.30 秒取得，标题显示 16.00/16.00s。
末帧时间戳 15.966667 秒；480 帧元数据记录完整，播放器报告丢帧 0。末帧播放完后约保持 0.3 秒用于结束取证。起止截图均为真实可见 ffplay 窗口像素，窗口标题显示播放器进度、静音标记与北京时间，未编辑截图像素。
本轮通过依据是可见播放器的实际实时回放与截图；旧全片技术解码、17 张静帧和本轮日志只作辅助证据，未替代实时回放。

事实：播放前后，成片、工作 blend、碰撞汇总、母版 assembled/modules 与 L2 复制件六项 SHA256 全部匹配冻结锁。未启动 Blender、未连接 Blender MCP、未渲染、未修改冻结文件或 RUNNING.lock。播放器完成取证后仅向本轮自建窗口发送正常关闭消息，未终止其他进程。
事实：qa/greybox_review.json 只修改 silent_playback；小屏、关键帧联系表、参考比较、碰撞、媒体检查等其余字段逐项保持相同。该文件顶层旧会话、旧 FAIL 与旧 reason 保留为原 G1 记录，本轮结论以 G1_r2 EXIT 及官方校验为准。
事实：沿用既有软注——尸潮呈窄队列；小屏主体偏暗、人形及武器锚点较弱。本轮只补播放证据，未重做视觉检查或修片。
假设：上述辨识偏弱可能影响小屏阅读，尚无本轮新增实验作量化结论。
待验证：x=14/x=26 的时点、镜头是否出台阶、门与武器触发时序、与参考宽密尸潮的等同程度，以及后续人工验收。本轮不将这些事项扩为重渲或 G2。

失败次数：本轮播放器尝试 2 次，失败 1 次，完整成功 1 次；官方校验失败 0 次，当前未闭合硬门 0 项。原 G1 的历史 FAIL 另外保留，未抹除。首次失败是取证脚本的超时门槛错误：把启动耗时计入 22 秒上限，在媒体进度 15.29 秒时提前正常关闭。失败原文及原脚本、日志、起播截图已保留；随后仅修正取证计时并完整重播。
首次失败原始错误：
```text
Traceback (most recent call last):
  File "C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\g5_playback_r2\run_live_playback.py", line 183, in <module>
    raise RuntimeError("Live player did not yield all completion evidence within 22 playback seconds")
RuntimeError: Live player did not yield all completion evidence within 22 playback seconds
```

冻结文件路径与完整 SHA256：

- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\out\K2_007A01_g1_S01-S04.mp4`
  SHA256：`182246d2c166a437b4adb8778a13d127475814cf6309ad90fcb2c65fce36168b`；开始与结束一致。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\work\K2_007A01_greybox_g1.blend`
  SHA256：`9d1bff579aa08d5e84d758da98bf09eb6115703e78819cd66603e406f7c44c92`；开始与结束一致。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\K2_007A01_g1_collision_summary.json`
  SHA256：`7d03ab02bce589248c87bb21b21230b7fea68d09f78b62cf0301fa5e80d584b8`；开始与结束一致。
- `C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_assembled_v3e_r9.blend`
  SHA256：`9d32328b6c68c8a09e7b6b36d3581d5cc3a88db9826c6d19e51ca07fefd8d297`；开始与结束一致。
- `C:\Users\Administrator\k2_scn01\v3e_r9_build\K2_SCN01_modules_v3e_r9.blend`
  SHA256：`17e241179ef0cd9b2159e9e69e403f71504fa2dcd8aa0c8245082ce009a5d399`；开始与结束一致。
- `C:\Users\Administrator\k2_replica\K2_007A01_layout_l2\work\K2_007A01_layout_l2_copy.blend`
  SHA256：`8bbe03d2dfd6ef33f0db4ccbb3893e9917e5d57b54116817cbc05a819e4df6f2`；开始与结束一致。

本轮交付物与取证文件路径、完整 SHA256：

- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\base_sha_before.json`
  SHA256：`a829af89c458e7b8f664c3e775f2ce3bad1bdaa9f5998bec0e83e316fc12702c`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\base_sha_after.json`
  SHA256：`d3144b63a4607a936ac72a90c8b84800164d3206824f2e0e482d02d52ee81c68`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\greybox_review.json`
  SHA256：`bc27ffb6dca283351591cbc64f2a93ca8f556d3da2e4069943e0fbc9aee8bb6d`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\g5_playback_r2.json`
  SHA256：`521b33d8d127bcc5046d1f4a58096cd2d57b67a0bf36ca050caa0533a1aee1e1`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\g5_playback_r2\start.png`
  SHA256：`d07b386fd405cb96be8c0f671b8e8f878c48db185f70ea11fe2435134e88f281`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\g5_playback_r2\end.png`
  SHA256：`7265afcb9049cb79972a9867b21cc1f1243e6307f703dbc7116d47c9b18caa05`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\g5_playback_r2\ffplay_stderr.log`
  SHA256：`36946e8d16528917136c26aafc5fdd34e39eed58c04c895d1ba98e3bfdf5e25a`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\g5_playback_r2\run_live_playback.py`
  SHA256：`3386dd40d3c4860a927387a48dc02298cf94b12848efb6d4c900bf0b2272be88`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\g5_playback_r2\attempt1_result.json`
  SHA256：`e66a1fad560fb716c6c9b4b1df3e038f88d538915d292431ec34188ad22ebecf`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\g5_playback_r2\attempt1_start.png`
  SHA256：`a284cbdce82e4916db171e3a312385547113a1ec5c4640b0a19968d6dd5aeef9`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\g5_playback_r2\attempt1_ffplay_stderr.log`
  SHA256：`934befbed172dd0b333dc192e213dda26d0f4d4d17335d6067234351230991c8`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\g5_playback_r2\attempt1_run_live_playback.py`
  SHA256：`b98bba2cdd336b0824a4c3576b7459f2ed62d084140a25a6ed086b50b9ce9ff5`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\g5_playback_r2\desktop_preflight.png`
  SHA256：`ee9fe5b7f5fd47de3e7c1db943d524c1cc64becb3aab97af77faedac6dfa2bda`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\BRIEF.md`
  SHA256：`8311ac1fd8ba38da7e044f206f0c4111b7989090e389f5b7ecf9c4cec7211e26`。

原文件备份路径、完整 SHA256：

- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\EXIT_G1.json.bak_20261112_105944_941250`
  SHA256：`3353fe01f8be46e555d61e325c536e98092e201321ba0a54cdb38dcc840b37ef`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\STATUS.md.bak_20261112_105944_941250`
  SHA256：`aa3e0b3f65d8059f984eb61528f9135e658fbc4add8bee10820bdc6ea84f9de6`。
- `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\qa\greybox_review.json.bak_20261112_105944_941250`
  SHA256：`3c2d351ad5b9bf4c8c5be86714e67cb4ae6414d888f17188c602cfa761ad0eac`。

原 G1 EXIT：`C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\EXIT_G1.json`；SHA256：`3353fe01f8be46e555d61e325c536e98092e201321ba0a54cdb38dcc840b37ef`。
本报告：`C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\STATUS.md`；最终 SHA256 由 `C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\EXIT_G1_r2.json` 的 evidence 保存，以避免本文件自引用。
本轮 EXIT：`C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\EXIT_G1_r2.json`；官方校验记录：`C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\EXIT_G1_r2.validation.json`。官方校验时间：2026-11-12T11:08:11+08:00；verdict=PASS；fails=[]；该校验记录 SHA256：`65d225a4f5512d9d6bcc6b4838142bd488e1049f57dc670ff0e957a71eee5f73`。

官方命令：
```text
powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\_runner\validate_exit.ps1 -Root C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1 -Phase G1_r2 -SessionStart 2026-11-12T10:58:05.9597186+08:00
```

官方校验后的对齐顺序：先保留初版 EXIT 备份，再对齐本报告、BRIEF 和 silent_playback 状态，最后以 Python json.dump 一次写成本轮最终 EXIT 并更新所有证据 SHA。官方校验记录保留本次实际校验时的证据快照，最终文件 SHA 以最终 EXIT 为准。

初版本轮 EXIT 备份：`C:\Users\Administrator\k2_replica\K2_007A01_greybox_g1\EXIT_G1_r2.json.bak_20261112_110907_718423`；完整 SHA256：`6871fe7f7aeb36ea5a045ce55c4292095d2b39eb1a14dc97977a8652a7c36edd`。
最终本轮 EXIT 的完整 SHA256 在本轮最终回复中给出，避免 EXIT、STATUS 相互自引用。
