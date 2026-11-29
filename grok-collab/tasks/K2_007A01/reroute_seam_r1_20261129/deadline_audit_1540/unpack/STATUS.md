# K2_007A01 · SEAM_R1

**ASK｜开工预检停止。** Windows 控制台报告锁屏。BRIEF 要求锁屏时切换到 Mac，本轮指定的 Blender 为 Windows 便携版。执行机待 Jarvis 决定。

本轮会话 `01a22570-c9e8-7b61-b4ff-96a72da44129`，hop=1。检查时刻 2026-11-29T11:57:32.212111+08:00。运行参数为 gpt-6.2-astra / ultra / default。runner PID 为 63108，127.0.0.1:9876 的 owner 是本轮 Blender（PID 63020），已用指定路径、工作副本和 `--background --factory-startup` 启动。系统接口 WTSSessionInfoEx 返回 Console 会话 1、SessionFlags=0（锁屏）。

## 输入核验

锁表 10 项在本机使用的文件以及额外工作副本共 11 项，SHA256 全部相符。片源、RG6 的 EXIT/STATUS 和规则在本机按派发副本核验；盒上原件本轮未直接复算。每项实测全长摘要列于 `qa/base_sha_before.json`。RG6 源工程与本轮工作副本均为 `604f8211f606f8e18186d7c94e66f8eee4e672e288e15c4e6c91aaf3e987ea43`。

## 切点与交付状态

只读探测显示 RG6 第 181 帧的 PTS 为 6.000000 秒，帧型 B，key_frame=0。后一个带关键帧标记的包在 8.333333 秒。后续需按原定 6.000 秒切点验证拼接后尾段的解码画面。此次只探测了锁片编码结构。

本轮保留工作副本原始字节。S07 修改、渲染、穿插检查、全片拼接和 G5 均未执行。STITCH EXIT 无 PASS，成片 SHA 暂无。开工阻断 1 项，输入摘要差异 0 项。

## Jarvis 待决

首选保留 Windows 工具路径，待公司 PC 处于已解锁状态时由派活岗重新派发。若选 Mac，需给出独立工作目录及 Blender 5.2.4 路径。选项见 `ASK_SEAM_R1.json`。

## 本轮证据

- `qa/base_sha_before.json`　SHA256 `87ccddac0976cd5236432b11e20ca2b001260387f35def3eac2989a7869fde06`
- `qa/seam_r1_preflight.json`　SHA256 `090da8ffb2b3e2b84721b8e18d423871e423b2210193bcd83c89487563b506f3`
- `ASK_SEAM_R1.json`　SHA256 `edac803b43e2c74578c69008e715cefe293cfd9f90fa656e4b617163d8728ac5`
