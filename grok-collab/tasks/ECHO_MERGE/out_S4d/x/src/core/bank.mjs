export const SUBJECT_LABELS = Object.freeze({
  english: '英语',
  math: '数学',
  logic: '逻辑',
});

export const BOOK_LABELS = Object.freeze({
  kaoyan: '考研册',
  mba: 'MBA 册',
});

const KINDS = new Set(['mcq', 'vocab', 'sentence']);
const SUBJECTS = new Set(Object.keys(SUBJECT_LABELS));
const BOOKS = new Set(Object.keys(BOOK_LABELS));
const SOURCE_TYPES = new Set(['original', 'licensed']);
const TOP_FIELDS = new Set(['schemaVersion', 'bankId', 'version', 'license', 'items']);
const ITEM_FIELDS = new Set([
  'id', 'kind', 'subject', 'domain', 'prompt', 'options', 'answerIndex', 'explanation',
  'difficulty', 'holdout', 'tags', 'locator', 'attribution', 'source', 'book', 'word',
  'phonetic', 'pos', 'meaningZh', 'example', 'sceneId', 'hotspot', 'why',
  'answer', 'hint', 'grammar',
]);

function issue(path, message) {
  return `${path}: ${message}`;
}

function isObject(value) {
  return Boolean(value) && typeof value === 'object' && !Array.isArray(value);
}

function requiredString(value, path, errors) {
  if (typeof value !== 'string' || value.trim() === '') {
    errors.push(issue(path, '必须是非空字符串'));
  }
}

function validateSource(source, path, errors) {
  if (!isObject(source)) {
    errors.push(issue(path, '必须是对象'));
    return;
  }
  if (!SOURCE_TYPES.has(source.type)) {
    errors.push(issue(`${path}.type`, '只能是 original 或 licensed'));
  }
  requiredString(source.title, `${path}.title`, errors);
  requiredString(source.license, `${path}.license`, errors);
}

function validateHotspot(hotspot, path, errors) {
  if (!isObject(hotspot)) {
    errors.push(issue(path, '必须是对象'));
    return;
  }
  for (const key of Object.keys(hotspot)) {
    if (!['x', 'y', 'zx', 'zy'].includes(key)) errors.push(issue(`${path}.${key}`, '不是允许的字段'));
  }
  for (const name of ['x', 'y', 'zx', 'zy']) {
    const value = hotspot[name];
    if (typeof value !== 'number' || !Number.isFinite(value) || value < 0 || value > 100) {
      errors.push(issue(`${path}.${name}`, '必须是 0–100 范围内的数字'));
    }
  }
}

function validateItem(item, index, ids, errors) {
  const path = `items[${index}]`;
  if (!isObject(item)) {
    errors.push(issue(path, '必须是对象'));
    return;
  }

  for (const key of Object.keys(item)) {
    if (!ITEM_FIELDS.has(key)) errors.push(issue(`${path}.${key}`, '不是允许的字段'));
  }

  requiredString(item.id, `${path}.id`, errors);
  if (typeof item.id === 'string' && ids.has(item.id)) {
    errors.push(issue(`${path}.id`, `重复 ID：${item.id}`));
  }
  if (typeof item.id === 'string') ids.add(item.id);

  if (!KINDS.has(item.kind)) errors.push(issue(`${path}.kind`, '只能是 mcq 或 vocab'));
  if (!SUBJECTS.has(item.subject)) errors.push(issue(`${path}.subject`, '只能是 english、math 或 logic'));

  if (item.kind !== 'sentence') {
    if (!Array.isArray(item.options)) {
      errors.push(issue(`${path}.options`, '必须是数组'));
    } else {
      const minimum = item.kind === 'vocab' ? 3 : 2;
      if (item.kind === 'vocab' && item.options.length !== 3) {
        errors.push(issue(`${path}.options`, 'vocab 必须恰好有 3 个选项'));
      } else if (item.options.length < minimum) {
        errors.push(issue(`${path}.options`, `至少需要 ${minimum} 个选项`));
      }
      if (item.options.some((value) => typeof value !== 'string')) {
        errors.push(issue(`${path}.options`, '每个选项必须是字符串'));
      }
      if (!Number.isInteger(item.answerIndex)
        || item.answerIndex < 0
        || item.answerIndex >= item.options.length) {
        errors.push(issue(`${path}.answerIndex`, '必须是选项范围内的整数'));
      }
    }
  }

  requiredString(item.explanation, `${path}.explanation`, errors);
  validateSource(item.source, `${path}.source`, errors);

  if (item.difficulty !== undefined
    && (!Number.isInteger(item.difficulty) || item.difficulty < 1 || item.difficulty > 5)) {
    errors.push(issue(`${path}.difficulty`, '必须是 1–5 的整数'));
  }
  if (item.holdout !== undefined && typeof item.holdout !== 'boolean') {
    errors.push(issue(`${path}.holdout`, '必须是布尔值'));
  }
  if (item.tags !== undefined
    && (!Array.isArray(item.tags) || item.tags.some((tag) => typeof tag !== 'string'))) {
    errors.push(issue(`${path}.tags`, '必须是字符串数组'));
  }

  if (item.kind === 'mcq') {
    requiredString(item.prompt, `${path}.prompt`, errors);
  }
  if (item.kind === 'vocab') {
    if (!BOOKS.has(item.book)) errors.push(issue(`${path}.book`, '只能是 kaoyan 或 mba'));
    for (const field of ['word', 'phonetic', 'pos', 'meaningZh', 'example', 'sceneId']) {
      requiredString(item[field], `${path}.${field}`, errors);
    }
    validateHotspot(item.hotspot, `${path}.hotspot`, errors);
  }
  if (item.kind === 'sentence') {
    for (const field of ['prompt', 'answer', 'hint', 'grammar']) {
      requiredString(item[field], `${path}.${field}`, errors);
    }
  }
}

/** 返回所有题库和场景交叉引用错误，不抛异常。 */
export function validateBank(bank, scenes = []) {
  const errors = [];
  if (!isObject(bank)) return ['题库：必须是对象'];
  for (const key of Object.keys(bank)) {
    if (!TOP_FIELDS.has(key)) errors.push(issue(key, '不是允许的字段'));
  }
  if (bank.schemaVersion !== '2.0') errors.push(issue('schemaVersion', '必须是 2.0'));
  requiredString(bank.bankId, 'bankId', errors);
  requiredString(bank.version, 'version', errors);

  if (!isObject(bank.license)) {
    errors.push(issue('license', '必须是对象'));
  } else {
    for (const key of Object.keys(bank.license)) {
      if (!['name', 'sourceUrl', 'rightsVerified'].includes(key)) {
        errors.push(issue(`license.${key}`, '不是允许的字段'));
      }
    }
    requiredString(bank.license.name, 'license.name', errors);
    requiredString(bank.license.sourceUrl, 'license.sourceUrl', errors);
    if (bank.license.rightsVerified !== true) {
      errors.push(issue('license.rightsVerified', '必须为 true'));
    }
  }

  if (!Array.isArray(bank.items)) {
    errors.push(issue('items', '必须是数组'));
    return errors;
  }

  const ids = new Set();
  bank.items.forEach((item, index) => validateItem(item, index, ids, errors));
  const itemIds = new Set(bank.items.map((item) => item?.id).filter((id) => typeof id === 'string'));
  for (const scene of Array.isArray(scenes) ? scenes : [scenes]) {
    if (scene != null) errors.push(...validateScene(scene, itemIds));
  }
  return errors;
}

export function validateScene(scene, itemIdsOrBank) {
  const errors = [];
  if (!isObject(scene)) return ['scene：必须是对象'];
  for (const field of ['sceneId', 'title', 'book', 'image']) {
    requiredString(scene[field], `scene.${field}`, errors);
  }
  if (!BOOKS.has(scene.book)) errors.push(issue('scene.book', '只能是 kaoyan 或 mba'));
  if (!Array.isArray(scene.itemIds)) {
    errors.push(issue('scene.itemIds', '必须是数组'));
    return errors;
  }
  const itemIds = itemIdsOrBank instanceof Set
    ? itemIdsOrBank
    : new Set((Array.isArray(itemIdsOrBank) ? itemIdsOrBank : itemIdsOrBank?.items || [])
      .map((item) => typeof item === 'string' ? item : item?.id));
  for (const id of scene.itemIds) {
    if (typeof id !== 'string' || !itemIds.has(id)) {
      errors.push(issue('scene.itemIds', `指向不存在的项：${id}`));
    }
  }
  return errors;
}

export function assertValidBank(bank, scenes = []) {
  const errors = validateBank(bank, scenes);
  if (errors.length) {
    const error = new Error(`题库校验失败\n${errors.join('\n')}`);
    error.errors = errors;
    throw error;
  }
  return bank;
}

export function subjectLabel(subject) {
  return SUBJECT_LABELS[subject] || subject;
}

export function bookLabel(book) {
  return BOOK_LABELS[book] || book;
}

export function itemKey(item) {
  if (typeof item === 'string') return item;
  if (!item || typeof item !== 'object') throw new TypeError('题项必须是对象或队列键');
  return `${item.kind}:${item.id}`;
}

export { KINDS, SUBJECTS, BOOKS, SOURCE_TYPES };
