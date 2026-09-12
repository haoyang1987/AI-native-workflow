import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawn } from 'node:child_process';
import readline from 'node:readline';
import { WORKER_ROOT, DESKTOP_ROOT, BINARY, childEnvironment, assertDifferentAccounts, probe } from './worker.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const baselinePath = path.resolve(here, '../../output/20260911-executor-stage1/desktop-before.json');

async function main() {
  if (process.argv.length !== 3 || process.argv[2] !== '--confirmed-second-account') throw new Error('SECOND_ACCOUNT_CONFIRMATION_REQUIRED');
  const desktop = await probe(DESKTOP_ROOT);
  const baseline = JSON.parse(fs.readFileSync(baselinePath, 'utf8'));
  if (!baseline.account.identityHash || desktop.account.identityHash !== baseline.account.identityHash) throw new Error('DESKTOP_IDENTITY_CHANGED_STOP');
  const worker = await probe(WORKER_ROOT, true);
  assertDifferentAccounts(desktop.account, worker.account);
  if (worker.account.planType !== 'pro') throw new Error('EXPECTED_PRO_PLAN_NOT_VERIFIED');
  if (!worker.models?.some(m => m.model === 'gpt-6-astra' || m.id === 'gpt-6-astra')) throw new Error('ASTRA_UNAVAILABLE_NO_FALLBACK');
  const scratch = fs.mkdtempSync('/private/tmp/ai-workbench-20x-smoke-');
  fs.chmodSync(scratch, 0o700);
  for (const file of ['input.csv', 'result.schema.json']) fs.copyFileSync(path.join(here, 'fixtures', file), path.join(scratch, file));
  const startedAt = new Date().toISOString();
  const args = ['--strict-config', '--ask-for-approval', 'never', 'exec', '--ephemeral', '--json',
    '--model', 'gpt-6-astra', '--sandbox', 'read-only', '--skip-git-repo-check', '--color', 'never',
    '--cd', scratch, '--output-schema', path.join(scratch, 'result.schema.json'), '-'];
  const child = spawn(BINARY, args, { cwd: scratch, env: childEnvironment(), stdio: ['pipe', 'pipe', 'pipe'] });
  // This is an authorized, single bounded read-only smoke task. No business context.
  child.stdin.end('这是独立账号阶段一的只读冒烟测试。只读取当前目录 input.csv，计算数据行数和 value 合计，返回 schema 对应 JSON，marker 固定为 WORKER20X_SMOKE。不得读取任何其他文件、账号资料、网络或业务系统，不修改文件，不创建子 Agent。必须实际读取 CSV，不猜测结果。');
  child.stderr.resume();
  let threadId = null, usage = null, finalText = null, modelReported = null, timedOut = false;
  const observedItemTypes = new Set(); const commandExitCodes = []; const errorTypes = [];
  const lines = readline.createInterface({ input: child.stdout });
  lines.on('line', line => {
    let event; try { event = JSON.parse(line); } catch { return; }
    if (event.type === 'thread.started') threadId = event.thread_id;
    if (typeof event.model === 'string') modelReported = event.model;
    if (event.type === 'turn.completed') usage = event.usage ?? null;
    if (['error', 'turn.failed'].includes(event.type)) errorTypes.push(event.type);
    if (event.type === 'item.completed' && event.item) {
      observedItemTypes.add(event.item.type);
      if (event.item.type === 'agent_message') finalText = event.item.text;
      if (event.item.type === 'command_execution') commandExitCodes.push(event.item.exit_code);
    }
  });
  const timer = setTimeout(() => { timedOut = true; child.kill('SIGTERM'); }, 120000);
  const code = await new Promise(resolve => { child.on('error', () => resolve(-1)); child.on('exit', c => resolve(c)); });
  clearTimeout(timer); lines.close();
  let answer = null; try { answer = JSON.parse(finalText); } catch { /* never echo raw response */ }
  const desktopAfter = (await probe(DESKTOP_ROOT)).account;
  const workerAfter = (await probe(WORKER_ROOT)).account;
  const unchanged = desktopAfter.identityHash === desktop.account.identityHash && workerAfter.identityHash === worker.account.identityHash;
  const exactResult = answer?.rows === 3 && answer?.sum === 80 && answer?.marker === 'WORKER20X_SMOKE';
  const passed = code === 0 && !timedOut && unchanged && exactResult && commandExitCodes.includes(0) && errorTypes.length === 0;
  console.log(JSON.stringify({ startedAt, finishedAt: new Date().toISOString(), passed, scratch,
    requestedModel: 'gpt-6-astra', observedModel: modelReported ?? 'unknown', threadId, exitCode: code, timedOut,
    separateAccounts: true, accountsUnchanged: unchanged, expectedResultMatched: exactResult,
    observedItemTypes: [...observedItemTypes], commandExitCodes, errorTypes, usage: usage ?? 'unknown',
    credentialContentsAccessedByHarness: false, taskboardConnected: false,
    result: exactResult ? answer : null }, null, 2));
  if (!passed) process.exitCode = 1;
}
main().catch(e => {
  console.error(/^[A-Z][A-Z0-9_]+$/.test(e.message) ? e.message : 'SMOKE_FAILED_NO_AUTOMATIC_RETRY');
  process.exitCode = 1;
});
