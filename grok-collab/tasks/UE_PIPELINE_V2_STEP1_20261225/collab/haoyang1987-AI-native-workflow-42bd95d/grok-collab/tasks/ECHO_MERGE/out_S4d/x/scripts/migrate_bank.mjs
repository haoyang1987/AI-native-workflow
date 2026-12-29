#!/usr/bin/env node

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { assertValidBank } from '../src/core/bank.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DEFAULT_INPUT = path.join(ROOT, 'inputs/mba/question-bank.sample.json');
const DEFAULT_ECHO = path.join(ROOT, 'inputs/echo/build_v3.py');
const DEFAULT_OUTPUT = path.join(ROOT, 'content/bank.v2.json');
const SCENE_FILE = path.join(ROOT, 'content/scenes/interview_v3.json');

function capture(text, key) {
  const match = text.match(new RegExp(`${key}\\s*=\\s*"((?:\\\\.|[^"\\\\])*)"`));
  if (!match) throw new Error(`词卡字段缺失：${key}`);
  return match[1].replaceAll('\\"', '"');
}

/** 从 Echo build_v3.py 的 words 列表中提取五个词卡字段。 */
export function parsePythonWords(text) {
  const startMatch = text.match(/words\s*=\s*\[/);
  const start = startMatch?.index ?? -1;
  if (start < 0) throw new Error('未在 build_v3.py 找到 words 列表');
  const endMatch = text.slice(start).match(/\]\s*(?:html\s*=|$)/);
  if (!endMatch) throw new Error('build_v3.py 的 words 列表未闭合');
  const end = start + endMatch.index;
  const block = text.slice(start, end);
  const rows = [];
  for (const match of block.matchAll(/dict\(([\s\S]*?)\)/g)) {
    const row = match[1];
    const optionsMatch = row.match(/opts=\[([^\]]*)\]/);
    if (!optionsMatch) throw new Error('词卡缺少 opts');
    const options = [...optionsMatch[1].matchAll(/"((?:\\.|[^"\\])*)"/g)]
      .map((value) => value[1].replaceAll('\\"', '"'));
    rows.push({
      word: capture(row, 'w'),
      phonetic: capture(row, 'ph'),
      pos: capture(row, 'pos'),
      meaningZh: capture(row, 'cn'),
      x: Number(row.match(/\bx=([0-9.]+)/)?.[1]),
      y: Number(row.match(/\by=([0-9.]+)/)?.[1]),
      zx: Number(row.match(/\bzx=([0-9.]+)/)?.[1]),
      zy: Number(row.match(/\bzy=([0-9.]+)/)?.[1]),
      example: capture(row, 'ex'),
      options,
      why: capture(row, 'why'),
    });
  }
  if (rows.length !== 5) throw new Error(`场景词数量异常：${rows.length}，预期 5`);
  for (const row of rows) {
    if (row.options.length !== 3 || Object.values(row).some((value) => typeof value === 'number' && Number.isNaN(value))) {
      throw new Error(`词卡字段异常：${row.word}`);
    }
  }
  return rows;
}

const SUBJECT_MAP = Object.freeze({ 英语: 'english', 数学: 'math', 逻辑: 'logic' });

export function migrateQuestions(input) {
  if (!Array.isArray(input?.questions)) throw new Error('MBA sample 缺少 questions 数组');
  return input.questions.map((question) => ({
    id: question.id,
    kind: 'mcq',
    subject: SUBJECT_MAP[question.subject] || question.subject,
    domain: question.domain,
    prompt: question.prompt,
    options: question.options,
    answerIndex: question.answerIndex ?? question.answer,
    explanation: question.explanation,
    difficulty: question.difficulty,
    holdout: question.holdout,
    tags: question.tags,
    source: { ...question.source },
  }));
}

export function migrateWords(rows) {
  return rows.map((word, index) => ({
    id: `vocab-interview-v3-${String(index + 1).padStart(2, '0')}`,
    kind: 'vocab',
    subject: 'english',
    domain: 'scene-vocabulary',
    options: word.options,
    answerIndex: 0,
    explanation: word.why,
    difficulty: 3,
    holdout: false,
    tags: ['scene', 'vocabulary'],
    source: {
      type: 'original',
      title: 'Echo 求职面试场景原创词卡',
      license: '原创',
      locator: 'inputs/echo/build_v3.py',
    },
    book: 'kaoyan',
    word: word.word,
    phonetic: word.phonetic,
    pos: word.pos,
    meaningZh: word.meaningZh,
    example: word.example,
    sceneId: 'interview_v3',
    hotspot: { x: word.x, y: word.y, zx: word.zx, zy: word.zy },
    why: word.why,
  }));
}

export function migrateBank({
  inputFile = DEFAULT_INPUT,
  echoFile = DEFAULT_ECHO,
  outputFile = DEFAULT_OUTPUT,
  sceneFile = SCENE_FILE,
} = {}) {
  const sample = JSON.parse(fs.readFileSync(inputFile, 'utf8'));
  const rows = parsePythonWords(fs.readFileSync(echoFile, 'utf8'));
  const sourceLicense = sample.questions?.[0]?.source?.license || 'CC0-1.0';
  const bank = {
    schemaVersion: '2.0',
    bankId: 'echo-merge-s1',
    version: '0.1.0',
    license: {
      name: sourceLicense,
      // sample 没有题库级 sourceUrl，按任务约定使用本地原创占位符。
      sourceUrl: 'urn:local:original',
      rightsVerified: true,
    },
    items: [...migrateQuestions(sample), ...migrateWords(rows)],
  };
  const scenes = sceneFile && fs.existsSync(sceneFile)
    ? [JSON.parse(fs.readFileSync(sceneFile, 'utf8'))]
    : [];
  assertValidBank(bank, scenes);
  fs.mkdirSync(path.dirname(outputFile), { recursive: true });
  fs.writeFileSync(outputFile, `${JSON.stringify(bank, null, 2)}\n`, 'utf8');
  return bank;
}

function main() {
  const outputFile = process.argv[2] || DEFAULT_OUTPUT;
  const bank = migrateBank({ outputFile });
  console.log(`迁移完成：${bank.items.length} 项 -> ${outputFile}`);
  console.log('题库级 sourceUrl 缺失，按约定写入 urn:local:original；请在 STATUS 记录。');
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) main();
