# SLG 创意库工作台 · AIHOT 阅读逻辑（本地）

时间：2026-12-10 Asia/Shanghai  
依据：浩洋 t1737u / t1738u — 用现有创意库页面按 AIHOT 逻辑做前端工作台，后台也照搬；不另起独立热点站。

## 怎么打开

任选其一：

```bash
# 1) 直接用浏览器打开（推荐先试这个；数据已打进 workbench_data.js，不依赖 fetch）
xdg-open /workspace/tasks/K2_REF_LIBRARY/workbench_aihot_20261210/index.html
xdg-open /workspace/tasks/K2_REF_LIBRARY/workbench_aihot_20261210/admin.html

# 2) 本机静态服务（仅 127.0.0.1，不暴露公网）
cd /workspace/tasks/K2_REF_LIBRARY/workbench_aihot_20261210
python3 serve_local.py
# 然后打开 http://127.0.0.1:8765/ 与 http://127.0.0.1:8765/admin.html
```

## 文件

| 文件 | 作用 |
|---|---|
| `index.html` | 前端工作台（默认「今日值得跟」） |
| `admin.html` | 后台（信源 / 内容改分 / SelectBench / 运行 / 模型预算） |
| `workbench_data.js` / `.json` | 从 v8.3.16 `daily_items` 生成的真实数据 |
| `serve_local.py` | 可选本地静态服务 |
| `SELFCHECK.md` | 自检记录 |

## 未做（按要求）

- 未上传 AdClaw、未改线上 v11、未改 8788、未发飞书、未改例程
- 未部署 Docker/Postgres、未接付费模型
- SelectBench 未校准（标注样本 0）
- 未改 v8.3.16 源文件
