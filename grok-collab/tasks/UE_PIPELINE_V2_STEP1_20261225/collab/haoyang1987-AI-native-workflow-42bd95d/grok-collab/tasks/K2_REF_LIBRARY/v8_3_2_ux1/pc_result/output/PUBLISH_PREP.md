# UX1 发布准备（本地）

候选 HTML 已通过本地验证，发布决定由父端/Jarvis 处理。本页命令仅供核对，本会话未执行。

## 当前入口快照

元数据来自 raw/report_list_before.json。回读样本与标头来自 raw/deployed_v3.html 和 raw/deployed_v3.headers.txt。

| 字段 | 记录值 |
|---|---|
| 报告 UUID | c7ff5ea9-1201-4c52-b8e1-de30127ee996 |
| 当前版本 / 更新条件 | 3 / expected=3 |
| 记录标题 | K2 新包装与新孵化参考原型库（当前入口 · v8.3.1） |
| 记录描述 | 当前入口更新：并入 2026-11-23 灵感日报 8 条，去重后共 40 条；同时发布此前未上线的 v8.3（W6 候选 84–93）。不改原有孵化事实，不写旧报告。 |
| 记录入口 | https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html |
| 内容字节数 | 1082277 |
| 身份方法 / 目录 | agent_identity / 未设置 |
| 创建时间 | 2026-11-19T17:34:25.14+08:00 |
| 更新时间 | 2026-11-23T09:13:57.915+08:00 |
| HTTP 标头缓存时间 | Mon, 23 Nov 2026 03:58:26 GMT |
| 历史响应 Content-Type | text/html; charset=utf-8 |
| 历史 ETag | "F7D706E8710A9D4B7FC63E8F5AD40567" |
| 平台 v3 缓存 SHA256 | c354d939ffaf414343bea8b05683c886a1e83491a8b37b9860a8ac502fa57971 |
| v8.3.1 干净底稿 SHA256 | 0dfbe8faf58cf5759f55852b4e602e0d019dc2bc601580324520eca5fda1ac68 |
| 待发布本地 HTML | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\k2_ref_library_v8_3_2.html |
| 待发布本地 SHA256 | bc8db484cd9b79c08cfc4263a3864aa28600052ed5fb47e457ff81b8912113d7 |
| 待发布本地字节数 | 1107127 |

## 经授权后的内网命令

先用原内网 adclaw-cli report list 复查 UUID、标题、入口和当前版本。若版本已变化，重新核对目标内容及 SHA。更新参数依据随附 raw/report_update_help.txt。

```powershell
adclaw-cli report update c7ff5ea9-1201-4c52-b8e1-de30127ee996 --if-version 3 --file "C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\k2_ref_library_v8_3_2.html" --title "K2 新包装与新孵化参考原型库（当前入口 · v8.3.2）" --summary "并入 W6 84–86 对应 8 条创意剪法，更正 Giant Rush! 核片规则，保留 40 条灵感日报、既有筛选和导出字段。" --json
```

获授权后若由另一台执行机操作，将 --file 指向该机的候选副本并核对同一 SHA256。

## 发布后回读检查

1. 记录 update 返回的报告 UUID、新版本、内容链接及字节数，复查 list。基于 v3 替换内容时预期新版本为 v4，最终以返回值为准。
2. 从新内容链接保存实际响应原始字节和 Content-Type。对照本地候选 SHA256 及字节数，按 UTF-8 严格解码。用 build_ux1.py 的 encoding_scan 或同口径统计 U+FFFD、字符引用及明显乱码签名，保留偏移、行列和原文差异。
3. 新回读出现 SHA 差异或字符异常时，逐项比对并留证。v3 缓存的 150 个 U+FFFD 已与干净底稿的 50 个原字符逐组定位，历史证据见 ENCODING_DIFF.json。平台当前状态和候选发布后的回读均待复核。
4. 在授权后的入口抽查 W6 片源与 86 更正、11-23 日报、标记刷新和导出。原外链联网可访问性也待复核。
