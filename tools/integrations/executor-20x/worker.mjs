import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { spawn } from 'node:child_process';
import readline from 'node:readline';
import { createInterface } from 'node:readline/promises';
import { pathToFileURL } from 'node:url';

export function localRoots(env = process.env) {
  const user = path.resolve(env.USER_ROOT || env.HOME || os.homedir());
  return {
    USER_ROOT: user,
    WORKER_ROOT: path.resolve(env.WORKER_ROOT || path.join(user, '.local/share/ai-workbench-executor/worker-20x')),
    DESKTOP_ROOT: path.resolve(env.DESKTOP_ROOT || path.join(user, '.codex')),
    TRUSTED_WORKSPACE: path.resolve(env.TRUSTED_WORKSPACE || path.join(user, 'Documents/ChatGPT/AI 工作台')),
  };
}

const roots = localRoots();
export const WORKER_ROOT = roots.WORKER_ROOT;
export const DESKTOP_ROOT = roots.DESKTOP_ROOT;
export const BINARY = '/Applications/ChatGPT.app/Contents/Resources/codex';
export const USER_ROOT = roots.USER_ROOT;
export const TRUSTED_WORKSPACE = roots.TRUSTED_WORKSPACE;
export const CONFIG = `# Independent phase-one worker. No API key or copied desktop config.
forced_login_method = "chatgpt"
cli_auth_credentials_store = "file"
model_provider = "openai"
sandbox_mode = "read-only"
approval_policy = "on-request"
web_search = "disabled"

[history]
persistence = "none"

[analytics]
enabled = false
`;

// Codex 0.153.4 records trust for the explicitly authorized development checkout.
// Accept only this known metadata addition; all execution/account configuration
// and any other project trust additions still require a fresh review.
export function expectedWorkerConfig(text) {
  if (text === CONFIG) return true;
  const base = CONFIG.trimEnd();
  if (!text.startsWith(base)) return false;
  return text.slice(base.length).trim() ===
    `[projects."${TRUSTED_WORKSPACE}"]\ntrust_level = "trusted"`;
}

// CODEX_HOME is used only for its documented child-process state location.
// No mutation of the parent environment; preserve host security declarations.
export function childEnvironment(source = process.env, stateRoot = WORKER_ROOT) {
  const result = {};
  for (const key of ['HOME', 'USER', 'LOGNAME', 'TMPDIR', 'LANG', 'LC_ALL', 'LC_CTYPE',
    'TERM', 'COLORTERM', 'SSL_CERT_FILE', 'SSL_CERT_DIR', 'CODEX_CA_CERTIFICATE',
    'CODEX_PERMISSION_PROFILE', 'CODEX_SANDBOX', 'CODEX_SANDBOX_NETWORK_DISABLED']) {
    if (source[key] !== undefined) result[key] = source[key];
  }
  result.PATH = '/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin';
  result.CODEX_HOME = stateRoot;
  return result;
}

function checkPath(target) {
  for (let p = target; p !== path.dirname(p); p = path.dirname(p)) {
    const stat = fs.lstatSync(p);
    if (!stat.isDirectory() || stat.isSymbolicLink()) throw new Error('UNSAFE_STATE_PATH');
  }
}

export function checkWorker() {
  checkPath(WORKER_ROOT);
  const mode = fs.statSync(WORKER_ROOT).mode & 0o777;
  if ((mode & 0o077) !== 0) throw new Error('STATE_DIRECTORY_NOT_PRIVATE');
  const file = path.join(WORKER_ROOT, 'config.toml');
  if (fs.lstatSync(file).isSymbolicLink() || !expectedWorkerConfig(fs.readFileSync(file, 'utf8'))) {
    throw new Error('WORKER_CONFIG_CHANGED_REVIEW_REQUIRED');
  }
}

export function accountSummary(response) {
  const a = response?.account;
  return {
    loggedIn: !!a,
    type: a?.type ?? null,
    planType: a?.planType ?? null,
    // This is a pseudonymous comparison marker, not an auth token.
    identityHash: typeof a?.email === 'string' && a.email.trim()
      ? createHash('sha256').update('ai-workbench-account-v1:' + a.email.trim().toLowerCase()).digest('hex') : null,
    requiresOpenaiAuth: response?.requiresOpenaiAuth ?? null,
  };
}

export function assertDifferentAccounts(desktop, worker) {
  if (desktop?.type !== 'chatgpt' || !desktop.identityHash) throw new Error('DESKTOP_IDENTITY_UNVERIFIED');
  if (worker?.type !== 'chatgpt' || !worker.identityHash) throw new Error('WORKER_CHATGPT_LOGIN_REQUIRED');
  if (worker.identityHash === desktop.identityHash) throw new Error('SAME_ACCOUNT_STOP');
}

export class ReadOnlyRpc {
  constructor(stateRoot) {
    this.nextId = 1;
    this.pending = new Map();
    const args = stateRoot === WORKER_ROOT ? ['--strict-config', 'app-server', '--listen', 'stdio://']
      : ['app-server', '--listen', 'stdio://'];
    this.child = spawn(BINARY, args, {
      cwd: stateRoot, env: childEnvironment(process.env, stateRoot), stdio: ['pipe', 'pipe', 'pipe'],
    });
    // Never persist raw server diagnostics or auth-related notifications.
    this.child.stderr.resume();
    this.lines = readline.createInterface({ input: this.child.stdout });
    this.lines.on('line', line => {
      let msg; try { msg = JSON.parse(line); } catch { return; }
      const p = this.pending.get(msg.id);
      if (!p) return;
      this.pending.delete(msg.id); clearTimeout(p.timer);
      if (msg.error) p.reject(new Error('RPC_ERROR_' + String(msg.error.code ?? 'UNKNOWN')));
      else p.resolve(msg.result);
    });
    const fail = () => {
      for (const p of this.pending.values()) { clearTimeout(p.timer); p.reject(new Error('RPC_PROCESS_EXIT')); }
      this.pending.clear();
    };
    this.child.on('error', fail); this.child.on('exit', fail);
  }
  request(method, params = {}) {
    if (!['initialize', 'account/read', 'account/rateLimits/read', 'model/list', 'skills/list'].includes(method)) {
      throw new Error('READ_ONLY_RPC_METHOD_REQUIRED');
    }
    const id = this.nextId++;
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => { this.pending.delete(id); reject(new Error('RPC_TIMEOUT')); }, 25000);
      this.pending.set(id, { resolve, reject, timer });
      this.child.stdin.write(JSON.stringify({ id, method, params }) + '\n');
    });
  }
  async initialize() {
    await this.request('initialize', { clientInfo: { name: 'ai_workbench_stage1', version: '0.1.0' } });
    this.child.stdin.write(JSON.stringify({ method: 'initialized', params: {} }) + '\n');
  }
  async close() {
    this.lines.close(); this.child.stdin.end();
    if (this.child.exitCode !== null || this.child.signalCode !== null) return;
    await new Promise(resolve => {
      const timer = setTimeout(() => this.child.kill('SIGTERM'), 1000);
      this.child.once('exit', () => { clearTimeout(timer); resolve(); });
    });
  }
}

export async function probe(stateRoot, capabilities = false) {
  if (stateRoot === WORKER_ROOT) checkWorker();
  const rpc = new ReadOnlyRpc(stateRoot);
  try {
    await rpc.initialize();
    const account = accountSummary(await rpc.request('account/read', { refreshToken: false }));
    const result = { at: new Date().toISOString(), stateRoot, account };
    if (capabilities && account.type === 'chatgpt') {
      const models = []; let cursor = null; const cursors = new Set();
      do {
        const page = await rpc.request('model/list', { limit: 100, cursor, includeHidden: false });
        models.push(...page.data.map(m => ({ id: m.id, model: m.model, isDefault: m.isDefault,
          supportedReasoningEfforts: m.supportedReasoningEfforts })));
        cursor = page.nextCursor;
        if (cursor && (cursors.has(cursor) || cursors.size >= 20)) throw new Error('MODEL_PAGINATION_INCOMPLETE');
        if (cursor) cursors.add(cursor);
      } while (cursor);
      result.models = models;
      try {
        const limits = await rpc.request('account/rateLimits/read');
        const trim = r => r ? { limitId: r.limitId, planType: r.planType, primary: r.primary,
          secondary: r.secondary, rateLimitReachedType: r.rateLimitReachedType } : null;
        result.rateLimits = trim(limits.rateLimits);
        result.rateLimitsByLimitId = Object.fromEntries(Object.entries(limits.rateLimitsByLimitId ?? {}).map(([k, v]) => [k, trim(v)]));
      } catch (e) { result.rateLimitsStatus = e.message; }
    }
    return result;
  } finally { await rpc.close(); }
}

async function login() {
  checkWorker();
  if (!process.stdin.isTTY || !process.stdout.isTTY) throw new Error('LOGIN_REQUIRES_USER_TERMINAL');
  const desktopBefore = (await probe(DESKTOP_ROOT)).account;
  if (desktopBefore.type !== 'chatgpt' || !desktopBefore.identityHash) throw new Error('DESKTOP_IDENTITY_UNVERIFIED');
  const existing = (await probe(WORKER_ROOT)).account;
  if (existing.loggedIn) throw new Error('WORKER_ALREADY_LOGGED_IN_USE_STATUS');
  console.log('这是独立 20X 执行环境，当前桌面账号保持不动。');
  console.log('浏览器中请明确选择你的另一账号；不要把密码、验证码或登录链接发到聊天。');
  const terminal = createInterface({ input: process.stdin, output: process.stdout });
  await terminal.question('按回车打开正常 ChatGPT 登录；取消请按 Ctrl+C。');
  terminal.close();
  const code = await new Promise(resolve => {
    const child = spawn(BINARY, ['--strict-config', 'login'], { cwd: WORKER_ROOT,
      env: childEnvironment(), stdio: 'inherit' });
    child.on('error', () => resolve(1)); child.on('exit', code => resolve(code ?? 1));
  });
  if (code !== 0) throw new Error('LOGIN_NOT_COMPLETED');
  const worker = (await probe(WORKER_ROOT)).account;
  const desktopAfter = (await probe(DESKTOP_ROOT)).account;
  assertDifferentAccounts(desktopBefore, worker);
  if (desktopBefore.identityHash !== desktopAfter.identityHash) throw new Error('DESKTOP_IDENTITY_CHANGED_STOP');
  console.log(`第二环境登录成功（${worker.planType ?? '套餐未知'}），两账号不同，原账号保持。`);
  console.log('请返回原 Codex 对话回复“第二账号已登录”，继续只读执行验证。');
}

export async function main(argv) {
  if (argv.length !== 1 || !['baseline', 'status', 'capabilities', 'login'].includes(argv[0])) {
    throw new Error('USAGE_baseline_status_capabilities_login');
  }
  if (argv[0] === 'login') return login();
  const result = await probe(argv[0] === 'baseline' ? DESKTOP_ROOT : WORKER_ROOT, argv[0] === 'capabilities');
  console.log(JSON.stringify(result, null, 2));
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main(process.argv.slice(2)).catch(e => {
    // Only our fixed error codes; never forward provider/OS free-form errors.
    const code = /^[A-Z][A-Z0-9_]+$/.test(e.message) ? e.message : 'LOCAL_OPERATION_FAILED';
    console.error(code); process.exitCode = 1;
  });
}
