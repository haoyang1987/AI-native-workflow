from pathlib import Path
import csv,json,re,collections,hashlib
r=Path('/workspace/tasks/SLG_CREATIVE_TREND/NEW_PRODUCT_MODULE')
def rd(p):return list(csv.DictReader((r/p).open(encoding='utf-8-sig')))
def wr(p,a):
 keys=list(dict.fromkeys(k for x in a for k in x))
 with (r/p).open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(a)
def key(s):return re.sub(r'[^a-z0-9\u4e00-\u9fff]','',s.casefold())
E=rd('PRODUCT_EVENT_CATALOG.csv');A=rd('ARTICLE_INDEX.csv');old=rd('checkpoint_1939/SOURCE_MATRIX.csv');by=collections.defaultdict(list)
for e in E:by[key(e['product'])].append(e)
alias_specs=[
 ('The Last Duo',['Last Duo: Survival'],'DD5BdsFqvo20PdxheBrcyQw7ned'),
 ('Vice Throne',['Mafia Monopoly','Gangster Go','Mafiapoly'],'MeM8w9MBpiiaiIkTlstct1s5nPf'),
 ('Top Force: Commander',['Top General','Top Commander'],'IrMDwV2itiAFeqkkBcPcIOTsncg'),
 ('Shelter Defense',['Bunker Siege'],'BenZwu2WhiS1VykixkVcb5UJnet'),
 ('Last Asylum: Plague',['Plague Hospital: Survival'],'L2zGwhLNQiLvJuk4Y06cYyzWn8d'),
 ('Z Route: Redemption',['Death Route Survivor'],'Osb1wApBVii3OSk0b1hcWqG7ntd'),
 ('MistCrush Survival',['Within the Dome: Survival','Oxygenless Survival'],'X5UPwevlNilwyUkruJoc9u0Tn0c'),
 ('九霄仙府',['龙之复苏'],'JuAOwzwwqiTgKHkdSXzclWmrnSg'),
 ('Dead Outbreak',['Zombie Bastion'],'AwjFwq8Q7iDRfdk8biocbR6mnSf'),
 ('EvoNations: Forge History',['Warlords: Chaos of Ages'],'https://applink.feishu.cn/client/chat/open?openChatId=oc_086fff1d4c4495841ad8dd91acb7fd52&position=1730')]
rep={};aliases=[]
for canonical,aka,ref in alias_specs:
 url=ref if ref.startswith('https:') else next((x['url'] for x in A if x['url'].endswith(ref)),'')
 for n in [canonical]+aka:rep[key(n)]=key(canonical)
 aliases.append(dict(canonical=canonical,explicit_aliases=' | '.join(aka),source_url=url,basis='原文明确曾用名/商店测试名；不凭厂商相同合并',labels_found_in_history=' | '.join(n for n in [canonical]+aka if key(n) in by)))
wr('ENTITY_ALIASES.csv',aliases)
canon=collections.defaultdict(list)
for k,es in by.items():canon[rep.get(k,k)].extend(es)
# Hand-reviewed case annotations: observations attributed to UX, not our own game/video tests.
C=[
 ('我在古代有座城','BgGnwQLHFiC5YSkZBVMcnctFn7g','三国瘟疫/医馆','摇杆治病经营→城建探索→约1小时大地图','LW式无自由行军世界+DW式前中期','UX称上线素材以医馆题材AI剧情为先，尚非经营展示为主','内部记载26年11月15日，公开TapTap标注11月12日；平台/版本口径分列，未统一成首发日','产品有经营，不等于广告主打经营；AI工艺/消耗未独立证明'),
 ('The Last Duo','DD5BdsFqvo20PdxheBrcyQw7ned','末日/宠物狗','搜打撤→带出金币换SLG资源；射击/宠物养成逐步绑定','SLG建造/英雄养成与搜打撤资源承接','十月发行段称狗与末日生活/改造/建造AI剧情；摘要又称最新版本未监控到素材','文章并列多个测试版本，不能把发行观察拼成同一时点','摘要与十月发行段存在时间口径矛盾；深度与减负并存，留存效果未知'),
 ('Ashshot: Survival','UY2mw91PgiDZzjkYvWKcmqd8nug','卡通丧尸','Thronefall入口→摇杆小队RPG，加入踩格子/二选一选择门','DW式城建和自由行军大地图；自动建造/自动推关','UX列AI剧情、塔防演示、小队RPG+选择门等多路并行','2月→6月→11月三轮版本变化','自动化减负也可能使目标提前耗尽；UX高强度体验时长不是留存统计'),
 ('Shelter Defense','BenZwu2WhiS1VykixkVcb5UJnet','沙漠/地下避难所/丧尸','路径塔防改中心塔防；搜打撤作较轻的章节式数值副本','WOS式内城经营与大地图','美女开场+横版搜打撤/地下经营；美女要素未实装','7月首测→9月二测，10月报告','塔防复杂度降低；广告承诺与产品内容不完全一致'),
 ('Vice Throne','MeM8w9MBpiiaiIkTlstct1s5nPf','黑帮','大富翁主循环→与街区挂钩→退为独立副玩法；跑酷前置','流程向LW靠拢；原文旧版世界为COK式','上线期街机经营/潜行射击，非只投大富翁','24年11月→25年11月→26年5月→9月更名上线','创新并非单向加深；不能用作者收入估算认定回本或解释撤回原因'),
 ('Hope Under Fire','SH16wyiKTigvwpkLYVXcGrl9npc','战争/丧尸/战地医院','医院经营→武器装备生产；前25分钟剧情经营，约55分钟世界','经营资源/剧情与LW式推关城建连接','题材开场+经营演示；战线对推/AI剧情/前线作战多开场','9月首测；UX记载德国早期小量测试','场景扩写而非只换皮；不能由早期展示估计推广全市场有效'),
 ('Z Route: Redemption','Osb1wApBVii3OSk0b1hcWqG7ntd','写实丧尸','常规跑酷→城建绕城→约25分钟大地图','LW式长线框架','连续门/射击解锁/柱子/环形路径突出战力增长；另有剧情','25年6月/11月→26年8月版本','UX明确该版本未实装发行端微创新；公开评论仅作错配风险个案'),
 ('Top Lords','I7JNwrpwfinMKck9Qccc5qZ4nId','冰雪中世纪','跑酷连续门/旋转门/柱子→城建；领主头衔替代拯救任务','LW式前中期，复用Winter Lord部分美术','微创新跑酷展示；部分机制进入实装关卡','6月→8月；另复用11月迭代报告','部分实装，不是所有广告都完全一致；与Z Route构成对照'),
 ('Frontier War','PTIZwmaNxi0FNtk9CzqciG0unfh','卡通中世纪','跑酷微机制，打柱/打金人部分实装；王权升级','LW式城建/自由行军世界','差异化跑酷，打柱/打金人/旋转门/叠牌等','25年9月→26年3月→9月','不能把素材列出的每种机制都当作已实装'),
 ('Top Force: Commander','IrMDwV2itiAFeqkkBcPcIOTsncg','冰雪/兵人','铁匠铺生产→放置军团→卡牌/轻RTS；战斗解锁区域','LW式英雄城建世界','人海对推→雪地拉线+轻战术；不同版本素材方向变化','24年12月→25年5月/10月→26年6月/8月','策略反馈与操作负担同时增加；并非统一变轻'),
 ('Marmot Shelter','XQxtwTTQ4iukd6k49JccYQcdn2j','土拨鼠/丧尸','地下格子间+铁匠铺经营/战斗；后加居民派遣','与MarmotShot相同WOS式养成、活动、世界','地下建造/数值战斗/土拨鼠剧情','25年8月国内小程序→26年海外多测','同资产不同入口可作试验设计启发；测试动机为UX推断非研发声明'),
 ('MarmotShot','XQxtwTTQ4iukd6k49JccYQcdn2j','土拨鼠/丧尸','Kingshot式塔防入口；常规城建和副关','与Marmot Shelter相同WOS式长线','以塔防演示为主，另有题材/城镇素材','26年1月首次海外测试','必须与Marmot Shelter分成两款，不因资产/长线相同合并'),
 ('Last Asylum: Plague','L2zGwhLNQiLvJuk4Y06cYyzWn8d','中世纪瘟疫','治病→金币→雇工→扩院；缺资源引出城建','加入绕城/任务后连接LW式大地图','猎奇题材开场+经营；流水线/战斗组合；少量剧情','25年9月无大地图→12月接入→26年2月发行报告','故事、经营、战斗可以组合；不能把题材统一当AI工艺证据'),
 ('九霄仙府','JuAOwzwwqiTgKHkdSXzclWmrnSg','修仙/微信小程序','铁匠铺→8月改跑酷；拾取道具小兵升阶与修仙境界呼应','从Winter Lord式前期改LW式，世界约25分钟','1月铁匠铺/实机讲解/修仙剧情；8月新包未监控到发行','1月→8月；不能合并两版产品/素材','题材可贯穿养成而入口仍换成熟框架；新版发行缺口保留'),
 ('Dead Outbreak','AwjFwq8Q7iDRfdk8biocbR6mnSf','丧尸','迭代塔防→26年7月更换LW式跑酷包体','大地图前置约25分钟，城内加跑酷副本','旧版塔防素材；7月新包尚未监控到素材','25年9月/12月→26年7月','反例：不是所有塔防都会深化；不要用旧版素材替新版发行填空'),
 ('MistCrush Survival','X5UPwevlNilwyUkruJoc9u0Tn0c','毒气/颜色圈→弱化生存包装','摇杆经营/居民流水线→挖矿割草RPG','COK式世界和城建基本保留','从颜色圈经营改挖矿割草展示','报告旧标题25.12但正文含26年3月更新；一处25年3月疑似日期错位','创新撤回/题材变视觉遮挡的反例；日期冲突不擅自纠正')]
case={key(x[0]):x for x in C};reviewed_tokens={x[1] for x in C}|{'RVw2wnVWtii09lkanaqc96Y4nxh','WpYBdyQYXo4kvIx1KBbcMDoDnpd','CHykwVwyTi6SOlkbq0DcKNh1ndg'}
for a in A:
 if a['url'].split('/')[-1] in reviewed_tokens:a['read_depth']='已读完整正文的文字部分；未逐图/逐原片核验'+('；专题附录长表未逐产品实体化' if 'CHykw' in a['url'] else '')
# Aggregate Q2 file was discovered in a group post but is not a fetched text document.
A=[x for x in A if x['url']!='https://funplus.feishu.cn/file/Sq6rbFn70oUUbRxBmpAcAU0anCf']
A.append(dict(url='https://funplus.feishu.cn/file/Sq6rbFn70oUUbRxBmpAcAU0anCf',ok='False',title='2026上半年SLG新品测试情况（file附件）',document_id='',revision_id='',characters=0,local_fulltext='',read_depth='只读7月27日完整群摘要；未回收file正文',error='未尝试用docs命令读取非文档文件；不混入7次实际失败',source_message_ids='om_x100b6958947e6c88b1ca48c523653e9'))
wr('ARTICLE_INDEX.csv',A)
lookup={key(x['product']):x for x in old}
for x in old:lookup.setdefault(rep.get(key(x['product']),key(x['product'])),x)
rows=[]
for k,es in canon.items():
 es.sort(key=lambda e:e['date_CST']);last=es[-1];n=next((n for n,aka,ref in alias_specs if key(n)==k),last['product']);o=lookup.get(k,{});d=dict(o)
 d.update(product=n,source_category='真实监控群全历史标题/明确列表目录（非市场抽样）',source_chat_name='SLG线上及新品监控',source_chat_id='oc_086fff1d4c4495841ad8dd91acb7fd52',message_date_CST=last['date_CST'],message_id=last['message_id'],original_message_url=last['original_message_url'],local_raw='raw/MONITOR_ALL_ACCESSIBLE_MESSAGES.jsonl',source_excerpt=last['source_text'],first_monitored_CST=es[0]['date_CST'],last_monitored_CST=last['date_CST'],monitor_event_count=len(es),has_2026_event=any(x['date_CST']>='2026' for x in es),has_2026_primary_post=any(x['date_CST']>='2026' and x['extraction_basis']!='列表明确产品' for x in es),source_layers=' | '.join(sorted({x['extraction_basis'] for x in es})),historical_names=' | '.join(sorted({x['product'] for x in es})),all_message_ids=' | '.join(x['message_id'] for x in es if x['message_id']),all_message_urls=' | '.join(dict.fromkeys(x['original_message_url'] for x in es)),publisher_labels=' | '.join(sorted({x['publisher_at_source'] for x in es})),associated_article_urls=' | '.join(sorted({u for x in es for u in x['article_urls'].split(' | ') if u})),product_side_keyword_hint=any(x['product_side_explicit']=='True' for x in es),publishing_side_keyword_hint=any(x['publishing_side_explicit']=='True' for x in es),name_resolution='标点大小写去重；10组明确别名见ENTITY_ALIASES；其余包名/跨语别名仍待核',review_depth='已编目原始播报，尚未逐款人工精读',pairing='未人工核定；关键词线索不能当作双侧解读已配对',article_read_state='不由关联链接推定该产品全文已读',design_intent_evidence='未知；不从外观或公司归属推断真实立项动机',statistical_use='目录项；含休闲参考/成熟产品更新/历年产品，不计作新品数量或市场占比')
 if k in case:
  c=case[k];a=next(x for x in A if x['url'].endswith(c[1]));d.update(theme=c[2],entry_and_core_loop=c[3],SLG_integration=c[4],publishing_content_promise=c[5],publishing_rhythm=c[6],counterevidence_and_unknowns=c[7],article_url=a['url'],article_read_state='完整正文文字已读（不是完整原片观看）',full_article_local=a['local_fulltext'],review_depth='逐款全文文字深读',pairing='同一报告有产品/发行分节；版本对齐状态见未知项',product_side='UX作者试玩观察，非本轮独立实测',publishing_side='UX作者素材观察；展示估值不是实际消耗/回本',target_user='原作者/公开开发者未明确的部分保持未知',test_release_status='按报告多版本记录；监控时间不等于首测时间')
 elif o.get('full_article_local') and any(z in o.get('full_article_local','') for z in ['Battleburg','Sanguosha']):
  d.update(review_depth='上一轮完整正文文字深读复用',pairing=o.get('pairing','见上一轮逐款核对'),article_read_state='既有全文复用；未重看片')
 rows.append(d)
covered={rep.get(key(x['product']),key(x['product'])) for x in rows}
for o in old:
 if rep.get(key(o['product']),key(o['product'])) not in covered:
  d=dict(o);d.update(has_2026_event='',has_2026_primary_post='',review_depth='沿用先前其他来源线索；与当前群目录未完成实体匹配',statistical_use='来源层不同；不计作真实群去重新品数');rows.append(d)
# Attach newly opened, publicly verifiable store statements only.
P=[('P16','Ashshot: Survival','https://play.google.com/store/apps/details?id=com.ashshotsurvival.android','2026-10-30','SkyRise Digital；商店承诺战斗选择、50+关卡、英雄组合、重建避难所。','不能证明实装细节、AI制作、IGG母公司归属、消耗或留存。'),('P17','Z Route: Redemption','https://play.google.com/store/apps/details?id=com.zroute.global','2026-11-23','37GAMES GLOBAL；商店强调选择门、武器成长、联盟/团队。','不能证明所有广告微机制实装；广告错配评论是单人陈述，不能推算比例。'),('P18','Top Force: Commander','https://play.google.com/store/apps/details?id=com.project.idle.cd','2026-11-11','当前标题Top Force，Century Games；描述军营建设、武装士兵；更新记录含跨服劫掠/服务器事件。','商店更新可支持存在长线服务器系统，不能证明付费/留存表现；玩家抱怨非统计。'),('P19','Last Asylum: Plague','https://play.google.com/store/apps/details?id=com.phs.global','2026-11-20','37GAMES GLOBAL；经营医院、制药、塔防、采资源、英雄小队争城/扩张领土。','支持公开承诺横跨经营与战略，不证明全部玩家都完成承接或因此回本。')]
for d in rows:
 for pid,n,u,dt,f,b in P:
  if key(d['product'])==key(n):d.update(public_source_ids=' | '.join(filter(None,[d.get('public_source_ids'),pid])),public_verified_urls=' | '.join(filter(None,[d.get('public_verified_urls'),u])),public_product_or_publishing_facts=f,public_evidence_boundaries=b,public_checked_CST='2026-11-25 19:39 CST')

for d in rows:
 assoc=[a for a in A if a['url'] in d.get('associated_article_urls','').split(' | ') and a.get('local_fulltext')]
 d['associated_available_fulltext_urls']=' | '.join(a['url'] for a in assoc)
 d['associated_available_fulltext_paths']=' | '.join(a['local_fulltext'] for a in assoc)
 names=[key(n) for n in d.get('historical_names',d['product']).split(' | ') if len(key(n))>=5]
 d['dedicated_article_title_candidates']=' | '.join(a['url'] for a in assoc if any(n in key(a['title']) for n in names))
 d['article_linking_boundary']='关联全文可能用于参照；仅标题候选也须人工核对，不自动当双侧配对。'
rows.sort(key=lambda d:(str(d.get('has_2026_primary_post'))=='True',d.get('last_monitored_CST',d.get('message_date_CST',''))),reverse=True)
wr('SOURCE_MATRIX.csv',rows)
wr('SOURCE_MATRIX_2026_PRIMARY.csv',[x for x in rows if x.get('has_2026_primary_post') is True])
wr('SOURCE_MATRIX_2026_ALL_LABELS.csv',[x for x in rows if x.get('has_2026_event') is True])
wr('review/DEEP_READ_CASES.csv',[x for x in rows if x.get('review_depth') in ['逐款全文文字深读','上一轮完整正文文字深读复用']])
# Triage all 14 previously unparsed long posts; do not convert aggregate mentions or an old forward into 2026 new products.
U=rd('review/UNPARSED_2026_MESSAGES.csv')
for x in U:
 x['review_state']='已核全文/主题；非独立新品标题，不自动造新产品'
 x['classification']='专题/行业/站点或成熟产品动态'
 if x['date_CST'].startswith('2026-08-12'):x['classification']='2025年Pet Clash旧播报转发；不当2026首测'
 if x['date_CST'].startswith('2026-09-07'):x['classification']='跑酷微创新专题：文字机制已读，图中对照名单未逐图识别'
wr('review/AGGREGATE_POST_TRIAGE.csv',U)
stat=json.loads((r/'evidence/EXPANDED_COUNTS.json').read_text());stat.update(canonical_directory_labels=len(canon),source_matrix_rows=len(rows),directory_labels_2026=sum(x.get('has_2026_event') is True for x in rows),primary_post_labels_2026=sum(x.get('has_2026_primary_post') is True for x in rows),explicit_alias_groups=10,deep_read_text_reports=21,available_fulltext_reports=58,remaining_available_reports_not_deep_read=37,deep_case_rows=sum(x.get('review_depth') in ['逐款全文文字深读','上一轮完整正文文字深读复用'] for x in rows),unparsed_2026_long_posts_triaged=14,public_sources=19,public_products=13,note='所有label计数是实体目录进度，不是新品或SLG全市场产品数量；37份未深读不含更早历史尚未回收原文。')
(r/'evidence/EXPANDED_COUNTS.json').write_text(json.dumps(stat,ensure_ascii=False,indent=2))
(r/'public_raw/PUBLIC_ADDITIONS_20261125.json').write_text(json.dumps([dict(id=i,product=n,url=u,page_update_date=dt,checked_CST='2026-11-25 19:39',supported=f,not_supported=b) for i,n,u,dt,f,b in P],ensure_ascii=False,indent=2))
print(json.dumps(stat,ensure_ascii=False,indent=2))
