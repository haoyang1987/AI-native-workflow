"""创建本轮各源入口和简短说明；只写今日 work。"""
from common import *
from dispatch import SKIP

sources=['video_prototype','creator_play','store_public','steam_public','sensortower_public','ad_library_public',*SKIP]
sources=list(dict.fromkeys(sources))
for name in sources:
    folder=RD/'work'/'sources'/name
    folder.mkdir(parents=True,exist_ok=True)
    script='import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path(__file__).resolve().parents[1]))\nfrom dispatch import run\n\nif __name__ == "__main__":\n    run('+repr(name)+')\n'
    (folder/'fetch.py').write_text(script,encoding='utf-8')
    enabled='false' if name=='github' else 'trial'
    login='true' if name in {'datalens_creative','sensortower','xiaohongshu','agg','ux_insights','own_perf','feishu_internal'} else 'false'
    (folder/'source.yaml').write_text(f'name: {name}\nenabled: {enabled}\nlogin: {login}\nfrequency: daily\ntimeout_seconds: 20\nrequest_policy: "同一源串行，无重试、无 sleep，不使用 Cookie 或登录态"\ninputs: "RD/inputs（只读）"\n',encoding='utf-8')
    lines=[f'# {name}','',f'本轮信源与口径：{SKIP.get(name,"仅采公开页面、RSS 或公开元数据接口。")}',f'运行：`python work/sources/{name}/fetch.py`','输出：`work/raw/'+name+'/20261119.jsonl`；失败或未采写同名 `.error`。','请求超时 20 秒，同一源串行；无自动重试、无 sleep。','不登录，不使用现有账号，不下载视频。','共用实现：`../common.py`、对应的 `*_collect.py` 与 `../dispatch.py`。','每条保留原始快照或验链证据；字段按 plan §2。','视频窗口：严格晚于 `2026-11-18T07:38:00+08:00`。','常见失败：HTTP 403/404、RSS 为空、风控、公开页只有登录或脚本壳。']
    if name=='video_prototype': lines+=['先拉清单 RSS 核最近一条；近 90 天活跃者才日常扫。','八个指定频道只核防重复，Deconstructor of Fun 不发请求。','综合频道按指定题材筛；PocketGamerbiz 仅作背景。']
    if name=='store_public': lines+=['只处理监测清单 30 款和 Tiles Survive!；GP 固定 en/US。','与 11-18 同平台同包名基线比对，版本缺失保持 null。','HTML 同时保存在 `work/snap/store/`，缺失字段明确列出。']
    assert len(lines)<=30
    (folder/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
write_json(RD/'work'/'source_manifest.json',{'session':'slg20261119_fetch','stage':'fetch','hop':1,'sources':sources,'started_at':now()})
print(json.dumps({'sources':sources,'started_at':now()},ensure_ascii=False))
