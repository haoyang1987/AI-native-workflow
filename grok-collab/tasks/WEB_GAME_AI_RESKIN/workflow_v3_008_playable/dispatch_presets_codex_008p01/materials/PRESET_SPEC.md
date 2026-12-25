# K2_008P01 头部素材预设规格（去敏文字 · 供工程实现）

来源：抽帧笔记 KOA_18888U01 + 跑酷数字门专题节奏笔记（2026-10-17）。**未上传原片/抽帧到外部 AI。**
Gemini 本轮：`GEMINI_PRESET_SKIPPED`（见同目录 GEMINI_STATUS.md）。本规格由派活岗按已落盘去敏笔记整理，数值全部未冻，仅作页面可调起始值。

## 交互总要求（所有预设共通）

1. 设置面板保留可调项；点预设后写入该方案起始值，**仍可再改**任一滑杆/开关。
2. 点预设后**直接自动演示播放**该方案一局（等同现有「自动演示」+该设置）；演示中落指/键鼠可接管实拖；保留重播。
3. 每个预设按钮标签要能看出对应哪条参考；**不要**把未核实品牌写成 Last War 官方定论。13d0e 品牌归属待验证。
4. **形式差异必须在播放中可辨**：不能只换按钮名、关卡完全一样。可改门值模式、首门时机、人数、敌群、二段街、巨人、尾板、开场钩子等；若现有 settingSchema 不够表达（例如尾板多门对比、敌方总计数 HUD），允许在 008 包内**最小扩展** schema/sim/UI，仍复用 playable-core。
5. 保留现有「早门扩编」「先跑打 · 巨人关」。若与新预设实质重复，保留旧按钮，新按钮可指向同一组起始值但文案仍标参考来源；优先让新预设各自有可辨差异。
6. 禁止 ember/frost/sunset 换皮交差；skin 默认仍 coast（dusk 仅作可选项，不作为完成标准）。
7. 正式包新版本名：`K2_008P01_v1.1.0.html`（或同级更高），**不得覆盖** `Staging/K2_008P01_v1.0.0.html`。

## 预设清单

### P0 早门扩编（保留）
- 对应：现有默认母版早门正向扩编。
- 起始：接近 defaultSettings（1 人、早 firstGate、gateMode=positive、无巨人、ending=natural）。
- 播放：点选后自动演示。

### P1 先跑打 · 巨人关（保留）
- 对应：现有 latePreset；形式接近主参考「先跑射再选门+巨人+重试」。
- 起始：firstGate 偏晚、gateMode=mixed、openingHook、boss、ending=retry、duration≈38。
- 播放：点选后自动演示。

### P2 主参考 · 潮岸单街（KOA_18888U01 9:16）
- 参考：KOA_18888U01_916 抽帧节奏（约 37.6s）：开场钩子 → 持枪跑打 → 连续 ± 门 → 全宽 +N 扩编 → 火力抬升 → 巨人 → 失败重试尾板（约 12% 进度失败感可用 ending=retry + 路程）。
- 起始建议（未冻）：startCount=1；openingHook=true；firstGate≈14；gateMode=mixed；gateRows≥5；upgrades=true；boss=true；ending=retry；duration≈38；twoStage=false；autoFire=true。
- 与 P1 可同源或微调；若完全相同，P2 文案仍写「主参考 KOA_18888U01」，并在 STATUS 说明与 P1 同源。
- 播放差异重点：1 人开局、开场破障钩子、中段 ± 门与一次明确扩编、巨人砸地失败重试。

### P3 过门火力覆盖（参考 57889 节奏）
- 参考：小撮对红色人海 → 过 +1 门兵团变大 → 扫射覆盖 → Boss 血量数字下降 → 途中再过门补兵。
- 起始建议：startCount=2～4；firstGate≈5；gateMode=positive；gateScale 适中；waves≥4；crowdScale≥1.4；boss=true；bossHp 可见下降；ending=natural 或 finish；openingHook=false；twoStage=false。
- 播放差异重点：开场即对人海压力、早门扩编后弹幕变密、Boss 战中再过门。

### P4 覆盖后多门尾（参考 e1023 玩法段）
- 参考：选择后大面积火力覆盖；尾段多门对比（×7 / −5 / −2 / +4 一类）。**不要**做真人街采钩子。
- 起始建议：gateMode=multiply 或在尾段出现乘法/混合门（若需，扩展关卡生成让最后 1～2 排呈现多门对比）；waves 中高；attackScale/weaponCap 偏高体现覆盖；boss 可选；duration 略长。
- 播放差异重点：中段火焰/火力覆盖感 + 尾板多门数值对比可读。

### P5 敌方计数下降（参考 1e201）
- 参考：敌方计数器一路下降，中间多次过 +1 门。
- 起始建议：crowdScale/waves 高；gateMode=positive；firstGate 早；多次门排；showProgress=true。
- **若画面上没有「剩余敌量」总计数**，增加最小 HUD（例如顶部/角上剩余敌方总数随击杀掉落），作为本预设默认开启的可选项（可进 schema）。
- 播放差异重点：计数可视化 + 多次 +1。

### P6 二段切关再提升（参考 57f6e）
- 参考：切关后敌人升级，再过门再提升。
- 起始建议：twoStage=true；stageAt≈55；stageBoost≥1.5；第二段 crowd/火力更强；gateRows 足够在二段后再过门；boss 可选。
- 播放差异重点：中段标记切关、敌人外观/强度升级、再选择再提升。

### P7 选错的代价（参考 13d0e 机制；品牌待验证）
- 参考：红色负数门、「选错的代价」。**预设名不要写成已确认的某官方素材。**
- 起始建议：gateMode=mixed；门值侧明显偏负（可用 gateScale 或生成逻辑让负门更扎眼）；startCount=1；barrels/crowd 压迫；ending=retry 或 natural。
- 播放差异重点：负门显眼、选错明显掉人/掉势。

## 自测清单（写进 EXIT 证据）

对每个预设按钮：能选中 → 自动开演示 → 播放中形式与上表差异可辨 → 改一个滑杆后重开局生效 → 演示中指针接管。旧两键仍可用。包非 ember/frost/sunset 换皮。
