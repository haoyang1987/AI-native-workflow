#!/usr/bin/env node

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const BANK_FILE = path.join(ROOT, 'content', 'bank.v2.json');

const ORIGINAL_SOURCE = {
  type: 'original',
  title: 'Echo Merge S2 原创练习包',
  license: 'CC0-1.0（原创，个人非商用）',
  locator: 'scripts/generate_s2_content.mjs',
  attribution: 'Echo Merge S2',
};

function mcq({ id, subject, domain, prompt, options, answerIndex, explanation, difficulty = 3, tags = [] }) {
  return {
    id,
    kind: 'mcq',
    subject,
    domain,
    prompt,
    options,
    answerIndex,
    explanation,
    difficulty,
    holdout: false,
    tags,
    source: { ...ORIGINAL_SOURCE, title: `Echo Merge S2 原创${subject === 'math' ? '数学' : '逻辑'}模拟题` },
  };
}

function vocab({ id, book, word, phonetic, pos, meaningZh, example, sceneId, hotspot, options, why }) {
  return {
    id,
    kind: 'vocab',
    subject: 'english',
    domain: 'scene-vocabulary',
    options,
    answerIndex: 0,
    explanation: why,
    difficulty: 3,
    holdout: false,
    tags: ['scene', 'vocabulary', book],
    source: { ...ORIGINAL_SOURCE, title: `Echo Merge S2 ${book === 'mba' ? 'MBA' : '考研'}场景原创词卡` },
    book,
    word,
    phonetic,
    pos,
    meaningZh,
    example,
    sceneId,
    hotspot,
    why,
  };
}

function sentence({ id, prompt, answer, hint, grammar, tags = [] }) {
  return {
    id,
    kind: 'sentence',
    subject: 'english',
    domain: 'cn2en',
    prompt,
    answer,
    hint,
    grammar,
    options: [],
    explanation: grammar,
    difficulty: 3,
    holdout: false,
    tags: ['cn2en', 'sentence', ...tags],
    source: { ...ORIGINAL_SOURCE, title: 'Echo Merge S2 原创中译英句包' },
  };
}

const math = [
  ['math-s2-002', '分数运算', '2/3 + 1/6 等于多少？', ['1/2', '2/3', '5/6', '1', '7/6'], 2, '通分为 4/6 + 1/6 = 5/6。', ['arithmetic', 'fraction']],
  ['math-s2-003', '一元一次方程', '若 3x + 5 = 20，x 等于多少？', ['3', '4', '5', '6', '7'], 2, '两边减 5 得 3x = 15，所以 x = 5。', ['algebra', 'equation']],
  ['math-s2-004', '百分比', '240 元商品打 15% 折扣后价格是多少？', ['196', '200', '204', '210', '216'], 2, '折后支付 85%，240 × 0.85 = 204。', ['percentage']],
  ['math-s2-005', '平均数', '5 个数平均数为 18，再加入一个 30，新的平均数是多少？', ['18', '19', '20', '21', '22'], 2, '原总和 90，加 30 得 120，120 ÷ 6 = 20。', ['average']],
  ['math-s2-006', '工程问题', '甲单独 6 天完成，乙单独 3 天完成，两人合作几天完成？', ['1', '1.5', '2', '2.5', '3'], 2, '合计效率为 1/6 + 1/3 = 1/2，每天完成一半，需 2 天。', ['work-rate']],
  ['math-s2-007', '概率', '两枚公平骰子点数和为 7 的概率是多少？', ['1/12', '1/8', '1/6', '1/4', '1/3'], 2, '和为 7 有 6 种，全部 36 种，概率为 6/36 = 1/6。', ['probability']],
  ['math-s2-008', '数列', '数列 2、5、10、17 的下一项是多少？', ['22', '24', '26', '28', '30'], 2, '相邻差为 3、5、7，下一差为 9，所以为 26。', ['sequence']],
  ['math-s2-009', '不等式', '不等式 |x − 3| < 2 的解集是？', ['x < 1', '1 < x < 5', 'x > 5', '−2 < x < 2', '0 < x < 3'], 1, '距离 3 小于 2，故 x 在 1 与 5 之间。', ['inequality']],
  ['math-s2-010', '比例', '若 x:y = 3:5 且 x+y=64，x 等于多少？', ['18', '21', '24', '27', '30'], 2, '总份数 8，每份 8，x=3×8=24。', ['ratio']],
  ['math-s2-011', '利息', '本金 1000 元，年单利率 5%，存 2 年利息是多少？', ['50', '75', '100', '125', '150'], 2, '单利 = 1000 × 5% × 2 = 100 元。', ['interest']],
  ['math-s2-012', '集合', '40 人喜欢 A，25 人喜欢 B，10 人两者都喜欢，至少喜欢一种的有多少人？', ['45', '50', '55', '60', '65'], 2, '容斥：40 + 25 − 10 = 55。', ['set']],
  ['math-s2-013', '浓度', '10 升 20% 溶液与若干升 50% 溶液混合成 30%，需要多少升 50% 溶液？', ['2', '4', '5', '6', '8'], 2, '2 + 0.5x = 0.3(10+x)，解得 x=5。', ['mixture']],
  ['math-s2-014', '二次方程', '方程 x² − 5x + 6 = 0 的两根之和是多少？', ['3', '4', '5', '6', '7'], 2, '由韦达定理，两根之和等于 −(−5)=5。', ['quadratic']],
  ['math-s2-015', '路程', '汽车以 60 千米/时行驶 1.5 小时，行驶了多少千米？', ['75', '80', '90', '100', '120'], 2, '路程 = 速度 × 时间 = 60 × 1.5 = 90。', ['distance']],
  ['math-s2-016', '几何', '矩形周长为 30，长为 10，面积是多少？', ['40', '45', '50', '55', '60'], 2, '2(10+w)=30，w=5，面积 10×5=50。', ['geometry']],
  ['math-s2-017', '数字问题', '两位数十位与个位之和为 9，十位比个位大 3，该数是多少？', ['36', '54', '63', '72', '81'], 2, '个位 3，十位 6，组成 63。', ['digits']],
  ['math-s2-018', '统计', '数据 3、7、8、12、20 的中位数是多少？', ['3', '7', '8', '12', '20'], 2, '五个有序数据的中间项是 8。', ['median']],
  ['math-s2-019', '增长率', '本金 100 元连续增长 2 年后为 121 元，年复合增长率是多少？', ['5%', '8%', '10%', '12%', '15%'], 2, '100(1+r)²=121，故 1+r=1.1，r=10%。', ['growth']],
  ['math-s2-020', '函数', '若 f(x)=2x−1，则 f(4) 等于多少？', ['5', '6', '7', '8', '9'], 2, '代入 x=4：2×4−1=7。', ['function']],
].map(([id, domain, prompt, options, answerIndex, explanation, tags]) => mcq({ id, subject: 'math', domain, prompt, options, answerIndex, explanation, tags }));

const logic = [
  ['logic-s2-002', '因果削弱', '培训后业绩上升，所以培训提升了业绩。哪项最能削弱？', ['培训材料很清楚', '同期上线了更快的工具', '培训只有两小时', '业绩按月记录', '员工喜欢培训'], 1, '若同期工具升级，业绩上升可能由工具造成，培训与结果的因果链被削弱。', ['causality', 'weaken']],
  ['logic-s2-003', '演绎推理', '所有项目组成员都通过了测验。林是项目组成员。必然可推出？', ['林通过了测验', '林是组长', '林喜欢测验', '项目组只有林', '测验很容易'], 0, '把“所有成员”规则应用到林这一成员，只有“林通过了测验”必然成立。', ['deduction']],
  ['logic-s2-004', '充分条件', '如果警报已设置，指示灯就会闪烁。现在指示灯没有闪烁。可推出？', ['警报没有设置', '警报一定损坏', '房间没人', '灯泡一定正常', '无法观察灯光'], 0, '由“设置警报→灯闪烁”的逆否命题，灯未闪烁可推出警报未设置。', ['conditional']],
  ['logic-s2-005', '集合推理', '有些 A 是 B，所有 B 都是 C。必然可推出？', ['有些 A 是 C', '所有 A 都是 C', '有些 C 不是 B', '所有 C 都是 A', 'A 与 C 没关系'], 0, '那一部分既属于 A 又属于 B，而所有 B 属于 C，所以它也属于 C。', ['set']],
  ['logic-s2-006', '集合推理', '没有 M 是 N，所有 P 都是 M。必然可推出？', ['没有 P 是 N', '所有 N 都是 P', '有些 P 是 N', 'M 与 P 无关', '所有 P 都是 N'], 0, 'P 是 M 的子集，而 M 与 N 不相交，因此 P 与 N 也不相交。', ['set']],
  ['logic-s2-007', '样本偏差', '只调查自愿报名者就断言全校学生都喜欢新食堂。哪项最能削弱？', ['问卷很短', '自愿者可能比其他学生更喜欢新食堂', '食堂营业时间长', '答案可匿名', '新食堂有菜单'], 1, '自愿样本可能与全体学生不同，样本代表性不足会削弱总体结论。', ['sampling', 'weaken']],
  ['logic-s2-008', '因果加强', '新学习软件能提高记忆效率。哪项最能加强？', ['软件颜色明亮', '随机分组且两组只差软件使用', '很多人听说过软件', '软件有登录页', '使用者都很自律'], 1, '随机分组并控制其他条件，能更好地把效率差异归因于软件。', ['experiment', 'strengthen']],
  ['logic-s2-009', '条件推理', '若周一开会，则周二提交纪要。周一确实开会。必然可推出？', ['周二提交纪要', '周二一定放假', '周一没有纪要', '会议一定线上', '无法判断日期'], 0, '题干给出周一开会这一前件，直接得到周二提交纪要。', ['conditional']],
  ['logic-s2-010', '析取推理', '甲乙两项只能选一项，不能同时选。若甲未选，必然？', ['乙被选', '甲乙都未选', '甲乙都被选', '无法选择', '乙也未选'], 0, '“只能二选一”意味着恰好一项被选，甲未选则乙被选。', ['exclusive-or']],
  ['logic-s2-011', '因果削弱', '降价后销量上升，因此销量上升由降价导致。哪项最能削弱？', ['商品包装没变', '同期进行了大规模广告投放', '降价幅度明确', '销量按周统计', '顾客知道价格'], 1, '广告投放是同时发生的替代原因，无法把销量增长单独归因于降价。', ['causality', 'weaken']],
  ['logic-s2-012', '充分性', '要判断 x 是否等于 6：①x+y=10；②y=4。下列判断正确？', ['①单独足够', '②单独足够', '两者合在一起足够，单独都不够', '任一单独都足够', '合在一起仍不够'], 2, '两式合用可得 x=10−4=6；各自单独都不能确定 x。', ['data-sufficiency']],
  ['logic-s2-013', '充分性', '要判断 n 是否为偶数：①n 能被 4 整除；②n 能被 6 整除。下列判断正确？', ['①单独足够', '②单独足够', '两者合在一起足够，单独都不够', '任一单独都足够', '合在一起仍不够'], 3, '能被 4 或能被 6 整除都必为偶数，所以任一条件单独都足够。', ['data-sufficiency']],
  ['logic-s2-014', '充分性', '要判断 a>b：①a−b=3；②b=0。下列判断正确？', ['①单独足够', '②单独足够', '两者合在一起足够，单独都不够', '任一单独都足够', '合在一起仍不够'], 0, '条件①直接给出 a−b 为正，因此单独足够；②单独无法判断 a。', ['data-sufficiency']],
  ['logic-s2-015', '隐藏假设', '员工运动者压力报告更低，因此运动能降低压力。论证必须假设？', ['运动者与非运动者没有任何差别', '运动者不是本来就更少焦虑的人', '压力无法测量', '报告一定匿名', '运动没有成本'], 1, '若本来低焦虑的人更愿意运动，差异可能来自自选择而非运动效果。', ['assumption']],
  ['logic-s2-016', '顺序', 'A 在 B 前，B 在 C 前。必然成立的是？', ['A 在 C 前', 'C 在 A 前', 'A 与 C 同时', 'B 在 A 前', '无法比较 A 与 C'], 0, '前后关系具有传递性：A 在 B 前且 B 在 C 前，所以 A 在 C 前。', ['ordering']],
  ['logic-s2-017', '必要条件', '只有持有门禁卡才能进入实验室。小周进入了实验室。必然可推出？', ['小周持有门禁卡', '小周是管理员', '门一直开着', '小周没有门禁卡', '实验室无人'], 0, '“只有卡才能进”表示进入以持卡为必要条件，进入者必持卡。', ['necessary-condition']],
  ['logic-s2-018', '枚举', '三项任务中至少完成两项。已完成甲，未完成乙。为了满足要求，丙应？', ['完成丙', '不完成丙', '甲也要重做', '乙必须先完成', '无法判断'], 0, '已有甲一项，乙未完成，要达到至少两项只能完成丙。', ['counting']],
  ['logic-s2-019', '比较', '方案甲成本低于方案乙，方案乙低于方案丙。必然成立的是？', ['甲成本低于丙', '丙成本低于甲', '甲乙成本相同', '乙丙成本相同', '无法比较'], 0, '低于关系可传递，甲低于乙且乙低于丙，所以甲低于丙。', ['ordering']],
  ['logic-s2-020', '解释', '记录显示早班迟到少，因此早班制度降低迟到。哪项最能提供替代解释？', ['早班人数更多', '早班员工本来住得更近', '迟到按分钟记录', '制度公告很清楚', '考勤设备更新'], 1, '如果早班员工通勤更近，迟到少可能由通勤距离造成。', ['causality', 'alternative']],
].map(([id, domain, prompt, options, answerIndex, explanation, tags]) => mcq({ id, subject: 'logic', domain, prompt, options, answerIndex, explanation, tags }));

const vocabItems = [
  vocab({ id: 'vocab-study-v3-01', book: 'kaoyan', word: 'outline', phonetic: '/ˈaʊtlaɪn/', pos: 'n./v.', meaningZh: '提纲；概述', example: 'She wrote an outline before reading the chapter.', sceneId: 'study_v3', hotspot: { x: 18, y: 28, zx: 18, zy: 18 }, options: ['提纲；概述', '结果；结论', '入口；通道'], why: '学习场景中先列提纲能帮助把握文章结构。' }),
  vocab({ id: 'vocab-study-v3-02', book: 'kaoyan', word: 'highlight', phonetic: '/ˈhaɪlaɪt/', pos: 'v./n.', meaningZh: '标出重点；亮点', example: 'Please highlight the key sentence.', sceneId: 'study_v3', hotspot: { x: 48, y: 38, zx: 18, zy: 18 }, options: ['标出重点；亮点', '隐藏；遮盖', '复制；粘贴'], why: '阅读笔记里 highlight 常表示标出重点。' }),
  vocab({ id: 'vocab-study-v3-03', book: 'kaoyan', word: 'recall', phonetic: '/rɪˈkɔːl/', pos: 'v./n.', meaningZh: '回忆；召回', example: 'Try to recall the definition without looking.', sceneId: 'study_v3', hotspot: { x: 82, y: 30, zx: 18, zy: 18 }, options: ['回忆；召回', '拒绝；否认', '预测；猜测'], why: '不看答案回忆定义，是主动检索练习。' }),
  vocab({ id: 'vocab-study-v3-04', book: 'kaoyan', word: 'concentrate', phonetic: '/ˈkɒnsəntreɪt/', pos: 'v.', meaningZh: '集中；专注', example: 'A quiet room helps me concentrate.', sceneId: 'study_v3', hotspot: { x: 24, y: 65, zx: 18, zy: 18 }, options: ['集中；专注', '分散；稀释', '延迟；推迟'], why: '安静环境常帮助学习者 concentrate on a task。' }),
  vocab({ id: 'vocab-study-v3-05', book: 'kaoyan', word: 'schedule', phonetic: '/ˈʃedjuːl/', pos: 'n./v.', meaningZh: '日程；安排', example: 'I made a study schedule for the week.', sceneId: 'study_v3', hotspot: { x: 70, y: 66, zx: 18, zy: 18 }, options: ['日程；安排', '证据；证明', '空间；范围'], why: '把复习任务写入 schedule 可减少临时决策。' }),
  vocab({ id: 'vocab-study-v3-06', book: 'kaoyan', word: 'accurate', phonetic: '/ˈækjərət/', pos: 'adj.', meaningZh: '准确的', example: 'Check that your answer is accurate.', sceneId: 'study_v3', hotspot: { x: 78, y: 82, zx: 18, zy: 18 }, options: ['准确的', '复杂的', '偶然的'], why: '核对答案时要关注是否 accurate，而不只看速度。' }),
  vocab({ id: 'vocab-meeting-v3-01', book: 'mba', word: 'agenda', phonetic: '/əˈdʒendə/', pos: 'n.', meaningZh: '议程', example: 'The first item on the agenda is the budget.', sceneId: 'meeting_v3', hotspot: { x: 16, y: 25, zx: 18, zy: 18 }, options: ['议程', '利润', '仓库'], why: '会议开始前通常先确认 agenda 上的项目。' }),
  vocab({ id: 'vocab-meeting-v3-02', book: 'mba', word: 'budget', phonetic: '/ˈbʌdʒɪt/', pos: 'n./v.', meaningZh: '预算；编预算', example: 'The team reviewed the project budget.', sceneId: 'meeting_v3', hotspot: { x: 48, y: 38, zx: 18, zy: 18 }, options: ['预算；编预算', '顾客；客户', '合同；协议'], why: '项目会议要先看预算，再讨论资源安排。' }),
  vocab({ id: 'vocab-meeting-v3-03', book: 'mba', word: 'strategy', phonetic: '/ˈstrætədʒi/', pos: 'n.', meaningZh: '策略；战略', example: 'The new strategy focuses on steady growth.', sceneId: 'meeting_v3', hotspot: { x: 82, y: 27, zx: 18, zy: 18 }, options: ['策略；战略', '库存；存货', '噪音；嘈杂'], why: 'strategy 关注长期方向，不只是某一次行动。' }),
  vocab({ id: 'vocab-meeting-v3-04', book: 'mba', word: 'deadline', phonetic: '/ˈdedlaɪn/', pos: 'n.', meaningZh: '截止日期', example: 'We must meet the deadline on Friday.', sceneId: 'meeting_v3', hotspot: { x: 26, y: 65, zx: 18, zy: 18 }, options: ['截止日期', '出发地点', '折扣价格'], why: '项目管理中 deadline 是需要按时完成的时间点。' }),
  vocab({ id: 'vocab-meeting-v3-05', book: 'mba', word: 'negotiate', phonetic: '/nɪˈɡəʊʃieɪt/', pos: 'v.', meaningZh: '谈判；协商', example: 'They will negotiate a fair contract.', sceneId: 'meeting_v3', hotspot: { x: 68, y: 65, zx: 18, zy: 18 }, options: ['谈判；协商', '测量；计算', '搬运；运输'], why: '双方就合同条款交换条件时是在 negotiate。' }),
  vocab({ id: 'vocab-meeting-v3-06', book: 'mba', word: 'feedback', phonetic: '/ˈfiːdbæk/', pos: 'n.', meaningZh: '反馈；意见', example: 'The designer asked for feedback.', sceneId: 'meeting_v3', hotspot: { x: 82, y: 82, zx: 18, zy: 18 }, options: ['反馈；意见', '燃料；能源', '方向；朝向'], why: '收集 feedback 能帮助团队改进方案。' }),
];

const sentences = [
  ['sentence-s2-001', '我每天早上读十分钟。', 'I read for ten minutes every morning.', '注意时长短语 for ten minutes 和时间状语 every morning。', '一般现在时：主语 I + 动词 read + 时长 + 时间。', ['daily']],
  ['sentence-s2-002', '她正在整理会议记录。', 'She is organizing the meeting notes.', '正在发生的动作要用 is organizing。', '现在进行时：主语 + be + 动词-ing。', ['present-continuous']],
  ['sentence-s2-003', '我们已经完成计划。', 'We have finished the plan.', '“已经”提示 have finished。', '现在完成时：have/has + 过去分词。', ['present-perfect']],
  ['sentence-s2-004', '如果下雨，我们就改期。', 'If it rains, we will reschedule.', 'if 从句用一般现在时，主句用 will。', '第一条件句：If + 一般现在时，主句 will + 动词。', ['conditional']],
  ['sentence-s2-005', '这份报告比上一份更清晰。', 'This report is clearer than the previous one.', '比较级 clearer 后接 than。', '形容词比较级：be + clearer + than。', ['comparative']],
  ['sentence-s2-006', '请把重点词圈出来。', 'Please circle the key words.', '祈使句直接用动词原形 circle。', '祈使句：Please + 动词原形 + 宾语。', ['imperative']],
  ['sentence-s2-007', '他昨天没有参加讨论。', 'He did not join the discussion yesterday.', '过去否定用 did not，后面动词回到原形。', '一般过去时否定：did not + 动词原形。', ['past']],
  ['sentence-s2-008', '你能解释这个步骤吗？', 'Can you explain this step?', 'Can 后面接动词原形 explain。', '情态动词疑问句：Can + 主语 + 动词原形？', ['modal']],
  ['sentence-s2-009', '我想先确认时间。', 'I want to confirm the time first.', 'want 后面接 to confirm。', 'want to do：want + to + 动词原形。', ['infinitive']],
  ['sentence-s2-010', '他们正在寻找更简单的方案。', 'They are looking for a simpler solution.', 'look for 是“寻找”，比较级 simpler 修饰 solution。', '现在进行时 + look for 短语动词。', ['phrasal']],
  ['sentence-s2-011', '会议在三点开始。', 'The meeting starts at three.', '固定日程可用一般现在时。', '一般现在时表示安排：The meeting starts…', ['schedule']],
  ['sentence-s2-012', '我花了两小时复习。', 'I spent two hours reviewing.', 'spend 后面接时间和动名词 reviewing。', 'spend time doing：spend + 时间 + 动词-ing。', ['gerund']],
  ['sentence-s2-013', '这个例子说明了差异。', 'This example shows the difference.', '主语 This example 是第三人称单数，show 要加 s。', '一般现在时三单：主语 + shows + 宾语。', ['third-person']],
  ['sentence-s2-014', '除非你保存，否则修改会丢失。', 'Unless you save, the changes will be lost.', 'unless 表示“除非”，从句里不用 will。', 'unless 条件句：Unless + 一般现在时，主句 will。', ['unless']],
  ['sentence-s2-015', '她被要求提前到达。', 'She was asked to arrive early.', '被要求用 was asked，to arrive 是不定式。', '一般过去时被动：was/were + 过去分词。', ['passive']],
  ['sentence-s2-016', '我们需要把问题分成两部分。', 'We need to divide the problem into two parts.', 'need 后面接 to divide，固定搭配 divide into。', 'need to do：need + to + 动词原形。', ['infinitive']],
  ['sentence-s2-017', '我不确定答案是否正确。', 'I am not sure whether the answer is correct.', 'whether 引导嵌入的一般疑问句。', '形容词后接 whether 从句表达不确定。', ['clause']],
  ['sentence-s2-018', '完成后请告诉我。', 'Please tell me after you finish.', 'after 从句表示将来时也常用一般现在时。', '时间状语从句：after + 主语 + 一般现在时。', ['time-clause']],
  ['sentence-s2-019', '这次练习帮助我发现弱点。', 'This practice helps me find my weak points.', 'help 后可接宾语加动词原形 find。', 'help + 宾语 + 动词原形。', ['causative']],
  ['sentence-s2-020', '虽然很累，他还是继续学习。', 'Although he was tired, he kept studying.', 'although 引导让步从句，keep 后接 studying。', '让步从句 + keep doing：Although + 从句，主句 keep + -ing。', ['although']],
].map(([id, prompt, answer, hint, grammar, tags]) => sentence({ id, prompt, answer, hint, grammar, tags }));

function main() {
  const bank = JSON.parse(fs.readFileSync(BANK_FILE, 'utf8'));
  const keep = bank.items
    .filter((item) => !/^math-s2-|^logic-s2-|^vocab-(study|meeting)-v3-|^sentence-s2-/.test(item.id))
    .map((item) => {
      if (item.id === 'math-ratio-001' && item.options.length === 4) return { ...item, options: [...item.options, '105'] };
      if (item.id === 'logic-selection-001' && item.options.length === 4) return { ...item, options: [...item.options, '培训场地舒适'] };
      return item;
    });
  const next = {
    ...bank,
    bankId: 'echo-merge-s2',
    version: '0.2.0',
    items: [...keep, ...math, ...logic, ...vocabItems, ...sentences],
  };
  fs.writeFileSync(BANK_FILE, `${JSON.stringify(next, null, 2)}\n`, 'utf8');
  const counts = next.items.reduce((out, item) => {
    const key = `${item.kind}:${item.subject}`;
    out[key] = (out[key] || 0) + 1;
    return out;
  }, {});
  console.log(JSON.stringify({ file: path.relative(ROOT, BANK_FILE), total: next.items.length, counts }, null, 2));
}

main();
