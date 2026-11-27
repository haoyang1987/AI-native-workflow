# v8.2 本地校验 · 2026-11-19 14:24:20 Asia/Shanghai

## 产物
- HTML：`/workspace/tasks/K2_REF_LIBRARY/v8_2/K2_新包装与新孵化_参考原型库_v8.2_2026-11-19.html`
- sha256：`6c1ea4ce352f96e909a5baf7f6bf343da036bf16eb475d1a5343196e41d129df`
- 大小：938,928 bytes
- 基底 v8.1 sha256：`dcdb11a02206e3b1e64f00a5a2fb271f0f141e94b8009ded8fbf897ef8d400fb`（未改源文件）
- 条目源：`daily_items_v8_2.json` sha256 `0751ee19c6b74b15131ee8d8f4114387dd1c8334cea04b2769b1c6e706a152cd`
- 入库日志：`INGEST_LOG.md`

## 结构校验
- HTMLParser：struct_errors=0，unclosed=[]，dup_ids=[]
- payload 与 v8.1 完全一致：directions 53、videos 181
- 方向卡 54、视频卡 178、研究卡 4（与 v8.1 相同）
- 日报卡 26，id 全部落地
- 外链均为 http/https
- localStorage 键仍为 `k2IncubationReferenceVideoMarksV1`
- 导出 13 字段未改

## 入库与去重
- 日期范围：2026-11-16 至 2026-11-19（另核 11-11 至 11-15，未写成灵感卡）
- 正文原始 29 条，去重后 26 条
- 去重 3 条（均有 11-18 正文「11-17 已成稿但当时未推送」及同一 YouTube ID 证据）：
  - Topdeck Automat `iQ_dP5uLMhw`：跳过 11-18 第 6 条，保留 11-17 第 1 条
  - Bannerlings `QX69jucH1TE`：跳过 11-18 第 7 条，保留 11-17 第 4 条
  - Clicky Islands `nddYrxjBNYE`：跳过 11-18 第 8 条，保留 11-17 第 2 条
- 按日保留：11-16 共 8；11-17 共 7；11-18 共 5（另 3 条已去重）；11-19 共 6
- 11-19 附录对 Cash & Ammo 新链的去重属于原日报，不计入本轮 3 条
- 课题标签（沿用原报，可并列）：K1 8、K2 14、NEO 5、孵化 22
- 26 条均有可点击链接

## headless Chrome（156，box）
- JS error / unhandledrejection：0
- 默认仍在 K2 页签，可见 5 张方向卡；灵感日报区默认隐藏
- 切到「灵感日报」后 26 张卡可见，26 条「能怎么用」，26 条打开链接
- 课题筛选 K1 可见 8 条
- 新孵化页签可见 49 张方向卡（含索引卡，与 v8 一致）
- 方向卡/研究卡结论条 58 + 日报结论条 26 = 84；折叠细节 58
- 样例打开链接为 https://www.youtube.com/watch?v=Wpork8G3vik
- 探针副本仅在 `/tmp/v8_2_probe.html`，未改交付 HTML

## 发布
- 本文件写入时尚未对 AdClaw 做 report update，以防重复发布。


## 2026-11-19 14:52 Asia/Shanghai · 灵感日报页签点不开（v8.2.1 本地已测，线上未更新）

详见 `VERIFY_v8_2_1.md` 与 `PUBLISH_STATUS.md`。不要把本文件里 v8.2 的「0 JS 错误」当成现网页签已可用。


## 2026-11-19 17:35 Asia/Shanghai · 新报告部署副本已验证

当前入口见 `PUBLISH_STATUS.md` 与 `VERIFY_deployed_new_v1.md`。id `c7ff5ea9-1201-4c52-b8e1-de30127ee996` / v1，回读 SHA 与源一致，点击断言通过。
