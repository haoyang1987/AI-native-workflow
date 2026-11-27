from pathlib import Path
import csv,json,collections,re
r=Path('/workspace/tasks/SLG_CREATIVE_TREND/NEW_PRODUCT_MODULE')
inputs=[('/workspace/feishu-digest/2026-10-22 飞书梳理.md',['The Last Duo','Train Hard','Farm Friends','Ugga Bugga: Bonkdom Rising']),('/workspace/feishu-digest/2026-11-02 飞书梳理.md',['Tiny War Survival Express','Empire: Titans & Dragons','Lost Day: Survival','Survival Refuge','Top Survivors','Zombie Island','Top Museum','Ugga Bugga: Bonkdom Rising','Ashshot']),('/workspace/feishu-digest/2026-11-10 飞书梳理.md',['Farm Rise: Survival','Ant Survival: Merge Empire','Castaway Clash','三国志：王道天下','Last Throne','Lost Day: Survival','Ugga Bugga: Bonkdom Rising','Survival War','海洋時代-Ocean Age']),('/workspace/tasks/SLG_INTEL/inbox/jarvis_fyi_20261113.md',['Lands of Cartel','Barren Survival: Oasis Ark','The War for Survival','Pentaforge','Farm Rise: Survival','Ant Survival: Merge Empire','Castaway Clash','Lost Day: Survival','Ugga Bugga: Bonkdom Rising','Survival War','Last Throne'])]
short={'Lost Day: Survival':'Lost Day','Ugga Bugga: Bonkdom Rising':'Ugga Bugga','海洋時代-Ocean Age':'海洋時代'}
leads=[]
for path,products in inputs:
 lines=Path(path).read_text().splitlines()
 for n in products:
  pat=short.get(n,n);ss=[(i+1,l) for i,l in enumerate(lines) if pat in l]
  leads.append(dict(product=n,source_digest=path,source_lines=';'.join(str(i) for i,l in ss),read_state='历史梳理/收件转述已读，原始播报及逐款文章未回收，不计原始消息数',excerpt='\n'.join(l for i,l in ss),article_url='https://funplus.feishu.cn/docx/DD5BdsFqvo20PdxheBrcyQw7ned' if n=='The Last Duo' else ''))
with (r/'DIGEST_ONLY_LEADS.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=list(leads[0]));w.writeheader();w.writerows(leads)
with (r/'SOURCE_MATRIX.csv').open(encoding='utf-8-sig') as f:rd=csv.DictReader(f);fields=rd.fieldnames;rows=list(rd)
known={x['product'] for x in rows};new=collections.defaultdict(list)
for l in leads:
 if l['product'] not in known:new[l['product']].append(l)
for n,ls in sorted(new.items()):
 row=dict.fromkeys(fields,'未知 / 未取得原文')
 row.update(product=n,source_category='历史梳理转述线索（不是原始UX播报）',source_chat_name='待回收原始来源核实，不能由摘要猜群',source_chat_id='',message_date_CST='原消息日期待核；摘要见source_excerpt',message_id='',inventory_message_id='',original_message_url='',local_raw='DIGEST_ONLY_LEADS.csv',original_export=' | '.join(l['source_digest'] for l in ls),product_side='转述可能涉及；原文未核',publishing_side='转述可能涉及；原文未核',pairing='不得算已配对',article_url='',article_read_state='只读历史摘要/收件，不等于读原文',full_article_local='',recording_or_material_links='',public_urls='',test_release_status='摘要含测试/上线描述；本轮未核原文',design_intent_evidence='未知；没有开发者立项原话',counterevidence_and_unknowns='不得把摘要转述升级为已核事实；同名、发行主体、版本与源群待核',source_excerpt='\n\n'.join(l['source_digest']+'\n'+l['excerpt'] for l in ls),name_resolution='仅名称线索，未核产品ID')
 rows.append(row)
with (r/'SOURCE_MATRIX.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
stat=json.loads((r/'evidence/COUNTS.json').read_text());stat.update(primary_matrix_rows=stat['matrix_rows'],matrix_rows=len(rows),additional_digest_only_product_labels=len(new),digest_only_lead_rows=len(leads),digest_only_unique_labels=len(set(x['product'] for x in leads)),all_matrix_unique_labels=len(set(x['product'] for x in rows)))
(r/'evidence/COUNTS.json').write_text(json.dumps(stat,ensure_ascii=False,indent=2));print(json.dumps(stat,ensure_ascii=False,indent=2));print('additional only:',', '.join(new))
