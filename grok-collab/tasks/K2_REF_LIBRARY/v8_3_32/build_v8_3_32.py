#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v8.3.32: 把 2026-12-29 灵感日报去重并入本地干净源 v8.3.31，不改孵化事实，不覆盖 v8.3.31 源文件。"""
from __future__ import annotations

import hashlib
import html
import json
import re
import subprocess
from collections import OrderedDict
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path("/workspace/tasks")
REPORT_DIR = ROOT / "SLG_INTEL/reports"
BASE = ROOT / "K2_REF_LIBRARY/v8_3_31/K2_新包装与新孵化_参考原型库_v8.3.31_2026-12-28.html"
OUT_DIR = ROOT / "K2_REF_LIBRARY/v8_3_32"
OUT = OUT_DIR / "K2_新包装与新孵化_参考原型库_v8.3.32_2026-12-29.html"
OUT_JSON = OUT_DIR / "daily_items_v8_3_32.json"
OUT_LOG = OUT_DIR / "INGEST_LOG.md"
SHA_FILE = OUT_DIR / "SHA256SUMS.txt"

DAILY_DATES = [
    "2026-11-16", "2026-11-17", "2026-11-18", "2026-11-19", "2026-11-20", "2026-11-23", "2026-11-24", "2026-11-25", "2026-11-26", "2026-11-27", "2026-11-30", "2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04", "2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11", "2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17", "2026-12-18", "2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-25", "2026-12-28", "2026-12-29",
]
TOPIC_ORDER = ["K1", "K2", "NEO", "孵化"]
ITEM_RE = re.compile(r"^##\s+(\d+)\s*·\s*(.+?)\s*$", re.M)
FIELD_RE = {
    "saw": re.compile(r"\*\*看到了什么\*\*：\s*(.*?)(?=\n\*\*|\Z)", re.S),
    "relation": re.compile(r"\*\*和我们有什么关系\*\*：\s*(.*?)(?=\n\*\*|\Z)", re.S),
    "how": re.compile(r"\*\*我们能怎么用\*\*：\s*(.*?)(?=\n\*\*|\Z)", re.S),
    "board": re.compile(r"\*\*要不要浩洋拍板\*\*：\s*(.*?)(?=\n\*\*|\Z)", re.S),
}
LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
YT_RE = re.compile(r"(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/|youtube\.com/shorts/)([A-Za-z0-9_-]{11})")
GAP_HINT = re.compile(r"(未核实|待核|先并存|片源缺口|未把其中一种当成|先核后再当|未声称|待验证)")

DAY_NOTES = {
    "2026-11-16": "新口径首发，正文 8 条，均为视频原型；附录未写数量缺口。",
    "2026-11-17": "正文 7 条，附录写明无数量缺口。当日已在公司 PC 成稿，当时未推送飞书；11-18 补推了其中 3 条，入库按来源去重，保留 11-17 原文。",
    "2026-11-18": "正文 8 条，附录写明数量达标、无须写数量缺口。其中 Topdeck Automat、Bannerlings、Clicky Islands 注明为 11-17 补入，已去重。",
    "2026-11-19": "正文 6 条，均为已核开的视频原型；6 条在 6–8 口径内，正文未写数量缺口。附录写明与 11-18 已推送的 Cash & Ammo 去重，该条未进当日正文，本轮也未另计。",
    "2026-11-20": "正文 6 条，均为已核开的视频原型；6 条在 6–8 口径内，正文未写数量缺口。",
    "2026-11-23": "新口径试跑周一日报。正文 8 条，均为已核 YouTube oEmbed 的视频原型；条数与视频原型数已达标，无需写缺口。",
    "2026-11-24": "正文 8 条，均为已核 YouTube oEmbed 的视频原型；条数与视频原型数已达标，无需写缺口。",
    "2026-11-25": "正文 6 条，均为可参考视频原型；窗口内新视频 8 条，去重后正文 6 条，条数与视频原型数已达标。Call of Dragons 1.0.55 更新预告与 11-24 已报同属一次更新，按 7 天同对象合并不进正文；IGN 与 GameTrailers 的 Stylia 预告为同一官方片，只保留 IGN 链接。",
    "2026-11-26": "正文 7 条，均为可参考视频原型；窗口内新视频 16 条，条数与视频原型数已达标。综合频道里 GTA 6 等无明确题材证据的条目未入正文；纯商店变更 3 款留给周报。",
    "2026-11-27": "正文 8 条，均为可参考视频原型；其中《Station to Station》为阶段 B 按说明补入。综合频道无明确题材证据的条目未入正文；纯商店变更留给周报。",
    "2026-11-30": "新口径试跑周一日报。正文 5 条，均为可参考视频原型；窗口内新视频 22 条、原型候选 20 条。不够 6 条的原因：7 天内同对象合并了《Probably Stolen》《Forge the Fates》《Attack of the Astrals》《Memoria Rhapsody》；综合频道《DRONES》《Cards n\u2019 Varmints》《Astral Throne 2》没有核到明确的放置、经营、策略或生存证据，未入正文。纯商店变更 5 款留给周报。",

    "2026-12-01": "正文 4 条，均为可参考视频原型；窗口内新视频 7 条、原型候选 6 条。不够 6 条的原因：7 天内同对象合并了《Attack of the Astrals》；《Surviving Mars: Relaunched》为 11-17、11-24 已报对象的系列续集 Stream 5，未入正文；PocketGamerbiz 节目只作背景；综合频道窗口内其余预告没有核到明确的放置、经营、策略或生存证据，未拿来凑数。纯商店变更 3 款留给周报。",
    "2026-12-02": "正文 1 条，为可参考视频原型；窗口内新视频 7 条、原型候选 7 条。不够 6 条的原因：7 天内同对象合并了《Attack of the Astrals》；《Bannerlings》在 11-17、11-18 已报组军自动战斗，今日只是另一位作者的新实玩，说明未给出可独立写成用法的新钩子；quill18《Peasant Powered Portugal》Ep 24 / Ep 25 为长线大策略系列续集，说明仍是频道套话；综合频道因说明出现 strategy 一词保留的《One More》，商店与预告均为多人轮盘/喝酒派对，未建立可借鉴的放置、经营、生存或策略循环；《Pale Coins》是开放世界动作 RPG，未建立放置、经营、策略或生存证据。综合频道其余预告没有核到明确题材证据，未拿来凑数。纯商店变更 6 款留给周报。",
    "2026-12-03": "正文 6 条，均为可参考视频原型；窗口内新视频 15 条、原型候选 15 条。7 天内同对象合并了《Attack of the Astrals》；《Kingdom Two Crowns: Pharaoh Lands》在 12-02 已报，今日只是另一位作者的新实玩；《Probably Stolen》在 11-26 已报店主经营，今日为 Stream 3，说明仍是同一段商店介绍。综合频道《Cronos: Lazarus》是生存恐怖动作 DLC；《Jurassic World Evolution 3》圣地扩展、《Planet Zoo 2》更新 1 与《Cities: Skylines 2》公园扩展都只展示新物种或景观，没有可独立写成用法的经营循环，未拿来凑数。纯商店变更 4 款留给周报。",
    "2026-12-04": "正文 6 条，均为可参考视频原型；窗口内新视频 16 条、原型候选 16 条。7 天内同对象合并了《Attack of the Astrals》；《Cronos: Lazarus》在 12-03 已拒收同一对象。综合频道《Perfect Hosts》是第三人称动作射击；《Plants vs. Zombies: Replanted》只是重制上线预告；《Volvy's Game Factory》是叙事短片；《Strategic Command: Korea》是赞助发售直播；GTA 6 银行潜行指南与 Rise of Kingdoms 联盟竞猜短片未拿来凑数。GameTrailers 同期《Thief: Reign of Ash》与 IGN 为同一官方预告，正文只用 IGN。纯商店变更 8 款留给周报。",
    "2026-12-07": "新口径试跑周一日报。正文 8 条，均为可参考视频原型；窗口内新视频 25 条、原型候选 25 条。7 天内同对象合并了《Attack of the Astrals》《Probably Stolen》《Dungeonbound》；quill18《Peasant Powered Portugal》Ep 26 为长线续集、说明仍是频道套话；《BLUE PRINCE》说明未给出放置、经营、策略或生存证据；综合频道《GTA 6》随机遭遇未拿来凑数；RoK 与 Call of Dragons 的巴黎社区聚会回顾、RoK 延时短片与 Warpath 军官教程因说明过短或不是可复用的玩法循环未入正文；《Queen's Domain》为动作 RPG 探索，《AscendiA》为动作肉鸽爬塔，《Everbloom》为轻松种植社交，均未建立可独立写成用法的循环；《Witherbloom》偏生存动作 RPG 搜刮，本轮正文优先更能写成短循环的条目。纯商店变更 4 款留给周报。",
    "2026-12-08": "正文 4 条，全部是可参考视频原型（达到至少 3 条的要求，但不够 6 条）。不够 6 条的原因：窗口只有 12-07 06:04 之后约一天；窗口内新视频里，Retromation《CitaDrill》在 12-01 已作为正文条 1 报过，quill18《Probably Stolen》Stream 5 是系列续集（11-26 已报店主经营），DasTactic《Dawn of War IV》在 12-01 已报；GameTrailers、GameSpot、PC Gamer 其余窗口内条目是射击、格斗、角色扮演 DLC、赛车或电影预告，没有放置、经营、策略或生存的可写循环；PocketGamerbiz 6 条只作背景；creator_play 今日 3 条是 DroidCrunch 的 Linux/Kubernetes 认证内容，不是游戏；试玩广告库仍是缺口。纯商店变更 2 款留给周报。",
    "2026-12-09": "正文 3 条，全部是可参考视频原型（达到至少 3 条的要求，但不够 6 条）。不够 6 条的原因：窗口只有 12-08 07:09 之后约一天；窗口内新视频里，quill18《Peasant Powered Portugal》Ep 27 是长线续集，说明仍是频道套话；quill18《Blue Prince》Day 3、Day 4 在 12-07 已按解谜、无放置/经营/策略/生存证据拒收；Rise of Kingdoms 是指挥官时装预览；Warpath 补丁预览以圣诞活动、基地皮肤和兑换码为主，另一条军官教程短片说明为空；GameTrailers 多条是 VR 展示会的恐怖、竞速、军事模拟或撤离射击；IGN、GameSpot、PC Gamer 窗口内条目多为电影、GTA 或动作角色扮演；PocketGamerbiz 只作背景；试玩广告库仍是缺口。纯商店变更留给周报。",
    "2026-12-10": "正文 4 条，全部是可参考视频原型（达到至少 3 条的要求，但不够 6 条）。不够 6 条的原因：窗口只有 12-09 07:09 之后约一天；Nookrium 的《Colonials》在 12-04 已报同一对象；quill18《Blue Prince》Day 5 是 12-07、12-09 已拒收的解谜续集；quill18《Surviving Mars!》Machine Utopia 扩展 Stream 1 是 11-17、11-24、12-01 已按系列续集处理的同一对象，说明仍是频道套话；GameTrailers 的《Wartales》Fardensa 扩展和《Star Trek Voyager》Year of Hell 扩展说明以剧情、阵营选择为主，写不出可见玩法循环；综合频道其余条目多为电影、GTA、动作或格斗；creator_play 唯一一条是 AI 语音客服测评；试玩广告库仍是缺口；纯商店变更留给周报。",
    "2026-12-11": "正文 4 条，全部是可参考视频原型（达到至少 3 条的要求，但不够 6 条）。不够 6 条的原因：窗口只有 12-10 07:04 之后约一天；GameTrailers 的《CitaDrill》发售预告在 12-01（Wanderbots 实玩）已报同一对象，12-08 已按同对象去重；quill18《Blue Prince》Day 6 是 12-07、12-09、12-10 已拒收的解谜续集；quill18《Peasant Powered Portugal》Ep 28 是长线续集、说明仍是频道套话；IGN / GameTrailers 的《Minecraft x Shrek》只是皮肤联动；IGN《10 Million Pixels》是弹球找金色像素的物理小游戏；Splattercatgaming《TankRat》与 Retromation《Caves of Qud: Diaspora》属动作载具战斗和沙盒肉鸽 RPG，写不出可迁移的放置、经营、策略循环；Wanderbots 的图书馆整理模拟偏叙事整理；PocketGamerbiz 两条是行业讲座，只作背景；creator_play 今日 0 条；试玩广告库仍是缺口；纯商店变更留给周报。",
    "2026-12-14": "今天收到 6 条，全部是可参考视频原型（达到 6 条和至少 3 条视频原型的要求）。窗口是 12-11 07:05 之后的周末三天；未入选的主要是已报对象（《Woodland Rebels》11-26 已报，《Tavern Rivals》此前已评分未入正文）、解谜或系列续集、社区访谈和皮肤主题，详见附录。试玩广告库仍是缺口；纯商店变更留给今日周报。",
    "2026-12-15": "今天收到 6 条，全部是可参考视频原型（达到 6 条和至少 3 条视频原型的要求）。窗口是 12-14 06:05 之后；未入选的主要是已报对象（《Frostpunk 2: The Surge》12-11 已报）、系列续集和解谜续集，以及说明没写出玩法的联动或剧情预告，详见附录。试玩广告库仍是缺口；纯商店变更留给周一周报。",
    "2026-12-16": "今天收到 6 条，全部是可参考视频原型（达到 6 条和至少 3 条视频原型的要求）。最值得看的是 Rise of Kingdoms 频道发布的 Julius Caesar Prime 统帅解读：拆解这名统帅的核心机制、使用场景和高共识搭配，片中注明统帅真实表现要等 KVK 开战才清楚。另外有 Nookrium 的《Citystate Metropolis》实玩（无网格分区的沙盒城市建造，规划与法规驱动城市成长），GameTrailers 的《Tiny Routes》公布预告（极简策略解谜，把小小的公交线路养成城市交通网），GameTrailers 的《V.O.L.T. Survivors》公布预告（1–4 人科幻割草肉鸽，组合配件把基础手枪变成清屏武器），Retromation 的《Slotline》首玩（把轨道赛车玩具做成放置增量赛车生涯），以及 GameTrailers 的《Wei Qing》实机预告（西汉背景，融合战略治理、即时动作战斗与政治抉择）。窗口是 12-15 07:02 之后；未入选的主要是系列续集（quill18《Peasant Powered Portugal》Ep 30、《Blue Prince》Day 10）、《Astral Throne 2》（11-30 已按无明确策略证据处理）、解谜和开放世界 RPG，以及《Vampire Survivors: Final Update》（联动更新预告，留作备选），详见附录。试玩广告库仍是缺口；纯商店变更留给周一周报。",
    "2026-12-17": '今天收到 7 条，全部是可参考视频原型（达到 6 条和至少 3 条视频原型的要求）。最值得看的是 Rise of Kingdoms 频道发布的 Cleopatra VII Prime 统帅解读：拆解这名统帅的核心机制、使用场景和共识最高的搭配，片中注明统帅真实表现要等 KVK 开战才清楚。另外有 GameTrailers 的《Tiny Harbor》发售日预告（舒适放置经营，建港、自动化渔港，可在桌面模式下后台成长）、GameTrailers 的《Rolls and Dungeons》公布预告（赌场与地牢结合的增量游戏，战斗中转老虎机）、Wanderbots 的《TerraTech Legion》实玩（按方块拼装战车的割草建造）、GameTrailers 的《Fakutori》发售预告（从火水地气四种元素不断组合出新元素的休闲工厂游戏）、SayGames 的《Pachinko RPG》宣传片（柏青哥弹珠与塔防结合的僵尸生存），以及 Tiles Survive! 频道的互动剧集第 1 集（由观众投票决定后续剧情）。窗口是 12-16 07:08 之后；未入选的主要是 12-15 已报的《State of Survival》×《Dead by Daylight》联动续片、系列续集（quill18《Blue Prince》Day 13、《Probably Stolen》Stream 6）、12-15 附录已处理的《End of End》、纯解谜《Path Layers》，详见附录。试玩广告库仍是缺口；纯商店变更留给周一周报。',
    "2026-12-18": '今天收到 7 条，全部是可参考视频原型（达到 6 条和至少 3 条视频原型的要求）。最值得看的是 IGN 发布的《Rise of the Merchants》首个内容更新预告：这是持久在线世界里的中世纪城市建造、经济、政治与贸易模拟，更新加入季节、大师工坊、隐藏路径与贸易路线、纹章编辑器和任务。另外有 GameTrailers 的《Airship 2: Kingdoms Ablaze》公布预告（实时空战、贸易与工业网络、舰队指挥）、GameTrailers 的《Dig In》公开试玩预告（一战堑壕殖民地模拟，实时战术战斗）、DasTactic 的《Malignus》实玩（地牢建造加角色驱动的殖民地模拟，派喽啰去地面掠夺、再守住宝库）、GameTrailers 的《Star Trek: Outposts Unknown》2.0 更新预告（前哨建造，新增沙盒与挑战模式、无人机和站点间传送等物流工具）、GameTrailers 的《Find The Needle》抢先体验预告（从手工挖草垛到围绕草垛建自动化工厂），以及 Retromation 的《Postponed》试玩（经营游戏开发工作室的街机式 roguelite）。窗口是 12-17 07:01 之后；未入选的主要是 quill18《Peasant Powered Portugal》Ep 31（11 月起多次按长线系列续集处理）、PocketGamerbiz 背景访谈、Steam 冬季促销盘点，以及地牢爬行、恐怖、解谜等非目标品类，详见附录。试玩广告库仍是缺口：Google Ads Transparency 今日公开访问返回 HTTP 429；纯商店变更留给周一周报。',
    "2026-12-21": "今天收到 7 条，全部是可参考视频原型（达到 6 条和至少 3 条视频原型的要求）。最值得看的是 Age of Empires Mobile 频道发布的 Chaos Rift 新模式玩法视频：说明写这是一段教程，讲新模式的流程与规则、得分方式、Resonance 系统升级和活动奖励，并给出上线时间（预告期 Dec 23 – Dec 24，战斗期 Dec 25 – Dec 27）。另外有 Splattercatgaming 的《Gladiator Command》实玩（在古罗马经营角斗士学校，招募培养斗士、经营背后的生意，再看实时竞技场战斗）、GameTrailers 的《Primordial Empire》公开试玩预告（从干细胞起步培育生态的 2D 殖民地模拟）、DasTactic 的《Worldkampf '72》实玩（实时 4X 大战略，开发地块、管资源、扩张后要处理行政过度扩张和民怨）、GameTrailers 的《Dogwash》官方预告（从一块海绵起步，升级成全自动狗狗 SPA 的增量游戏）、Wanderbots 的《Mycelarium》实玩（引导菌丝网络找资源、建菌落的轻度增量），以及 Nookrium 的《Legends of the Round Table》大更新实玩（中世纪艺术风格的亚瑟王传说 RPG）。窗口是 12-18 07:12 之后的周末三天；未入选的主要是系列续集（quill18《Blue Prince》《Probably Stolen》《Peasant Powered Portugal》）、Steam 冬季促销盘点、PocketGamerbiz 背景播客、RoK 频道的社区投票与剧情短片、AoE Mobile 的皮肤主题片、已报对象的新视频（《Here Comes the Horde》11-18 已报、《Heroes of Might and Magic 3 Remake》11-23 已报、《Legendum》11-25 已报），以及 roguelike 卡牌、恐怖、RPG 等非目标品类，详见附录。试玩广告库仍是缺口：Google Ads Transparency 今日公开访问返回 HTTP 429；纯商店变更留给今日周报。",
    "2026-12-22": '今天收到 8 条，全部是可参考视频原型（达到 6 条和至少 3 条视频原型的要求）。最值得看的是 SayGames 频道发布的《War Factory - Merge & Battle》：说明写它把路径建造和战斗结合，指挥官搭建补给线、在奇幻关卡里击败敌人，并写有塔防策略；Google Play 页短述写“合并军队路径，武装行进中的英雄，征服敌方据点”。另外有 Wanderbots 的《Stellar Initiative 2》试玩实玩（肉鸽塔防，用轨道飞船空投建筑并从上方打击敌人）、GameTrailers 的《ReStory》手游上线预告（东京电子修理店经营）、GameTrailers 的《So Much Tea》公布预告（手工采茶到招动物帮手、建传送带）、GameTrailers 的《Wrap It Up》公布预告（从简陋车库做到专业汽车贴膜生意）、GameTrailers 的《Steel Bounty》抢先体验定档预告（机甲出击与佣兵公司经营交替）、Splattercatgaming 的《DRUDGE》实玩（丧尸地堡里按配额干活求生），以及 GameTrailers 的《The Signal: Stranded on Sirenis》抢先体验定档预告（剧情驱动的生存建造）。窗口是 12-21 06:04 之后约一天；阶段 A 抓取时 12 个频道 RSS 返回 HTTP 429，阶段 B 放慢重试后补回其中 11 个（仅 IGN 仍为 429），SayGames 与 Wanderbots 的 2 条入选片来自这次补抓。未入选的主要是已报对象的新视频（Nookrium《Citadrill》12-01 已报）、系列续集（quill18《Peasant Powered Portugal》Ep 33）、Last War 频道的圣诞剧情短片、RoK 频道说明只有社媒链接的 55 秒战斗短片、Call of Dragons 冬季更新预告，以及弹幕 JRPG、解谜 roguelike、圣诞 DLC 预告等，详见附录。试玩广告库仍是缺口：Google Ads Transparency 今日公开访问返回 HTTP 429；纯商店变更留给周一周报。',
    "2026-12-23": '今天收到 5 条，全部是可参考视频原型（视频原型达到至少 3 条的要求，但总数不够 6 条，缺 1 条）。缺口原因：窗口是 12-22 07:11 之后约一天，视频主源窗口内新视频 11 条，其中可写成「能怎么用」的目标品类新对象只有下面 5 条；其余是已报对象的新视频（Retromation《Probably Stolen》，11-26 已报店主经营）、Steam 冬季促销盘点、PocketGamerbiz 背景访谈、RoK 频道剧情短片、火影卡牌预告（只有一句「策略卡牌」，未写出玩法）、南极恐怖合作 FPS，以及联动、电影、年度盘点等非目标品类，详见附录。试玩广告库仍是缺口：Google Ads Transparency 落地页可开但检索未完成；纯商店变更留给周一周报。',
    "2026-12-24": '今天收到 6 条，全部是可参考视频原型，达到 6 条和至少 3 条视频原型的要求。最值得看的是 GameTrailers 发布的《Inkhaven》公布预告：说明写这是画在旧羊皮纸地图上的舒适城市建造，用墨水画出建筑、画出路，看着城市成长。另外有《Shop Crush》更新玩法预告（店主模拟加视觉小说，进货、讨价还价、管名声）、《Christmas Gingerbread Cookie Shop》合作更新预告（亲手做姜饼、接待顾客、按天结算）、《Element TD 3》实玩（元素组合塔防，并加入英雄）、Gate Guard Simulator 发售日预告（城堡门卫检查印信、决定谁能进城），以及《Winter Whiskers》评价预告（吸雪、修蒸汽管网、给小镇供能）。窗口是 12-23 07:05:40 之后。视频主源窗口内保留 14 条；其中 Dig In、Boom Busters: Island Battles 是已报对象的新视频，Indie Loop 里的 Wild Wild Eden 昨天已报，另有长线续集、促销盘点、PocketGamerbiz 背景和若干非目标品类，未拿来凑数。Shop Crush、姜饼店、门卫模拟和 Winter Whiskers 在阶段 A 被综合频道题材词筛掉，阶段 B 按说明和 Steam 页复核后补入。试玩广告库仍是缺口：Google Ads Transparency 落地页可开但检索未完成。纯商店变更留给周一周报。',
    "2026-12-25": '今天只收到 4 条，全部是可参考视频原型：视频原型达到至少 3 条，但总数不够 6 条，缺 2 条。最值得看的是 IGN 发布的《Martian Isolation》9 分钟实玩：说明写这是火星上的单人第一人称生存，要管理氧气、食物、水和电力，维持栖息地，再到地表找资源。另外有 Nookrium 的《Dwarf Fortress》实玩（在闹鬼苔原开一座小据点）、Wanderbots 的《Against the Storm》（标题强调降价，说明写的是永不停雨世界里的肉鸽城市建造），以及 SayGames 的《Fit to Pop》（按数字线索把格子分成矩形）。窗口是 12-24 07:04:31 之后。视频主源窗口内保留 8 条；其中 Martian Isolation 在 IGN 和 GameTrailers 各有一条，按同一对象只留 IGN 这条。Rise of Kingdoms 是冠军访谈，Enlisted 是军事射击的 Frontline 更新预告，Path of Exile 2 是动作角色扮演上手，均不进正文。综合频道其余窗口内条目是恐怖、GTA、格斗嘉宾或动作肉鸽，说明里没有放置、经营、策略、生存或试玩广告的依据，未补入。quill18 窗口内 1 条已按重复去掉。试玩广告库仍是缺口：Google Ads Transparency 落地页可开但检索未完成。纯商店变更留给周一周报。',
    "2026-12-28": '今天收到 7 条，全部是可参考视频原型（达到 6 条和至少 3 条视频原型的要求）。最值得看的是 Nookrium 发布的《Resilient》实玩：说明写在 17 世纪丧尸末日之后，带着少数幸存者建一座逐渐扩大的殖民地，白天发展、夜里防守。另外有 GameTrailers 的《Undead States of America》公布预告（俯视角丧尸策略，搜刮、建基地、跑补给）、Nookrium 的《Macaronpolis》实玩（从小店做成马卡龙工厂）、GameTrailers 的《Bravers》定档预告（造船、招募并管理船员）、Nookrium 的《Metropolis 1998》实玩（城市建造，标题把它比作 SimCity 与 The Sims）、SayGames 的《Detonate It》（放置炸药拆除建筑），以及 Wanderbots 的《Shortcircuit》实玩（自动战斗肉鸽，先搭一台机器再看它运转）。窗口是 12-25 07:01:36 之后的周末。未入选的主要是已报对象的新视频（《Toxic Frontier》12-11 已报、《Inkhaven》12-24 已报、《Cannon Keep》12-03 已报）、系列续集（quill18《Blue Prince》《Peasant Powered Portugal》）、年度盘点、Arknights: Endfield 开发者访谈，以及动作角色扮演、密室逃脱等非目标品类，详见附录。试玩广告库仍是缺口：Google Ads Transparency 落地页可开、检索未完成；纯商店变更留给今日周报。',
    "2026-12-29": '今天先看《One More Voyage》，为下一跳备足物资和为下一趟攒升级点，是两笔不同的账。《Growback》适合接着试，它让玩家在下刀前就要决定，是保住养出的嫁接，还是多拿种子。',
}

HISTORY = [
    {"date": "2026-11-11", "status": "未按灵感卡补录", "reason": "当日仍是旧版式（TopN / 竞品变化 / 选题候选），正文没有「看到了什么 / 能怎么用」四行结构，不能改写成新口径条目。"},
    {"date": "2026-11-12", "status": "无条目", "reason": "正文仅为「今日无重点」，没有可入库灵感卡。"},
    {"date": "2026-11-13", "status": "无条目", "reason": "正文仅为「今日无重点」，没有可入库灵感卡。"},
    {"date": "2026-11-14", "status": "无本地日报", "reason": "周六，任务卡与 reports/ 下没有当日日报文件。"},
    {"date": "2026-11-15", "status": "无本地日报", "reason": "周日，任务卡与 reports/ 下没有当日日报文件。"},
    {"date": "2026-11-21", "status": "无本地日报", "reason": "周六，例程仅工作日跑，reports/ 下没有当日日报文件。"},
    {"date": "2026-11-22", "status": "无本地日报", "reason": "周日，例程仅工作日跑，reports/ 下没有当日日报文件。"},
    {"date": "2026-11-28", "status": "无本地日报", "reason": "周六，例程仅工作日跑，reports/ 下没有当日日报文件。"},
    {"date": "2026-12-05", "status": "无本地日报", "reason": "周六，例程仅工作日跑，reports/ 下没有当日日报文件。"},
    {"date": "2026-12-06", "status": "无本地日报", "reason": "周日，例程仅工作日跑，reports/ 下没有当日日报文件。"},
    {"date": "2026-12-12", "status": "无本地日报", "reason": "周六，例程仅工作日跑，reports/ 下没有当日日报文件。"},
    {"date": "2026-12-13", "status": "无本地日报", "reason": "周日，例程仅工作日跑，reports/ 下没有当日日报文件。"},
    {"date": "2026-12-19", "status": "无本地日报", "reason": "周六，例程仅工作日跑，reports/ 下没有当日日报文件。"},
    {"date": "2026-12-20", "status": "无本地日报", "reason": "周日，例程仅工作日跑，reports/ 下没有当日日报文件。"},
    {"date": "2026-12-26", "status": "无本地日报", "reason": "周六，例程仅工作日跑，reports/ 下没有当日日报文件。"},
    {"date": "2026-12-27", "status": "无本地日报", "reason": "周日，例程仅工作日跑，reports/ 下没有当日日报文件。"},
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compact(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip())


def youtube_id(url: str):
    m = YT_RE.search(url or "")
    return m.group(1) if m else None


def source_key(links):
    for lk in links:
        yid = youtube_id(lk["url"])
        if yid:
            return "youtube:" + yid
    if links:
        return "url:" + re.sub(r"[#?].*$", "", links[0]["url"]).rstrip("/")
    return ""


def topics_of(relation: str):
    return [t for t in TOPIC_ORDER if t in (relation or "")]


def extract_source(saw: str, links):
    lead = compact(LINK_RE.sub("", saw or ""))
    if "，" in lead:
        lead = lead.split("，", 1)[0]
    if "。" in lead:
        lead = lead.split("。", 1)[0]
    labels = "；".join(lk["label"] for lk in links)
    if labels and labels not in lead:
        return compact(f"{lead}（{labels}）") if lead else labels
    return lead or labels or "来源见原文链接"


def item_gap_text(body: str) -> str:
    sents = re.split(r"(?<=[。；])", compact(body))
    hits = [s.strip() for s in sents if s.strip() and GAP_HINT.search(s)]
    return "".join(hits)


def parse_report(date: str) -> dict:
    md_path = REPORT_DIR / f"slg_intel_{date.replace('-', '')}.md"
    text = md_path.read_text(encoding="utf-8")
    rec = {"date": date, "path": str(md_path), "sha256": sha256_file(md_path), "lead": "", "items": []}
    first = ITEM_RE.search(text)
    rec["lead"] = compact(text[: first.start()] if first else text)
    matches = list(ITEM_RE.finditer(text))
    for i, m in enumerate(matches):
        body = text[m.end(): matches[i + 1].start() if i + 1 < len(matches) else len(text)].strip()
        fields = {k: compact(rx.search(body).group(1) if rx.search(body) else "") for k, rx in FIELD_RE.items()}
        blob = fields["saw"] + "\n" + fields["relation"] + "\n" + fields["how"]
        links = [{"label": a, "url": b} for a, b in LINK_RE.findall(blob)]
        rec["items"].append({
            "date": date,
            "n": int(m.group(1)),
            "title": compact(m.group(2)),
            "saw": fields["saw"],
            "relation": fields["relation"],
            "how": fields["how"],
            "board": fields["board"],
            "links": links,
            "topics": topics_of(fields["relation"]),
            "source": extract_source(fields["saw"], links),
            "source_key": source_key(links),
            "item_gaps": item_gap_text(body),
        })
    return rec


def ingest():
    days = [parse_report(d) for d in DAILY_DATES]
    seen = OrderedDict()
    deduped = []
    kept = []
    for day in days:
        for it in day["items"]:
            key = it["source_key"] or f"{it['date']}:{it['n']}:{it['title']}"
            it["dedup_key"] = key
            if key in seen:
                prev = seen[key]
                deduped.append({
                    "key": key,
                    "title": it["title"],
                    "url": it["links"][0]["url"] if it["links"] else "",
                    "skipped_date": it["date"],
                    "skipped_n": it["n"],
                    "kept_date": prev["date"],
                    "kept_n": prev["n"],
                    "reason": f"与 {prev['date']} 第 {prev['n']} 条来源相同（{key}），按日期及条目来源去重，保留较早原文。",
                })
                continue
            seen[key] = it
            kept.append(it)
    for it in kept:
        it["id"] = f"daily-{it['date'].replace('-', '')}-{it['n']:02d}"
    return {
        "built_at": datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z"),
        "base_html": str(BASE),
        "base_sha256": sha256_file(BASE),
        "days": [{
            "date": d["date"], "path": d["path"], "sha256": d["sha256"],
            "lead": d["lead"], "raw_item_count": len(d["items"]), "note": DAY_NOTES[d["date"]],
        } for d in days],
        "history_notes": HISTORY,
        "deduped": deduped,
        "items": kept,
        "counts": {
            "raw_items": sum(len(d["items"]) for d in days),
            "kept": len(kept),
            "deduped": len(deduped),
            "by_date_kept": {d: sum(1 for it in kept if it["date"] == d) for d in DAILY_DATES},
            "new_today": sum(1 for it in kept if it["date"] == "2026-12-29"),
        },
    }


def write_log(data):
    lines = [
        "# 灵感日报入库日志 · v8.3.32",
        "",
        f"- 生成时间：{data['built_at']}",
        f"- 基底 HTML：`{data['base_html']}`",
        f"- 基底 sha256：`{data['base_sha256']}`",
        f"- 入库日期范围：{DAILY_DATES[0]} ～ {DAILY_DATES[-1]}（另核 11-11 至 11-15、11-21、11-22、11-28、11-29、12-05、12-06）",
        f"- 正文原始条数：{data['counts']['raw_items']}",
        f"- 去重后入库：{data['counts']['kept']}",
        f"- 去重跳过：{data['counts']['deduped']}",
        f"- 今日（2026-12-29）新入库：{data['counts']['new_today']}",
        "",
        "## 按日保留条数",
        "",
    ]
    for d in data["days"]:
        kept_n = data["counts"]["by_date_kept"][d["date"]]
        lines.append(f"- {d['date']}：原文 {d['raw_item_count']} 条，入库 {kept_n} 条。{d['note']} 源 `{d['path']}` sha256 `{d['sha256']}`")
    lines += ["", "## 去重（有原文证据）", ""]
    if data["deduped"]:
        for x in data["deduped"]:
            lines.append(f"- 跳过 {x['skipped_date']} 第 {x['skipped_n']} 条「{x['title']}」，保留 {x['kept_date']} 第 {x['kept_n']} 条。{x['reason']} 链接：{x['url']}")
    else:
        lines.append("- 无。")
    lines += ["", "## 未按灵感卡补录的历史日报", ""]
    for h in data["history_notes"]:
        lines.append(f"- {h['date']}：{h['status']}。{h['reason']}")
    lines += [
        "",
        "## 处理原则",
        "",
        "- 只转录已出日报正文，不重新采集，不编数据，不改原有孵化内容（含 v8.3 已并入的 W6 84–93 候选，以及 v8.3.12 已并入的 W8 104–113 候选；W7 仍未入库）。",
        "- 每条保留日期、原始来源、可点击视频/试玩链接、「能怎么用」和原文里已写的缺口。",
        "- 用日期及条目来源（优先 YouTube 视频 ID）去重，保留较早日期的原文。重跑不重复加入。",
        "- 日报入库不等于批准制作，不自动开启 K1/K2 等生产任务。",
        "",
    ]
    OUT_LOG.write_text("\n".join(lines), encoding="utf-8")


def md_links_to_html(text: str) -> str:
    parts = []
    last = 0
    for m in LINK_RE.finditer(text or ""):
        parts.append(html.escape(text[last:m.start()]))
        label, url = m.group(1), m.group(2)
        parts.append(
            '<a href="%s" target="_blank" rel="noopener">%s</a>'
            % (html.escape(url, quote=True), html.escape(label))
        )
        last = m.end()
    parts.append(html.escape((text or "")[last:]))
    return compact("".join(parts))


def daily_card_html(it: dict) -> str:
    topics = it.get("topics") or []
    chips = "".join('<span class="chip">%s</span>' % html.escape(t) for t in topics)
    links_html = []
    for i, lk in enumerate(it["links"]):
        cls = "open-link" if i == 0 else "open-link secondary"
        links_html.append(
            '<a class="%s" href="%s" target="_blank" rel="noopener">%s ↗</a>'
            % (cls, html.escape(lk["url"], quote=True), html.escape(lk["label"]))
        )
    if not links_html:
        links_html.append('<span class="small">本条正文没有可点击视频或试玩链接</span>')
    gap = it.get("item_gaps") or ""
    gap_html = ('<p class="small"><b>原文缺口：</b>%s</p>' % html.escape(gap)) if gap else ""
    search = " ".join([
        it["date"], it["title"], " ".join(topics), it.get("source") or "",
        it["how"], it["saw"], it["relation"],
    ])
    return (
        '<article class="card daily-card" id="{id}" data-kind="daily" data-project="灵感日报" '
        'data-date="{date}" data-topics="{topics}" data-source-key="{skey}" data-search="{search}">'
        '<div class="top"><span class="kicker">{date} · 灵感日报</span><div class="chips">{chips}</div></div>'
        "<h3>{title}</h3>"
        '<div class="card-conclusion"><p class="k-label">能怎么用</p>'
        '<p class="how"><b>我们能怎么用：</b>{how}</p>'
        '<p class="open-links">{links}</p></div>'
        '<details class="more-detail"><summary>看到了什么、和我们的关系、来源与缺口</summary>'
        '<p class="fact"><b>看到了什么：</b>{saw}</p>'
        '<p class="meta"><b>和我们有什么关系：</b>{relation}</p>'
        '<p class="small"><b>日期：</b>{date}　<b>原始来源：</b>{source}　'
        "<b>要不要浩洋拍板：</b>{board}</p>{gap}</details></article>"
    ).format(
        id=it["id"],
        date=it["date"],
        topics=html.escape(" ".join(topics), quote=True),
        skey=html.escape(it.get("source_key") or "", quote=True),
        search=html.escape(search),
        chips=chips,
        title=html.escape(it["title"]),
        how=html.escape(it["how"]),
        links="".join(links_html),
        saw=md_links_to_html(it["saw"]),
        relation=html.escape(it["relation"]),
        source=html.escape(it.get("source") or ""),
        board=html.escape(it.get("board") or "—"),
        gap=gap_html,
    )


def daily_section(data: dict) -> str:
    days = {d["date"]: d for d in data["days"]}
    date_nav = "".join(
        '<a href="#daily-%s">%s（%s）</a>' % (d, d, data["counts"]["by_date_kept"][d])
        for d in reversed(DAILY_DATES)
        if data["counts"]["by_date_kept"][d]
    )
    topic_btns = '<button class="topic-filter active" data-topic="all">全部课题</button>' + "".join(
        '<button class="topic-filter" data-topic="%s">%s</button>' % (t, t) for t in TOPIC_ORDER
    )
    groups = []
    for d in reversed(DAILY_DATES):
        items = [it for it in data["items"] if it["date"] == d]
        if not items:
            continue
        day = days[d]
        cards = "\n".join(daily_card_html(it) for it in items)
        groups.append(
            '<section class="daily-day" id="daily-%s" data-kind="daily-day" data-project="灵感日报">'
            "<h3>%s · %s 条</h3><p class=\"note\">%s %s</p>"
            '<div class="grid">%s</div></section>'
            % (d, d, len(items), html.escape(day["lead"]), html.escape(day["note"]), cards)
        )
    hist = "".join(
        "<li>%s：%s。%s</li>" % (h["date"], html.escape(h["status"]), html.escape(h["reason"]))
        for h in data["history_notes"]
    )
    if data["deduped"]:
        dedup = "".join(
            "<li>跳过 %s「%s」，已保留 %s 原文（%s）。</li>"
            % (x["skipped_date"], html.escape(x["title"]), x["kept_date"], html.escape(x["key"]))
            for x in data["deduped"]
        )
    else:
        dedup = "<li>无跨日重复。</li>"
    kept = data["counts"]["kept"]
    # 筛选项紧挨 h2，沿用 v8.2.2 第一次点击可见的顺序
    return (
        '<section id="daily-intel" class="tab-only" data-project="灵感日报">'
        "<h2>灵感日报</h2>"
        '<div class="date-nav">%s</div><div class="topic-nav" id="daily-topic-nav">%s</div>'
        '<p class="note"><b>本区只归档已出灵感日报正文</b>（日期范围 %s 至 %s，去重后 %s 条）。'
        "分类沿用原报的 K1 / K2 / NEO / 孵化，不另建词表，也不改上面的 K2 与新孵化方向卡。"
        "每条先给「能怎么用」和可点击视频/试玩链接，细节默认折叠。去重按日期和条目来源（视频 ID）。"
        "入库不等于批准制作。</p>"
        "%s"
        '<details class="changelog" id="daily-history-notes"><summary>历史日报核对与去重说明</summary>'
        '<ul class="source-list">%s%s</ul></details></section>'
        % (date_nav, topic_btns, DAILY_DATES[0], DAILY_DATES[-1], kept, "".join(groups), hist, dedup)
    )


def section_span(raw: str, at: int):
    open_tag = at if raw.startswith("<section", at) else raw.rfind("<section", 0, at + 1)
    if open_tag < 0:
        raise SystemExit("section open not found")
    pos = raw.find(">", open_tag) + 1
    depth = 1
    for m in re.finditer(r"</?section\b[^>]*>", raw[pos:]):
        if m.group().startswith("</"):
            depth -= 1
            if depth == 0:
                return open_tag, pos + m.end()
        else:
            depth += 1
    raise SystemExit("section unclosed")


def payload_of(h: str):
    i = h.index("{", h.index("const payload = "))
    pl, _ = json.JSONDecoder().raw_decode(h[i:])
    return pl


CHANGELOG = (
    '<details class="changelog" id="changelog-v8-3-32" open>'
    "<summary>v8.3.32 变更日志（2026-12-29）</summary><ul>"
    "<li>把 2026-12-29 灵感日报去重后并入本库，并保留 2026-11-16 至 2026-12-28 已入库条目；不改原有孵化事实（含 W6 84–93、W8 104–113、W9 114–123 产品初筛状态、v8.3.24 并入的 W10 124–133 候选，以及 v8.3.30 并入的 W11 134–143 候选），不编评分，不另建库。W7（94–103）仍未入库。</li>"
    "<li>当前入口沿用 11-27 已核验报告 96329208-b516-4445-82cb-d0f5285c2b0e（当时按浩洋 11-26 选定路径另建）。本版对其执行更新，不重试写入旧报告 7cb15bca / c7ff5ea9 / cd50d25e。</li>"
    "<li>基底为本地干净源 v8.3.31（已含 W11 134–143 候选）。入库不等于批准制作，不自动开启生产任务。</li>"
    "</ul></details>"
)


def patch(raw: str, data: dict) -> str:
    kept = data["counts"]["kept"]
    old_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.31 · 2026-12-28</title>"
    new_title = "<title>K2 新包装与新孵化参考原型库 · v8.3.32 · 2026-12-29</title>"
    if old_title not in raw:
        raise SystemExit("base title v8.3.31 not found")
    raw = raw.replace(old_title, new_title, 1)
    old_bar = '<div class="verbar" id="version-bar"><span>版本 <b>v8.3.31</b> · 2026-12-28</span><span>上一版 v8.3.30 · 2026-12-25</span><a href="#changelog">变更日志</a></div>'
    new_bar = '<div class="verbar" id="version-bar"><span>版本 <b>v8.3.32</b> · 2026-12-29</span><span>上一版 v8.3.31 · 2026-12-28</span><a href="#changelog">变更日志</a></div>'
    if old_bar not in raw:
        raise SystemExit("base verbar v8.3.31 not found")
    raw = raw.replace(old_bar, new_bar, 1)
    raw = raw.replace("当前库（v8.3.31）：", "当前库（v8.3.32）：", 1)
    old_daily = "灵感日报去重后 183 条（2026-11-16 至 2026-12-28）"
    new_daily = f"灵感日报去重后 {kept} 条（2026-11-16 至 2026-12-29）"
    if old_daily not in raw:
        raise SystemExit("lead daily count text not found")
    raw = raw.replace(old_daily, new_daily, 1)
    raw = raw.replace(
        '<button class="tab" data-project-tab="灵感日报">灵感日报（183）</button>',
        f'<button class="tab" data-project-tab="灵感日报">灵感日报（{kept}）</button>',
        1,
    )
    if "changelog-v8-3-32" not in raw:
        if '<details class="changelog" id="changelog-v8-3-31" open>' not in raw:
            raise SystemExit("changelog-v8-3-31 not found")
        raw = raw.replace(
            '<details class="changelog" id="changelog-v8-3-31" open>',
            CHANGELOG + '<details class="changelog" id="changelog-v8-3-31">',
            1,
        )
    daily_open = raw.find('<section id="daily-intel"')
    if daily_open < 0:
        raise SystemExit("cannot find daily-intel section")
    da, db = section_span(raw, daily_open)
    raw = raw[:da] + daily_section(data) + raw[db:]
    return raw


def validate_structure(html_text: str, base: str, data: dict) -> dict:
    VOID = {"meta", "br", "input", "img", "link", "hr", "source", "area", "base", "col", "embed", "param", "track", "wbr"}

    class P(HTMLParser):
        def __init__(s):
            super().__init__()
            s.stack, s.err, s.ids = [], [], []

        def handle_starttag(s, t, a):
            a = dict(a)
            if "id" in a:
                s.ids.append(a["id"])
            if t not in VOID:
                s.stack.append(t)

        def handle_endtag(s, t):
            if t in VOID:
                return
            if not s.stack or s.stack[-1] != t:
                s.err.append((t, s.stack[-1] if s.stack else None))
            for k in range(len(s.stack) - 1, -1, -1):
                if s.stack[k] == t:
                    del s.stack[k:]
                    break

    p = P()
    p.feed(html_text)
    p.close()
    kept_ids = [it["id"] for it in data["items"]]
    missing = [i for i in kept_ids if f'id="{i}"' not in html_text]
    da, db = section_span(html_text, html_text.find('<section id="daily-intel"'))
    dir_open = html_text.find('<section id="direction-section">')
    span = html_text[da:db]
    report = {
        "struct_errors": len(p.err),
        "unclosed": list(p.stack),
        "dup_ids": [x for x in set(p.ids) if p.ids.count(x) > 1],
        "daily_cards": html_text.count('class="card daily-card"'),
        "direction_cards": len(re.findall(r'class="card direction-card', html_text)),
        "video_cards": len(re.findall(r'class="card video-card"', html_text)),
        "payload_equal": payload_of(html_text) == payload_of(base),
        "quoted_keys": "'机制分类':v.category" in html_text and "r['标记状态']" in html_text,
        "subnav_before_header": html_text.find('id="subnav"') < html_text.find("<header>"),
        "daily_before_direction": html_text.find('id="daily-intel"') < html_text.find('id="direction-section"'),
        "has_reveal": "window._revealActiveProject=function" in html_text,
        "storage_key": "k2IncubationReferenceVideoMarksV1" in html_text,
        "daily_closed_before_dir": 0 < db <= dir_open,
        "all_days_in_daily": all(
            s in span
            for s in (
                'id="daily-2026-11-16"',
                'id="daily-2026-11-17"',
                'id="daily-2026-11-18"',
                'id="daily-2026-11-19"',
                'id="daily-2026-11-20"',
                'id="daily-2026-11-23"',
                'id="daily-2026-11-24"',
                'id="daily-2026-11-25"',
                'id="daily-2026-11-26"',
                'id="daily-2026-11-27"',
                'id="daily-2026-11-30"',
                'id="daily-2026-12-01"',
                'id="daily-2026-12-02"',
                'id="daily-2026-12-03"',
                'id="daily-2026-12-04"',
                'id="daily-2026-12-07"',
                'id="daily-2026-12-08"',
                'id="daily-2026-12-09"',
                'id="daily-2026-12-10"',
                'id="daily-2026-12-11"',
                'id="daily-2026-12-14"',
                'id="daily-2026-12-15"',
                'id="daily-2026-12-16"',
                'id="daily-2026-12-17"',
                'id="daily-2026-12-18"',
                'id="daily-2026-12-21"',
                'id="daily-2026-12-22"',
                'id="daily-2026-12-23"',
                'id="daily-2026-12-24"',
                'id="daily-2026-12-25"',
                'id="daily-2026-12-28"',
                'id="daily-2026-12-29"',
                'id="daily-history-notes"',
            )
        ),
        "filters_after_h2": bool(re.search(
            r'<h2>灵感日报</h2><div class="date-nav">.*</div><div class="topic-nav" id="daily-topic-nav">',
            span,
            re.S,
        )),
        "w6_present": html_text.count('id="dir-inc-w6-84"') == 1 and html_text.count('id="dir-inc-w6-93"') == 1,
        "w8_present": html_text.count('id="dir-inc-w8-104"') == 1 and html_text.count('id="dir-inc-w8-113"') == 1,
        "inc_tab_78": "新孵化项目（98 + 研究 4）" in html_text,
        "fffd": html_text.count("\ufffd"),
        "daily_missing_ids": missing,
        "today_ids_present": all(f'id="daily-20261229-{n:02d}"' in html_text for n in range(1, 9)),
    }
    return report


def node_check(html_text: str) -> str:
    scripts = re.findall(r"<script>(.*?)</script>", html_text, re.S)
    if not scripts:
        return "NO_SCRIPT"
    tmp = OUT_DIR / "_script_check.js"
    tmp.write_text("\n".join(scripts), encoding="utf-8")
    r = subprocess.run(["node", "--check", str(tmp)], capture_output=True, text=True)
    tmp.unlink(missing_ok=True)
    if r.returncode != 0:
        return "FAIL: " + (r.stderr or r.stdout)
    return "PASS"


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    if sha256_file(BASE) != "ff41baae5b663e7397bbdd40633cc10dc852d3e63527b13a4a6e35834e464203":
        raise SystemExit("v8.3.31 base sha mismatch")
    data = ingest()
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_log(data)
    base = BASE.read_text(encoding="utf-8")
    out = patch(base, data)
    report = validate_structure(out, base, data)
    OUT.write_text(out, encoding="utf-8")
    digest = sha256_file(OUT)
    node = node_check(out)
    report["node_check"] = node
    SHA_FILE.write_text(
        f"{data['base_sha256']}  {BASE}\n{digest}  {OUT}\n{sha256_file(OUT_JSON)}  {OUT_JSON}\n{sha256_file(OUT_LOG)}  {OUT_LOG}\n",
        encoding="utf-8",
    )
    summary = {
        "out": str(OUT),
        "sha256": digest,
        "bytes": OUT.stat().st_size,
        "counts": data["counts"],
        "deduped": data["deduped"],
        "validate": report,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    hard = (
        report["struct_errors"]
        or report["unclosed"]
        or report["dup_ids"]
        or (not report["payload_equal"])
        or (not report["quoted_keys"])
        or (not report["subnav_before_header"])
        or (not report["daily_before_direction"])
        or (not report["has_reveal"])
        or (not report["daily_closed_before_dir"])
        or (not report["all_days_in_daily"])
        or (not report["filters_after_h2"])
        or (not report["w6_present"])
        or (not report["w8_present"])
        or (not report["inc_tab_78"])
        or not (out.count('id="dir-inc-w9-114"') == 1 and out.count('id="dir-inc-w9-123"') == 1 and out.count('id="dir-inc-w10-124"') == 1 and out.count('id="dir-inc-w10-133"') == 1 and out.count('id="dir-inc-w11-134"') == 1 and out.count('id="dir-inc-w11-143"') == 1)
        or report["fffd"]
        or report["daily_missing_ids"]
        or (not report["today_ids_present"])
        or report["daily_cards"] != data["counts"]["kept"]
        or report["direction_cards"] != 103
        or report["video_cards"] != 324
        or (not report["storage_key"])
        or node != "PASS"
        or data["counts"]["new_today"] != 8
    )
    if hard:
        raise SystemExit("structure validate failed")
    print("STRUCTURE_OK")


if __name__ == "__main__":
    main()
