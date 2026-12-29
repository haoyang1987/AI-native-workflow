"""各源独立执行；异常只落本源错误，不影响其他源。"""
from common import *

SKIP={
 'x_public':'账号清单待补',
 'industry_news':'RSS 列表待补',
 'github':'停用不抓',
 'feishu_internal':r'不重抓；inbox\jarvis_fyi_20261116.md 可供筛选补充，不改写飞书结论；飞书群未接入',
 'datalens_creative':'登录态源未采',
 'sensortower':'登录态源未采',
 'xiaohongshu':'登录态源未采',
 'agg':'登录态源未采',
 'ux_insights':'登录态源未采',
 'own_perf':'登录态源未采',
 'steam_next_fest':'开展前不当日常源（仅有 2027-02 预告页）',
}

def run(source):
    try:
        if source in SKIP:
            return finish(source,[],[SKIP[source]],{'requested':False})
        if source in {'video_prototype','creator_play'}:
            from video_collect import run_video,run_creator
            return run_video() if source=='video_prototype' else run_creator()
        if source=='store_public':
            from store_collect import run_store
            return run_store()
        from public_collect import run_public
        return run_public(source)
    except Exception as ex:
        return finish(source,[],['源执行失败：'+str(ex)])
