import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import test from 'node:test';
import { buildQueue, dueCount, answerItem, progressStats } from '../src/core/queue.mjs';
import {
  createEmptyStore,
  createMemoryStorage,
  exportStore,
  importStore,
  loadStore,
  saveStore,
} from '../src/core/storage.mjs';

const ROOT = fileURLToPath(new URL('..', import.meta.url));
const bank = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/bank.v2.json'), 'utf8'));
const NOW = Date.UTC(2026, 0, 1, 8);

test('queue：英语词与数学/逻辑题混排，回答后 due 与进度变化', () => {
  const store = createEmptyStore();
  const before = buildQueue(bank, store, NOW);
  assert.ok(before.some((entry) => entry.item.kind === 'vocab'));
  assert.ok(before.some((entry) => entry.item.id === 'math-ratio-001'));
  assert.equal(dueCount(bank, store, NOW), bank.items.length);
  answerItem(store, 'mcq:math-ratio-001', true, NOW);
  assert.equal(store.log.length, 1);
  assert.equal(dueCount(bank, store, NOW), bank.items.length - 1);
  const stats = progressStats(bank, store, NOW);
  assert.equal(stats.todayAnswered, 1);
  assert.equal(stats.learnedCards, 1);
  assert.equal(stats.correctCount, 1);
});

test('storage：导出导入往返一致，坏文件不覆盖已有数据', () => {
  const storage = createMemoryStorage();
  const store = createEmptyStore({ theme: 'light' });
  store.cards['vocab:test'] = {
    due: NOW, stability: 0, difficulty: 0, elapsed_days: 0, scheduled_days: 0,
    reps: 0, lapses: 0, state: 0, last_review: NOW, learning_steps: 0,
  };
  saveStore(storage, store);
  const exported = exportStore(store, NOW);
  assert.match(exported, /"schemaVersion": "1\.0"/);
  assert.match(exported, /"exportedAt"/);
  const imported = importStore(storage, exported);
  assert.deepEqual(imported, store);
  const before = loadStore(storage);
  assert.throws(() => importStore(storage, '{"schemaVersion":"bad"}'));
  assert.deepEqual(loadStore(storage), before);
});
