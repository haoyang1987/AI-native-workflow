import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { WORKER_ROOT, CONFIG } from './worker.mjs';

const patchTool = process.argv[2];
if (!patchTool || !path.isAbsolute(patchTool)) throw new Error('An explicit apply_patch executable is required');
const parent = path.dirname(WORKER_ROOT);
const configPath = path.join(WORKER_ROOT, 'config.toml');
for (const target of [parent, WORKER_ROOT]) {
  if (fs.existsSync(target)) throw new Error('Install target exists; review before resuming');
}
for (let p = path.dirname(parent); p !== path.dirname(p); p = path.dirname(p)) {
  if (fs.lstatSync(p).isSymbolicLink()) throw new Error('Symlink ancestor');
}
fs.mkdirSync(parent, { mode: 0o700 });
fs.mkdirSync(WORKER_ROOT, { mode: 0o700 });
const patch = `*** Begin Patch\n*** Add File: ${configPath}\n${CONFIG.trimEnd().split('\n').map(line => '+' + line).join('\n')}\n*** End Patch\n`;
const result = spawnSync(patchTool, [], { input: patch, encoding: 'utf8' });
if (result.status !== 0) throw new Error('Configuration installation failed; no automatic cleanup');
fs.chmodSync(configPath, 0o600);
if (fs.readFileSync(configPath, 'utf8') !== CONFIG) throw new Error('Installed config mismatch');
console.log(JSON.stringify({ installed: true, stateRoot: WORKER_ROOT, directoryMode: '700', configMode: '600', loginStarted: false }));
