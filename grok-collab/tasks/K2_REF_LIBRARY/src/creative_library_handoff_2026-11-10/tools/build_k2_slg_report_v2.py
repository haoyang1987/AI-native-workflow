"""Generate the K2 x Gameplay Atlas interactive HTML report (HTML only)."""
from html import escape
from json import dumps
from pathlib import Path

OUT = Path('output')
OUT.mkdir(exist_ok=True)
REPORT = OUT / 'K2_SLG_GameplayAtlas_Report_2026-11-07.html'
ATLAS_URL = 'https://gameplayatlas.loopyhop.com/assets/fe93b4be8ae4079e/index.json'

TAG_ZH = {
    'spatial':'空间（spatial）', 'planning':'规划（planning）', 'risk':'风险（risk）',
    'precision':'精确（precision）', 'information':'信息判断（information）',
    'time':'时间压力（time）', 'economy':'经济分配（economy）',
    'progression':'成长（progression）', 'optimization':'优化（optimization）',
}
ATLAS_ZH = {
    'cooperation-downed-revival':'倒地协作救援（cooperation-downed-revival）',
    'command-threat-redirection':'威胁转移指挥（command-threat-redirection）',
    'defense-mobile-defender':'机动防守者（defense-mobile-defender）',
    'movement-carry-object':'移动搬运物体（movement-carry-object）',
    'exploration-earned-map':'探索获得地图信息（exploration-earned-map）',
    'combat-intent-preview':'战斗意图预览（combat-intent-preview）',
    'combat-cover-flanking':'掩体与侧翼（combat-cover-flanking）',
    'command-prebattle-formation':'战前编队（command-prebattle-formation）',
    'command-focus-fire':'集火指挥（command-focus-fire）',
    'command-frontline-shielding':'前排承伤（command-frontline-shielding）',
    'progression-permanent-run-currency':'局外成长资源（progression-permanent-run-currency）',
    'automation-fluid-routing':'液体与管道输送（automation-fluid-routing）',
    'defense-ammunition-supply':'弹药补给（defense-ammunition-supply）',
    'command-workers-or-soldiers':'工人或士兵分配（command-workers-or-soldiers）',
    'command-split-objectives':'分叉目标（command-split-objectives）',
    'commerce-timed-contracts':'限时合同（commerce-timed-contracts）',
}
SYSTEM_ZH = {
    'building + movement + exploration':'建造 + 移动 + 探索',
    'combat + command + defense + progression':'战斗 + 指挥 + 防守 + 成长',
    'automation + defense + command + commerce':'自动化 + 防守 + 指挥 + 贸易',
}

# These are design hypotheses. Each card keeps its Atlas rationale, MVP limit,
# and evidence boundary visible so it cannot be confused with product data.
DIRECTIONS = [
    {
        'id':'beam', 'title':'救援推进',
        'system':'building + movement + exploration',
        'tags':['spatial','planning','risk','precision','information','time'],
        'scope':'轻量 → 中等', 'play':'单人最小原型；后期合作',
        'mvp':'12×8 一屏、1 个救援器、4 名幸存者、2 类障碍、90 秒；首版只做拖拽、碰撞和返航。',
        'atlas':'cooperation-downed-revival；command-threat-redirection；defense-mobile-defender；movement-carry-object；exploration-earned-map',
        'tag_basis':[
            ('spatial','光束只能穿过可用格，锚点、遮挡、出口位置改变路径。'),
            ('planning','先选锚点和路径，再决定救援顺序，顺序会改变返航风险。'),
            ('risk','更远目标与更长光束带来更高暴露和失败损失。'),
            ('precision','拖拽落点、光束宽度和擦障碍距离直接影响成功。'),
            ('information','玩家要读出倒地目标、危险区、障碍与安全区。'),
            ('time','毒水、坍塌或波次倒计时迫使玩家压缩选择。'),
        ],
        'loop':[
            ('扫描','发现倒地目标、出口和危险区，建立首个可见问题。'),
            ('选锚点','规划一条可回收的光束/吊索路径，明确先救谁。'),
            ('搭建/切断','拖动光束避开遮挡；必要时切断旧线给新目标让路。'),
            ('护送','牵引幸存者穿过障碍，途中保持光束和安全距离。'),
            ('容量取舍','近处三人快速回收，或绕路救稀有医生/高价值目标。'),
            ('结算升级','成功回收或损失结算，升级射程、容量或速度并进入下一波。'),
        ],
        'decisions':['救近处三人还是绕路救稀有医生？','加长光束还是提高一次携带容量？','先断电避险还是继续救援？'],
        'params':'光束长度/宽度、收容容量、移动速度、倒计时、障碍刷新、幸存者价值。',
        'hook':'0–2 秒毒水上涨且只剩三人；2–6 秒一笔画光束；擦障碍导致断裂；10–15 秒成功救回并解锁更长光束。',
        'refs':['itb','bad-north','kingdom-two-crowns','rescue-hq'], 'priority':'P0',
        'boundary':'玩法图谱条目支持“倒地救援/威胁转移/移动防守”的标签依据；光束、毒水、目标价值和广告镜头是 K2 改造推断。'
    },
    {
        'id':'skull', 'title':'骷髅末日小队成长',
        'system':'combat + command + defense + progression',
        'tags':['information','planning','risk','spatial','economy','progression','time'],
        'scope':'轻量 → 中等', 'play':'单人最小原型；后期合作',
        'mvp':'6×6 战斗格、3 名角色、3 类敌人、2 个技能、3 波；先做自动普攻+每回合一次技能/移动。',
        'atlas':'combat-intent-preview；combat-cover-flanking；command-prebattle-formation；command-focus-fire；command-frontline-shielding；progression-permanent-run-currency',
        'tag_basis':[
            ('information','敌人意图、弱点和当前视野先给出，再让玩家决定。'),
            ('planning','编队、技能顺序和撤离时机在行动前安排。'),
            ('risk','继续搜刮可得更高价值，但伤势和永久损失会累积。'),
            ('spatial','掩体、侧翼、前排盾位和集火角度改变结果。'),
            ('economy','药品、弹药和战利品要在当前战斗与基地成长间分配。'),
            ('progression','装备、人口和营地升级让下一轮出现可见差异。'),
            ('time','短回合/波次压力限制反复试错。'),
        ],
        'loop':[
            ('编队','从基地选三人和补给，做一次可见的队伍搭配。'),
            ('侦测','揭示敌意、掩体和可拾取资源，减少无信息随机。'),
            ('布阵','拖拽队员、护盾和集火目标，准备一回合行动。'),
            ('清波','自动普攻配合一次技能/移动，处理当前威胁。'),
            ('拾取','战后看到装备、人口或救援 NPC，形成继续深入诱因。'),
            ('撤离/成长','决定继续一波还是回基地，治疗、升级并推进更危险街区。'),
        ],
        'decisions':['带治疗者降低火力，还是全输出速杀？','稀有装备值得再打一波吗？','受伤英雄继续上场，还是保住永久成长？'],
        'params':'敌人预告准确率、技能冷却、伤势阈值、掉落稀有度、撤离收益倍率、街区波数。',
        'hook':'红箭头打向平民；玩家把坦克推到火线、治疗者救人；“再打一波拿金枪”与全队只剩 1 血形成反转；撤离后基地亮灯。',
        'refs':['ftl','this-war-of-mine','itb','they-are-billions'], 'priority':'P0',
        'boundary':'玩法图谱支持可见意图、掩体侧翼、集火、前排承伤与成长标签；三人队、骷髅题材、永久损失和素材节奏均为 K2 推断。'
    },
    {
        'id':'supply', 'title':'基地到前线供给线',
        'system':'automation + defense + command + commerce',
        'tags':['planning','economy','optimization','spatial','risk','information','time'],
        'scope':'轻量 → 中等', 'play':'单人最小原型；后期合作共护线路',
        'mvp':'1 个基地、3 个前线节点、2 条路、1 种补给、1 种车辆、2 波伏击；只做画线、发车、自动行驶和结算。',
        'atlas':'automation-fluid-routing；defense-ammunition-supply；command-workers-or-soldiers；command-split-objectives；commerce-timed-contracts；defense-mobile-defender',
        'tag_basis':[
            ('planning','先估前线缺口，再安排生产、车辆和护卫顺序。'),
            ('economy','产能、燃料、弹药与护卫共享有限预算。'),
            ('optimization','路线长度、吞吐和防守成本需要在约束下找最优解。'),
            ('spatial','路口、断点和节点位置决定线路能否连通。'),
            ('risk','短路线更快但暴露，断供会让前线停摆。'),
            ('information','需要读前线需求、当前威胁和道路状态。'),
            ('time','前线消耗和伏击倒计时让等待变成失败风险。'),
        ],
        'loop':[
            ('分工','在生产者、运输者和战斗者之间分配当前人手。'),
            ('画线','从基地仓库画出补给路线，选择短险路或长安全路。'),
            ('预判','观察伏击点、道路容量和前线缺口，决定是否加护卫。'),
            ('投送','车队自动行驶，玩家处理断路、伏击或临时改道。'),
            ('推进/撤退','补给抵达后前线清街或抢节点，断供则后退。'),
            ('升级','结算损耗，把资源投给仓库、车辆、路线或防线。'),
        ],
        'decisions':['一车满弹药，还是分两车送医疗？','护卫跟车降低产能，是否值得换失车率？','修近路省时间，还是绕行避开高危区？'],
        'params':'道路容量、油耗、车辆载重、护卫火力、伏击概率、前线消耗速度、断路持续时间。',
        'hook':'基地弹药为 0、前线只剩一格血；一笔画路线；道路被炸断瞬间改道；车队抵达后炮塔开火、街区清空。',
        'refs':['factorio','snowrunner','death-stranding','mini-motorways','the-riftbreaker','against-the-storm'], 'priority':'P0',
        'boundary':'玩法图谱支持液体/管道输送、弹药补给、人员分配、分叉目标和移动防守；补给车装满再回家、街区推进和联盟协作是 K2 推断。'
    },
]

REFS = [
    {'id':'itb','title':'Into the Breach','category':'可见预判 / 回合防守','priority':'P0','url':'https://subsetgames.com/itb.html','fact':'官方页面明确：敌方攻击会在极简回合战斗中预告，玩家每回合分析攻击并寻找反制；挑战按局随机生成。','inference':'把预告箭头改成 K2 街区清理：少量小队单位、一个技能或障碍，单次部署改变结果。','hook':'红色箭头直指安全屋，移动一名队员让敌人互撞。'},
    {'id':'bad-north','title':'Bad North','category':'可见预警 / 区域防守','priority':'P0','url':'https://www.badnorth.com/welcome','fact':'官方页面描述实时战术肉鸽玩法，玩家定位和调动部队应对不同威胁。','inference':'把小岛入口换成街区缺口，让小队在看到来向后快速换位并保住一栋楼。','hook':'登陆点亮起，拖小队到唯一缺口，守住后解锁下一街区。'},
    {'id':'kingdom-rush','title':'Kingdom Rush','category':'路径防守 / 建造','priority':'P0','url':'https://store.steampowered.com/app/246420/Kingdom_Rush__Tower_Defense/','fact':'商店页面将其归为塔防与策略，核心是沿路径建造防御并应对连续敌波。','inference':'只借“路径+防御点+波次”的可读结构，换成 K2 的安全屋/街区节点。','hook':'敌群沿唯一道路涌来，玩家只补一座炮塔就把路线变成安全区。'},
    {'id':'kingdom-two-crowns','title':'Kingdom Two Crowns','category':'救援 / 基地 / 波次','priority':'P1','url':'https://store.steampowered.com/app/701160/Kingdom_Two_Crowns/','fact':'商店页面描述单人或合作的微型策略与塔防，玩家招募居民、建造王国、探索并抵御夜间波次。','inference':'将居民与王国替换为救援人员和避难所，保留“白天建设、夜间防守”的短循环。','hook':'只能招一个人，夜袭前必须决定让他建墙还是拿武器。'},
    {'id':'rescue-hq','title':'Rescue HQ','category':'救援调度 / 基地经营','priority':'P1','url':'https://store.steampowered.com/app/809240/Rescue_HQ__The_Tycoon/','fact':'商店页面把它描述为建立和管理警察、消防、救护站并派遣队伍完成救援任务。','inference':'可取“基地备勤→派队→回收”的调度因果，压缩成一辆车、一个事件和一个回收反馈。','hook':'三个事件同时报警，玩家只派出一支队伍，另一处风险开始上升。'},
    {'id':'snowrunner','title':'SnowRunner','category':'运输 / 护送 / 路线','priority':'P1','url':'https://store.steampowered.com/app/1465360/SnowRunner/','fact':'商店页面描述驾驶特种车辆穿越极端开放环境完成任务；官方内容围绕运输、维修、恢复道路与复杂地形。','inference':'压缩成 K2 补给车：拖运弹药/净水，遇断桥后选修路、绕行或牺牲货物。','hook':'补给车卡在泥地，前线只剩一格弹药，一笔改线救回车队。'},
    {'id':'death-stranding','title':'DEATH STRANDING','category':'运输 / 负重 / 地形','priority':'P1','url':'https://store.steampowered.com/app/1190460/DEATH_STRANDING_DIRECTORS_CUT/','fact':'官方入门指南介绍货物重量、路线规划、地形风险和配送评价之间的关系。','inference':'只抽象“负重—路线—风险—送达”的因果，换成 K2 物资和补给车，不复用人物或世界观。','hook':'背包超重无法跨桥，丢一件医疗包才能在倒计时前送达。'},
    {'id':'mini-motorways','title':'Mini Motorways','category':'网络瓶颈 / 运输','priority':'P0','url':'https://store.steampowered.com/app/1127500/Mini_Motorways/','fact':'商店页面描述为城市道路网络设计，随着城市增长需要管理道路与交通拥堵。','inference':'把住宅/商业网络换成基地—前线节点，只保留一个瓶颈和一次改线。','hook':'前线需求爆表、道路变红，拖一条新路后物资流重新亮起。'},
    {'id':'factorio','title':'Factorio','category':'供给线 / 自动化 / 生产','priority':'P0','url':'https://store.steampowered.com/app/427520/Factorio/','fact':'商店页面描述建造自动化工厂，生产复杂度逐步提升，并归类为自动化、基地建造和资源管理。','inference':'只取“生产点→运输→前线消耗”的可见因果，先做一条供给线，不引入完整科技树。','hook':'缺一件弹药导致前线停摆，补上一段线路后炮塔重新开火。'},
    {'id':'the-riftbreaker','title':'The Riftbreaker','category':'基地到前线 / 生产防守','priority':'P0','url':'https://store.steampowered.com/app/780310/The_Riftbreaker/','fact':'商店页面列出矿、精炼厂、电站和研究设施的生产链，并要求建墙、屏障和炮塔抵御增强的攻击。','inference':'压缩成一个生产节点、一条能量/弹药线和一个前线塔，验证补给恢复是否比纯战斗更易懂。','hook':'炮塔断供停火，补上一段线路后火力重新连成一线。'},
    {'id':'dome-keeper','title':'Dome Keeper','category':'资源撤离 / 回防风险','priority':'P0','url':'https://store.steampowered.com/app/1637320/Dome_Keeper/','fact':'商店页面描述在异形波次间挖掘资源并防守基地，直接提出是否冒险挖得更深。','inference':'改成地下追源：样本装满后决定回防还是继续深挖，接入 K2 毒水/氧气视觉。','hook':'氧气只剩一格却看见高价值矿点，必须立即返航或贪一铲。'},
    {'id':'subnautica','title':'Subnautica','category':'资源采集 / 氧气返程','priority':'P0','url':'https://store.steampowered.com/app/264710/Subnautica/','fact':'商店页面描述在海底探索、采集、制作和生存；具体氧气与返程参数需要以试玩或官方资料进一步核验。','inference':'只取“采集—氧气预算—返程”的短循环，换成地下污染层和净水样本。','hook':'氧气条闪红，远处出现稀有样本，玩家拖路线回到出口。'},
    {'id':'this-war-of-mine','title':'This War of Mine','category':'避难所 / 资源撤离','priority':'P1','url':'https://store.steampowered.com/app/282070/This_War_of_Mine/','fact':'商店页面描述平民管理避难所，白天制作和照顾幸存者，夜间派人搜集物资，并在保护所有人和牺牲部分人之间选择。','inference':'把夜间搜集压缩成 K2 小队“带货回家”回路，保留容量、伤势和撤离取舍。','hook':'一个单位背着最后一箱药回到安全屋，门外威胁逼近。'},
    {'id':'terra-nil','title':'Terra Nil','category':'区域清理 / 环境治理','priority':'P0','url':'https://store.steampowered.com/app/1593030/Terra_Nil/','fact':'商店页面描述净化土壤、清洁海洋、恢复生态，并在阶段目标完成后回收建筑、留下干净环境。','inference':'把复绿换成净水覆盖：净化一块污染地后，安全屋/街区恢复功能，保留颜色变化反馈。','hook':'灰黑污染格变清，街区灯一盏盏亮起。'},
    {'id':'against-the-storm','title':'Against the Storm','category':'短局城建 / 远征成长','priority':'P2','url':'https://store.steampowered.com/app/1336490/Against_the_Storm/','fact':'商店页面将其描述为肉鸽式城市建造，远征后继承资源、升级和经验，面对不同生物群系与威胁。','inference':'首轮只取“短局完成一个营地目标→带一件遗产离开”，不做完整肉鸽城市。','hook':'风暴倒计时只剩几秒，选择带走净化器还是武器，下一张地图立刻生效。'},
    {'id':'they-are-billions','title':'They Are Billions','category':'基地到前线 / 感染潮','priority':'P1','url':'https://store.steampowered.com/app/644930/They-Are-Billions/','fact':'商店页面描述末日殖民地建造与管理，感染者以大群寻找人类；玩家可以暂停安排建造和军队命令。','inference':'取“扩基地→推安全边界→感染潮反扑”的节奏，首轮限制一座基地、三波敌群。','hook':'安全区刚扩一格，黑雾从缺口涌入，关掉噪声设施保住基地。'},
    {'id':'ftl','title':'FTL: Faster Than Light','category':'资源分配 / 应急调度','priority':'P2','url':'https://store.steampowered.com/app/212680/FTL_Faster_Than_Light/','fact':'商店页面描述管理船员、系统和资源，在事件与战斗中做决策；暂停用于安排命令。','inference':'把多房间系统压缩成基地的生产者/战斗者分配，辅助 Skull 的队伍取舍，不做太多界面。','hook':'两处同时受损，只能把唯一工程师派到电力还是医疗。'},
]

# 视频优先参考：公开可观看的官方预告、平台发布或开发者视频。
# "原作事实" 仅记录视频标题/发布方描述中可见的玩法事实；"K2 改造启发" 为内部推断。
VIDEOS = [
    {'id':'v-rescue-hq','title':'Rescue HQ – The Tycoon｜官方预告','category':'救援 / 调度 / 基地经营','priority':'P0','direction':'救援推进','url':'https://www.youtube.com/watch?v=Jtr562rkUcw','observe':'00:18–00:38：基地分区、车辆与任务调度；00:52–01:10：多部门同时响应。','fact':'Aerosoft 官方视频介绍从零建造应急总部，管理警察、消防和救护，并在预算、人员、车辆和事件之间做选择。','inspiration':'压缩为 K2 的“一个基地—一支队伍—一个事件—一次返航”，观察玩家是否先理解派谁、何时回收。'},
    {'id':'v-itb','title':'Into the Breach｜Netflix 官方游戏预告','category':'可见攻击预判 / 防守','priority':'P0','direction':'骷髅末日小队成长','url':'https://www.youtube.com/watch?v=jkb4F7OuB0A','observe':'00:20–00:43：敌方威胁与小队应对；00:44–01:00：回合后果和城市保护。','fact':'Netflix Games 官方预告把 Into the Breach 描述为回合策略游戏，玩家带领小队应对外星威胁、保护文明。','inspiration':'只借“先看威胁再调位”的可读性，做三角色、三波的 K2 街区清理素材。'},
    {'id':'v-bad-north','title':'Bad North｜官方预告页 / 游戏展示','category':'可见预警 / 区域防守','priority':'P0','direction':'骷髅末日小队成长','url':'https://www.youtube.com/results?search_query=Bad+North+official+trailer','observe':'建议观察 00:10–00:35（搜索结果中官方/发行方视频）：登陆点、单位换位、缺口防守。','fact':'当前公开官方站点可核验 Bad North 的实时战术、单位定位与威胁应对定位；视频入口使用 YouTube 公开搜索页，具体视频由素材人员选择。','inspiration':'把小岛入口换成污染街区缺口，验证“看到来向后换位”是否比复杂技能更快读懂。'},
    {'id':'v-kingdom-rush','title':'Kingdom Rush｜Ironhide 官方 Steam 版预告','category':'路径防守 / 建造','priority':'P0','direction':'骷髅末日小队成长','url':'https://www.youtube.com/watch?v=Teqxm67wC9k','observe':'00:15–00:39：沿路径建塔、敌波进入；00:40–01:00：技能与火力反馈。','fact':'Ironhide 官方视频展示沿路线建造防御塔、使用法术并应对敌群。','inspiration':'仅取“路径＋防守点＋波次”的强可读结构，换成安全屋到街区节点，减少塔种。'},
    {'id':'v-snowrunner','title':'SnowRunner｜PlayStation 概览预告','category':'运输 / 护送 / 路线','priority':'P0','direction':'基地到前线供给线','url':'https://www.youtube.com/watch?v=jrM7TAPs66Y','observe':'00:24–00:48：泥、雪、河流等路况；00:49–01:15：车辆完成任务和路线推进。','fact':'PlayStation 官方视频介绍特种车辆、极端地形、任务运输与道路挑战。','inspiration':'压缩成 K2 补给车：断桥时只能修路、绕行或牺牲一部分货物，突出路线决策。'},
    {'id':'v-death-stranding','title':'DEATH STRANDING｜PlayStation 发售预告','category':'运输 / 负重 / 地形','priority':'P1','direction':'基地到前线供给线','url':'https://www.youtube.com/watch?v=tCI396HyhbQ','observe':'00:45–01:12：负重、地形与配送；01:13–01:35：送达后的网络/据点反馈。','fact':'PlayStation 官方发售预告展示跨越危险地形、连接据点和完成配送的主题。','inspiration':'只抽象“负重—路线—风险—送达”因果，不复制人物与世界观；适合一车一物资素材。'},
    {'id':'v-mini-motorways','title':'Mini Motorways｜官方预告搜索入口','category':'网络瓶颈 / 运输','priority':'P0','direction':'基地到前线供给线','url':'https://www.youtube.com/watch?v=3qkgLabCByo','observe':'建议观察 00:15–00:45（官方/发行方视频）：道路变红、连接节点、临时改线。','fact':'商店与官方资料公开描述 Mini Motorways 是道路网络设计与拥堵管理；视频入口采用公开搜索页，具体版本需素材人员选择。','inspiration':'把住宅/商业网络换成基地—前线补给，只留一个断点和一次拖线改道。'},
    {'id':'v-factorio','title':'Factorio｜官方预告搜索入口','category':'供给线 / 自动化 / 生产','priority':'P0','direction':'基地到前线供给线','url':'https://www.youtube.com/watch?v=9yDZM0diiYc','observe':'建议观察 00:20–00:50：生产线、传送带/运输、产能扩张。','fact':'Factorio 官方商店与开发者资料公开其自动化工厂、资源加工与运输链定位；视频入口保留公开搜索页。','inspiration':'首轮只取“生产点→运输→前线消耗”三段因果，不引入完整科技树。'},
    {'id':'v-riftbreaker','title':'The Riftbreaker｜EXOR Studios 更新预告','category':'基地到前线 / 生产防守','priority':'P0','direction':'基地到前线供给线','url':'https://www.youtube.com/watch?v=hPdjx2wGPb8','observe':'00:12–00:34：基地、采样和研究；00:35–01:00：炮塔与敌潮。','fact':'EXOR Studios 官方视频说明 The Riftbreaker 是基地建造、生存、动作 RPG，可建基地、采样、研究并抵御敌群。','inspiration':'压缩成一条弹药/能量线和一个前线炮塔，验证断供恢复是否比纯战斗更有因果。'},
    {'id':'v-dome-keeper','title':'Dome Keeper｜IGN 官方玩法预告','category':'资源撤离 / 回防风险','priority':'P0','direction':'救援推进','url':'https://www.youtube.com/watch?v=qTnGtmh8eTE','observe':'00:18–00:45：挖矿、回到穹顶、防守波次；00:46–01:05：资源与风险取舍。','fact':'IGN 视频简介明确“挖掘资源以保护穹顶”，展示资源挖掘与外敌波次的交替。','inspiration':'改成地下追源：样本装满后选择回防或继续深挖，用毒水/氧气条做即时风险。'},
    {'id':'v-dome-keeper-release','title':'Dome Keeper｜发售预告','category':'资源撤离 / 回防风险','priority':'P1','direction':'救援推进','url':'https://www.youtube.com/watch?v=UWYHV4RrXu0','observe':'00:20–00:52：地下资源、返防与怪物波次的交替剪辑。','fact':'GameTrailers 发售视频简介称其为 roguelike 挖掘游戏，挖掘与战斗循环并置。','inspiration':'用第二条剪辑验证“贪一铲还是立即返航”的悬念是否适合 15 秒买量。'},
    {'id':'v-subnautica-search','title':'Subnautica｜官方预告搜索入口','category':'资源采集 / 氧气返程','priority':'P0','direction':'救援推进','url':'https://www.youtube.com/results?search_query=Subnautica+official+trailer','observe':'建议观察 00:20–00:50（官方/发行方视频）：潜水、采集、氧气/返程压力。','fact':'商店与官方资料公开 Subnautica 的海底探索、采集、制作和生存定位；当前入口为公开搜索页。','inspiration':'只取“采集—氧气预算—返程”的短循环，换成地下污染层和净水样本。'},
    {'id':'v-this-war-of-mine','title':'This War of Mine｜11 bit studios 发售预告','category':'避难所 / 资源撤离','priority':'P1','direction':'救援推进','url':'https://www.youtube.com/watch?v=gotK5DLdVvI','observe':'00:23–00:55：避难所、人物状态与搜集；00:56–01:20：资源与生存压力。','fact':'11 bit studios 官方视频围绕战争中幸存者与避难所生存主题，展示资源与人物状态压力。','inspiration':'把夜间搜集压缩成 K2 小队带货回家，保留容量、伤势、撤离时机的取舍。'},
    {'id':'v-terra-nil','title':'Terra Nil｜Nintendo 官方发售预告','category':'区域清理 / 环境治理','priority':'P0','direction':'救援推进','url':'https://www.youtube.com/watch?v=bgyDDZAdynQ','observe':'00:16–00:46：污染地净化、生态恢复；00:47–01:10：区域从灰黑到有生命的变化。','fact':'Nintendo 官方视频描述从毒海、荒地到生态恢复，展示净化与环境变化。','inspiration':'把复绿换成净水覆盖，做“清掉一块污染→安全屋亮起”的强颜色反馈。'},
    {'id':'v-terra-nil-gog','title':'Terra Nil｜GOG 发售预告','category':'区域清理 / 环境治理','priority':'P1','direction':'救援推进','url':'https://www.youtube.com/watch?v=jSe3MkmsZJc','observe':'00:20–00:50：清洁海洋、播种森林、回收建筑；观察清理前后对比。','fact':'GOG 视频简介明确其目标是把荒地变成生态系统，清洁污染海洋、恢复森林并撤走建筑。','inspiration':'提取“先净化、再回收设备”的闭环，作为 K2 区域清理素材第二变体。'},
    {'id':'v-they-are-billions','title':'They Are Billions｜官方预告','category':'基地防守 / 感染潮','priority':'P1','direction':'基地到前线供给线','url':'https://www.youtube.com/watch?v=QX1rPWPN4DI','observe':'00:18–00:47：基地建设、感染者大群与防线压力；00:48–01:10：殖民地存活反馈。','fact':'GameSpot Trailers 官方频道视频简介称其为末日殖民地建造与管理，感染者成群袭击人类聚居地。','inspiration':'取“扩基地→推安全边界→感染潮反扑”节奏，首轮限制一座基地、三波敌群。'},
    {'id':'v-against-storm','title':'Against the Storm｜Nintendo Switch 发售预告','category':'基地经营 / 短局成长','priority':'P2','direction':'基地到前线供给线','url':'https://www.youtube.com/watch?v=Wpork8G3vik','observe':'00:18–00:48：营地建设、不同族群分工与风暴压力；00:49–01:10：远征/成长感。','fact':'Nintendo 官方视频将其描述为在末日降雨中重建文明的黑暗奇幻城市建造。','inspiration':'首轮只取“短局完成一个营地目标→带一件遗产离开”，不搬完整肉鸽城市系统。'},
    {'id':'v-kingdom-rush-2','title':'Kingdom Rush｜Ironhide 早期官方预告','category':'路径防守 / 建造','priority':'P1','direction':'骷髅末日小队成长','url':'https://www.youtube.com/watch?v=IfYQHO1xqrA','observe':'00:12–00:35：敌群沿路线推进；00:36–01:00：塔、法术、单位组合。','fact':'Ironhide 官方视频描述沿 12 个关卡用塔和法术防守敌群，并展示多种敌人和技能。','inspiration':'作为“可见路径＋少量防守点”的第二参考，验证画面信息密度上限。'},
]

BY_ID = {r['id']: r for r in REFS}

def e(x): return escape(str(x))

def chips(items, cls='chip'):
    return ''.join(f'<span class="{cls}">{e(TAG_ZH.get(x, x))}</span>' for x in items)

def atlas_items(text):
    return '；'.join(ATLAS_ZH.get(x.strip(), x.strip()) for x in text.split('；'))

def flow(items):
    return '<ol class="flow">' + ''.join(
        f'<li><span class="num">{i:02d}</span><b>{e(a)}</b><span>{e(b)}</span></li>'
        for i,(a,b) in enumerate(items,1)
    ) + '</ol>'

def ref_links(ids):
    return ' '.join(f'<a class="ref-link" href="#ref-{e(i)}">{e(BY_ID[i]["title"])}</a>' for i in ids)

def k2_card(d):
    basis = ''.join(f'<li><b>{e(TAG_ZH.get(t, t))}：</b>{e(x)}</li>' for t,x in d['tag_basis'])
    decisions = ''.join(f'<li>{e(x)}</li>' for x in d['decisions'])
    return f'''<article class="card direction" data-kind="direction" data-priority="{e(d['priority'])}" data-search="{e(d['title']+' '+' '.join(d['tags'])+' '+d['system'])}">
      <div class="top"><span class="priority {e(d['priority'].lower())}">优先级 {e(d['priority'])}</span><span class="kicker">K2 玩法方向</span></div>
      <h3>{e(d['title'])}</h3><div class="chips">{chips(d['tags'])}</div>
      <p class="meta"><b>玩法系统：</b>{e(SYSTEM_ZH.get(d['system'], d['system']))}<br><b>原型复杂度：</b>{e(d['scope'])} · <b>参与方式：</b>{e(d['play'])}</p>
      <p class="mvp"><b>最小原型：</b>{e(d['mvp'])}</p>
      <details open><summary>标签成立依据</summary><ul class="compact">{basis}</ul><p class="small"><b>玩法图谱条目（Gameplay Atlas）：</b>{e(atlas_items(d['atlas']))} · <a href="{ATLAS_URL}" target="_blank" rel="noopener">公开数据 index.json ↗</a></p></details>
      <h4>核心循环与每一步解释</h4>{flow(d['loop'])}
      <details><summary>关键取舍</summary><ul class="compact">{decisions}</ul></details>
      <p><b>参数：</b>{e(d['params'])}</p><p><b>广告钩子（推断）：</b>{e(d['hook'])}</p>
      <p><b>参考原型：</b>{ref_links(d['refs'])}</p><p class="boundary"><b>事实与推断边界：</b>{e(d['boundary'])}</p>
    </article>'''

def ref_card(r):
    return f'''<article class="card reference" id="ref-{e(r['id'])}" data-kind="reference" data-priority="{e(r['priority'])}" data-search="{e(r['title']+' '+r['category'])}">
      <div class="top"><span class="priority {e(r['priority'].lower())}">优先级 {e(r['priority'])}</span><span class="kicker">{e(r['category'])}</span></div>
      <h3>{e(r['title'])}</h3><p><b>原作品事实：</b>{e(r['fact'])}</p>
      <p class="inference"><b>K2 改造推断：</b>{e(r['inference'])}</p><p><b>可压缩广告钩子：</b>{e(r['hook'])}</p>
      <a href="{e(r['url'])}" target="_blank" rel="noopener">公开页面 / 视频 / 商店 ↗</a>
    </article>'''

def video_card(v):
    return f'''<article class="card video-card" id="video-{e(v['id'])}" data-kind="video" data-video-id="{e(v['id'])}" data-priority="{e(v['priority'])}" data-search="{e(v['title']+' '+v['category']+' '+v['direction'])}">
      <div class="top"><span class="priority {e(v['priority'].lower())}">优先级 {e(v['priority'])}</span><span class="kicker">{e(v['category'])}</span></div>
      <h3>{e(v['title'])}</h3><p class="small"><b>对应方向：</b>{e(v['direction'])}</p>
      <p><b>原作事实：</b>{e(v['fact'])}</p><p class="inference"><b>K2 改造启发：</b>{e(v['inspiration'])}</p>
      <p class="small"><b>建议观察时间点：</b>{e(v['observe'])}</p>
      <a href="{e(v['url'])}" target="_blank" rel="noopener">观看公开视频 ↗</a>
      <div class="video-mark"><span class="small"><b>标记状态：</b></span><button class="mark-btn" data-mark="未选">未选</button><button class="mark-btn" data-mark="已选">已选</button><button class="mark-btn" data-mark="高优先级">高优先级</button></div>
      <label class="video-field">备注 <input class="video-note" placeholder="例如：优先截取断桥改道镜头"></label>
      <label class="video-field">实际观察片段 <input class="video-observe" placeholder="例如：00:31–00:43"></label>
      <p class="small">目标助手：Ignis / Sozai（仅导出，不自动发送）</p>
    </article>'''


def build():
    directions = ''.join(k2_card(d) for d in DIRECTIONS)
    references = ''.join(ref_card(r) for r in REFS)
    videos = ''.join(video_card(v) for v in VIDEOS)
    payload = dumps({'directions': DIRECTIONS, 'references': REFS, 'videos': VIDEOS}, ensure_ascii=False)
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>K2 × 玩法图谱（Gameplay Atlas）· 2026-11-07</title>
<style>
:root{{--bg:#f5f7fb;--ink:#172033;--muted:#667085;--line:#e1e5ef;--brand:#5b50e6;--teal:#087f78;--card:#fff}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.65 Inter,system-ui,-apple-system,"Noto Sans SC",sans-serif}}header{{background:linear-gradient(135deg,#1f2555,#5b50e6 68%,#08a49a);color:#fff;padding:42px max(18px,calc((100vw - 1240px)/2)) 35px}}header h1{{font-size:clamp(28px,4vw,46px);line-height:1.1;margin:9px 0}}header p{{max-width:850px;opacity:.9}}main,footer{{max-width:1240px;margin:auto}}main{{padding:22px 20px 70px}}h2{{font-size:25px;margin:34px 0 13px}}h3{{font-size:20px;line-height:1.3;margin:6px 0 9px}}h4{{margin:18px 0 8px}}.lead,.card{{background:var(--card);border:1px solid var(--line);border-radius:17px;box-shadow:0 8px 24px #26375d0c}}.lead{{padding:20px}}.card{{padding:18px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:16px}}.top{{display:flex;justify-content:space-between;gap:8px;align-items:center}}.kicker{{font-size:11px;letter-spacing:.08em;color:var(--muted);text-transform:uppercase}}.priority{{font-size:11px;font-weight:800;padding:3px 8px;border-radius:999px;background:#edf0f6;color:#667085}}.priority.p0{{background:#ddf7ef;color:#087f78}}.priority.p1{{background:#fff1d8;color:#8a5300}}.priority.p2{{background:#edf0f6;color:#667085}}.chips{{display:flex;flex-wrap:wrap;gap:5px;margin:8px 0}}.chip{{font-size:12px;padding:3px 8px;border-radius:999px;background:#efedff;color:#4f46c7}}.meta,.small{{font-size:13px;color:#596579}}.mvp{{background:#f7f8ff;border:1px solid #e6e7ff;border-radius:10px;padding:9px 11px;font-size:13px}}details{{border-top:1px solid var(--line);margin-top:12px;padding-top:9px}}summary{{cursor:pointer;font-weight:700;color:#4339a3}}.compact{{margin:7px 0;padding-left:20px;font-size:13px}}.flow{{list-style:none;margin:0;padding:4px 0;background:#fbfbff;border:1px solid #e3e1ff;border-radius:12px}}.flow li{{display:grid;grid-template-columns:32px 75px 1fr;gap:7px;padding:8px 11px;border-bottom:1px dashed #dfe2ee;font-size:13px}}.flow li:last-child{{border-bottom:0}}.num{{font-weight:800;color:var(--brand)}}.flow li span:last-child{{color:#596579}}.boundary{{font-size:12px;color:#596579;background:#f6f7fa;padding:9px 11px;border-radius:9px}}.inference{{border-left:3px solid #18a999;background:#f0fffb;padding:9px 10px;border-radius:7px}}.ref-link{{color:#4f46c7;text-decoration:none;border-bottom:1px dotted #8b83ed;margin-right:7px;display:inline-block}}.reference p{{font-size:13px}}.reference>a,.small a{{color:#4f46c7;font-weight:650}}.note{{border-left:4px solid var(--teal);background:#eafaf7;padding:12px 15px;border-radius:9px}}.toolbar{{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:14px 0}}button,input{{font:inherit;border:1px solid var(--line);border-radius:10px;background:#fff;padding:8px 11px}}button{{cursor:pointer}}button.active{{color:white;background:var(--brand);border-color:var(--brand)}}.video-mark{{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin-top:13px;padding-top:10px;border-top:1px solid var(--line)}}.video-mark .mark-btn{{font-size:12px;padding:5px 8px}}.video-mark .mark-btn.active{{background:var(--teal);border-color:var(--teal)}}.video-field{{display:flex;gap:7px;align-items:center;font-size:12px;color:var(--muted);margin-top:7px}}.video-field input{{min-width:0;flex:1;font-size:12px;padding:6px 8px}}input{{min-width:260px;flex:1}}.hidden{{display:none!important}}.atlas{{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}}.atlas div{{background:#fbfbff;border:1px solid var(--line);padding:13px;border-radius:12px;font-size:13px}}footer{{padding:20px;color:var(--muted);font-size:12px}}@media(max-width:650px){{main{{padding:14px}}.grid{{grid-template-columns:1fr}} .flow li{{grid-template-columns:28px 60px 1fr}}.video-field{{display:block}}.video-field input{{width:100%;margin-top:3px}}}}
</style></head><body>
<header><div style="max-width:1240px;margin:auto"><div style="font-size:12px;letter-spacing:.14em;opacity:.8">玩法图谱（Gameplay Atlas）× K2 / SLG</div><h1>K2 玩法方向与可验证参考原型</h1><p>版本 2026-11-07。将三条 K2 方向拆成玩法系统、体验标签、原型复杂度、参与方式、循环、取舍、参数和买量钩子；公开参考用“原作事实 / K2 改造推断”分栏。</p></div></header>
<main>
<section class="lead"><h2 style="margin-top:0">首轮建议</h2><p class="note"><b>优先级 P0：</b>救援推进、骷髅末日小队成长、基地到前线供给线。每条先做一个资源、一个危机、一个主决策的灰盒，不把参考作品的复杂系统直接搬入。</p><div class="toolbar"><input id="search" placeholder="搜索方向、标签、参考原型…"><button class="active" data-priority="all">全部</button><button data-priority="P0">优先级 P0</button><button data-priority="P1">优先级 P1</button><button data-priority="P2">优先级 P2</button></div><p class="small">筛选作用于方向卡和参考卡；优先级是内部验证顺序推断，不是投放数据结论。</p></section>
<section><h2>三条 K2 玩法方向</h2><div class="grid">{directions}</div></section>
<section><h2>公开参考原型（{len(REFS)} 个）</h2><p class="small">覆盖救援/护送、供给线/运输、可见预判防守、基地到前线、资源撤离和区域清理。</p><div class="grid">{references}</div></section>
<section><h2>视频优先参考库（{len(VIDEOS)} 个）</h2><p class="small">优先放入可直接观看的公开视频；搜索入口类视频需素材人员从公开结果中选定具体版本。每张卡可标记、填写备注和实际观察时间点，数据保存在本地浏览器。</p><div class="toolbar"><button class="active video-filter" data-video-filter="all">视频全部</button><button class="video-filter" data-video-filter="未选">未选</button><button class="video-filter" data-video-filter="已选">已选</button><button class="video-filter" data-video-filter="高优先级">高优先级</button><button id="export-json">导出已选 / 高优先级 JSON</button><button id="export-csv">导出已选 / 高优先级 CSV</button></div><div class="grid">{videos}</div></section>
<section><h2>玩法图谱（Gameplay Atlas）字段转译</h2><div class="atlas"><div><b>玩法系统</b><br>机制主分类，不等于题材。</div><div><b>体验标签</b><br>规划（planning）、风险（risk）、空间（spatial）、信息判断（information）、经济分配（economy）、成长（progression）、精确（precision）、时间压力（time）等；多标签按并集筛选（AND）。</div><div><b>原型复杂度</b><br>轻量；少量系统联动；复杂实时状态。三条 K2 都先按轻量最小可行原型限制。</div><div><b>参与方式</b><br>单人、合作或对抗，描述原型参与方式，不等同参考产品联机模式。</div><div><b>循环、取舍、参数</b><br>每条卡必须解释输入、约束、状态变化、反馈和下一轮。</div><div><b>公开数据</b><br><a href="{ATLAS_URL}" target="_blank" rel="noopener">玩法图谱公开数据 index.json ↗</a></div></div></section>
<section><h2>首轮素材验证矩阵</h2><div class="grid"><article class="card"><span class="priority p0">优先级 P0</span><h3>救援推进</h3><p>只改“目标可见 / 不可见”，验证玩家是否在 3 秒内知道谁需要被救。</p><p><b>15 秒结构：</b>危机 3 秒 → 画光束 4 秒 → 途中断裂 4 秒 → 成功回收/损失 4 秒。</p></article><article class="card"><span class="priority p0">优先级 P0</span><h3>可见预判小队</h3><p>只改“预告箭头 / 不预告”，限制 3 角色、1 技能、3 波。</p><p><b>15 秒结构：</b>箭头 3 秒 → 调位 4 秒 → 技能反制 4 秒 → 资源/营地成长 4 秒。</p></article><article class="card"><span class="priority p0">优先级 P0</span><h3>基地到前线</h3><p>只保留一个生产点、一个断点和一个前线节点，避免自动运输变成等待。</p><p><b>15 秒结构：</b>断供 3 秒 → 画线/派护卫 4 秒 → 伏击改道 4 秒 → 火力恢复 4 秒。</p></article></div></section>
<section class="lead"><h2 style="margin-top:0">事实与推断边界</h2><p>项目方向与 K2 背景来自内部工作区记录；玩法图谱只提供可筛选的机制字段和条目。参考卡中的“原作品事实”来自公开商店、官网或官方指南；“K2 改造推断、参数、广告镜头和优先级”是待验证提案，不代表参考产品的买量结论。</p><p class="small">仅生成 HTML 的脚本：build_k2_slg_report_v2.py · 2026-11-07</p></section>
</main><footer>K2 × 玩法图谱（Gameplay Atlas）· 内部研究与原型筛选版 · 2026-11-07</footer>
<script>
const payload = {payload};
let selected = 'all', query = '', videoFilter = 'all';
const videoStorageKey = 'k2GameplayAtlasVideoMarksV1';
let videoMarks = {{}};
try {{ videoMarks = JSON.parse(localStorage.getItem(videoStorageKey) || '{{}}'); }} catch (err) {{ videoMarks = {{}}; }}
function saveVideoMarks() {{ localStorage.setItem(videoStorageKey, JSON.stringify(videoMarks)); }}
function markFor(id) {{ return videoMarks[id] || {{status:'未选', note:'', observe:''}}; }}
function applyVideoMark(card) {{
  const id = card.dataset.videoId, m = markFor(id);
  card.querySelectorAll('.mark-btn').forEach(btn => btn.classList.toggle('active', btn.dataset.mark === m.status));
  card.querySelector('.video-note').value = m.note || '';
  card.querySelector('.video-observe').value = m.observe || '';
  card.dataset.videoStatus = m.status;
}}
document.querySelectorAll('.video-card').forEach(card => {{
  applyVideoMark(card);
  card.querySelectorAll('.mark-btn').forEach(btn => btn.addEventListener('click', () => {{
    const id = card.dataset.videoId, m = markFor(id); m.status = btn.dataset.mark; videoMarks[id] = m; saveVideoMarks(); applyVideoMark(card); refresh();
  }}));
  card.querySelector('.video-note').addEventListener('input', ev => {{ const id = card.dataset.videoId, m = markFor(id); m.note = ev.target.value; videoMarks[id] = m; saveVideoMarks(); }});
  card.querySelector('.video-observe').addEventListener('input', ev => {{ const id = card.dataset.videoId, m = markFor(id); m.observe = ev.target.value; videoMarks[id] = m; saveVideoMarks(); }});
}});
function refresh() {{
  document.querySelectorAll('[data-kind]').forEach(card => {{
    const p = card.dataset.priority || '';
    const text = (card.dataset.search || card.textContent || '').toLowerCase();
    const okP = selected === 'all' || p === selected;
    const okQ = !query || text.includes(query);
    const okV = card.dataset.kind !== 'video' || videoFilter === 'all' || (card.dataset.videoStatus || '未选') === videoFilter;
    card.classList.toggle('hidden', !(okP && okQ && okV));
  }});
}}
document.querySelectorAll('button[data-priority]').forEach(btn => btn.addEventListener('click', () => {{
  document.querySelectorAll('[data-priority]').forEach(b => b.classList.remove('active'));
  btn.classList.add('active'); selected = btn.dataset.priority; refresh();
}}));
document.querySelectorAll('.video-filter').forEach(btn => btn.addEventListener('click', () => {{
  document.querySelectorAll('.video-filter').forEach(b => b.classList.remove('active')); btn.classList.add('active'); videoFilter = btn.dataset.videoFilter; refresh();
}}));
document.querySelector('#search').addEventListener('input', e => {{ query = e.target.value.toLowerCase().trim(); refresh(); }});
function selectedVideoRows() {{
  return payload.videos.map(v => {{ const m = markFor(v.id); return {{方向:v.direction,机制分类:v.category,视频标题:v.title,视频链接:v.url,优先级:v.priority,备注:m.note || '',观察片段:m.observe || v.observe,原作事实:v.fact,K2改造启发:v.inspiration,目标助手:'Ignis / Sozai',标记状态:m.status}}; }}).filter(r => r.标记状态 === '已选' || r.标记状态 === '高优先级');
}}
function downloadText(text, name, type) {{ const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], {{type}})); a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 500); }}
document.querySelector('#export-json').addEventListener('click', () => downloadText(JSON.stringify(selectedVideoRows(), null, 2), 'K2_视频素材助手任务.json', 'application/json;charset=utf-8'));
document.querySelector('#export-csv').addEventListener('click', () => {{ const rows = selectedVideoRows(), keys = ['方向','机制分类','视频标题','视频链接','优先级','备注','观察片段','原作事实','K2改造启发','目标助手','标记状态']; const esc = v => '"' + String(v ?? '').replaceAll('"','""') + '"'; downloadText('\ufeff' + [keys, ...rows.map(r => keys.map(k => r[k]))].map(row => row.map(esc).join(',')).join('\\n'), 'K2_视频素材助手任务.csv', 'text/csv;charset=utf-8'); }});
refresh();
</script></body></html>'''

if __name__ == '__main__':
    REPORT.write_text(build(), encoding='utf-8')
    print(REPORT)
