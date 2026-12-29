# 情报完整报告拉取

## token=<REDACTED> typ=wiki ok=True
url: https://funplus.feishu.cn/wiki/PAnHweZhRiXCDQkEyK7cDh89nYc?from=from
来源: grp_msgs.md:2  11-19 18:05 宋嫣: <p>老师们好，近一个月内《Top Lords》在上线后连续对多个LW-like系统做了迭代，截至目前已涉及王国职务、家臣系统（LW-like幸存者）、战车系统（LW-like无人机），整体思路是以题材替换为切入加深系统的付费深度，同时丰富服务器生态。</p><p></p><p>为方便大家跟进，我们整理了一份Top Lords上线后对LW已有系统的迭代记录文档，包含每次更新的变更模块、时间节点、具体改动和潜在影响，文档后续会保持更新</p><p>内容详见报告：https://funplus.feishu.cn/wiki/PAnHweZhRiXCDQkEyK7cDh89nYc?from=from
title: PAnHweZhRiXCDQkEyK7cDh89nYc

<title>[UX26.11] 江娱《Top Lords》LW-like系统差异化迭代追踪</title>

## 研究背景

- 《Top Lords》是江娱于 2026 年 Q2 上线的中世纪题材 SLG，以跑酷玩法引入，上线时核心循环、活动节奏和商业化基本照搬Last War，10 月流水约1300万美元，是势头最好的26年新品之一。
- 产品现有策略是先用已验证的LW框架上线，再结合题材逐步调整现有系统，底层数值和活动节奏保持不变。本文档持续记录这些迭代及其对玩家和商业化的影响，为 LW-like产品的题材换皮和中长线内容思路提供参考。

# 迭代记录

| **模块** | **时间节点** | **变化内容** | **潜在影响** |
|-|-|-|-|
| **战车（无人机）系统** | 26.11.19 | **将狮鹫系统变更为战车系统**。原狮鹫系统（照搬LW无人机）的**框架得以延续**，增加**技能等级上限**至7星，升级到特定节点后解锁大地图**被动技能** | **养成深度**：技能等级7星拉高养成上限，同时增加了被动技能的养成内容；  <br/>**影响大地图战斗来拉高付费天花板**：后期部件技能带来士气/英雄攻击增益，大幅影响战斗表现，拉高付费天花板 |
| **家臣（幸存者）系统** | 26.11.05 | **将对标LW幸存者的工人系统，调整为家臣**。加成由"建筑单独派驻"改为"每类建筑**统一派驻**"；184个工人合并为特定家臣，配置更成熟的**抽卡系统** | **减负设计**：减少工人数量，分配操作大幅减少  <br/>**付费加深**：将重心从工人的“填满槽位”转向“家臣养成”，提高家臣抽卡商业化的影响力 |
| **王国职务** | 26.10.21 | **借鉴Kingshot的王国官职及增益设计**；加入七宗罪惩罚、分档嘉奖、国王技能、王国法令等内容；新增国王可向非本盟领主征税的**题材微创新** | **服务器生态**：更接近COK-like产品服务器生态体系  <br/>**题材适配与微创新**：参考Kingshot国王体系，强化中世纪王国的题材感知，同时加入了征税等符合题材的新设定 |

## 2026.11 - 狮鹫系统迭代为战车系统

产品于11月19日完成对原狮鹫系统的玩法迭代，**新版本改为战车系统**，拥有新的**外观、技能机制与战斗表现**

- 原狮鹫系统：整体为换皮Last War无人机系统，养成、技能、参战方式都与Last War无人机系统保持一致

<grid>
<column width-ratio="0.250000">
![狮鹫养成](https://feishu.cn/file/Uw31bO8OvoHhZXxTP8Zc1Z5InXf)
</column>
<column width-ratio="0.250000">
![狮鹫技能可在跑酷关卡中使用](https://feishu.cn/file/HmkxbkcKJoY9VVxylaqcehKVnsf)
</column>
<column width-ratio="0.250000">
![战场设定](https://feishu.cn/file/IbfFbVOOBoZOQ1xlxbUcnzKDnPe)
</column>
<column width-ratio="0.250000">
![升级加成影响](https://feishu.cn/file/IbMnbYRekowMmqxxX8ZccOSXnJc)
</column>
</grid>

- **更新战车系统**中，原狮鹫系统（照搬LW无人机）的**技能、养成框架得以延续**，同时保留战车切换“狮鹫”形象的选项

<grid>
<column width-ratio="0.250000">
![战车研发方式与狮鹫养成一致](https://feishu.cn/file/Y08fbYfE5oG6vkxLANccarV5n3d)
</column>
<column width-ratio="0.250000">
![战车可在跑酷关卡中使用](https://feishu.cn/file/DPonbqTxwoPU8JxCzImc61Emnqf)
</column>
<column width-ratio="0.250000">
![关卡技能形式](https://feishu.cn/file/UDwLbttKforuDLx4DaJc33LAnkd)
</column>
<column width-ratio="0.250000">
![狮鹫形象作为选项之一](https://feishu.cn/file/D4TKbkTEHo0dWhxl3Ohc3GQHnKc)
</column>
</grid>

- **核心变化点**是在保留原有系统的基础上**深化养成**，同时进一步**加强战车系统对大地图战斗的影响**

  - 技能星级由狮鹫阶段的五星增至七星，同时拓展外观进阶的节点，深化了模块的养成
  - 新增部件元素，随等级逐步解锁，部件技能主要用于全队的大地图战斗增益，加强了战车在大地图战斗中的作用

<grid>
<column width-ratio="0.250000">
![提升战车的星级上限](https://feishu.cn/file/LZqab8xtdoT1sZx1NvHcijFrnLg)
</column>
<column width-ratio="0.250000">
![随等级跃升逐步解锁战车部件](https://feishu.cn/file/RMJcb2wbBocgEZx8jAJcY6IpnLd)
</column>
<column width-ratio="0.250000">
![部件带来大地图战斗增益，丰富战车在大地图战斗中的作用](https://feishu.cn/file/Z4Pfb3r51oudxSxc6j7c8KDFnVg)
</column>
<column width-ratio="0.250000">
![战车外观随等级变化](https://feishu.cn/file/APUvbjDv3osDIZxgtvncd01Ln4f)
</column>
</grid>

## 2026.11 - 家臣系统上线

《Top Lords》在11月5日1.0.045正式将工人系统（Worker System，同Last War幸存者系统）替换为家臣系统（Retainer System）。核心调整思路是将建筑加成由【每栋建筑单独派工人】改为**【解锁特定家臣后同类型所有建筑都生效】，同时深化了家臣的养成深度**。

- 原工人系统：和Last War的幸存者系统基本一致。工人按稀有度分档，派驻到每一栋建筑提供加成，每栋4个槽位，同类建筑需重复派人；靠重复卡和碎片升星，通过招募和商店获取

<grid>
<column width-ratio="0.274240">
![加成按单栋建筑计算，同类建筑各自列出](https://feishu.cn/file/UBfgbVKW1o56qTxtpqHciYMXneg)
</column>
<column width-ratio="0.274362">
![工人按稀有度分级，带职业标签（农夫、镇民、建造者等）](https://feishu.cn/file/PkJQblz84ohlDuxSMbGcUksXnBb)
</column>
<column width-ratio="0.275449">
![每栋建筑4个槽位，兵营11/12 即3座兵营各派4人](https://feishu.cn/file/Xqc1bEsfzoHnLbxHEgUcrhkenEh)
</column>
<column width-ratio="0.175950">
![工人商店出售工人碎片，每月1日刷新](https://feishu.cn/file/NLPjbBLaso47KoxIA5EcLfb9nyb)
</column>
</grid>

- **家臣系统**：家臣系统把派遣槽位从"每栋建筑"收拢到"每类建筑"，降低家臣收集门槛；同时用低爆率的专属信物、50抽保底自选和图鉴返券，把付费引向特定家臣的收集和养成深度

<grid>
<column width-ratio="0.200000">
![每类建筑4个槽位，不再受建筑数量影响](https://feishu.cn/file/QAVibq9pyooAaqxY8N6czoeFnjb)
</column>
<column width-ratio="0.200000">
![融合抽卡机制，划分家臣爆率等](https://feishu.cn/file/L8Q4bWrEHovqyFxMaLxccy8Vndd)
</column>
<column width-ratio="0.200000">
![家臣等级决定加成](https://feishu.cn/file/GHpxbWCPConI8mxrWN5cnVz5nWg)
</column>
<column width-ratio="0.200000">
![升级需同时赠送专属信物和通用信物](https://feishu.cn/file/Emt2bxpQsoDCP9xauUccZqVVncc)
</column>
<column width-ratio="0.200000">
![信物升级+图鉴成长，养成/付费进一步深化](https://feishu.cn/file/Kc1Bb8a37oMCrsxk7b3cVxrKnlh)
</column>
</grid>



## 2026.10 - 王国职务重做

《Top Lords》在10月21日的1.0.41版本中**重做了“王室头衔”系统**。**核心思路是以Kingshot的国王系统为框架**，部分功能结合自身**沿用LW-like玩法做嫁接**，同时配合题材加入了一些**创新包装。**

- **沿用Kingshot/COK框架**：沿用了COK-like官职增益、负面头衔、分档嘉奖等经典设计，七宗罪惩罚+货币驱动的国王技能则更直接参考了Kingshot

  <grid>
  <column width-ratio="0.250000">
  ![王城：官职/法令/技能三大模块，布局与Kingshot一致](https://feishu.cn/file/MeX0bhF3covZcExMTBFcIyPvnnh)
  </column>
  <column width-ratio="0.250000">
  ![官职：包含6个职位，沿用 COK-like官职增益](https://feishu.cn/file/Uw6mbalJBoIFFwxtxTjcIUe5nXg)
  </column>
  <column width-ratio="0.250000">
  ![王国惩戒：以七宗罪形式对应Kingshot负面惩罚](https://feishu.cn/file/UgBRbgSfAovvVVxZN9Sc1WndnEe)
  </column>
  <column width-ratio="0.250000">
  ![国王嘉奖：消耗王国资金购买发放，延续分档嘉奖设计](https://feishu.cn/file/UXmCbgCARoAWKkxKU6CcFFRZnFb)
  </column>
  </grid>

  - 对比Kingshot：

  <grid>
  <column width-ratio="0.253554">
  ![这是游戏《Top Lords》的王国国王界面，界面顶部标注了当前王国名称为"Peaches Of Chaos #"，编号556。画面中央是坐在装饰有双鹰元素的华丽王座上的卡通风格女王角色，其头衔显示为King: 420 Peaches。王座下方的卷轴区域展示了官方祝福文本，底部三个功能按钮分别对应官职任命、国王技能、授权授予模块，直观呈现了该游戏参考Kingshot框架打造的王国职务系统的核心入口视觉效果。](https://feishu.cn/file/UtEIbh5jFoiBpxxAagqctiCxnFf)
  </column>
  <column width-ratio="0.250944">
  ![这是《Top Lords》游戏对应王国职务重做迭代的官职任命界面对比参考截图，界面顶部设有“Ministers（大臣）”和“Offender（负面头衔）”两个分页标签，当前停留在大臣任命页面。页面中展示了6个王国核心职务的卡片，分别为首相、司法大臣、内政大臣、战地指挥官、元帅与王室顾问，每张卡片都标注了对应任职玩家的ID，以及该职务的剩余任职时长。界面背景是卡通风格的城堡与三名角色立绘，整体和本次迭代中沿用经典官职增益设计的内容相呼应。](https://feishu.cn/file/Qa5Ib5OBCo50sXxG5FJcWAM7nog)
  </column>
  <column width-ratio="0.250596">
  ![这是《Top Lords》游戏内的王国职务相关“Offender（惩戒对象）”界面，界面上方标注“Appointment”，对应2026.10王国职务重做内容里的负面头衔、七宗罪惩罚相关设计。界面展示6项对应七宗罪的惩戒审判头衔，分别为贪婪审判、傲慢审判、忧郁审判、怯懦审判、支配审判、怠惰审判，所有头衔当前均显示“Not Appointed（尚未任命）”，界面中部标注有“国王拥有惩戒的权力”，直观呈现该作参考Kingshot的七宗罪惩罚核心设定。](https://feishu.cn/file/ZBwMbqlu9oQ6tTxkITRcv17sn3e)
  </column>
  <column width-ratio="0.244906">
  ![这是《Top Lords》游戏内的“Exalted Award（崇高嘉奖）”功能界面，对应文档中提及的王国职务重做里的分档嘉奖相关内容。界面顶部配有卡通风格的插画：戴金冠披蓝披风的角色正与持剑的红发角色碰拳致意，下方依次展示三档不同级别的嘉奖，分别为将军表彰、骑士嘉奖、士兵表彰，每档都配有专属图标、对应的荣誉说明文字、剩余可授予数量，以及“Grant（授予）”操作按钮，界面底部还设有“List of Grants”按钮，用于呈现嘉奖授予的相关记录。](https://feishu.cn/file/Njq4bAhhuoJ07dxSdexcHYYInBb)
  </column>
  </grid>
- 部分王国功能结合LW-like自身玩法作嫁接：**在国王技能的基础上加入了“王国法令”模块**，把"停战"从技能中独立出来作为法令，并结合了LW-like的马车、悬赏玩法在技能和法令中补充了对应规则

<grid>
<column width-ratio="0.331599">
![Top Lords 王国法令：包含停战，以及和商队悬赏对应的两条法令](https://feishu.cn/file/B3GRbUPFUokeLXxH3RjcHYxQnTf)
</column>
<column width-ratio="0.331599">
![Top Lords 国王技能：整体与Kingshot一致，配合LW-like玩法新增马车技能等](https://feishu.cn/file/JcdnbpHNvov4UQxFW0ScaEwZnmb)
</column>
<column width-ratio="0.336803">
![Kingshot原有技能模块](https://feishu.cn/file/N0KdbPyg4oYXyOxy9XBctaX3nNg)
</column>
</grid>

- **结合中世纪的题材创新点**：与大地图领地征税规则（R5在打下城市后，可以向领地内非本盟玩家征税）一致，国王也获得征税权；税收转为城市资金和王国资金，驱动国王技能与嘉奖；同时，服内普通玩家也可以通过赞美王国获得短暂王国增益；相关包装均为Top Lords新增。

<grid>
<column width-ratio="0.170383">
![大地图位于非联盟领土的领地会被征税，初期为NPC征税](https://feishu.cn/file/AgSpbxnVfoBX39xbSoKcEIolnPt)
</column>
<column width-ratio="0.829617">
![打下城市后，R5可以向领地内的非本盟、等级不高于自己的玩家征税，税收按固定比例转为城市资金](https://feishu.cn/file/Wxp9b1eZtoQcOzxS5UpcELBcnrg)
</column>
</grid>
