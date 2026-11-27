import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import test from 'node:test';
import { validateBank } from '../src/core/bank.mjs';

const ROOT = fileURLToPath(new URL('..', import.meta.url));
const bank = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/bank.v2.json'), 'utf8'));
const scenes = ['interview_v3.json', 'study_v3.json', 'meeting_v3.json']
  .map((name) => JSON.parse(fs.readFileSync(path.join(ROOT, 'content/scenes', name), 'utf8')));

test('S2 内容：数学、逻辑、两册词卡与中译英句包达到体验门槛', () => {
  assert.equal(validateBank(bank, scenes).length, 0);
  const math = bank.items.filter((item) => item.kind === 'mcq' && item.subject === 'math');
  const logic = bank.items.filter((item) => item.kind === 'mcq' && item.subject === 'logic');
  const kaoyan = bank.items.filter((item) => item.kind === 'vocab' && item.book === 'kaoyan');
  const mba = bank.items.filter((item) => item.kind === 'vocab' && item.book === 'mba');
  const sentences = bank.items.filter((item) => item.kind === 'sentence');
  assert.ok(math.length >= 20);
  assert.ok(logic.length >= 20);
  assert.ok(kaoyan.length > 0);
  assert.ok(mba.length > 0);
  assert.ok(sentences.length >= 20);
  assert.ok(logic.every((item) => item.options.length === 5));
  assert.ok(sentences.every((item) => item.answer && item.hint && item.grammar));
  assert.ok(bank.items.every((item) => item.source?.type === 'original' || item.source?.license));
  assert.match(fs.readFileSync(path.join(ROOT, 'src/app/app.mjs'), 'utf8'), /speechSynthesis/);
});
