"""离线修正解析结果并核题材，不重复请求已经保存的本轮证据。"""
from common import *
from store_collect import parse_gp,compare,baseline_index
from video_collect import topics,GENERAL

def refresh_store():
    src='store_public'; p=RAW/src/(DAY+'.jsonl')
    rows=[json.loads(x) for x in p.read_text(encoding='utf-8').splitlines() if x.strip()]
    old=baseline_index()
    coverage=json.loads((RAW/src/(DAY+'.coverage.json')).read_text(encoding='utf-8'))
    for r in rows:
        if r['type']!='app_update' or r['metrics'].get('platform')!='Google Play': continue
        new,vids=parse_gp(Path(r['raw_ref']).read_text(encoding='utf-8'))
        m=r['metrics']; m.update(new); compare(m,old.get(('Google Play',m['package_name'])))
        r['summary']=clean('商店更新说明（原文）：'+(m['whats_new'] or '公开页未展示更新说明'))[:200]
        r['published_at']=m['updated_on']
        for x in coverage:
            if x.get('package_name')==m['package_name']:
                x.update(changed=m['changed'],changed_fields=m['changed_fields'],unavailable_fields=m['unavailable_fields'],comparison_unavailable_fields=m['comparison_unavailable_fields'])
    write_json(RAW/src/(DAY+'.coverage.json'),coverage)
    errors=(RAW/src/(DAY+'.error')).read_text(encoding='utf-8').splitlines()
    finish(src,rows,errors,{'expected_products':31,'coverage_ref':str(RAW/src/(DAY+'.coverage.json')),'gp_success':sum(x['gp']=='成功' for x in coverage),'gp_missing':sum(x['gp']!='成功' for x in coverage),'ios_success':sum(x['ios']=='成功' for x in coverage),'gp_changed':sum(x.get('changed',False) and not x.get('baseline_missing',True) for x in coverage),'gp_fallback_changed':sum(x.get('changed',False) and x.get('baseline_missing',False) for x in coverage),'gp_baseline_missing':sum(x.get('baseline_missing',False) for x in coverage),'metadata_refreshed_from_snapshots_at':now()})

def review_video():
    src='video_prototype'; p=RAW/src/(DAY+'.jsonl')
    rows=[json.loads(x) for x in p.read_text(encoding='utf-8').splitlines() if x.strip()]
    candidates=json.loads((RAW/src/(DAY+'.candidates.json')).read_text(encoding='utf-8'))
    scans=json.loads((RAW/src/(DAY+'.scan.json')).read_text(encoding='utf-8'))
    by_url={x['url']:x for x in candidates}
    kept=[]; changes=[]
    for r in rows:
        e=by_url[r['url']]; m=r['metrics']
        matched=topics(e['title'],e['description'])
        m['topic_matches']=matched
        if r['object'] in GENERAL and not matched:
            e['decision']='复核排除：角色名 Strategist 不构成策略玩法证据'
            changes.append({'url':r['url'],'channel':r['object'],'reason':e['decision']})
            for s in scans:
                if s['name']==r['object']: s['retained']-=1; s['topic_rejected']+=1
            continue
        if r['object']=='Rise of Kingdoms' and 'congratulations' in r['title'].lower():
            m.update(is_video_proto=False,candidate_exclusion_reason='赛事祝贺短片，元数据未显示玩法展示；只作竞品发布备查')
        kept.append(r)
    p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in kept),encoding='utf-8')
    write_json(RAW/src/(DAY+'.candidates.json'),candidates)
    write_json(RAW/src/(DAY+'.scan.json'),scans)
    write_json(RAW/src/(DAY+'.review.json'),{'reviewed_at':now(),'changes':changes,'criteria':'综合频道只收明确题材相关视频；角色职能词不等同策略玩法。赛事祝贺片不计原型候选。'})
    status=json.loads((RAW/src/(DAY+'.status.json')).read_text(encoding='utf-8')); status['count']=len(kept); status['reviewed_at']=now(); write_json(RAW/src/(DAY+'.status.json'),status)
    print(json.dumps({'video_after_review':len(kept),'prototype_candidates':sum(x['metrics'].get('is_video_proto',False) for x in kept),'removed':len(changes)},ensure_ascii=False))

if __name__=='__main__':
    refresh_store()
    review_video()
