import test from 'node:test';
import assert from 'node:assert/strict';
import path from 'node:path';
import { childEnvironment, accountSummary, assertDifferentAccounts, ReadOnlyRpc, main, WORKER_ROOT, USER_ROOT, CONFIG, expectedWorkerConfig, localRoots } from './worker.mjs';

test('child isolates routing and billing variables without mutating parent or dropping sandbox declarations', () => {
  const source = { HOME: '/Users/example', OPENAI_API_KEY: 'test-secret', CODEX_ACCESS_TOKEN: 'test-secret',
    CODEX_HOME: '/old', CODEX_APP_TOOLS_PIPE_PATH: '/old-pipe', CODEX_THREAD_ID: 'old-thread',
    CODEX_INTERNAL_ORIGINATOR_OVERRIDE: 'desktop', RUST_LOG: 'trace', CODEX_SANDBOX: 'seatbelt',
    CODEX_PERMISSION_PROFILE: 'managed', CODEX_SANDBOX_NETWORK_DISABLED: '1' };
  const env = childEnvironment(source);
  assert.equal(env.CODEX_HOME, WORKER_ROOT);
  assert.equal(source.CODEX_HOME, '/old');
  assert.equal(env.HOME, source.HOME);
  for (const key of ['OPENAI_API_KEY', 'CODEX_ACCESS_TOKEN', 'CODEX_THREAD_ID', 'CODEX_APP_TOOLS_PIPE_PATH', 'RUST_LOG']) assert.equal(env[key], undefined);
  assert.equal(env.CODEX_PERMISSION_PROFILE, 'managed');
  assert.equal(env.CODEX_SANDBOX_NETWORK_DISABLED, '1');
});

test('account result retains no email or unexpected credential fields', () => {
  const result = accountSummary({ account: { type: 'chatgpt', email: ' Test@Example.COM ', planType: 'pro', token: 'test-secret' } });
  assert.equal(result.identityHash, accountSummary({ account: { email: 'test@example.com' } }).identityHash);
  assert.equal(result.type, 'chatgpt');
  assert.equal(JSON.stringify(result).includes('test-secret'), false);
  assert.equal(JSON.stringify(result).includes('@'), false);
  assert.equal(accountSummary({ account: null }).loggedIn, false);
});

test('missing, API, same-account and missing identity cannot pass two-account gate', () => {
  const desktop = { type: 'chatgpt', identityHash: 'a' };
  assert.throws(() => assertDifferentAccounts(desktop, desktop), /SAME_ACCOUNT/);
  assert.throws(() => assertDifferentAccounts(desktop, { type: 'apiKey', identityHash: 'b' }), /CHATGPT_LOGIN/);
  assert.throws(() => assertDifferentAccounts(desktop, { type: 'chatgpt', identityHash: null }), /CHATGPT_LOGIN/);
  assert.doesNotThrow(() => assertDifferentAccounts(desktop, { type: 'chatgpt', identityHash: 'b' }));
});

test('probe cannot invoke login, logout, turns or reset-credit spending', () => {
  for (const method of ['account/login/start', 'account/logout', 'turn/start', 'account/rateLimitResetCredit/consume']) {
    assert.throws(() => ReadOnlyRpc.prototype.request.call({}, method), /READ_ONLY_RPC/);
  }
});

test('no arbitrary CLI args, commands or model execution through phase-one wrapper', async () => {
  await assert.rejects(main(['exec']), /USAGE/);
  await assert.rejects(main(['login', '--with-api-key']), /USAGE/);
  assert.match(CONFIG, /forced_login_method = "chatgpt"/);
  assert.match(CONFIG, /cli_auth_credentials_store = "file"/);
  assert.match(CONFIG, /sandbox_mode = "read-only"/);
});

test('only verified development-checkout trust metadata can augment the exact worker configuration', () => {
  const suffix = '\n[projects."/private/tmp/obsolete/candidate"]\ntrust_level = "trusted"\n';
  const workspace = `\n[projects."${path.join(USER_ROOT, 'Documents/ChatGPT/AI 工作台')}"]\ntrust_level = "trusted"\n`;
  assert.equal(expectedWorkerConfig(CONFIG + suffix), false);
  assert.equal(expectedWorkerConfig(CONFIG + suffix + workspace), false);
  assert.equal(expectedWorkerConfig(CONFIG + workspace), true);
  assert.equal(expectedWorkerConfig(CONFIG + workspace + workspace), false);
  assert.equal(expectedWorkerConfig(CONFIG + workspace + '\nmodel_provider = "other"\n'), false);
  assert.equal(expectedWorkerConfig(CONFIG.replace('read-only', 'danger-full-access') + workspace), false);
  assert.equal(expectedWorkerConfig(CONFIG + '\n[profiles.unsafe]\nsandbox_mode = "danger-full-access"\n'), false);
});

test('HOME keeps the original Mac worker paths and accepts env overrides', () => {
  const mac = localRoots({ HOME: '/Users/zhaohaoyang' });
  assert.equal(mac.USER_ROOT, '/Users/zhaohaoyang');
  assert.equal(mac.WORKER_ROOT, '/Users/zhaohaoyang/.local/share/ai-workbench-executor/worker-20x');
  assert.equal(mac.DESKTOP_ROOT, '/Users/zhaohaoyang/.codex');
  assert.equal(mac.TRUSTED_WORKSPACE, '/Users/zhaohaoyang/Documents/ChatGPT/AI 工作台');
  const overridden = localRoots({
    HOME: '/Users/zhaohaoyang',
    WORKER_ROOT: '/tmp/worker',
    DESKTOP_ROOT: '/tmp/desktop',
    TRUSTED_WORKSPACE: '/tmp/workspace',
  });
  assert.equal(overridden.WORKER_ROOT, '/tmp/worker');
  assert.equal(overridden.DESKTOP_ROOT, '/tmp/desktop');
  assert.equal(overridden.TRUSTED_WORKSPACE, '/tmp/workspace');
  const relative = localRoots({
    HOME: '/Users/zhaohaoyang',
    WORKER_ROOT: './worker-state',
    DESKTOP_ROOT: './desktop-state',
  });
  assert.equal(relative.WORKER_ROOT, path.resolve('./worker-state'));
  assert.equal(relative.DESKTOP_ROOT, path.resolve('./desktop-state'));
  assert.equal(path.isAbsolute(relative.WORKER_ROOT), true);
  assert.equal(path.isAbsolute(relative.DESKTOP_ROOT), true);
});
