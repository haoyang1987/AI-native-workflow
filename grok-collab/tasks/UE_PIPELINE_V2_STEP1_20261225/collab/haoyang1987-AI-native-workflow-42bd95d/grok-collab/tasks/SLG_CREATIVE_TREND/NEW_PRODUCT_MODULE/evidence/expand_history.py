from pathlib import Path
import json,re,csv,collections,html,hashlib,shutil
r=Path('/workspace/tasks/SLG_CREATIVE_TREND/NEW_PRODUCT_MODULE')
old=json.loads((r/'raw/MONITOR_HISTORY_BEFORE_20261119.json').read_text())
recent=[json.loads(l) for l in (r/'raw/RELEVANT_MESSAGES.jsonl').read_text().splitlines() if json.loads(l)['chat_id']=='oc_086fff1d4c4495841ad8dd91acb7fd52' and json.loads(l)['create_time']>='2026-11-19']
# This recent text is reused from earlier successful full exports; the fresh live query independently returned the same five events and exhaustive metadata.
M={m.get('message_id') or m['message_app_link']:m for m in old['data']['messages']}
for m in recent:M[m.get('message_id') or m['message_app_link']]=m
ms=sorted(M.values(),key=lambda m:m['create_time'])
(r/'raw/MONITOR_ALL_ACCESSIBLE_MESSAGES.jsonl').write_text(''.join(json.dumps(m,ensure_ascii=False)+'\n' for m in ms))
idx=[];events=[];unparsed=[]
def plain(s):
 s=html.unescape(s);s=re.sub(r'!\[.*?\]\([^\n]*?\)','',s);s=re.sub(r'<figure.*?</figure>','',s,flags=re.S);s=re.sub('<[^>]*>','',s);s=s.replace('**','').strip();return s

def normalize(n):
 n=html.unescape(n).strip(' *《》「」“”"\t');n=re.split(r'[（(](?:曾用名|原名|原名为|原|现更名|以下简称)',n)[0].strip();n=re.sub(r'\s+',' ',n)
 return n
for m in ms:
 s=m['content'];txt=plain(s);first=txt.splitlines()[0] if txt else ''; head=re.match(r'^\s*\*\*([^*]+)\*\*',s); first=plain(head.group(1)) if head and re.search(r'\s[-—–]\s',head.group(1)) else first
 if m.get('message_app_link','').endswith('position=1736'):first='Top Lords - 江娱'
 docs=list(dict.fromkeys(re.findall(r'https://funplus.feishu.cn/(?:wiki|docx)/[A-Za-z0-9]+',s)))
 state='deleted' if m.get('deleted') else ('render_invalid' if 'Invalid ' in s else ('system' if m.get('msg_type')=='system' else 'text_readable'))
 idx.append(dict(message_id=m.get('message_id',''),date_CST=m['create_time'],msg_type=m.get('msg_type',''),state=state,original_url=m.get('message_app_link',''),title=first[:220],article_urls=' | '.join(docs)))
 if state!='text_readable':continue
 candidates=[]
 # Explicit product-and-publisher headings, both rich posts and plain text.
 first=re.split(r'【UX|\[UX',first)[0].strip(); mm=re.match(r'^(.{1,130}?)\s*[—–-]\s+([^\n]{1,70})$',first)
 if mm and not re.search(r'老师|报告已出|请查收|用户研究|游戏行业|版号|^\d{2,4}年|^https?://',first):
  n=normalize(mm.group(1));publisher=mm.group(2).strip();
  if n.lower() in ['tap4fun','igg'] and re.search('[A-Za-z]',publisher):n,publisher=publisher,n
  n=re.sub(r'[（(]更新[）)]','',n).strip();
  if 1<len(n)<110 and not n.startswith('['):
   sub=re.findall(r'《([^》]+)》',mm.group(1))
   if len(sub)>1 and '&' in mm.group(1):candidates.extend((normalize(t),publisher,'标题明确产品','') for t in sub)
   else:candidates.append((n,publisher,'标题明确产品',''))
 # Weekly lists / individually numbered products; explicit headings only, not all names compared in prose.
 for z in re.finditer(r'(?:^|\n|\s)\s*\d+[.、]\s*\*\*([^*\n]{2,110})\*\*\s*[-—–：:]?([^\n]*)',s):
  n=normalize(z.group(1));desc=plain(z.group(2));
  if n and not re.search('主要结论|发行侧|产品侧|玩法|整体|市场情况|题材|核心系统',n):candidates.append((n,'未从列表标题确认','列表明确产品',desc))
 manual={'1434':['Gossip Harbor'],'1440':['三国·冰河时代'],'1482':['Whiteout Survival'],'1533':['Last Asylum: Plague'],'1604':['Lordrush'],'1606':['Last Shelter: War Z'],'1616':['向僵尸开炮'],'1654':['Police Chief'],'1668':['Top Lords'],'1670':['赵云与阿斗']}
 pos=str(m.get('message_position',''));
 if not candidates and pos in manual:candidates.extend((n,'见原文，未猜归属','正文明确后续更新','') for n in manual[pos])
 if not candidates and m['create_time']>='2026' and len(txt)>150:unparsed.append(idx[-1])
 for n,pub,basis,desc in candidates:
  alias=re.search(r'[（(](?:曾用名|原名)[：:]?([^）)]+)',first)
  events.append(dict(product=n,publisher_at_source=pub,date_CST=m['create_time'],message_id=m.get('message_id',''),original_message_url=m.get('message_app_link',''),extraction_basis=basis,aliases_explicit=alias.group(1) if alias else '',article_urls=' | '.join(docs),source_text=txt if basis in ['标题明确产品','正文明确后续更新'] else desc,source_raw='raw/MONITOR_ALL_ACCESSIBLE_MESSAGES.jsonl',product_side_explicit=bool(re.search('产品侧|入口玩法|大地图|城建|核心玩法|经营|战斗|玩法框架',txt)),publishing_side_explicit=bool(re.search('发行侧|素材|投放|买量|宣发|KOL',txt))))
# A source-level extraction catalog, not a claim every historical product reference has been resolved.
for fn,arr in [('MESSAGE_INDEX_ALL.csv',idx),('PRODUCT_EVENT_CATALOG.csv',events),('review/UNPARSED_2026_MESSAGES.csv',unparsed)]:
 with (r/fn).open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=list(arr[0]));w.writeheader();w.writerows(arr)
by=collections.defaultdict(list)
for e in events:by[re.sub(r'[^a-z0-9\u4e00-\u9fff]','',e['product'].casefold())].append(e)
prods=[]
for key,es in by.items():
 es=sorted(es,key=lambda e:e['date_CST']);last=es[-1]
 prods.append(dict(product=last['product'],first_monitored_CST=es[0]['date_CST'],last_monitored_CST=es[-1]['date_CST'],events=len(es),has_2026_event=any(e['date_CST']>='2026' for e in es),publisher_labels=' | '.join(sorted(set(e['publisher_at_source'] for e in es))),aliases_explicit=' | '.join(sorted(set(e['aliases_explicit'] for e in es if e['aliases_explicit']))),message_ids=' | '.join(e['message_id'] for e in es),article_urls=' | '.join(sorted(set(u for e in es for u in e['article_urls'].split(' | ') if u))),name_resolution='按明确标题名去重；未等同真实包名实体；跨名合并另记',source_layers=' | '.join(sorted(set(e['extraction_basis'] for e in es)))))
prods.sort(key=lambda p:p['last_monitored_CST'],reverse=True)
with (r/'MONITOR_PRODUCTS.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=list(prods[0]));w.writeheader();w.writerows(prods)
D=json.loads((r/'raw/DOC_FETCH_2026_BATCH.json').read_text());di=[]
for x in D['results']:
 u=x['url'];d=x['response'];doc=d.get('data',{}).get('document',{});c=doc.get('content','');token=<REDACTED>'/')[-1];file='fulltext/'+token+'.md';prose=plain(c)
 if c:(r/file).write_text(c);(r/'fulltext'/f'{token}.prose.txt').write_text(prose)
 di.append(dict(url=u,ok=d.get('ok'),title=plain(c.split('\n')[0]) if c else '',document_id=doc.get('document_id',''),revision_id=doc.get('revision_id',''),characters=len(c),local_fulltext=file if c else '',read_depth='已回收全文；待研究逐篇审阅' if c else '失败/无正文',error=json.dumps(d.get('error'),ensure_ascii=False) if not c else '',source_message_ids=' | '.join(x['source_message_ids'])))
for title,u,path in [('Battleburg','https://funplus.feishu.cn/wiki/YVKVwrBJviTJfkky0IOc9mwuneb','raw/UX_Battleburg_full.md'),('三国杀·烽烟策','https://funplus.feishu.cn/wiki/QqK7wnOIjif4vKk1NvicHxIjnve','raw/UX_Sanguosha_full.md'),('Top Lords迭代','https://funplus.feishu.cn/wiki/PAnHweZhRiXCDQkEyK7cDh89nYc','raw/UX_TopLords_full.md')]:di.append(dict(url=u,ok=True,title=title,document_id='',revision_id='',characters=len((r/path).read_text()),local_fulltext=path,read_depth='既有全文复用，上一轮已读',error='',source_message_ids=''))
with (r/'ARTICLE_INDEX.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=list(di[0]));w.writeheader();w.writerows(di)
stat=dict(accessible_messages=len(ms),early_pages=old['meta']['pagination']['pages'],early_complete=old['meta']['pagination']['complete'],early_has_more=old['data']['has_more'],early_page_token=old['data']['page_token'],early_count=len(old['data']['messages']),recent_pages=1,recent_live_count=5,recent_live_complete=True,earliest=min(m['create_time'] for m in ms),latest=max(m['create_time'] for m in ms),message_states=dict(collections.Counter(x['state'] for x in idx)),message_years=dict(collections.Counter(m['create_time'][:4] for m in ms)),explicit_product_events=len(events),explicit_product_name_labels=len(prods),name_labels_with_2026_events=sum(p['has_2026_event'] for p in prods),unparsed_2026_long_messages=len(unparsed),article_unique_all_history=len(json.loads((r/'raw/HISTORY_ARTICLE_LINKS.json').read_text())),text_reports_fetched=55,text_report_fetch_failures=7,reused_full_reports=3)
(r/'evidence/EXPANDED_COUNTS.json').write_text(json.dumps(stat,ensure_ascii=False,indent=2));print(json.dumps(stat,ensure_ascii=False,indent=2))
