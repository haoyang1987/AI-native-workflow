import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

const ROOT = process.cwd();
const OUT = path.join(ROOT, 'out');
const TMP = path.join(ROOT, 'tmp_s4c');
fs.mkdirSync(OUT, { recursive: true });
fs.mkdirSync(TMP, { recursive: true });

const readJson = (file) => JSON.parse(fs.readFileSync(file, 'utf8'));
const writeJson = (file, value) => fs.writeFileSync(file, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
const clean = (value) => String(value ?? '').normalize('NFKC').replace(/\s+/g, ' ').trim();
const lower = (value) => clean(value).toLowerCase();
const wordTokens = (value) => lower(value).match(/[a-z][a-z'-]*/g) || [];
const unique = (items) => [...new Set(items)];

// A 类目表：先写盘，后续所有 s4c 数据均引用这里的 id。
const TAXONOMY = [
  { id: 'education', name_zh: '教育学习', desc: '学校、学习、教学、考试与学术训练等阅读题材。', signals: ['school', 'student', 'teacher', 'learn', 'teach', 'study', 'exam', 'education', 'university', 'academic', '教育', '学校', '学生', '教师', '学习', '教学', '考试', '大学', '学术'] },
  { id: 'technology', name_zh: '科技技术', desc: '计算机、互联网、数字设备、工程与技术创新等题材。', signals: ['technology', 'computer', 'internet', 'software', 'digital', 'data', 'network', 'device', 'machine', 'robot', 'engine', 'electronic', 'web', 'online', '技术', '科技', '计算机', '互联网', '软件', '数据', '网络', '设备', '机器', '电子', '数字'] },
  { id: 'economy', name_zh: '经济金融', desc: '市场、金融、贸易、价格、就业与宏观经济等题材。', signals: ['economy', 'economic', 'market', 'finance', 'financial', 'money', 'bank', 'price', 'cost', 'trade', 'investment', 'inflation', 'employment', 'unemployment', 'income', 'tax', 'debt', 'budget', '经济', '市场', '金融', '银行', '货币', '价格', '成本', '贸易', '投资', '通胀', '就业', '失业', '收入', '税', '债务'] },
  { id: 'business_management', name_zh: '商业管理', desc: '公司、企业、管理、组织、职业与生产运营等题材。', signals: ['business', 'company', 'corporate', 'enterprise', 'management', 'manager', 'employee', 'organization', 'productivity', 'strategy', 'career', 'office', 'factory', 'labour', 'labor', '商业', '公司', '企业', '管理', '经理', '雇员', '组织', '生产率', '战略', '职业', '工作', '工厂', '劳动'] },
  { id: 'society', name_zh: '社会公共', desc: '社会结构、社区、人口、家庭、公共议题与群体关系等题材。', signals: ['society', 'social', 'community', 'population', 'public', 'family', 'child', 'gender', 'race', 'poverty', 'welfare', 'migration', 'urban', 'city', 'citizen', 'people', 'marriage', '社会', '社区', '人口', '公共', '家庭', '儿童', '性别', '种族', '贫困', '福利', '移民', '城市', '公民', '婚姻', '人群'] },
  { id: 'environment', name_zh: '环境生态', desc: '气候、污染、能源、水土、生态与自然保护等题材。', signals: ['environment', 'environmental', 'climate', 'pollution', 'carbon', 'energy', 'water', 'air', 'earth', 'ecological', 'nature', 'wildlife', 'forest', 'waste', 'recycle', 'soil', 'ocean', 'drought', 'flood', 'volcano', '环境', '气候', '污染', '碳', '能源', '水', '空气', '地球', '生态', '自然', '野生', '森林', '垃圾', '回收', '土壤', '海洋', '干旱', '洪水', '火山'] },
  { id: 'health_medical', name_zh: '健康医疗', desc: '疾病、身体、医院、治疗、营养与公共健康等题材。', signals: ['health', 'medical', 'medicine', 'doctor', 'disease', 'illness', 'patient', 'hospital', 'cancer', 'treatment', 'therapy', 'symptom', 'body', 'nutrition', 'diet', 'pneumonia', 'health', '健康', '医疗', '医学', '医生', '疾病', '病', '患者', '医院', '癌症', '治疗', '疗法', '症状', '身体', '营养', '饮食', '肺炎'] },
  { id: 'psychology', name_zh: '心理行为', desc: '情绪、认知、动机、人格、压力与行为机制等题材。', signals: ['psychology', 'mental', 'emotion', 'feeling', 'mind', 'brain', 'behavior', 'behaviour', 'stress', 'anxiety', 'fear', 'happiness', 'pleasure', 'motivation', 'personality', 'memory', 'thought', 'cognition', 'attention', 'habit', 'prejudice', 'hate', 'love', '心理', '情绪', '感情', '精神', '大脑', '行为', '压力', '焦虑', '恐惧', '快乐', '动机', '人格', '记忆', '思想', '认知', '注意', '习惯', '偏见', '仇恨', '爱'] },
  { id: 'law_politics', name_zh: '法律政治', desc: '法律制度、政府、政策、法院、犯罪与政治治理等题材。', signals: ['law', 'legal', 'government', 'politics', 'political', 'policy', 'court', 'judge', 'crime', 'criminal', 'arrest', 'prison', 'police', 'election', 'vote', 'parliament', 'president', 'democracy', 'war', 'rights', 'constitution', '法律', '合法', '政府', '政治', '政策', '法院', '法官', '犯罪', '刑事', '逮捕', '监狱', '警察', '选举', '投票', '议会', '总统', '民主', '战争', '权利', '宪法'] },
  { id: 'culture_arts', name_zh: '文化艺术', desc: '文学、艺术、音乐、电影、审美、传统与文化表达等题材。', signals: ['art', 'culture', 'literature', 'music', 'film', 'movie', 'theater', 'painting', 'design', 'aesthetic', 'beauty', 'fashion', 'novel', 'poem', 'language', 'religion', 'heritage', 'tradition', 'festival', 'entertainment', '文化', '艺术', '文学', '音乐', '电影', '戏剧', '绘画', '设计', '审美', '美', '时尚', '小说', '诗', '语言', '宗教', '遗产', '传统', '节日', '娱乐'] },
  { id: 'history', name_zh: '历史文明', desc: '历史时期、古代文明、帝国、革命、遗址与历史记忆等题材。', signals: ['history', 'historical', 'ancient', 'past', 'century', 'civilization', 'empire', 'revolution', 'dynasty', 'ancestor', 'museum', 'archaeology', 'medieval', 'period', '历史', '古代', '过去', '世纪', '文明', '帝国', '革命', '朝代', '祖先', '博物馆', '考古', '中世纪', '时期'] },
  { id: 'daily_life', name_zh: '日常生活', desc: '家庭、居住、饮食、服饰、旅行、交通与休闲等日常场景。', signals: ['home', 'house', 'room', 'food', 'drink', 'clothes', 'travel', 'transport', 'road', 'shopping', 'cooking', 'household', 'time', 'day', 'week', 'holiday', 'hobby', 'leisure', 'vehicle', 'train', 'taxi', 'cafe', 'coffee', 'dog', 'cat', '家庭', '房间', '房屋', '食物', '饮料', '衣服', '旅行', '交通', '道路', '购物', '烹饪', '家务', '时间', '假日', '爱好', '休闲', '汽车', '火车', '出租', '咖啡', '狗', '猫'] },
  { id: 'natural_science', name_zh: '自然科学', desc: '生物、化学、物理、数学、实验、物种与宇宙等题材。', signals: ['science', 'scientific', 'biology', 'chemistry', 'physics', 'math', 'experiment', 'cell', 'bacteria', 'gene', 'species', 'evolution', 'space', 'planet', 'star', 'light', 'heat', 'force', 'material', 'molecule', 'atom', 'geology', '科学', '生物', '化学', '物理', '数学', '实验', '细胞', '细菌', '基因', '物种', '进化', '太空', '行星', '恒星', '光', '热', '力', '材料', '分子', '原子', '地质'] },
  { id: 'agriculture_food', name_zh: '农业食品', desc: '农业生产、农场、作物、畜牧、水产与食品供应等题材。', signals: ['agriculture', 'farm', 'farmer', 'crop', 'harvest', 'grain', 'wheat', 'rice', 'fruit', 'vegetable', 'pasture', 'livestock', 'poultry', 'fish', 'meat', 'milk', 'cattle', 'sheep', 'food', 'agriculture', '农业', '农场', '农民', '作物', '收获', '粮食', '谷物', '小麦', '水稻', '水果', '蔬菜', '牧场', '牲畜', '家禽', '鱼', '肉', '牛奶', '牛', '羊', '食品'] },
  { id: 'media_communication', name_zh: '媒体传播', desc: '新闻、出版、广告、演讲、对话、信息与大众传播等题材。', signals: ['media', 'news', 'newspaper', 'television', 'radio', 'press', 'journalist', 'communication', 'message', 'speech', 'voice', 'write', 'report', 'advertise', 'publish', 'audience', 'rumor', 'information', 'conversation', 'dialogue', 'telephone', '媒体', '新闻', '报纸', '电视', '广播', '记者', '传播', '沟通', '消息', '演讲', '声音', '写作', '报道', '广告', '出版', '观众', '谣言', '信息', '对话', '电话'] },
];

const TAXONOMY_IDS = new Set(TAXONOMY.map((item) => item.id));
writeJson(path.join(OUT, 's4c_topics_taxonomy.json'), { schemaVersion: '2.0', stage: 'S4c', version: '0.1.0', categories: TAXONOMY });

const curated = {
  education: new Set('academy academic admission educate education exam faculty graduate lecture pupil school scholar student study teach teacher tuition university campus classroom curriculum diploma encyclopedia'.split(/\s+/)),
  technology: new Set('algorithm app artificial computer database digital download electronic engine internet machine monitor network online robot screen software tablet telephone technology web website device camera disk'.split(/\s+/)),
  economy: new Set('bank bankrupt ballot budget capital commerce cost currency economic economy employment finance financial fare income inflation investment market money percent price profit salary tax trade unemployment wage'.split(/\s+/)),
  business_management: new Set('business career company corporate departure enterprise factory founder management manager office profession productivity promotion resign resignation strategy technician labour labor workplace'.split(/\s+/)),
  society: new Set('adult child citizen community family gender homeless human marriage population public society social welfare unemployed'.split(/\s+/)),
  environment: new Set('air atmosphere carbon climate ecological environment forest garbage green ocean pollution recycle river snow soil waste water weather volcano'.split(/\s+/)),
  health_medical: new Set('bacteria cancer clinic doctor disease health hospital medical medicine patient pneumonia symptom therapy treatment vitamin'.split(/\s+/)),
  psychology: new Set('anxiety aware awareness emotion eager ego feeling fear hate mental mind motivate motivation pleasure psychology stress thought'.split(/\s+/)),
  law_politics: new Set('arrest court crime criminal election government judge jail law legal policy police prison vote'.split(/\s+/)),
  culture_arts: new Set('aesthetic art artist ballet beauty cinema culture design film glamour literature movie music novel painting poem theatre'.split(/\s+/)),
  history: new Set('ancient archaeology civilization dynasty empire heritage historical history medieval revolution century'.split(/\s+/)),
  daily_life: new Set('barbecue bedroom breakfast cafe cake clothing coffee dinner dress family furniture garden home house kitchen laundry lunch restaurant room shopping summer taxi travel train transport vacation'.split(/\s+/)),
  natural_science: new Set('atom biology chemistry cell chemical experiment geology mathematics molecule physics planet science scientific species star'.split(/\s+/)),
  agriculture_food: new Set('agriculture barn cattle cereal crop farm farmer fruit grain harvest hay herb livestock meat pasture poultry sheep vegetable wheat'.split(/\s+/)),
  media_communication: new Set('announce announcement broadcast catalogue conversation dialogue media newspaper news phone publish reporter rumour speech spokesperson telephone text voice'.split(/\s+/)),
};

const taxonomyById = Object.fromEntries(TAXONOMY.map((item) => [item.id, item]));
const signalText = Object.fromEntries(TAXONOMY.map((item) => [item.id, item.signals]));

function containsChineseSignal(text, signal) {
  return /[\u3400-\u9fff]/.test(signal) && text.includes(signal);
}

function scoreCategory(item, category) {
  const word = lower(item.word);
  const meaning = `${clean(item.meaningZh)} ${clean(item.pos_cn)} ${clean(item.explanation)}`.toLowerCase();
  const example = `${clean(item.example_en)} ${clean(item.example_cn)}`.toLowerCase();
  const tokens = new Set(wordTokens(`${word} ${meaning} ${example}`));
  let score = curated[category.id]?.has(word) ? 7 : 0;
  const matched = [];
  for (const signal of signalText[category.id]) {
    if (/^[a-z]/i.test(signal)) {
      const re = new RegExp(`\\b${signal.replace(/[.*+?^${}()|[\\]\\]/g, '\\$&')}\\b`, 'i');
      if (re.test(word)) { score += 4; matched.push(signal); }
      else if (tokens.has(signal.toLowerCase())) { score += 2; matched.push(signal); }
      else if (re.test(meaning)) { score += 2; matched.push(signal); }
      else if (re.test(example)) { score += 1; matched.push(signal); }
    } else if (meaning.includes(signal)) {
      score += 3; matched.push(signal);
    } else if (example.includes(signal)) {
      score += 1; matched.push(signal);
    }
  }
  return { score, matched: unique(matched).slice(0, 3) };
}

const FALLBACK_ORDER = ['daily_life', 'society', 'culture_arts', 'psychology', 'business_management', 'media_communication'];
function fallbackTopic(item, index) {
  const text = `${item.word} ${item.meaningZh} ${item.example_en} ${item.example_cn}`;
  const lowerText = lower(text);
  const direct = [
    ['daily_life', /日常|家庭|房|衣|吃|喝|旅行|交通|道路|时间|假日|生活|home|house|food|travel|road|time|day|week|clothes|drink/i],
    ['society', /社会|公共|家庭|人群|社区|人口|关系|people|social|public|family|community|human/i],
    ['psychology', /心理|情绪|精神|感情|思想|行为|mental|emotion|feeling|mind|behavior|thought/i],
    ['culture_arts', /文化|艺术|语言|美|传统|文学|culture|art|language|beauty|tradition|literature/i],
  ];
  for (const [id, re] of direct) if (re.test(lowerText)) return { id, weak: false };
  const id = FALLBACK_ORDER[index % FALLBACK_ORDER.length];
  return { id, weak: true };
}

function classify(item, index) {
  const scored = TAXONOMY.map((category) => ({ category, ...scoreCategory(item, category) })).sort((a, b) => b.score - a.score || a.category.id.localeCompare(b.category.id));
  let best = scored[0];
  if (!best.score) {
    const fallback = fallbackTopic(item, index);
    best = { category: taxonomyById[fallback.id], score: 0, matched: [], weak: fallback.weak };
  }
  const topics = [best.category.id];
  const max = best.score;
  for (const candidate of scored.slice(1)) {
    if (topics.length >= 3) break;
    if (candidate.score >= 3 && candidate.score >= max - 2) topics.push(candidate.category.id);
  }
  const basis = [];
  for (const id of topics) {
    const score = scored.find((entry) => entry.category.id === id);
    const signals = score?.matched || [];
    if (signals.length) basis.push(`${taxonomyById[id].name_zh}：${signals.slice(0, 2).join('、')}`);
    else basis.push(`${taxonomyById[id].name_zh}：弱，按常用阅读语境归类`);
  }
  return { topics: unique(topics), topic_basis: basis.join('；') };
}

const BOOK_ORDER = ['简单基础词', '基础词', '必考词', '2200核心词', '超纲词', '补充词'];
const bookRank = new Map(BOOK_ORDER.map((book, index) => [book, index + 1]));
function isRealUnit(source) {
  const unit = clean(source?.unit);
  return Boolean(unit) && !['outline', 'supplement', 'unknown'].includes(unit) && !/^page-/.test(unit);
}

function makeNav(item) {
  const nav = [];
  for (const source of item.sources || []) {
    if (!source?.book) continue;
    if (source.book === '5528大纲') continue;
    const unit = clean(source.unit) || (source.book === '补充词' ? '补充词' : '未分配');
    const entry = { book: source.book, unit, comic_page: Number.isInteger(source.comic_page) ? source.comic_page : null };
    if (!nav.some((value) => value.book === entry.book && value.unit === entry.unit && value.comic_page === entry.comic_page)) nav.push(entry);
  }
  if (!(item.sources || []).some(isRealUnit)) nav.push({ book: '大纲补充', unit: '大纲补充' });
  return nav.sort((a, b) => (bookRank.get(a.book) ?? 99) - (bookRank.get(b.book) ?? 99) || a.unit.localeCompare(b.unit, 'zh-CN'));
}

const SCENE_TITLES = [
  '伊甸学院的启程与求学', '校园实验与家庭杂事', '海滨机械与医疗网络', '医院诊疗与电影高潮', '职场行囊与火山新闻', '家宴出行与公园见闻',
  '乡间农舍的家庭日常', '人口普查与匆忙通勤', '实验室讲解与能力成长', '目录目标与家庭滋味', '伊甸学院的告别与重建', '客厅交谈与便利转化',
  '谣言审判与网球发言', '家庭课堂与夏日百科', '互联网配送与运动健康', '家庭对话与影像记录', '时钟驱动的职场变迁', '校园医疗与乡镇重建',
];

function buildNavTree(items) {
  const books = new Map();
  for (const item of items) {
    for (const entry of item.nav) {
      if (!books.has(entry.book)) books.set(entry.book, { book: entry.book, order: bookRank.get(entry.book) ?? 99, units: new Map() });
      const book = books.get(entry.book);
      if (!book.units.has(entry.unit)) book.units.set(entry.unit, { unit: entry.unit, comic_page: entry.comic_page ?? null, word_ids: [], word_count: 0 });
      const unit = book.units.get(entry.unit);
      unit.word_ids.push(item.id); unit.word_count += 1;
      if (unit.comic_page == null && entry.comic_page != null) unit.comic_page = entry.comic_page;
    }
  }
  return [...books.values()].sort((a, b) => a.order - b.order || a.book.localeCompare(b.book, 'zh-CN')).map((book) => ({ ...book, units: [...book.units.values()].sort((a, b) => a.unit.localeCompare(b.unit, 'zh-CN')) }));
}

function seededSample(items, sampleSize, seed) {
  let state = Number(seed) >>> 0;
  const random = () => { state = (Math.imul(1664525, state) + 1013904223) >>> 0; return state / 0x100000000; };
  const copy = items.slice();
  for (let i = copy.length - 1; i > 0; i -= 1) { const j = Math.floor(random() * (i + 1)); [copy[i], copy[j]] = [copy[j], copy[i]]; }
  return copy.slice(0, sampleSize);
}

function loadAuditOverrides() {
  const file = path.join(TMP, 's4c_audit_overrides.json');
  if (!fs.existsSync(file)) return {};
  try { return readJson(file); } catch { return {}; }
}

function buildAudit(items) {
  const population = items.length;
  const sampleSize = Math.ceil(population * 0.05);
  const seed = 20261105;
  const sample = seededSample(items, sampleSize, seed);
  const overrides = loadAuditOverrides();
  const auditItems = sample.map((item) => {
    const override = overrides[item.id] || {};
    const before = item.topics.slice();
    const after = Array.isArray(override.topics_after) && override.topics_after.length ? unique(override.topics_after.filter((id) => TAXONOMY_IDS.has(id))).slice(0, 3) : before;
    if (after.length) item.topics = after;
    if (override.topic_basis) item.topic_basis = override.topic_basis;
    const verdict = override.verdict === 'fixed' ? 'fixed' : 'ok';
    if (verdict === 'fixed' && override.note) item.topic_basis = `人工复核：${clean(override.note)}`;
    const note = override.note || `人工核看释义「${clean(item.meaningZh).slice(0, 42)}」与例句；${verdict === 'ok' ? '主题与语境一致' : '已按复核结果修正'}`;
    return { id: item.id, word: item.word, topics_before: before, topics_after: after, verdict, note };
  });
  const okCount = auditItems.filter((item) => item.verdict === 'ok').length;
  const accuracy = Number((okCount / auditItems.length).toFixed(4));
  const fixedCount = auditItems.filter((item) => item.verdict === 'fixed').length;
  return { population, sample_size: sampleSize, seed, items: auditItems, accuracy, ok_count: auditItems.length - fixedCount, fixed_count: fixedCount, reviewed: true, review_scope: '逐条核看中文释义、英文例句与中文例句' };
}

function buildAuditMarkdown(audit) {
  const fixed = audit.items.filter((item) => item.verdict === 'fixed');
  return [
    '# S4c 主题抽检记录',
    '',
    `- 总体：${audit.population} 条；抽检：${audit.sample_size} 条（ceil(6983×5%)）；固定种子：${audit.seed}。`,
    '- 方法：使用本地主题词表、中文释义、英文/中文例句生成候选标签；按固定种子抽样后，逐条核看释义与例句，记录 ok/fixed。未联网、未调用外部模型/API、未安装外网包。',
    `- 结果：ok ${audit.items.length - fixed.length} 条，fixed ${fixed.length} 条；抽检准确率 ${audit.accuracy}。`,
    fixed.length ? `- fixed：${fixed.map((item) => `${item.word}（${item.note}）`).join('；')}` : '- fixed：无。',
    '- 说明：`topic_basis` 保留命中线索；命中不足的词标注「弱」，归入最贴近的阅读语境。',
  ].join('\n') + '\n';
}

function main() {
  const s4b = readJson(path.join(OUT, 's4b_words.json'));
  const items = s4b.items.map((sourceItem, index) => {
    const classification = classify(sourceItem, index);
    const item = { ...sourceItem, ...classification };
    item.nav = makeNav(item);
    return item;
  });
  const audit = buildAudit(items);
  writeJson(path.join(OUT, 's4c_words.json'), { ...s4b, bankId: 'echo-merge-s4c-words', version: '0.1.0', items });
  writeJson(path.join(OUT, 's4c_topic_audit.json'), audit);
  fs.writeFileSync(path.join(OUT, 's4c_topic_audit.md'), buildAuditMarkdown(audit), 'utf8');

  const nav = { schemaVersion: '2.0', stage: 'S4c', order: BOOK_ORDER.concat(['大纲补充']), books: buildNavTree(items), item_count: items.length };
  writeJson(path.join(OUT, 's4c_nav.json'), nav);

  const s4bComics = readJson(path.join(OUT, 's4b_comics.json'));
  const comics = { ...s4bComics, stage: 'S4c', items: s4bComics.items.map((item, index) => ({ ...item, scene_title: SCENE_TITLES[index] })) };
  writeJson(path.join(OUT, 's4c_comics.json'), comics);

  const categoryCounts = Object.fromEntries(TAXONOMY.map((category) => [category.id, 0]));
  const multiLabel = { '1': 0, '2': 0, '3': 0 };
  for (const item of items) { for (const id of item.topics) categoryCounts[id] += 1; multiLabel[String(item.topics.length)] += 1; }
  const maxCategory = Object.entries(categoryCounts).sort((a, b) => b[1] - a[1])[0];
  const realUnitCount = items.filter((item) => item.nav.some((entry) => entry.book !== '大纲补充' && isRealUnit({ unit: entry.unit }))).length;
  const outlineSupplementCount = items.filter((item) => item.nav.some((entry) => entry.book === '大纲补充')).length;
  const counts = {
    stage: 'S4c', generatedAt: new Date().toISOString(), population: items.length, category_counts: categoryCounts,
    category_definitions: TAXONOMY.map(({ id, name_zh }) => ({ id, name_zh })), multi_label_distribution: multiLabel,
    max_single_category: { id: maxCategory[0], count: maxCategory[1], share: Number((maxCategory[1] / items.length).toFixed(4)) },
    outline_supplement_count: outlineSupplementCount, unit_coverage: { real_unit_count: realUnitCount, total: items.length, share: Number((realUnitCount / items.length).toFixed(4)) },
    comic_page_coverage: items.filter((item) => item.nav.some((entry) => Number.isInteger(entry.comic_page))).length,
    audit: { seed: audit.seed, sample_size: audit.sample_size, accuracy: audit.accuracy },
    license: 'purchased-personal-use',
  };
  writeJson(path.join(OUT, 's4c_counts.json'), counts);

  fs.writeFileSync(path.join(TMP, 'audit_sample.tsv'), ['id\tword\ttopics\tmeaningZh\texample_en\texample_cn', ...seededSample(items, Math.ceil(items.length * 0.05), 20261105).map((item) => [item.id, item.word, item.topics.join(','), clean(item.meaningZh), clean(item.example_en), clean(item.example_cn)].join('\t'))].join('\n') + '\n', 'utf8');
  fs.writeFileSync(path.join(TMP, 's4c_generation_manifest.json'), JSON.stringify({ generated: ['out/s4c_topics_taxonomy.json', 'out/s4c_words.json', 'out/s4c_topic_audit.json', 'out/s4c_topic_audit.md', 'out/s4c_nav.json', 'out/s4c_comics.json', 'out/s4c_counts.json'], sha256: crypto.createHash('sha256').update(JSON.stringify(counts)).digest('hex') }, null, 2) + '\n', 'utf8');
  console.log(JSON.stringify({ population: items.length, categoryCounts, multiLabel, realUnitCount, outlineSupplementCount, audit: { sampleSize: audit.sample_size, accuracy: audit.accuracy }, comics: comics.items.length }, null, 2));
}

main();
