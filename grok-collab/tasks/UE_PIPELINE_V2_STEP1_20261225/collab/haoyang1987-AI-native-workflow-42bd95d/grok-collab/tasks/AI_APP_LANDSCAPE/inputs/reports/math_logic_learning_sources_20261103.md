# Echo 数学与逻辑学习源短名单（MBA 联考风格 / 通用定量推理）

- **日期**：2026-11-03（Asia/Shanghai）
- **范围**：管理类综合能力（数学问题求解 + 条件充分性 + 逻辑推理）及通用定量推理（GMAT/GRE 风格）
- **用途**：浩洋个人备考站 Echo（与 FunPlus 隔离）；调研可合法复用的开源/非商用项目与题库
- **硬性约束**：**禁止**建议或接入任何盗版真题站、破解题库、未授权扫描 PDF 分发站；真题仅可走官方/高校公开渠道个人学习，且默认**不**整卷入库到本地单文件站

---

## 学习方式（简表）

| 形态 | 适合管综哪块 | Echo 本地站注意 |
|------|--------------|-----------------|
| 五选一 + 错因/解析 | 问题求解、逻辑推理 | 首选 JSON 题包内嵌 |
| 条件充分性（A–E 五结论） | 管综数学第二节 / GMAT DS 近亲 | 需固定选项文案模板 |
| 分步解析 / worked solution | 算术代数应用题 | 字段 `steps[]` 或 `explanation` |
| 分析推理 / 排列分组 | 管综逻辑综合题、LSAT-style | 题干长，适合「一套题干多小题」 |
| 图形/空间推理 SVG | 通用认知；管综几何有图但非矩阵 | S3 再定是否上线 |
| 官方样题外链练习 | 对标题型与难度 | **只链不嵌**（版权） |

---

## 候选短名单（9 项）

### 1. Ultimate Aptitude

- **URL**：https://github.com/atmamoon/ultimate-aptitude  
  演示：https://moonbatant.com/ultimate-aptitude/
- **许可**：代码 MIT；题库 `banks/` 为 **CC BY 4.0**（需署名）
- **练习形态一句话**：纯静态 HTML/JS 定时模考 + 五选一 + 解析 + 按题计时；含数值/逻辑/高级 PS/数据充分性/DILR/图形 SVG 生成器，约 1,098 道原创风格题。
- **嵌入本地单文件站可行性**：**高**  
  JSON 银行 + 无构建依赖；可抽题字段（`promptHTML` / `options` / `correct` / `explanation`）塞进 Echo；注意署名与「非官方 GMAT/CAT」免责声明。

### 2. OpenMat

- **URL**：https://github.com/DMDaudio/OpenMat
- **许可**：内容 **CC BY-SA 4.0**；代码 MIT；明确原创、不收录真 GMAT 题
- **练习形态一句话**：按 GMAT Focus 主题 taxonomy 组织的 Markdown/JSON 题库 + 分步讲解/提示 + 本地练习站脚手架（审稿流 draft→verified）。
- **嵌入本地单文件站可行性**：**高（题）/ 中（整站）**  
  题文件可直接移植；ShareAlike 要求衍生内容同许可；站点内容量仍在 bootstrap，适合「结构 fork + 自填中文管综题」。

### 3. ooakdata/lsat-reasoning（Hugging Face）

- **URL**：https://huggingface.co/datasets/ooakdata/lsat-reasoning
- **许可**：**CC BY 4.0**（作者声明非官方 LSAT，为 LSAT-style 专家原创）
- **练习形态一句话**：约 1.4 万道逻辑推理 + Logic Games 选择题，多数带 explanation；题型覆盖加强/削弱/假设/flaw 与排序分组等，贴近管综论证类与综合分析题。
- **嵌入本地单文件站可行性**：**中**  
  可合法抽样导出为本地 JSON；体量大需精选子集；英文为主，Echo 可做「英→中」改编并保留署名；勿与 AR-LSAT 真题数据集混用。

### 4. LogiCola 3

- **URL**：站点 https://logicola.org/ ；源码 https://github.com/malikpiara/logicola
- **许可**：源码 **AGPL-3.0**（copyleft；嵌入/改发需谨慎合规）
- **练习形态一句话**：命题/三段论/模态/谬误等即时对错反馈训练（Gensler《Introduction to Logic》配套），夯实形式逻辑而非管综题面。
- **嵌入本地单文件站可行性**：**低（嵌代码）/ 中（外链练）**  
  个人备考推荐**外链练习**；Echo 不 fork 其代码进单文件站，避免 AGPL 传染；可自写「充分必要/三段论」微题对齐管综。

### 5. ETS GRE 官方样题与 Math Review

- **URL**：样题 PDF https://www.ets.org/pdfs/gre/gre-sample-questions.pdf ；Math Review https://www.ets.org/pdfs/gre/gre-math-review.pdf ；Mini Quiz https://www.ets.org/gre/gre-mini-quiz.html ；POWERPREP https://www.ets.org/gre/test-takers/general-test/prepare/powerprep.html
- **许可**：ETS 版权；**不允许**把 GRE 材料贴到第三方公开站；可链到 ets.org；商用/再发布需单独授权
- **练习形态一句话**：官方定量比较 / 多选 / 数值填空 / 数据解释 + 解析；配合 Math Review 与（可选）Khan 概念视频对标算术代数几何数据分析。
- **嵌入本地单文件站可行性**：**低**  
  Echo 只做「官方练习」外链卡片；**禁止** OCR/抄录入库。

### 6. GMAC 官方免费 GMAT 备考

- **URL**：免费总览 https://www.gmac.com/resources/learners/how-to-apply/exams-preparation/free-gmat-exam-prep ；mba.com Official Starter Kit / Mini Quiz / Practice Exams 1&2
- **许可**：GMAC 版权；真题仅在官方平台练习
- **练习形态一句话**：真实 GMAT Focus 题型体验（Quant PS、Data Insights、CR）；含免费模考与少量带解析样题。
- **嵌入本地单文件站可行性**：**低**  
  对标难度与题型用；Echo 外链，不镜像。

### 7. OpenStax College Algebra / Precalculus

- **URL**：https://openstax.org/books/college-algebra-2e/pages/preface （及 Precalculus 2e）
- **许可**：College Algebra 2e 多为 **CC BY-NC-SA 4.0**；早期版有 **CC BY 4.0**——落库前核对该书版权页
- **练习形态一句话**：数千道分节练习/章测，覆盖方程不等式函数等管综数学基础（非联考题型包装）。
- **嵌入本地单文件站可行性**：**中**  
  可改编为五选一「基础夯实」模块；NC/SA 条款约束商业分发；个人非商用站可引用并署名，建议摘题不整书镜像。

### 8. Project Euler

- **URL**：https://projecteuler.net/ ；版权说明 https://projecteuler.net/copyright
- **许可**：主站题目 **CC BY-NC-SA 4.0**（非商业、署名、相同方式共享）
- **练习形态一句话**：开放式数学题（偏编程求解），锻炼数论组合与建模，非五选一联考形态。
- **嵌入本地单文件站可行性**：**中偏低**  
  个人非商用可改编少量题并署名同许可；与管综刷题路径较远，仅作「思维拓展」外链或少量改编。

### 9. 中国管理类联考：官方大纲题型 + 高校公开 PDF（个人学习）

- **URL 示例（公开渠道，非盗版站）**：  
  - 大纲/题型以研招网及高等教育出版社《考试大纲》「题型示例」为准  
  - 高校公开汇编例：上海工程技术大学 MBA 中心 PDF（含历年综合能力试题与参考答案汇编）  
  - 北京理工大学专业学位中心备考区附件列表：https://pdc.bit.edu.cn/xs%26xy/bkq/d044e07614714a44a98f6a6d9ebf0ba7.htm  
  - 同济等院校公开的单年试卷 PDF（检索「管理类联考」站点附件）
- **许可**：**未授予**第三方站整卷再发布/嵌入许可；公共考试试题权利复杂——Echo **默认不入库**
- **练习形态一句话**：完整管综卷面（问题求解 15 + 条件充分性 10 + 逻辑 30 + 写作）；几何阴影等需配图。
- **嵌入本地单文件站可行性**：**低**  
  允许：个人打开官方/高校 PDF 对照练；Echo 可做「题型模板自编题」对齐大纲。  
  **禁止**：爬取盗版真题站、付费「内部卷」、未授权扫描包进站。

### （附）图形推理生成器 — raven-gen

- **URL**：https://github.com/shlomenu/raven-gen
- **许可**：**GPL-3.0**
- **练习形态一句话**：程序化生成 Raven 风格抽象矩阵图，测视觉规律推理。
- **嵌入本地单文件站可行性**：**低–中**  
  GPL 与单文件站分发需合规；管综主路径不依赖矩阵题——S3 若要图，优先用 Ultimate Aptitude 自带的 **inline SVG** 生成思路自写轻量版，而非整库嵌 GPL。

---

## 明确不推荐 / 禁止

| 类型 | 原因 |
|------|------|
| 各类「考研真题免费下载站 / 网盘合集 / 破解 VIP 题库」 | 盗版与恶意软件风险；Echo 政策禁止 |
| GitHub 上堆满 Kaplan/Manhattan/新东方扫描 PDF 的「Free resources」仓 | 多为未授权版权材料，不可 fork 进 Echo |
| AR-LSAT 等「真实 LSAT 卷」研究数据集再发布到公开站 | 即便研究 MIT 标注，LSAC 真题版权风险高；逻辑训练改用 ooakdata 声明的 style 题 |
| 把 ETS/GMAC 样题 OCR 进单文件 HTML | 官方明确禁止第三方站粘贴 |

---

## 给 Jarvis 的 3 条可落地方案（今晚）

### 1）今晚 S2 题库出题形态

采用 **「五选一 + 正误 + 短解析（可选错因标签）」** 最小 JSON：

```json
{
  "id": "ml-s2-001",
  "section": "math|logic",
  "subtype": "problem_solving|data_sufficiency|critical_reasoning|analytical",
  "stem": "题干",
  "choices": ["A…","B…","C…","D…","E…"],
  "answer": "C",
  "explain": "一两步推理",
  "trap": "常见错因一句话（可选）"
}
```

- **数学**：先做无图文字题（比例、方程、排列组合、应用题）；条件充分性复用固定 A–E 文案。  
- **逻辑**：假设/加强/削弱/推理漏洞 + 少量「题干+2 小题」分析推理。  
- **来源策略**：自编对齐大纲；可从 Ultimate Aptitude / OpenMat / ooakdata **合法摘改并署名**，**不要**贴真题原文。

### 2）S3 是否要数学图

- **建议：S3 再上，S2 不上重图。**  
- 管综确有几何阴影/图示，但今晚单文件站成本高（坐标系、半圆阴影）。  
- 若 S3 要图：优先 **轻量 inline SVG**（条形/饼图、简单几何），可参考 Ultimate Aptitude 的 SVG 题字段；完整 Raven 矩阵非管综刚需，可后置。

### 3）优先 fork 哪个

- **优先 fork：`atmamoon/ultimate-aptitude`**（MIT + 题库 CC BY 4.0，静态可跑，题型覆盖 Quant/逻辑/DS/图形最全）。  
- **次选结构参考：`DMDaudio/OpenMat`**（CC BY-SA 内容模型 + 审稿流，适合 Echo 自建中文管综 taxonomy）。  
- **逻辑题量补给**：从 `ooakdata/lsat-reasoning` 抽样改编（署名），勿嵌 LogiCola 源码（AGPL）。

---

## 调研方法备注

- 使用 WebSearch / WebFetch 核对 README、许可页与官方版权政策（ETS Licensing、Project Euler Copyright、各 GitHub LICENSE）。  
- 本报告不修改 ECHO_MERGE、不部署。
