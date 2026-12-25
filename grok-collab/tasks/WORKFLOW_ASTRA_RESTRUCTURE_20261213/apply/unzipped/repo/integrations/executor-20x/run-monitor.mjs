import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const RUNS = fileURLToPath(new URL('../../output/executor-20x/attempts/', import.meta.url));
export function writeSnapshot(file, snapshot) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, JSON.stringify(snapshot, null, 2) + '\n', { mode: 0o600 });
  fs.renameSync(temp, file);
}
export function classifySnapshot(snapshot, now = Date.now()) {
  const age = now - Date.parse(snapshot.updatedAt);
  const idle = now - Date.parse(snapshot.lastEventAt ?? snapshot.startedAt);
  const terminal = ['completed', 'failed'].includes(snapshot.phase);
  const state = terminal ? snapshot.phase : !Number.isFinite(age) || age > 150000 ? 'unobserved'
    : idle > 600000 ? 'needs_check' : snapshot.phase;
  return { attemptId: snapshot.attemptId, model: snapshot.requestedModel, state,
    startedAt: snapshot.startedAt, updatedAt: snapshot.updatedAt, lastEventAt: snapshot.lastEventAt,
    threadId: snapshot.threadId, elapsedSeconds: Math.max(0, Math.round(((terminal ? Date.parse(snapshot.finishedAt) : now) - Date.parse(snapshot.startedAt)) / 1000)),
    itemCounts: snapshot.itemCounts, errors: snapshot.failureDiagnostics ?? [],
    needsReview: state === 'completed', productionConnected: false,
    note: state === 'unobserved' ? '状态采集已中断，不能判断执行是否仍在进行；不自动重派。'
      : state === 'needs_check' ? '十分钟无新执行事件，需要核对；不等于任务失败。' : undefined };
}
export function readRuns(directory = RUNS, now = Date.now()) {
  if (!fs.existsSync(directory)) return [];
  return fs.readdirSync(directory, { withFileTypes: true }).filter(e =>
    e.isDirectory() && /^\d{4}-\d\d-\d\dT[0-9.-]+Z-[A-Za-z0-9][A-Za-z0-9_.-]{0,99}$/.test(e.name)
  ).map(e => {
    try {
      const source = path.join(directory, e.name, 'status.json');
      if (!fs.lstatSync(source).isFile()) throw new Error('UNSAFE_STATUS');
      return classifySnapshot(JSON.parse(fs.readFileSync(source, 'utf8')), now);
    }
    catch { return { attemptId: e.name, state: 'unreadable', productionConnected: false }; }
  });
}
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  if (process.argv.length !== 2) throw new Error('READ_ONLY_MONITOR_NO_ARGUMENTS');
  console.log(JSON.stringify({ checkedAt: new Date().toISOString(), runs: readRuns(), readOnly: true, modelCalls: 0 }));
}
