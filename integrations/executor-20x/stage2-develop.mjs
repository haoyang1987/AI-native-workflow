// One bounded implementation task on the already verified second account.
// Not a production dispatcher; no board connection or auth-file access.
import fs from 'node:fs';
import { spawn } from 'node:child_process';
import readline from 'node:readline';
import { sanitizeDiagnostic, failureDiagnostic } from './diagnostics.mjs';
import { WORKER_ROOT, DESKTOP_ROOT, BINARY, childEnvironment, assertDifferentAccounts, probe } from './worker.mjs';

const root = '/private/tmp/taskboard-worker-stage2-JTqYQo';
const desktopIdentity = '299948fdcad876adc5e6205c6b52e68da7a276b7b916d83a9e4f5f219732e79c';
const workerIdentity = 'a38b8d991de8ba39bd4b3c9c640165311c3adacb5779b362ecd325b78e6ac756';
async function main() {
  const readOnlyRetry = process.argv[2] === '--sanitized-readonly-retry';
  const sanitizedFixes = process.argv[2] === '--sanitized-review-retry';
  const diagnosticRetry = process.argv[2] === '--review-fixes-diagnostic-retry';
  const reviewFixes = process.argv[2] === '--review-fixes' || diagnosticRetry || sanitizedFixes;
  if (!['--authorized-stage2', '--review-fixes', '--review-fixes-diagnostic-retry', '--sanitized-readonly-retry', '--sanitized-review-retry'].includes(process.argv[2]) || process.argv.length !== 3) throw new Error('STAGE2_AUTHORIZATION_REQUIRED');
  const resultPath = root + (readOnlyRetry ? '/worker-readonly-sanitized-result.json' : sanitizedFixes ? '/worker-review-sanitized-result.json' : diagnosticRetry ? '/worker-review-retry-result.json' : reviewFixes ? '/worker-review-result.json' : '/worker-result.json');
  if (fs.existsSync(resultPath)) throw new Error('RESULT_EXISTS_NO_REPEAT');
  const desktop = (await probe(DESKTOP_ROOT)).account;
  const worker = await probe(WORKER_ROOT, true);
  assertDifferentAccounts(desktop, worker.account);
  if (desktop.identityHash !== desktopIdentity || worker.account.identityHash !== workerIdentity) throw new Error('ACCOUNT_IDENTITY_CHANGED_STOP');
  if (!worker.models.some(m => m.model === 'gpt-6-astra')) throw new Error('ASTRA_UNAVAILABLE_NO_FALLBACK');
  const limits = worker.rateLimitsByLimitId?.codex ?? worker.rateLimits;
  const windows = [limits?.primary, limits?.secondary].filter(w => w != null);
  if (!windows.length || windows.some(w => !Number.isFinite(w.usedPercent))) throw new Error('WORKER_QUOTA_UNKNOWN');
  if (windows.some(w => w.usedPercent >= 100)) throw new Error('WORKER_QUOTA_EXHAUSTED');
  const prompt = readOnlyRetry
    ? 'This is one bounded read-only diagnostic. Read only ./package.json in the current checkout using a read-only command. Do not edit files, access network, inspect credentials, create tasks or delegate. Reply exactly: READONLY_OK followed by the package name and version found in that file. Do not continue any development task.'
    : fs.readFileSync(root + (reviewFixes ? '/stage2-review-fixes.md' : '/stage2-task.md'), 'utf8');
  const startedAt = new Date().toISOString();
  const child = spawn(BINARY, ['--strict-config', '--ask-for-approval', 'never', 'exec', '--ephemeral', '--json',
    '--model', 'gpt-6-astra', '--sandbox', readOnlyRetry ? 'read-only' : 'workspace-write', '--color', 'never',
    '--cd', root + '/candidate', ...(readOnlyRetry ? [] : ['--add-dir', root + '/upstream', '--add-dir', root + '/runtime-dev']), '-'],
    { cwd: root + '/candidate', env: childEnvironment(), stdio: ['pipe', 'pipe', 'pipe'] });
  const stderrDiagnostics = [];
  const stderrLines = readline.createInterface({ input: child.stderr });
  stderrLines.on('line', line => {
    if (/error|warn|failed|request.id|unexpected status/i.test(line) && stderrDiagnostics.length < 8) stderrDiagnostics.push(sanitizeDiagnostic(line));
  });
  child.stdin.end(prompt);
  let threadId = null, usage = null, finalText = null, timedOut = false;
  const itemCounts = {}; const errors = []; const failureDiagnostics = [];
  const lines = readline.createInterface({ input: child.stdout });
  lines.on('line', line => {
    let e; try { e = JSON.parse(line); } catch { return; }
    if (e.type === 'thread.started') { threadId = e.thread_id; console.log(JSON.stringify({ event: 'worker_started', threadId })); }
    if (e.type === 'turn.completed') usage = e.usage;
    if (['error', 'turn.failed'].includes(e.type)) {
      errors.push(e.type);
      if (failureDiagnostics.length < 8) failureDiagnostics.push(failureDiagnostic(e));
      const message = String(e.message ?? e.error?.message ?? '');
      // Fixed categories only; no raw provider diagnostics, URLs, email or tokens.
      const categories = [/quota|usage limit|rate.limit/i, /auth|unauthorized|forbidden/i,
        /model.*(?:unavailable|support|not found)/i, /context.*(?:length|window)|too many tokens/i,
        /connect|network|stream|timeout|timed out/i, /request.*(?:invalid|validation)|bad request/i,
        /server|overload|capacity/i];
      if (failureDiagnostics.length < 8) failureDiagnostics.push({ type: e.type, categories: categories.map((r, i) => r.test(message) ?
        ['quota', 'authentication', 'model', 'context_length', 'transport', 'request_validation', 'provider_server'][i] : null).filter(Boolean),
        httpStatus: message.match(/\b(400|401|403|404|408|429|500|502|503|504)\b/)?.[1] ?? null,
        errorCode: /^[a-z][a-z0-9_]{0,64}$/i.test(e.error?.code ?? '') ? e.error.code : null });
    }
    if (e.type === 'item.completed' && e.item) {
      itemCounts[e.item.type] = (itemCounts[e.item.type] ?? 0) + 1;
      if (e.item.type === 'agent_message') finalText = sanitizeDiagnostic(e.item.text);
    }
  });
  const tick = setInterval(() => console.log(JSON.stringify({ event: 'worker_progress', elapsedSeconds: Math.round((Date.now() - Date.parse(startedAt)) / 1000), itemCounts })), 60000);
  const timer = setTimeout(() => { timedOut = true; child.kill('SIGTERM'); }, readOnlyRetry ? 120000 : 1800000);
  const exitCode = await new Promise(resolve => { child.once('error', () => resolve(-1)); child.once('close', resolve); });
  clearInterval(tick); clearTimeout(timer); lines.close(); stderrLines.close();
  const report = { startedAt, finishedAt: new Date().toISOString(), exitCode, timedOut, threadId,
    requestedModel: 'gpt-6-astra', observedModel: 'unknown', accountMatched: true,
    accountsUnchanged: 'pending',
    mode: readOnlyRetry ? 'read-only-diagnostic' : 'development', quotaAtStart: limits,
    itemCounts, errors, failureDiagnostics, stderrDiagnostics, usage: usage ?? 'unknown', finalText, productionConnected: false };
  fs.writeFileSync(resultPath, JSON.stringify(report, null, 2) + '\n', { flag: 'wx', mode: 0o600 });
  try {
    const afterDesktop = (await probe(DESKTOP_ROOT)).account;
    const afterWorker = (await probe(WORKER_ROOT)).account;
    report.accountsUnchanged = afterDesktop.identityHash === desktopIdentity && afterWorker.identityHash === workerIdentity;
  } catch { report.accountsUnchanged = 'unknown'; report.errors.push('POSTCHECK_FAILED'); }
  fs.writeFileSync(resultPath, JSON.stringify(report, null, 2) + '\n', { mode: 0o600 });
  console.log(JSON.stringify({ ...report, finalText: undefined }));
  if (exitCode !== 0 || timedOut || errors.length || report.accountsUnchanged !== true) process.exitCode = 1;
}
main().catch(e => { console.error(/^[A-Z][A-Z0-9_]+$/.test(e.message) ? e.message : 'STAGE2_WORKER_FAILED_NO_RETRY'); process.exitCode = 1; });
