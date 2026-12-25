#!/usr/bin/env node
// Unified offline test entry: Node tests, Python unit tests, Markdown link check.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');

function run(command, args) {
  const result = spawnSync(command, args, { cwd: ROOT, stdio: 'inherit' });
  if (result.error) {
    console.error(result.error.message);
    process.exit(1);
  }
  if (result.status !== 0) process.exit(result.status ?? 1);
}

run(process.execPath, ['--test']);
run(process.platform === 'win32' ? 'python' : 'python3', ['-B', '-X', 'utf8', 'tools/scripts/run-python-tests.py']);
run(process.execPath, ['tools/scripts/check-links.mjs']);
