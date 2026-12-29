import assert from 'node:assert/strict';
import test from 'node:test';
import { LEGACY_MBA_KEY, LEGACY_SCENE_KEY, migrateLegacyData } from '../src/core/migrate.mjs';

test('migrate：echo-scene-v3 与 MBA attempts 合并且幂等', () => {
  const now = Date.UTC(2026, 0, 1, 8);
  const sceneData = {
    candidate: { state: 'review', due: now + 86400000, stability: 2, difficulty: 4, reps: 2, lapses: 0, lastReview: now },
  };
  const mbaData = { attempts: [{ subject: '数学', ok: true, at: now }] };
  const first = migrateLegacyData({ sceneData, mbaData, now });
  assert.ok(first.cards['vocab:candidate']);
  assert.equal(first.cards['vocab:candidate'].state, 2);
  assert.equal(first.log.length, 1);
  assert.deepEqual(first.migratedFrom, [LEGACY_SCENE_KEY, LEGACY_MBA_KEY]);
  const second = migrateLegacyData({ sceneData, mbaData, store: structuredClone(first), now });
  assert.deepEqual(second, first);
});
