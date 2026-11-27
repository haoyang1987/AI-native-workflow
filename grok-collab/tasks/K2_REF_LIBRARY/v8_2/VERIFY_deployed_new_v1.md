# 部署回读点击断言 · 新报告 v1 · 2026-11-19 17:35 Asia/Shanghai

对象：公司 PC 从内网 GET 的
https://adclaw.funplus.com.cn/creativeplus/html_report/c7ff5ea9-1201-4c52-b8e1-de30127ee996/v1.html
保存为 `evidence_v8_2_1/deployed_new_v1.html`
sha256：`9979437ad640d8f5c01615d68b42e4c90c64a00a7d345976180a742525956a8f`（941,882 bytes，与本地 v8.2.1 源文件一致）
U+FFFD：0；`node --check`：通过；日报 26、方向卡 54、研究卡 4。

探针与 v8.2.1 本地断言相同（elementFromPoint + pointer/touch/mouse/click；断言 active、可见卡片、筛选、视口）。0 JS 错误。

| 场景 | 桌面 1280×713 | 移动（实测视口 500×757） |
|---|---|---|
| 首次点灵感日报，26 条/用法/链接，课题日期在视口 | 通过 | 通过 |
| 课题 K1=8，全部=26 | 通过 | 通过 |
| 日期 11-19=6，11-16=8 | 通过 | 通过 |
| 新孵化 49+研究 4 往返，再回日报，K2=5 | 通过 | 通过 |

K1 筛选后会滚到首张结果，芯片可能离开视口，但点击当时已命中该按钮。不能把旧报告 `/v3.html` 当作已修好。
