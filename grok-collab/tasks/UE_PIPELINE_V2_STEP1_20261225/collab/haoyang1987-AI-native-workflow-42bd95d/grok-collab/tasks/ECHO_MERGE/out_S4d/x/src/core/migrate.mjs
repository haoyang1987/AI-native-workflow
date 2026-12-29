import { newCard, ratingForAnswer } from './scheduler.mjs';

export const STORAGE_KEY = 'echo.merge.v1';
export const LEGACY_SCENE_KEY = 'echo-scene-v3';
export const LEGACY_MBA_KEY = 'mba-family-pwa-v2';

const STATE_MAP = Object.freeze({
  new: 0,
  learning: 1,
  review: 2,
  relearning: 3,
});

function isObject(value) {
  return Boolean(value) && typeof value === 'object' && !Array.isArray(value);
}

function asNumber(value, fallback) {
  return typeof value === 'number' && Number.isFinite(value) ? value : fallback;
}

function parseLegacy(value) {
  if (value == null || value === '') return null;
  if (typeof value === 'string') {
    try { return JSON.parse(value); } catch { return null; }
  }
  return value;
}

export function createEmptyStore(settings = {}) {
  return {
    schemaVersion: '1.0',
    cards: {},
    log: [],
    settings: { ...settings },
    migratedFrom: [],
  };
}

function normalizeLegacyCard(raw, now) {
  const source = isObject(raw) ? raw : {};
  const fallback = newCard(asNumber(source.lastReview, now));
  const state = typeof source.state === 'string'
    ? STATE_MAP[source.state] ?? 0
    : Number.isInteger(source.state) && source.state >= 0 && source.state <= 3
      ? source.state
      : 0;
  return {
    ...fallback,
    due: asNumber(source.due, fallback.due),
    stability: asNumber(source.stability, fallback.stability),
    difficulty: asNumber(source.difficulty, fallback.difficulty),
    elapsed_days: asNumber(source.elapsed_days, fallback.elapsed_days),
    scheduled_days: asNumber(source.scheduled_days, fallback.scheduled_days),
    reps: Math.max(0, Math.trunc(asNumber(source.reps, fallback.reps))),
    lapses: Math.max(0, Math.trunc(asNumber(source.lapses, fallback.lapses))),
    learning_steps: Math.max(0, Math.trunc(asNumber(source.learning_steps, fallback.learning_steps ?? 0))),
    state,
    last_review: asNumber(source.last_review ?? source.lastReview, fallback.last_review),
  };
}

function mergeSceneCards(store, legacy, now) {
  if (!isObject(legacy)) return 0;
  let count = 0;
  for (const [legacyId, raw] of Object.entries(legacy)) {
    if (!isObject(raw)) continue;
    const key = legacyId.startsWith('vocab:') ? legacyId : `vocab:${legacyId}`;
    if (!store.cards[key]) {
      store.cards[key] = normalizeLegacyCard(raw, now);
      count += 1;
    }
  }
  return count;
}

function mergeMbaAttempts(store, legacy, now) {
  if (!isObject(legacy) || !Array.isArray(legacy.attempts)) return 0;
  let count = 0;
  for (const [index, attempt] of legacy.attempts.entries()) {
    if (!isObject(attempt)) continue;
    const at = asNumber(attempt.at, now);
    const key = `legacy:mba:${index}`;
    if (store.log.some((entry) => entry.key === key && entry.at === at)) continue;
    store.log.push({
      key,
      rating: ratingForAnswer(Boolean(attempt.ok)),
      correct: Boolean(attempt.ok),
      at,
      subject: attempt.subject,
    });
    count += 1;
  }
  return count;
}

/**
 * 将两个旧 localStorage 数据对象合并到统一存储。函数不依赖 DOM，便于测试和阶段二复用。
 * 返回同一个 store 对象，第二次传入相同数据不会重复写卡或日志。
 */
export function migrateLegacyData({
  sceneData,
  mbaData,
  store = createEmptyStore(),
  now = Date.now(),
} = {}) {
  const target = isObject(store) ? store : createEmptyStore();
  target.schemaVersion ||= '1.0';
  target.cards ||= {};
  target.log ||= [];
  target.settings ||= {};
  target.migratedFrom ||= [];

  const scene = parseLegacy(sceneData);
  const mba = parseLegacy(mbaData);
  if (!target.migratedFrom.includes(LEGACY_SCENE_KEY)) {
    mergeSceneCards(target, scene, now);
    target.migratedFrom.push(LEGACY_SCENE_KEY);
  }
  if (!target.migratedFrom.includes(LEGACY_MBA_KEY)) {
    mergeMbaAttempts(target, mba, now);
    target.migratedFrom.push(LEGACY_MBA_KEY);
  }
  return target;
}

/** 从 localStorage 读取旧键并写回统一键；没有 localStorage 时仅返回内存结果。 */
export function migrateFromLocalStorage(storage, now = Date.now()) {
  const read = (key) => {
    try { return storage?.getItem?.(key); } catch { return null; }
  };
  let current = createEmptyStore();
  try {
    const saved = parseLegacy(read(STORAGE_KEY));
    if (isObject(saved)) current = saved;
  } catch {
    current = createEmptyStore();
  }
  const result = migrateLegacyData({
    sceneData: read(LEGACY_SCENE_KEY),
    mbaData: read(LEGACY_MBA_KEY),
    store: current,
    now,
  });
  try { storage?.setItem?.(STORAGE_KEY, JSON.stringify(result)); } catch { /* 只读环境仍返回结果 */ }
  return result;
}

export const migrateLegacyStorage = migrateFromLocalStorage;
export const migrateStorage = migrateFromLocalStorage;
export const migrateLegacy = migrateLegacyData;
