import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { classifySnapshot, readRuns, writeSnapshot } from './run-monitor.mjs';
const now = Date.parse('2026-09-11T05:00:00Z');
const snap = { phase: 'running', startedAt: new Date(now - 60000).toISOString(), updatedAt: new Date(now).toISOString(), lastEventAt: new Date(now - 2000).toISOString() };
test('fresh running, absent collector and long silence are distinct, never assumed failed', () => {
  assert.equal(classifySnapshot(snap, now).state, 'running');
  assert.equal(classifySnapshot({ ...snap, updatedAt: new Date(now-180000).toISOString() }, now).state, 'unobserved');
  assert.equal(classifySnapshot({ ...snap, lastEventAt: new Date(now-660000).toISOString() }, now).state, 'needs_check');
});
test('terminal completion is reviewable, not business acceptance; failure stays terminal', () => {
  assert.equal(classifySnapshot({ ...snap, phase: 'completed', finishedAt: snap.updatedAt }, now+999999).needsReview, true);
  assert.equal(classifySnapshot({ ...snap, phase: 'failed', finishedAt: snap.updatedAt }, now+999999).state, 'failed');
});
test('atomic snapshot and read-only scanner use only registered attempt directories', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'worker-monitor-test-'));
  try {
    const run = path.join(dir, '2026-12-13T050000Z-engineering'); fs.mkdirSync(run);
    writeSnapshot(path.join(run, 'status.json'), snap);
    fs.mkdirSync(path.join(dir, 'unrelated'));
    const before = fs.readFileSync(path.join(run, 'status.json'), 'utf8');
    assert.equal(readRuns(dir, now).length, 1);
    assert.equal(fs.readFileSync(path.join(run, 'status.json'), 'utf8'), before);
    assert.deepEqual(fs.readdirSync(run), ['status.json']);
  } finally { fs.rmSync(dir, { recursive: true }); }
});
