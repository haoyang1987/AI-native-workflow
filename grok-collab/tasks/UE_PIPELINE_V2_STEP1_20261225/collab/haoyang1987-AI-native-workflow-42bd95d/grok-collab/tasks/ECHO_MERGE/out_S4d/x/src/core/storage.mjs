import { isDue, newCard } from './scheduler.mjs';

export const STORAGE_KEY = 'echo.merge.v1';
export const STORE_SCHEMA_VERSION = '1.0';

function isObject(value) {
  return Boolean(value) && typeof value === 'object' && !Array.isArray(value);
}

export function createEmptyStore(settings = {}) {
  return {
    schemaVersion: STORE_SCHEMA_VERSION,
    cards: {},
    log: [],
    settings: { ...settings },
    migratedFrom: [],
  };
}

function clone(value) {
  return JSON.parse(JSON.stringify(value));
}

export function validateStore(value) {
  const errors = [];
  if (!isObject(value)) return ['存储数据必须是对象'];
  if (value.schemaVersion !== STORE_SCHEMA_VERSION) errors.push('schemaVersion 必须是 1.0');
  if (!isObject(value.cards)) errors.push('cards 必须是对象');
  if (!Array.isArray(value.log)) errors.push('log 必须是数组');
  if (!isObject(value.settings)) errors.push('settings 必须是对象');
  if (!Array.isArray(value.migratedFrom)) errors.push('migratedFrom 必须是数组');
  if (Array.isArray(value.log)) {
    value.log.forEach((entry, index) => {
      if (!isObject(entry)) errors.push(`log[${index}] 必须是对象`);
      else {
        if (typeof entry.key !== 'string' || !entry.key) errors.push(`log[${index}].key 无效`);
        if (!Number.isFinite(entry.rating)) errors.push(`log[${index}].rating 无效`);
        if (typeof entry.correct !== 'boolean') errors.push(`log[${index}].correct 无效`);
        if (!Number.isFinite(entry.at)) errors.push(`log[${index}].at 无效`);
      }
    });
  }
  return errors;
}

export function assertValidStore(value) {
  const errors = validateStore(value);
  if (errors.length) {
    const error = new Error(`存储校验失败\n${errors.join('\n')}`);
    error.errors = errors;
    throw error;
  }
  return value;
}

export function createMemoryStorage(initial = {}) {
  const values = new Map(Object.entries(initial));
  return {
    getItem(key) { return values.has(key) ? values.get(key) : null; },
    setItem(key, value) { values.set(String(key), String(value)); },
    removeItem(key) { values.delete(String(key)); },
    clear() { values.clear(); },
    _values: values,
  };
}

export function resolveStorage(storage) {
  if (storage && typeof storage.getItem === 'function' && typeof storage.setItem === 'function') {
    return storage;
  }
  if (typeof globalThis !== 'undefined' && globalThis.localStorage) return globalThis.localStorage;
  return createMemoryStorage();
}

export function loadStore(storage, key = STORAGE_KEY) {
  const target = resolveStorage(storage);
  let parsed;
  try {
    const raw = target.getItem(key);
    parsed = raw ? JSON.parse(raw) : null;
  } catch {
    parsed = null;
  }
  if (!parsed) return createEmptyStore();
  try {
    return assertValidStore(parsed);
  } catch {
    return createEmptyStore();
  }
}

export function saveStore(storage, store, key = STORAGE_KEY) {
  const target = resolveStorage(storage);
  const valid = assertValidStore(store);
  target.setItem(key, JSON.stringify(valid));
  return valid;
}

export function clearStore(storage, key = STORAGE_KEY) {
  resolveStorage(storage).removeItem(key);
}

export function exportStore(store, now = Date.now()) {
  const valid = assertValidStore(store);
  return JSON.stringify({
    ...clone(valid),
    exportedAt: new Date(now).toISOString(),
  }, null, 2);
}

export function parseImport(text) {
  if (typeof text !== 'string' || !text.trim()) throw new Error('导入文件为空');
  let parsed;
  try { parsed = JSON.parse(text); } catch { throw new Error('导入文件不是有效 JSON'); }
  // 导出文件的 exportedAt 是封装元数据，存储本体不保存它。
  const { exportedAt: _ignored, ...store } = parsed;
  return assertValidStore(store);
}

/** 先完整校验，再替换目标键；失败时不会碰已有数据。 */
export function importStore(storage, text, key = STORAGE_KEY) {
  const parsed = parseImport(text);
  return saveStore(storage, parsed, key);
}

export function createStorageAdapter(storage, key = STORAGE_KEY) {
  return {
    key,
    load: () => loadStore(storage, key),
    save: (store) => saveStore(storage, store, key),
    clear: () => clearStore(storage, key),
    export: (store, now) => exportStore(store ?? loadStore(storage, key), now),
    import: (text) => importStore(storage, text, key),
  };
}

// 便于调用方按常见命名使用。
export const readStore = loadStore;
export const writeStore = saveStore;
export const exportData = exportStore;
export const importData = importStore;
export const serializeStore = exportStore;
export const deserializeStore = parseImport;

// 避免旧调用方为了创建卡片再引入 scheduler。
export { newCard, isDue };
