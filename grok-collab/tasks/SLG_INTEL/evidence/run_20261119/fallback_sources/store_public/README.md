# store_public

本轮信源与口径：仅采公开页面、RSS 或公开元数据接口。
运行：`python work/sources/store_public/fetch.py`
输出：`work/raw/store_public/20261119.jsonl`；失败或未采写同名 `.error`。
请求超时 20 秒，同一源串行；无自动重试、无 sleep。
不登录，不使用现有账号，不下载视频。
共用实现：`../common.py`、对应的 `*_collect.py` 与 `../dispatch.py`。
每条保留原始快照或验链证据；字段按 plan §2。
视频窗口：严格晚于 `2026-11-18T07:38:00+08:00`。
常见失败：HTTP 403/404、RSS 为空、风控、公开页只有登录或脚本壳。
只处理监测清单 30 款和 Tiles Survive!；GP 固定 en/US。
与 11-18 同平台同包名基线比对，版本缺失保持 null。
HTML 同时保存在 `work/snap/store/`，缺失字段明确列出。
