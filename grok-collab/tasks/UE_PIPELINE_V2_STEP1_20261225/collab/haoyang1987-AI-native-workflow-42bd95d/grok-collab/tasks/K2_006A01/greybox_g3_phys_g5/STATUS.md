结论：PASS。本轮 G5 实时静音回放补跑完成，官方校验器已返回 VALIDATION PASS。

session：01a1d4f8-7005-7180-9965-20a2f116f3bb
阶段：G3_PHYS_G5；hop=1。
原 G3_PHYS 官方结论继续为 FAIL；本轮仅新增独立 G5 补证结果。

播放器：ffplay；静音：true（-an -volume 0）；速度：1.0；跳播：false；回放次数：1。
命令：C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Links\ffplay.exe -loglevel info -stats -an -sn -volume 0 -sync video -noframedrop -vf showinfo -window_title "K2 G3_PHYS G5 实时静音回放" -left 80 -top 70 -x 800 -y 1000 C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\K2_006A01_g3_phys_L11.mp4
命令核对：不含 -autoexit，包含 -an -volume 0 -sync video -noframedrop。
时区：Asia/Shanghai；首截图墙钟：2026-11-13T20:55:53.263183+08:00；末截图墙钟：2026-11-13T20:56:09.451976+08:00。
首尾截图间隔：16.188793s；启动至末截图：16.870076s；末媒体钟：16.33s。
实际帧日志：480；丢帧：0；silent_playback.performed=true。
首尾截图均由冻结脚本的 PIL.ImageGrab 从可见播放器窗口采集；已目视检查窗口、标题、静音标记与首尾不同画面。
ffplay 已用原脚本的 WM_CLOSE 正常退出：exit_code=0，terminate_used=false，kill_used=false。
改前脚本 SHA256：16d52274fa11865673369bc8943995461edbdedec02f20f57476c390ffd052c3
改后脚本 SHA256：11a1773f7b05982c9b6d35b106a781914898ac984c7b312de32e37de6e9b92fb
qa/g5_playback.json 仅追加以上两个 SHA 字段，其余字段逐项等于脚本原始 result.json。

冻结核对：成片、工作副本、原 EXIT、原 validation、两份母版、改后回放脚本均与锁值一致；22 项冻结技术证据均未变。
开工前快照：C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\base_sha_before.json
回放后快照：C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\base_sha_after.json
STATUS 修改前备份：C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\STATUS.md.bak_G3_PHYS_G5_20261113_205813_395680
本轮开跑前回放目标目录无旧 start.png / end.png / result.json / ffplay_stderr.log，qa/g5_playback.json 不存在，未移动或删除历史备份。

28 项产物路径与 SHA256：
（STATUS 自身最终 SHA 由 EXIT_G3_PHYS_G5.json 的 evidence[STATUS] 登记；在本文件中内嵌自身最终字节 SHA 会改变被散列内容，无法形成自洽的固定值。）

| check | 绝对路径 | SHA256 |
|---|---|---|
| mp4 | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\K2_006A01_g3_phys_L11.mp4 | 043a94f720d0a47fc7e5aa2752b910b60495c38da5d1c213a18822aa4579b39a |
| collision | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\K2_006A01_g3_phys_collision_summary.json | 9d78fef9b8109b78cbe4495317c6ee297c53b98d3490579ebcd11befa7940f8f |
| collision_csv | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\K2_006A01_g3_phys_collision_frames.csv | ebe3c3ede6644ef5c52427315095621cd59670e24718180e73593e2df77dd8b0 |
| top_S07 | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\K2_006A01_g3_phys_top_S07.png | 13bb1312707dc13d2ab50785a650c0a8b1bb1bee70af9083bc9f8fdaa88de4aa |
| top_S08 | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\K2_006A01_g3_phys_top_S08.png | 7b4edd22f0e6160479088b10af05b5b4bf8edad931b0b0a9b31a13371e2e4b1d |
| top_S09 | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\K2_006A01_g3_phys_top_S09.png | 3fa3a6d77dcb8e335170ff5be084997da96101805700f9f8375972dc2e82eda4 |
| top_overview | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\K2_006A01_g3_phys_top_overview.png | cc454f623847b1d2b2d0773d57a33348a24aca7b1171213500d5b5f68cb92a97 |
| compare_S07 | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\compare\K2_006A01_g3_phys_S07_sidebyside.png | e05111fb4a599833a045fcb4651554a734d5e487be13c0a6e9f1ba7f77ba39be |
| compare_S08 | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\compare\K2_006A01_g3_phys_S08_sidebyside.png | e2500c1edd48aa77053939277b27e8d04ac401238b54dc15ab75fb4099cce4ca |
| compare_S09 | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\out\compare\K2_006A01_g3_phys_S09_sidebyside.png | f1232e0fce4e29ae9e9c379f0d51bf26b7961b410e0350c3a29dc4c39b6e6ed8 |
| greybox_review | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\greybox_review.json | a2a1f9d31cd026b3720d0eea852866bd37676ed26798bbe0b1ddfdfd4f966d54 |
| camera_vs_ref | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\camera_vs_ref.json | ffbd7047ba6ad22ed9b452d5f5f3598dc40ba7726c5214d9ddcc75e26592e1b9 |
| g5_playback | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\g5_playback.json | 5dfc998e2560894150390fb487da9f6fe553e0275fcac4db1ec2720082fdc597 |
| base_sha_before | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\base_sha_before.json | 5ce216d7f02a7cf28b6c28f424de69437d6c54d798df23f66bc68795e72a5475 |
| base_sha_after | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\base_sha_after.json | b85a13363c72a141dc2657556806bfc908a14a681fc5bc8e3149b8304543334c |
| physics_events | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\physics_events.json | 74e9d7b7e5b23cfca49f5efd58380f82c9cac76646bb5707e092f533471411dc |
| physics_bake_summary | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\physics_bake_summary.json | c35e87cbed0a2edd814709a76557e549f0e478658c9dcd843b6ba05e5c8776e9 |
| physics_replay_check | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\physics_replay_check.json | d52222419c5f4b7d476884845b38bc1073d43db203088689052c5daffed267ff |
| frame_consistency | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\frame_consistency.json | 2113d53ebf6c1cd6902e7ae9ef4e4766eca1e88e4191b35315ff5cffdb2ee2f2 |
| camera_visual_review | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\camera_visual_review.json | 0280eea292391433909671964823db86252c5b2bc265eb462da631eef6145354 |
| input_locks | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\input_locks.json | d04355e3b9533c7ee0a9dfc7f5c7dd5de77894dd1e213917f0903edf4311df81 |
| c18_asset_search | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\c18_asset_search.json | dc7ad2ebea6b5caf3eec1cd99a978d7c9519ecead55a9f6cf6ef69675b8d6858 |
| work_blend | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\work\K2_006A01_greybox_g3_phys.blend | 6287ef7918a1236900429972d95a8a5d3269974f8ee53ac253ad84512b92cb3c |
| STATUS | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\STATUS.md | 最终全长 SHA 见 EXIT_G3_PHYS_G5.json 的 evidence[STATUS] |
| keyframe_contact | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\keyframe_contact.png | ac82ccd524570cc04ee709de9eee72008af453dd449dd3d5a894474faf8b7dff |
| small_screen | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\small_screen_contact.png | a422fcb63b5721db5c6f2e98003918eae8d1d5c18a70ed257ae5d87439632795 |
| g5_start | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\g5_playback\start.png | 47bdbf4e8ab3bd1e458a52b8c80d3d75849feccd0aa30836a42dbeba96e3ef08 |
| g5_end | C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\qa\g5_playback\end.png | 4fecdf0170e2363973a64ddc0c75bb2b26ab04acd6859aaf58c0c498aa9bc905 |

已知问题：
- 事实：原 G3_PHYS 官方 EXIT 与 validation 保持原 FAIL 文件及锁定 SHA；本阶段结论单独存放。
- 事实：本轮仅核对 22 项冻结技术证据的字节 SHA，未重新执行其物理、镜头或渲染检查。
- 事实：回放记录 stage=G3_PHYS 为原脚本输出，保持原始事实；本轮 EXIT stage=G3_PHYS_G5。
- 假设：无新增假设。
- 待验证：本轮 G5 补证范围内无未完成检查；runner 收尾会按约定再次运行同一官方校验器。

failures：0（本轮回放失败 0；冻结 SHA 不符 0；官方校验失败 0）。
官方校验结果：VALIDATION PASS；fails=0；记录路径：C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\EXIT_G3_PHYS_G5.validation.json。
本次对齐结论前的 STATUS 备份：C:\Users\Administrator\k2_replica\K2_006A01_greybox_g3_phys\STATUS.md.bak_G3_PHYS_G5_pre_final_20261113_205859_767609。
