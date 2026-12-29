"""Read rule execution for active ad sets in the largest paid campaign of each verified account."""
import sys
from concurrent.futures import ThreadPoolExecutor
from gateway_history import ROOT,bindings,call,gateway

def main():
    by_account={}
    for r in sorted(bindings(),key=lambda r:-r['cost']):
        if r['sg']=='Facebook Install Source':by_account.setdefault(r['account_id'],r['campaign_id'])
    jobs=[]
    for aid,cid in by_account.items():
        root='fadsets_'+cid
        if sys.argv[1]=='groups':
            jobs.append((root,'facebook_adset_list',dict(account_id=aid,campaign_id=cid)))
        else:
            result=gateway(root)
            if result is None:continue
            for row in result.get('items',[]):
                if str(row.get('campaign_id'))!=cid or str(row.get('account_id'))!=aid:continue
                gid=str(row['id'])
                jobs.append(('fgrule_'+gid,'facebook_adrules_history_get',dict(account_id=aid,object_id=gid,hide_no_changes=True,limit=100)))
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda x:call(*x),jobs))
if __name__=='__main__':main()
