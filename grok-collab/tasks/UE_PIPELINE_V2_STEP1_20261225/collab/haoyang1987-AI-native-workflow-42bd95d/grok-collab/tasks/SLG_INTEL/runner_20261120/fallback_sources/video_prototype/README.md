# video_prototype

本轮信源与口径：仅采公开页面、RSS 或公开元数据接口。
运行：`python work/sources/video_prototype/fetch.py`
输出：`work/raw/video_prototype/20261120.jsonl`；失败或未采写同名 `.error`。
请求超时 20 秒，同一源串行；无自动重试、无 sleep。
不登录，不使用现有账号，不下载视频。
共用实现：`../common.py`、对应的 `*_collect.py` 与 `../dispatch.py`。
每条保留原始快照或验链证据；字段按 plan §2。
视频窗口：严格晚于 `2026-11-19T07:21:00+08:00`。
常见失败：HTTP 403/404、RSS 为空、风控、公开页只有登录或脚本壳。
先拉清单 RSS 核最近一条；近 90 天活跃者才日常扫。
八个指定频道只核防重复，Deconstructor of Fun 不发请求。
综合频道按指定题材筛；PocketGamerbiz 仅作背景。
