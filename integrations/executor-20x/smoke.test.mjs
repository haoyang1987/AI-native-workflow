import test from 'node:test';
import assert from 'node:assert/strict';
import { smokeTarget, requireTarget } from './smoke.mjs';

const confirm = '--confirmed-second-account';
const argv = [confirm, '--model', 'test-model', '--effort', 'ultra'];

test('smoke requires explicit account, model and effort, without extra CLI switches', () => {
  assert.deepEqual(smokeTarget(argv), { model: 'test-model', effort: 'ultra' });
  assert.throws(() => smokeTarget(argv.slice(1)), /SECOND_ACCOUNT/);
  for (const invalid of [[confirm], argv.slice(0, 3), [...argv, '--extra'],
    [confirm, '--model', '--other', '--effort', 'ultra'], [...argv.slice(0, 4), '']]) {
    assert.throws(() => smokeTarget(invalid), /EXPLICIT_MODEL_AND_EFFORT/);
  }
});

test('capabilities must support the requested pair without fallback', () => {
  const target = smokeTarget(argv);
  const entry = { model: target.model, supportedReasoningEfforts: [{reasoningEffort: target.effort}] };
  requireTarget([entry], target);
  requireTarget([{id: target.model, supportedReasoningEfforts: [target.effort]}], target);
  for (const unavailable of [[], [{ ...entry, model: 'unrelated' }], [{ model: target.model }],
    [{ ...entry, supportedReasoningEfforts: ['low'] }]]) {
    assert.throws(() => requireTarget(unavailable, target), /UNAVAILABLE_NO_FALLBACK/);
  }
});
