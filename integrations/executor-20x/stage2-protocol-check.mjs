// Actual CLI protocol check: create/read one ephemeral empty thread, never start a model turn.
import { spawn } from 'node:child_process';
import { createInterface } from 'node:readline';
import fs from 'node:fs';
import { WORKER_ROOT, BINARY, childEnvironment, checkWorker, accountSummary } from './worker.mjs';
const root = '/private/tmp/taskboard-worker-stage2-JTqYQo';
checkWorker();
const scratch = fs.mkdtempSync(root + '/protocol-');
const child = spawn(BINARY, ['--strict-config', 'app-server', '--listen', 'stdio://'], {
  cwd: scratch, env: childEnvironment(), stdio: ['pipe', 'pipe', 'pipe'],
});
child.stderr.resume();
let next = 0; const pending = new Map();
const lines = createInterface({ input: child.stdout });
const send = message => child.stdin.write(JSON.stringify(message) + '\n');
lines.on('line', text => {
  let m; try { m = JSON.parse(text); } catch { return; }
  const p = pending.get(m.id); if (!p || m.method) return;
  clearTimeout(p.timer); pending.delete(m.id);
  m.error ? p.reject(new Error('PROTOCOL_REJECTED_' + String(m.error.code ?? 'UNKNOWN'))) : p.resolve(m.result);
});
function request(method, params) {
  if (!['initialize', 'account/read', 'thread/start', 'thread/read'].includes(method)) throw new Error('METHOD_FORBIDDEN');
  const id = ++next;
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => { pending.delete(id); reject(new Error('RPC_TIMEOUT')); }, 25000);
    pending.set(id, { resolve, reject, timer }); send({ id, method, params });
  });
}
try {
  await request('initialize', { clientInfo: { name: 'stage2_contract_check', version: '0.1' }, capabilities: { experimentalApi: true } });
  send({ method: 'initialized', params: {} });
  const account = accountSummary(await request('account/read', { refreshToken: false }));
  if (account.type !== 'chatgpt' || account.identityHash !== 'a38b8d991de8ba39bd4b3c9c640165311c3adacb5779b362ecd325b78e6ac756') throw new Error('ACCOUNT_MISMATCH');
  const r = await request('thread/start', { cwd: scratch, model: 'gpt-6-astra', modelProvider: 'openai',
    ephemeral: true, allowProviderModelFallback: false, sandbox: 'read-only', approvalPolicy: 'on-request',
    dynamicTools: [{ type: 'function', name: 'stage2_check_only', description: 'Synthetic contract check; do not call.',
      inputSchema: { type: 'object', properties: {}, additionalProperties: false } }] });
  const read = await request('thread/read', { threadId: r.thread.id, includeTurns: false });
  const report = { at: new Date().toISOString(), passed: read.thread.id === r.thread.id && read.thread.cwd === scratch,
    threadId: r.thread.id, accountMatched: true, experimentalDynamicToolRegistration: true,
    modelTurnsStarted: 0, productionConnected: false, usage: 'not_applicable_no_model_turn' };
  fs.writeFileSync(root + '/protocol-result.json', JSON.stringify(report, null, 2) + '\n', { flag: 'wx', mode: 0o600 });
  console.log(JSON.stringify(report));
} catch (e) { console.error(/^[A-Z][A-Z0-9_-]+$/.test(e.message) ? e.message : 'PROTOCOL_CHECK_FAILED'); process.exitCode = 1; }
finally { lines.close(); child.stdin.end(); child.kill('SIGTERM'); }
