// User-authorized Terra implementation attempt. Not a production dispatcher.
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import readline from 'node:readline';
import { WORKER_ROOT, DESKTOP_ROOT, BINARY, childEnvironment, assertDifferentAccounts, probe } from './worker.mjs';
import { sanitizeDiagnostic, failureDiagnostic } from './diagnostics.mjs';
import { RUNS, writeSnapshot, readRuns } from './run-monitor.mjs';
const root = '/private/tmp/taskboard-worker-stage2-JTqYQo';
const desktopIdentity = '299948fdcad876adc5e6205c6b52e68da7a276b7b916d83a9e4f5f219732e79c';
const workerIdentity = 'a38b8d991de8ba39bd4b3c9c640165311c3adacb5779b362ecd325b78e6ac756';
async function main() {
  if (process.argv.length !== 3 || process.argv[2] !== '--authorized-terra-continuation') throw new Error('EXPLICIT_TERRA_AUTHORIZATION_REQUIRED');
  if (readRuns().some(r => !['completed','failed'].includes(r.state))) throw new Error('PRIOR_ATTEMPT_REQUIRES_RECONCILIATION');
  const startedAt = new Date().toISOString();
  const attemptId = startedAt.replace(/[:.]/g, '-') + '-terra';
  const directory = path.join(RUNS, attemptId); fs.mkdirSync(directory, { recursive: true, mode: 0o700 });
  const statusFile = path.join(directory, 'status.json');
  const snapshot = { schemaVersion: 1, attemptId, startedAt, updatedAt: startedAt, lastEventAt: startedAt,
    phase: 'preflight', requestedModel: 'gpt-5.6-terra', requestedReasoning: 'medium', observedModel: 'unknown',
    requirementRevision: 2, threadId: null, itemCounts: {}, failureDiagnostics: [], usage: 'unknown',
    accountsUnchanged: 'pending', productionConnected: false, autoRetry: false, autoFallback: false };
  const save = () => { snapshot.updatedAt = new Date().toISOString(); writeSnapshot(statusFile, snapshot); };
  save();
  let child, timer, ticker;
  try {
    const desktop = (await probe(DESKTOP_ROOT)).account;
    const worker = await probe(WORKER_ROOT, true);
    assertDifferentAccounts(desktop, worker.account);
    if (desktop.identityHash !== desktopIdentity || worker.account.identityHash !== workerIdentity) throw new Error('ACCOUNT_IDENTITY_CHANGED_STOP');
    if (!worker.models.some(m => m.model === snapshot.requestedModel)) throw new Error('TERRA_UNAVAILABLE_NO_FALLBACK');
    const limits = worker.rateLimitsByLimitId !== undefined ? worker.rateLimitsByLimitId?.codex : worker.rateLimits;
    const windows = [limits?.primary, limits?.secondary].filter(w => w != null);
    if (!windows.length || windows.some(w => !Number.isFinite(w.usedPercent) || w.usedPercent < 0)) throw new Error('WORKER_QUOTA_UNKNOWN');
    if (limits?.rateLimitReachedType || windows.some(w => w.usedPercent >= 100)) throw new Error('WORKER_QUOTA_EXHAUSTED');
    snapshot.quotaAtStart = limits;
    const prompt = fs.readFileSync(root + '/stage2-terra-continuation.md', 'utf8');
    child = spawn(BINARY, ['--strict-config','--ask-for-approval','never','-c','model_reasoning_effort="medium"',
      'exec','--ephemeral','--json','--model',snapshot.requestedModel,'--sandbox','workspace-write','--color','never',
      '--cd',root+'/candidate','--add-dir',root+'/upstream','--add-dir',root+'/runtime-dev','-'],
      { cwd:root+'/candidate', env:childEnvironment(), stdio:['pipe','pipe','pipe'] });
    snapshot.phase = 'running'; save(); child.stdin.end(prompt);
    let completed = false;
    const stdout = readline.createInterface({ input:child.stdout });
    const stderr = readline.createInterface({ input:child.stderr });
    snapshot.stderrDiagnostics = [];
    stderr.on('line', line => { if (/error|warn|failed/i.test(line) && snapshot.stderrDiagnostics.length < 8) { snapshot.stderrDiagnostics.push(sanitizeDiagnostic(line)); save(); } });
    stdout.on('line', line => {
      let event; try { event = JSON.parse(line); } catch { return; }
      snapshot.lastEventAt = new Date().toISOString();
      if (event.type === 'thread.started') snapshot.threadId = event.thread_id;
      if (event.type === 'turn.completed') { completed = true; snapshot.usage = event.usage ?? 'unknown'; }
      if (['error','turn.failed'].includes(event.type) && snapshot.failureDiagnostics.length < 8) snapshot.failureDiagnostics.push(failureDiagnostic(event));
      if (event.type === 'item.completed' && event.item) {
        const type = event.item.type;
        snapshot.itemCounts[type] = (snapshot.itemCounts[type] ?? 0) + 1;
        if (type === 'agent_message') snapshot.latestMessage = sanitizeDiagnostic(event.item.text);
      }
      save();
    });
    ticker = setInterval(() => { save(); console.log(JSON.stringify({ attemptId, phase:snapshot.phase, itemCounts:snapshot.itemCounts })); },30000);
    timer = setTimeout(() => { snapshot.timedOut = true; child.kill('SIGTERM'); save(); },1800000);
    snapshot.exitCode = await new Promise(resolve => { child.once('error',() => resolve(-1)); child.once('close',resolve); });
    stdout.close(); stderr.close(); clearTimeout(timer); clearInterval(ticker);
    snapshot.phase = 'verifying'; save();
    try {
      const afterDesktop = (await probe(DESKTOP_ROOT)).account;
      const afterWorker = (await probe(WORKER_ROOT)).account;
      snapshot.accountsUnchanged = afterDesktop.identityHash === desktopIdentity && afterWorker.identityHash === workerIdentity;
    } catch { snapshot.accountsUnchanged = 'unknown'; }
    snapshot.phase = snapshot.exitCode === 0 && completed && !snapshot.timedOut && !snapshot.failureDiagnostics.length && snapshot.accountsUnchanged === true ? 'completed' : 'failed';
  } catch (e) {
    snapshot.phase = 'failed';
    snapshot.failureDiagnostics.push({ type:'controller_error',message:/^[A-Z][A-Z0-9_]+$/.test(e.message) ? e.message : 'MONITORED_EXECUTION_FAILED' });
    if (child && child.exitCode === null) { child.kill('SIGTERM'); snapshot.phase = 'unobserved'; }
  } finally {
    clearInterval(ticker); clearTimeout(timer); snapshot.finishedAt = new Date().toISOString(); save();
    writeSnapshot(path.join(directory,'result.json'),snapshot);
  }
  console.log(JSON.stringify({ attemptId,phase:snapshot.phase,resultPath:path.join(directory,'result.json'),failureDiagnostics:snapshot.failureDiagnostics,usage:snapshot.usage }));
  if (snapshot.phase !== 'completed') process.exitCode = 1;
}
main().catch(e => { console.error(/^[A-Z][A-Z0-9_]+$/.test(e.message) ? e.message : 'MONITOR_SETUP_FAILED'); process.exitCode = 1; });
