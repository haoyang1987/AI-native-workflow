import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, writeFileSync, mkdirSync, rmSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { execFileSync } from 'node:child_process';
import { runSync, excludedPath } from './sync.mjs';

function fixture(t) {
  const dir = mkdtempSync(join(tmpdir(), 'workflow-git-sync-test-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const remote = join(dir, 'remote.git').replaceAll('\\', '/'), a = join(dir, 'a'), b = join(dir, 'b');
  const git = (cwd, ...args) => execFileSync('git', args, { cwd, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }).trim();
  git(dir, 'init', '--bare', '--initial-branch=main', remote);
  git(dir, 'clone', remote, a);
  function identity(cwd) {
    git(cwd, 'config', 'user.name', 'Sync Test');
    git(cwd, 'config', 'user.email', 'test@example.invalid');
  }
  identity(a);
  function commit(cwd, name, body = 'test only') {
    mkdirSync(dirname(join(cwd, name)), { recursive: true });
    writeFileSync(join(cwd, name), body);
    git(cwd, 'add', '--', name);
    git(cwd, 'commit', '-m', 'fixture update', '--', name);
    return git(cwd, 'rev-parse', 'HEAD');
  }
  commit(a, 'README.md');
  git(a, 'push', 'origin', 'main');
  git(dir, 'clone', remote, b);
  identity(b);
  const sync = (cwd, command, reviewedHead) => runSync({ cwd, command, reviewedHead,
    allowedRemotes: [remote], checkPrivate() {} });
  return { a, b, remote, git, commit, sync };
}

test('two independent checkouts can push reviewed work and fast-forward pull it', t => {
  const f = fixture(t);
  const head = f.commit(f.a, 'handoff.md', 'next step');
  const before = f.sync(f.a, 'status');
  assert.equal(before.ahead, 1);
  assert.deepEqual(before.changedPaths, ['handoff.md']);
  assert.equal(f.sync(f.a, 'push', head).action, 'pushed');
  assert.equal(f.sync(f.b, 'pull').action, 'pulled');
  assert.equal(f.git(f.b, 'rev-parse', 'HEAD'), head);
  assert.equal(readFileSync(join(f.b, 'handoff.md'), 'utf8'), 'next step');
});

test('pull preserves staged and untracked work and does not stash', t => {
  const f = fixture(t);
  writeFileSync(join(f.b, 'draft.md'), 'keep me');
  f.git(f.b, 'add', 'draft.md');
  writeFileSync(join(f.b, 'untracked.md'), 'also keep');
  const status = f.git(f.b, 'status', '--porcelain');
  assert.throws(() => f.sync(f.b, 'pull'), /未提交/);
  assert.equal(f.git(f.b, 'status', '--porcelain'), status);
  assert.equal(f.git(f.b, 'stash', 'list'), '');
});

test('different commits on both machines stop pull and push without merging', t => {
  const f = fixture(t);
  const aHead = f.commit(f.a, 'a.md');
  f.sync(f.a, 'push', aHead);
  const bHead = f.commit(f.b, 'b.md');
  assert.throws(() => f.sync(f.b, 'pull'), /不同提交/);
  assert.throws(() => f.sync(f.b, 'push', bHead), /不同提交/);
  assert.equal(f.git(f.b, 'rev-parse', 'HEAD'), bHead);
  assert.equal(f.git(f.remote, 'rev-parse', 'main'), aHead);
});

test('reviewed head is mandatory and uncommitted files do not get pushed', t => {
  const f = fixture(t);
  const head = f.commit(f.a, 'approved.md');
  writeFileSync(join(f.a, 'not-approved.md'), 'do not send');
  assert.throws(() => f.sync(f.a, 'push'), /已审阅/);
  assert.throws(() => f.sync(f.a, 'push', '0'.repeat(40)), /已审阅/);
  f.sync(f.a, 'push', head);
  assert.equal(f.git(f.remote, 'ls-tree', '-r', '--name-only', 'main').includes('not-approved'), false);
  assert.equal(readFileSync(join(f.a, 'not-approved.md'), 'utf8'), 'do not send');
});

test('sensitive paths in intermediate history block push even if later removed', t => {
  const f = fixture(t);
  const original = f.git(f.remote, 'rev-parse', 'main');
  f.commit(f.a, '.codex/auth.json', '{}');
  f.git(f.a, 'rm', '.codex/auth.json');
  f.git(f.a, 'commit', '-m', 'remove fixture');
  assert.throws(() => f.sync(f.a, 'push', f.git(f.a, 'rev-parse', 'HEAD')), /排除路径/);
  assert.equal(f.git(f.remote, 'rev-parse', 'main'), original);
});

test('status is offline and leaves stale tracking refs, FETCH_HEAD and index unchanged', t => {
  const f = fixture(t);
  const oldHead = f.git(f.b, 'rev-parse', 'refs/remotes/origin/main');
  f.sync(f.a, 'push', f.commit(f.a, 'remote-change.md'));
  const fetchHead = join(f.b, '.git', 'FETCH_HEAD');
  writeFileSync(fetchHead, 'unmodified\n');
  const index = join(f.b, '.git', 'index');
  const previous = readFileSync(index);
  const result = runSync({ cwd: f.b, command: 'status', allowedRemotes: [f.remote],
    checkPrivate() { assert.fail('unexpected repository service call'); } });
  assert.equal(result.remoteFresh, false);
  assert.equal(result.remoteHead, oldHead);
  assert.equal(result.behind, 0);
  assert.equal(f.git(f.b, 'rev-parse', 'refs/remotes/origin/main'), oldHead);
  assert.equal(readFileSync(fetchHead, 'utf8'), 'unmodified\n');
  assert.deepEqual(readFileSync(index), previous);
});

test('unexpected push target and detached HEAD stop, missing local tracking is unknown', t => {
  const f = fixture(t);
  f.git(f.a, 'remote', 'set-url', '--push', 'origin', join(f.remote, 'wrong'));
  assert.throws(() => f.sync(f.a, 'status'), /不匹配/);
  f.git(f.a, 'remote', 'set-url', '--push', 'origin', f.remote);
  f.git(f.a, 'checkout', '--detach');
  assert.throws(() => f.sync(f.a, 'status'), /detached/);
  f.git(f.a, 'checkout', '-b', 'codex/unregistered');
  const offline = f.sync(f.a, 'status');
  for (const field of ['remoteHead', 'ahead', 'behind', 'changedPaths']) {
    assert.equal(offline[field], null);
  }
  assert.throws(() => f.sync(f.a, 'pull'), /尚无同名分支/);
});

test('public-repository rejection happens before transferring commits', t => {
  const f = fixture(t);
  const original = f.git(f.remote, 'rev-parse', 'main');
  const head = f.commit(f.a, 'a.md');
  assert.throws(() => runSync({ cwd: f.a, command: 'push', reviewedHead: head,
    allowedRemotes: [f.remote], checkPrivate() { throw new Error('private required'); } }), /private required/);
  assert.equal(f.git(f.remote, 'rev-parse', 'main'), original);
});

test('path exclusions cover local runtime data but allow example and memory summaries', () => {
  for (const path of ['.env', 'nested/.env.local', '.codex/memories/file.md', 'data/taskboard.sqlite-wal',
    'runs/issue-memory/k1/issue/state.json', 'credentials.json', 'keys/id_ed25519', 'logs/x.log']) {
    assert.equal(excludedPath(path), true, path);
  }
  for (const path of ['.env.example', 'nested/.env.example', 'runs/issue-memory/k1/issue/memory.md',
    'docs/github-sync.md', '.agents/skills/sample/SKILL.md']) {
    assert.equal(excludedPath(path), false, path);
  }
});
