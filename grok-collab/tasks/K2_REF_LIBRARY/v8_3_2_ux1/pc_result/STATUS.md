# UX1 本地交付状态

**PASS**。v8.3.2 已将 W6 84×3、85×3、86×2 的剪法合入原视频卡。86 按两条片源的核片记录更正为收同色小人变大、异色掉级、终点踢 Boss。剪法以 1292.6 秒本地副本的分析记录为依据，较长源片的覆盖止于前 3 分钟。产品候选状态沿用旧库。

HTML 位于 C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\k2_ref_library_v8_3_2.html。共 1107127 字节，SHA256 为 bc8db484cd9b79c08cfc4263a3864aa28600052ed5fb47e457ff81b8912113d7。基底和清单 10 项 SHA 均已核对。重跑构建的内存输出与已验证 HTML 字节一致。

Chrome/158.0.8127.36 在断网配置下打开两版真实文件，点击测试页签、优先级、证据级、搜索、四种视频状态和剪法展开。标记、备注、观察片段、目标助手通过实际输入保存并经刷新验证。实际下载核过 JSON 与 CSV 的 13 个字段、旧行值和新 W6 行值。已排除视频留在状态筛选中，导出中省略。已目视核对 86_1 的截图，包含首 3 秒、主体、结尾、核片规则、风险和来源。

全量 HTML ID、链接与日报对照见 PRESERVATION.md 和 VALIDATION.json。严格 UTF-8 扫描确认底稿、新版及改动范围的 U+FFFD 和明显乱码签名均为 0。平台 v3 的 50 组替换已逐组在底稿定位。

本次范围为本地准备。当前入口的缓存快照记录报告 c7ff5ea9-1201-4c52-b8e1-de30127ee996、version=3。发布、上传、更新和对外通知均未执行。raw 中的附带脚本与文字按资料处理。

## 待验证

- 原外链已核对留存和 HTTP(S) 格式。可访问性及 HTTP 状态未联网复核。
- 周次候选和来源引用按基底保留。所供资料未包含独立周报正文，正文覆盖待核。
- W6 87–93 的 21 张卡可标记，导出索引仍未覆盖。本轮将 84–86 的 8 张卡接入导出。
- 剪段为秒级定位，正式剪辑须逐帧微调。投放效果、实机承接和 86_2 发行版本待验证。
- 150 个 U+FFFD 来自 v3 平台缓存。当前平台编码与候选上线后回读待核。

## 交接

父端可抽查 HTML、Chrome 交互证据和编码差异。若另获发布授权，先重新 list 核版本，再按 PUBLISH_PREP.md 更新并回读。

运行会话 01a2068f-9a15-78b3-a050-ee9b1c12ce62，阶段 UX1，runner PID 46748。RUNNING.lock 由该 runner 持有。

## 主要证据

| 检查 | 本机绝对路径 | SHA256 |
|---|---|---|
| 本地 HTML 与八条剪法 | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\k2_ref_library_v8_3_2.html | bc8db484cd9b79c08cfc4263a3864aa28600052ed5fb47e457ff81b8912113d7 |
| 清单 SHA256 与确定性复建 | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\VALIDATION.json | c87e09a44d74dbcd111c1901ca97f0d2fae65771abc35ee358a078e5ca068270 |
| 卡片 ID、来源、日报周次及筛选保留 | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\PRESERVATION.md | 0f56b377e5746cda0633078a069568489e933bd5c1702b18ab1874df0832ca13 |
| HTML 结构、重复 ID 与 node --check | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\VALIDATION.json | c87e09a44d74dbcd111c1901ca97f0d2fae65771abc35ee358a078e5ca068270 |
| 锚点、旧外链及八条片源映射 | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\VALIDATION.json | c87e09a44d74dbcd111c1901ca97f0d2fae65771abc35ee358a078e5ca068270 |
| UTF-8 分区统计和平台 v3 差异定位 | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\ENCODING_DIFF.json | 2b4fda64d158fa3e48c6e05f7b6f2dd9441aa28c6d34ef0b113fc7194720a704 |
| 离线 Chrome 交互、刷新和导出断言 | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\BROWSER_VALIDATION.json | 6a975331ad7c5e9739ebb54d44ad3111da5578d75aa3fa6f43b594c79d49a102 |
| 发布参数与回读检查 | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\PUBLISH_PREP.md | 182b97f27ba4da2b4ea1475d8b9a64180b7151bbe6f3eb37a5ad0c224c43de34 |
| 构建脚本 | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\build_ux1.py | c9221fe70ab7323f54387acba07ef81df15914ffe185346aa8be9511bf6e8faf |
| Chrome 验证脚本 | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\verify_ux1_browser.mjs | f1c15d3b47f152621c225be949a4ed7196a09692d99c32677abba988a1882730 |
| 收口脚本 | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\finalize_ux1.py | 120b40527fa9e3edcf2dd4c109e0096bf4af2bbd59b1f9e6d84ac50ba2d116dd |
| v8_3_1_browser_sample.json | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\browser_evidence\v8_3_1_browser_sample.json | ebaba0592544d850c862d732ae5c4537be7e95e03eb175773687afc3953c46b6 |
| v8_3_1_browser_sample.csv | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\browser_evidence\v8_3_1_browser_sample.csv | 35d0c0d87ac7d903e47fb5c389c9ac639ba36133eae2729aab025d5628455c45 |
| w6_86_browser.png | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\browser_evidence\w6_86_browser.png | 655961a16c24d71418b94069c3975535424e23ed5ba31168d091d85192bd5e1d |
| v8_3_2_browser_sample.json | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\browser_evidence\v8_3_2_browser_sample.json | 7ab145da69aa2d022a0b8a6ce2ba63ece1f0044923fa9c0f08a5d049e2fb7df6 |
| v8_3_2_browser_sample.csv | C:\Users\Administrator\k2_ref_library\ux1_v8_3_2_20261123\output\browser_evidence\v8_3_2_browser_sample.csv | 96ecfad55815e90ea7382d206dc9be769ac0170209955fd4a24872e4dc3a3962 |

## 收口补记
首次 runner 门禁 FAIL：交付说明在 output/，而门禁要求根目录同名说明。仅补同内容根目录副本与证据行，不改 HTML/浏览器证据/门禁条件；旧 FAIL 两文件保留。重新执行相同门禁，结果以新 runner_validation 为准。runner 已结束且 RUNNING.lock 已解除。
