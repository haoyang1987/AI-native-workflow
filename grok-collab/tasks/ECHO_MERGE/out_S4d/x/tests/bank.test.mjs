import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import test from 'node:test';
import { validateBank } from '../src/core/bank.mjs';
import { migrateBank } from '../scripts/migrate_bank.mjs';

const ROOT = fileURLToPath(new URL('..', import.meta.url));
const sample = JSON.parse(fs.readFileSync(path.join(ROOT, 'inputs/mba/question-bank.sample.json'), 'utf8'));
const scene = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/scenes/interview_v3.json'), 'utf8'));

test('bank：sample 原样校验失败', () => {
  const errors = validateBank(sample);
  assert.ok(errors.length > 0);
  assert.ok(errors.some((error) => error.includes('schemaVersion')));
  assert.ok(errors.some((error) => error.includes('items')));
});

test('bank：迁移后的 v2 题库和场景交叉引用通过', () => {
  const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'echo-merge-bank-'));
  const output = path.join(temp, 'bank.v2.json');
  const bank = migrateBank({ outputFile: output });
  assert.equal(validateBank(bank, [scene]).length, 0);
  fs.rmSync(temp, { recursive: true, force: true });
});

function validBank() {
  return {
    schemaVersion: '2.0', bankId: 'test', version: '0.1',
    license: { name: '原创', sourceUrl: 'urn:local:original', rightsVerified: true },
    items: [{
      id: 'm-1', kind: 'mcq', subject: 'math', prompt: '1+1=?', options: ['1', '2'],
      answerIndex: 1, explanation: '基础计算', source: { type: 'original', title: '测试', license: '原创' },
    }],
  };
}

test('bank：逐项拒收规则均能被抓到', () => {
  const cases = [
    ['source.type', (bank) => { bank.items[0].source.type = 'unknown'; }],
    ['rightsVerified', (bank) => { bank.license.rightsVerified = false; }],
    ['answerIndex', (bank) => { bank.items[0].answerIndex = 2; }],
    ['重复 ID', (bank) => { bank.items.push({ ...bank.items[0] }); }],
    ['vocab 选项', (bank) => { bank.items[0] = { ...bank.items[0], id: 'v-1', kind: 'vocab', subject: 'english', options: ['a', 'b'], book: 'kaoyan', word: 'a', phonetic: '/a/', pos: 'n.', meaningZh: '甲', example: 'a', sceneId: 'x', hotspot: { x: 0, y: 0, zx: 1, zy: 1 } }; }],
  ];
  for (const [needle, mutate] of cases) {
    const bank = validBank();
    mutate(bank);
    const errors = validateBank(bank);
    assert.ok(errors.length > 0, needle);
  }
  const missingScene = validBank();
  assert.ok(validateBank(missingScene, [{ sceneId: 's', title: '场景', book: 'kaoyan', image: './x.jpg', itemIds: ['missing'] }]).some((error) => error.includes('不存在')));
});
