import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import test from 'node:test';

const ROOT = fileURLToPath(new URL('..', import.meta.url));
const readings = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/readings.s3.json'), 'utf8'));

test('S3 精读样张：来源、侧栏考点、理解题和 v2 卡片字段齐全', () => {
  assert.equal(readings.schemaVersion, '2.0');
  assert.equal(readings.items.length, 1);
  const reading = readings.items[0];
  assert.equal(reading.kind, 'reading');
  assert.equal(reading.source.type, 'original');
  assert.match(reading.source.license, /CC0|非商用/);
  assert.ok(reading.paragraphs.length >= 3);
  assert.ok(reading.focus.words.length >= 3);
  assert.ok(reading.focus.grammar.length >= 2);
  assert.ok(reading.focus.phrases.length >= 2);
  assert.ok(reading.questions.length >= 2);
  assert.ok(reading.questions.every((question) => question.options.length >= 3
    && Number.isInteger(question.answerIndex)
    && question.answerIndex >= 0
    && question.answerIndex < question.options.length
    && question.explanation));
  assert.ok(reading.focus.words.every((item) => item.id && item.term && item.meaningZh && item.example));
  assert.ok(reading.focus.phrases.every((item) => item.id && item.pattern && item.meaningZh && item.example));
});

test('S3 精读入口使用本地 speechSynthesis 与独立路由', () => {
  const app = fs.readFileSync(path.join(ROOT, 'src/app/app.mjs'), 'utf8');
  const render = fs.readFileSync(path.join(ROOT, 'src/app/views/render.mjs'), 'utf8');
  const build = fs.readFileSync(path.join(ROOT, 'scripts/build_s3.mjs'), 'utf8');
  assert.match(app, /case 'reading'/);
  assert.match(app, /speechSynthesis/);
  assert.match(render, /export function renderReading/);
  assert.match(render, /data-action="reading-answer"/);
  assert.match(build, /__ECHO_READINGS__/);
  assert.doesNotMatch(readings.items[0].source.license, /https?:\/\//);
});
