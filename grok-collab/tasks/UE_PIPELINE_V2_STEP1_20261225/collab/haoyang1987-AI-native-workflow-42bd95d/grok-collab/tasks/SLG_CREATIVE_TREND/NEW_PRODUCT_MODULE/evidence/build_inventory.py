from pathlib import Path
import json,re,csv,hashlib,shutil,collections
ROOT=Path('/workspace/tasks/SLG_CREATIVE_TREND/NEW_PRODUCT_MODULE')
MON='oc_086fff1d4c4495841ad8dd91acb7fd52'; PUB='oc_f7721dcba33a03744dab197c0193fdd0'; UX='oc_94f999d122d77b1e0f58227803a5b1dd'; DATA='oc_cf6c4da9b22b17144f410b14ed51dc9d'
names={MON:'SLG线上及新品监控',PUB:'竞品发行数据信息同步群',UX:'UX竞品监控（机器人私聊）',DATA:'DataAI / Datalens（机器人私聊）'}
records={}
def add(m,p,kind,state='原始消息全文'):
 m=dict(m);m['source_file']=str(p);m['source_kind']=kind;m['read_state']=state
 m['content']=str(m.get('content',''))
 if 'invited ' in m['content'] and 'to the group' in m['content']:return
 key=m.get('message_id') or m.get('message_app_link') or f"{m['chat_id']}|{m.get('create_time')}|{hashlib.sha256(m['content'].encode()).hexdigest()}"
 if key in records:return
 m['inventory_id']='MSG_'+hashlib.sha256(key.encode()).hexdigest()[:12];records[key]=m
for p in [Path('/workspace/rev1016/mac')/f for f in ['intel_'+MON+'.json','intel_'+PUB+'.json','week_all.json','today_all.json']]:
 for m in json.loads(p.read_text()).get('data',{}).get('messages',[]):
  if m.get('chat_id') in [MON,PUB]:add(m,p,'UX产品播报' if m['chat_id']==MON else '聚合情报推送')
# Current successful full p2p sources, no other private conversations copied.
for p in [Path('/workspace/feishu-digest/work-1125/raw/p2p.json'),*Path('/workspace/feishu-digest-tmp').glob('work-*/raw/p2p.json')]:
 for m in json.loads(p.read_text()).get('data',{}).get('messages',[]):
  cid=m.get('chat_id');t=str(m.get('content',''))
  if cid==UX and '新素材分析' in t:add(m,p,'UX逐款素材周报')
  if cid==DATA and '新游发现' in t:add(m,p,'DataAI新品发现')
def parse_md_section(p,selector,cid,kind,state='原始消息全文'):
 txt=p.read_text()
 for sec in re.split(r'(?m)^### ',txt):
  if not sec.strip() or not selector(sec.splitlines()[0]):continue
  body='\n'.join(sec.splitlines()[1:])
  chunks=re.split(r'(?m)^(?=\d\d-\d\d \d\d:\d\d )',body)
  for c in chunks:
   ma=re.match(r'(\d\d-\d\d \d\d:\d\d) ([^:\n]+): (.*)',c,re.S)
   if not ma:continue
   t,sender,content=ma.groups();link=re.search(r'(?m)^  link: (https?://\S+)',content)
   content=re.sub(r'(?m)^  link: .*','',content).strip()
   add({'chat_id':cid,'chat_name':names[cid],'create_time':'2026-'+t,'sender':{'name':sender},'content':content,'message_app_link':link.group(1) if link else ''},p,kind,state)
for p in [Path('/workspace/feishu-digest/work-1125/raw/extra_full.md'),*Path('/workspace/feishu-digest-tmp').glob('work-*/raw/extra_full.md')]:parse_md_section(p,lambda h:'intel_new' in h and MON in h,MON,'UX产品播报')
parse_md_section(Path('/workspace/feishu-digest-tmp/work-1119/full_key_today.md'),lambda h:h.startswith('SLG线上及新品监控'),MON,'UX产品播报')
# Remove duplicate Nov19 Top Lords if also present in Nov20's exact full export.
by=collections.defaultdict(list)
for k,m in records.items():by[(m['chat_id'],m.get('create_time'))].append(k)
for kk,ks in by.items():
 if len(ks)>1 and kk[0]==MON:
  ks.sort(key=lambda k:len(records[k]['content']),reverse=True)
  for k in ks[1:]:del records[k]
for p in [Path('/workspace/feishu-digest/work-1125/raw/grp_msgs.md'),*Path('/workspace/feishu-digest-tmp').glob('work-*/raw/grp_msgs.md')]:parse_md_section(p,lambda h:h.startswith('竞品发行数据信息同步群'),PUB,'聚合情报推送','采集器截断摘录（最多300字符）')
ms=sorted(records.values(),key=lambda m:(m.get('create_time',''),m['chat_id']))
(ROOT/'raw/RELEVANT_MESSAGES.jsonl').write_text(''.join(json.dumps(m,ensure_ascii=False)+'\n' for m in ms))
# Only verified source group metadata, not the whole chat list.
d=json.loads(Path('/workspace/feishu-digest/work-1125/raw/chats.json').read_text())
items=d.get('data',{}).get('items') or d.get('data',{}).get('chats') or []
(ROOT/'raw/VERIFIED_GROUP_METADATA.json').write_text(json.dumps({'source_file':'/workspace/feishu-digest/work-1125/raw/chats.json','identity':d.get('identity'),'ok':d.get('ok'),'groups':[x for x in items if x.get('chat_id') in names]},ensure_ascii=False,indent=2))
# Already-read full documents: copy only topic-specific source, no other private reports.
shutil.copyfile('/workspace/rev1016/mac/md/ux_battleburg.md',ROOT/'raw/UX_Battleburg_full.md')
shutil.copyfile('/workspace/rev1016/mac/md/ux_sgs.md',ROOT/'raw/UX_Sanguosha_full.md')
s=Path('/workspace/feishu-digest-tmp/work-1120/raw/intel_full.md').read_text();s=s.split('\n## 链接已记录')[0]
(ROOT/'raw/UX_TopLords_full.md').write_text(s)

def urls(t):return list(dict.fromkeys(re.findall(r'https?://[^\s)<>\]"，]+',t)))
def base_row(product,m,category):
 return dict(product=product,source_category=category,source_chat_name=names[m['chat_id']],source_chat_id=m['chat_id'],message_date_CST=m.get('create_time'),message_id=m.get('message_id',''),inventory_message_id=m['inventory_id'],original_message_url=m.get('message_app_link',''),local_raw='raw/RELEVANT_MESSAGES.jsonl#'+m['inventory_id'],original_export=m['source_file'],product_side='未知',publishing_side='未知',pairing='未配对',article_url='',article_read_state='无独立文章已读取',full_article_local='',recording_or_material_links='',public_urls='',test_release_status='未知',theme='未知',entry_and_core_loop='未知',SLG_integration='未知',target_user='未取得明确自述',difference='未知',publishing_content_promise='未知',publishing_rhythm='未知',design_intent_evidence='未见开发者/作者立项原话；不得将研究判断当动机',counterevidence_and_unknowns='未核真实花费、留存和成熟回本',source_excerpt=m['content'],name_resolution='明确')
rows=[]
for m in ms:
 t=m['content'];cid=m['chat_id']
 if cid==MON:
  products=[]
  for n in ['Battleburg','三国杀·烽烟策','Ugga Bugga: Bonkdom Rising','我在古代有座城','Top Lords','Last Beacon: Survival','吾剑之路','Dupe Troops']:
   if n in t:products.append(n)
  for n in products:
   r=base_row(n,m,'UX新品/产品迭代播报');uu=urls(t)
   r['recording_or_material_links']=' | '.join(x for x in uu if '/file/' in x or '/drive/folder/' in x)
   r['public_urls']=' | '.join(x for x in uu if any(h in x for h in ['play.google.com','apkcombo','download.com','fengyance.com']))
   r['product_side']='有（UX体验/分析，非本轮实机复验）'
   if n not in ['Top Lords','吾剑之路','Dupe Troops']:r.update(publishing_side='有（同条正文）',pairing='同一播报已同时含产品和发行解释')
   else:r.update(publishing_side='未取得该条发行侧解释',pairing='产品侧单边；商业化设计不等于发行策略')
   article={'Battleburg':'https://funplus.feishu.cn/wiki/YVKVwrBJviTJfkky0IOc9mwuneb','三国杀·烽烟策':'https://funplus.feishu.cn/wiki/QqK7wnOIjif4vKk1NvicHxIjnve','我在古代有座城':'https://funplus.feishu.cn/wiki/BgGnwQLHFiC5YSkZBVMcnctFn7g','Top Lords':'https://funplus.feishu.cn/wiki/PAnHweZhRiXCDQkEyK7cDh89nYc','吾剑之路':'https://uxinsights.funplus-inc.com/casual-game-list/','Dupe Troops':'https://uxinsights.funplus-inc.com/casual-game-list/'}.get(n,'')
   r['article_url']=article
   full={'Battleburg':'raw/UX_Battleburg_full.md','三国杀·烽烟策':'raw/UX_Sanguosha_full.md','Top Lords':'raw/UX_TopLords_full.md'}.get(n,'')
   r['full_article_local']=full;r['article_read_state']='已复用并阅读全文导出' if full else ('仅有链接，文章未读取；消息正文已读' if article else '同条消息解释已读；未发现独立文章链接')
   details={
   'Battleburg':('9月底小幅买量测试，10月停止（UX截至10月12日描述）','中世纪移动城堡','摇杆割草+吞噬升级/Buff；约20分钟转城建，27分钟走格子，约1h10大地图（UX记录）','WOS-like城建+卡牌关卡+LW-like大地图','入口机制和任务引导有版本迭代，不仅视觉换皮','移动城堡割草+PVP/街机建造/主堡进化','9月底测试后10月停止；无成功因果'),
   '三国杀·烽烟策':('2026-10-08首测；截至10月16日未大规模宣发','三国IP','身份阵营+赛季推演；回合卡牌表现，底层自动战斗','率土-like；身份影响赛季目标/策牌，不替换核心循环','IP机制进入赛季与大地图，不仅角色皮肤','三国杀IP+主忠反内；少数小体量KOL商单','首测阶段小规模KOL；未取得后续放量信息'),
   'Ugga Bugga: Bonkdom Rising':('截至2026-10-16测试/上架产品；具体首测日未知','卡通原始人部落','城建居民管理→绕城探索；5v5放置RPG+捡垃圾','COK-like前期+LW-like大地图','原始人视觉；UX指出前期资源/建造等待卡点','原始人部落模拟经营','未知'),
   '我在古代有座城':('2026-11-15国内App及小程序上线（UX）','三国+瘟疫医馆','摇杆医馆经营→城建城外探索→约1小时大地图','Last Asylum-like / DW-like','县衙审讯、食物发放；UX评价整体品质较好','UX称主要投放AI古代医馆题材素材；未逐条核AI工艺','截至11月17日早期爬榜；不能当留存或商业验证'),
   'Top Lords':('UX称2026Q2上线；10/21、11/05、11/19系统更新','中世纪王国','跑酷引入→LW-like核心循环；家臣/战车/王国职务迭代','LW框架与节奏上嫁接COK/Kingshot官职生态','少派遣操作+更深家臣抽卡；战车养成与大地图增益','未取得对应当期发行解读；不能用产品商业化替代','产品迭代节奏明确；发行节奏未知'),
   'Last Beacon: Survival':('截至11月25日发行素材变化；首测/上线时间未取得','卡通海洋生存','WOS-like城建+绕城关卡+5人塔防+修复潜艇任务','Dark War-like与COK-like大地图','UX称近期产品侧变化不大；发行表达变化明显','UX称AI短剧+Raft经营演示+AI庇护所升级；AI工艺未独立核验','UX称近期加量、欧美T1及中东拉美；无实际花费'),
   '吾剑之路':('2026-11-09~15休闲监控周报；新测（UX）','未知具体世界观；自走棋','每天5个探索事件获得强化棋子→有限格子布阵→异步自动对战','非SLG新品主样本；仅相邻玩法观察','参考大巴扎式构筑；UX指出机制复杂和移动端门槛','未取得','未取得'),
   'Dupe Troops':('2026-11-09~15休闲监控周报；测试日未知','卡通军团','正负数值方块轮流分兵→自动战斗→五局三胜','局外类皇室战争卡牌养成/竞技场；非SLG主样本','数值方块与回合军团组合','未取得','未取得')}
   vals=details[n]
   for key,val in zip(['test_release_status','theme','entry_and_core_loop','SLG_integration','difference','publishing_content_promise','publishing_rhythm'],vals):r[key]=val
   if n=='Ugga Bugga: Bonkdom Rising':r['counterevidence_and_unknowns']+='；UX明确前期资源、建造等待卡点，品质一般'
   rows.append(r)
 elif cid==UX:
  n=t.split('|')[0].strip();r=base_row(n,m,'UX逐款素材周报（不是产品设计报告）')
  r.update(product_side='没有；不从广告倒推真实产品',publishing_side='有（完整周报推送摘要）',pairing='仅发行侧',article_read_state='完整卡片摘要已读；详情网页未读',test_release_status='卡片标记测试期；不等于本轮核实上线状态',publishing_rhythm='统计周期2026-11-09~2026-11-15；推送时间11月24日',article_url=next((u for u in urls(t) if 'competitor-ads-weekly-trends' in u),''),publishing_content_promise=t.split('**主方向：**')[-1].split('[查看该产品本周详情]')[0].strip(),counterevidence_and_unknowns='只有一周摘要；广告关联数/复用数非实际消耗；未读详情、未实机，不能判断产品设计与效果')
  if n=='Throne of Roses':r['name_resolution']='冲突：标题Throne of Roses，正文Tavern Legend；不用于产品归属结论';r['counterevidence_and_unknowns']+='；标题/正文产品错配待修复'
  rows.append(r)
 elif cid==DATA:
  n=re.search(r'\*\*([^*]+)\*\*',t).group(1).replace('\u200c','').strip();r=base_row(n,m,'DataAI新品发现（二手公开资料摘要，非UX双侧解读）')
  r.update(product_side='仅发现卡片的玩法介绍',publishing_side='无',pairing='未配对；发现线索',article_read_state='卡片全文已读；公众号/商店原文未打开',source_excerpt=re.sub(r'https://dataai\.funplus\.com/api/external-push/open\?[^\s)]+','[带签名详情链接仅保留在本地原始消息]',t),entry_and_core_loop=t.split('**玩法与特点：**')[-1].split('**值得关注：**')[0].strip(),difference=t.split('**值得关注：**')[-1].split('来源：')[0].strip(),test_release_status='来源文章日期不等于测试/上线日期；未知',counterevidence_and_unknowns='二手摘要；未读原文、未实机、没有发行侧证据；签名跳转地址仅保存在本地原始消息，不放公开矩阵')
  rows.append(r)
fields=list(rows[0])
with (ROOT/'SOURCE_MATRIX.csv').open('w',newline='',encoding='utf-8-sig') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
aggs=[]
for m in ms:
 if m['chat_id']==PUB:aggs.append(dict(date_CST=m['create_time'],read_state=m['read_state'],inventory_message_id=m['inventory_id'],original_message_url=m.get('message_app_link',''),links=' | '.join(urls(m['content'])),content=m['content']))
with (ROOT/'AGGREGATE_LINKS.csv').open('w',newline='',encoding='utf-8-sig') as f:w=csv.DictWriter(f,fieldnames=list(aggs[0]));w.writeheader();w.writerows(aggs)
stats={'relevant_message_events':len(ms),'source_messages_by_chat':dict(collections.Counter(m['chat_id'] for m in ms)),'matrix_rows':len(rows),'primary_unique_product_labels':len(set(r['product'] for r in rows)),'name_conflict_rows':sum(r['name_resolution']!='明确' for r in rows),'main_UX_product_rows':sum(r['source_category'].startswith('UX新品') for r in rows),'dual_side_UX_product_rows':sum(r['pairing'].startswith('同一播报') for r in rows),'full_articles_read':3,'aggregate_message_events':len(aggs),'full_text_message_events':sum(m['read_state']=='原始消息全文' for m in ms),'excerpt_only_message_events':sum(m['read_state']!='原始消息全文' for m in ms)}
(ROOT/'evidence/COUNTS.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2));print(json.dumps(stats,ensure_ascii=False,indent=2))
for cid in names:
 arr=[m for m in ms if m['chat_id']==cid];print(names[cid],len(arr),min((m.get('create_time','') for m in arr),default=''),max((m.get('create_time','') for m in arr),default=''))
