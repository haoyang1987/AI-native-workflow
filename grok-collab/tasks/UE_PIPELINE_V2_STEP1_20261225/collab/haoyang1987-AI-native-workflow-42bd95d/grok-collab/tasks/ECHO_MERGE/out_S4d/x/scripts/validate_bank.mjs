#!/usr/bin/env node

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { validateBank } from '../src/core/bank.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

export function readScenesForBank(file) {
  const sceneDir = path.join(path.dirname(file), 'scenes');
  if (!fs.existsSync(sceneDir)) return [];
  return fs.readdirSync(sceneDir)
    .filter((name) => name.endsWith('.json'))
    .map((name) => JSON.parse(fs.readFileSync(path.join(sceneDir, name), 'utf8')));
}

export function validateFile(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  return validateBank(value, readScenesForBank(file));
}

function main() {
  const file = process.argv[2] || path.join(ROOT, 'content/bank.v2.json');
  try {
    const errors = validateFile(file);
    if (errors.length) {
      console.error(`校验失败：${file}`);
      for (const error of errors) console.error(`- ${error}`);
      process.exitCode = 1;
      return;
    }
    console.log(`校验通过：${file}`);
  } catch (error) {
    console.error(`读取失败：${error.message}`);
    process.exitCode = 1;
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) main();
