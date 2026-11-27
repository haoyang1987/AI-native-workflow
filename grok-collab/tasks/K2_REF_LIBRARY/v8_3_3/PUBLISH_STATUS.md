# v8.3.3 发布核验 · 2026-11-24 09:18 Asia/Shanghai

本地已生成，**尚未发布**。

- 基底：未上线的 v8.3.2（sha256 bc8db484cd9b79c08cfc4263a3864aa28600052ed5fb47e457ff81b8912113d7，1,107,127 bytes），未覆盖该源文件。
- 本地源：`v8_3_3/K2_新包装与新孵化_参考原型库_v8.3.3_2026-11-24.html`，sha256 `661f0da184451bf8662810eb42d261ee4b714800863b68c10ed72e3f5f183fc4`（1,127,640 bytes）。入库范围 2026-11-16 至 2026-11-24：原文 51 条，去重后 48 条（今日 8 条全部为新 YouTube 源，未与既有条目重复；历史 3 条 11-18/11-17 去重仍保留）。构建脚本 `v8_3_3/build_v8_3_3.py`，日志 `v8_3_3/INGEST_LOG.md`。payload 与 v8.3.2 相等，方向卡 64、视频卡 207、日报卡 48，U+FFFD=0，`node --check` 通过。
- 发布失败原因：公司 PC BJQJPC-0853（machineId d812de87-cbd5-4df2-999c-d02ba6616ca1）离线，无法执行 `adclaw-cli report update c7ff5ea9-1201-4c52-b8e1-de30127ee996 --if-version 3`。家里电脑 WIN-20261115RFX 已连接但未安装 adclaw-cli，未改用其他机器。不得称已入库。
- 当前线上入口仍为：https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v3.html（官方仍为 v8.3.1 / version 3）。旧报告 cd50d25e-71c8-4400-bb7f-1612c6af8b90 未写。
- 公司 PC 恢复后：对当前入口执行 report update --if-version 3，回读部署副本并做页签/筛选/往返点击核验后再改入口链接。
