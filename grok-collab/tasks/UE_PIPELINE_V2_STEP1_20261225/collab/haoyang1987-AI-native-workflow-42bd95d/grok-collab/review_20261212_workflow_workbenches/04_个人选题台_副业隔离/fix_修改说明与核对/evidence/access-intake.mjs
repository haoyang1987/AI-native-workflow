// Node 24. Uses only built-in APIs, the fixed Worker and an in-memory SQLite database.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { DatabaseSync } from 'node:sqlite';

const fixed = new URL('../src_fixed/', import.meta.url);
const { default: worker } = await import('data:text/javascript;base64,' +
  readFileSync(new URL('src/worker.js', fixed)).toString('base64'));
const database = new DatabaseSync(':memory:');
database.exec(readFileSync(new URL('schema.sql', fixed), 'utf8'));
let sqlCalls = 0;
let assetRequests = 0;
class Statement {
  constructor(sql, values = []) { this.sql = sql; this.values = values; }
  bind(...values) { return new Statement(this.sql, values); }
  execute(method) { ++sqlCalls; return database.prepare(this.sql)[method](...this.values); }
  all() { return { results: this.execute('all') }; }
  first() { return this.execute('get') ?? null; }
  run() { return this.execute('run'); }
}
const db = {
  prepare: sql => new Statement(sql),
  batch(statements) {
    database.exec('BEGIN');
    try {
      const result = statements.map(stmt => stmt.run());
      database.exec('COMMIT');
      return result;
    } catch (error) {
      database.exec('ROLLBACK');
      throw error;
    }
  },
};
const team = 'offline-test.cloudflareaccess.com';
const issuer = 'https://' + team;
const env = {
  CF_ACCESS_TEAM_DOMAIN: team, CF_ACCESS_AUD: 'offline-audience', CF_ACCESS_EMAIL: 'owner@example.invalid',
  DB: db, ASSETS: { fetch() { ++assetRequests; return new Response('LOCAL_ASSET'); } },
};
const algo = { name: 'RSASSA-PKCS1-v1_5', modulusLength: 2048, publicExponent: Uint8Array.of(1, 0, 1), hash: 'SHA-256' };
const keyPair = await crypto.subtle.generateKey(algo, true, ['sign', 'verify']);
const publicJwk = { ...await crypto.subtle.exportKey('jwk', keyPair.publicKey), kid: 'local-key', use: 'sig' };
let keyReads = 0;
let keysAvailable = false;
globalThis.fetch = (url, opts) => {
  assert.equal(url, issuer + '/cdn-cgi/access/certs');
  assert.equal(opts.redirect, 'error');
  keyReads++;
  return keysAvailable ? Response.json({ keys: [publicJwk] }) : new Response(null, { status: 503 });
};
const clock = Math.floor(Date.now() / 1000);
async function fixtureToken(claims = {}, header = {}) {
  const pack = obj => Buffer.from(JSON.stringify(obj)).toString('base64url');
  const signed = [pack({ alg: 'RS256', kid: publicJwk.kid, ...header }), pack({
    iss: issuer, aud: [env.CF_ACCESS_AUD], email: env.CF_ACCESS_EMAIL,
    nbf: clock - 30, exp: clock + 3600, ...claims,
  })].join('.');
  const signature = await crypto.subtle.sign(algo.name, keyPair.privateKey, new TextEncoder().encode(signed));
  return signed + '.' + Buffer.from(signature).toString('base64url');
}
function call(path, token, { method = 'GET', body, bindings = env } = {}) {
  return worker.fetch(new Request(new URL(path, 'https://offline.invalid'), {
    method, headers: token ? { 'Cf-Access-Jwt-Assertion': token } : {},
    body: body ? JSON.stringify(body) : undefined,
  }), bindings);
}
const valid = await fixtureToken();
const deniedCases = [null, 'not-a-token', await fixtureToken({ iss: 'https://other.invalid' }),
  await fixtureToken({ aud: ['other'] }), await fixtureToken({ email: 'other@example.invalid' }),
  await fixtureToken({ exp: clock - 1 }), await fixtureToken({ nbf: clock + 3600 }),
  await fixtureToken({}, { alg: 'unrecognized' })];
for (const token of deniedCases) assert.equal((await call('/', token)).status, 401);
assert.equal((await call('/api/intake', null, { method: 'POST' })).status, 401);
assert.equal((await call('/api/health', null, { method: 'OPTIONS' })).status, 401);
assert.equal((await call('/', valid, { bindings: { ...env, CF_ACCESS_AUD: '' } })).status, 503);
assert.equal((await call('/', valid, { bindings: { ...env, CF_ACCESS_TEAM_DOMAIN: 'other.invalid' } })).status, 503);
assert.equal(keyReads, 0);
assert.equal((await call('/', valid)).status, 503);
keysAvailable = true;
const parts = valid.split('.');
const invalidSignature = Buffer.from(parts[2], 'base64url');
invalidSignature[0] ^= 1;
assert.equal((await call('/', [parts[0], parts[1], invalidSignature.toString('base64url')].join('.'))).status, 401);
assert.equal((await call('/', await fixtureToken({}, { kid: 'missing' }))).status, 401);
assert.equal(sqlCalls, 0);
assert.equal(assetRequests, 0);
assert.equal(await (await call('/', valid)).text(), 'LOCAL_ASSET');
assert.equal((await (await call('/api/health', valid)).json()).service, 'side-topics');
assert.equal((await call('/api/health', valid, { method: 'OPTIONS' })).status, 204);
assert.equal(keyReads, 2); // first failure, one successful refresh shared by all following requests
console.log('PASS Access：正确签名和应用、邮箱、时效可读静态页及 API；缺凭证、错误签名/算法/密钥/颁发方/受众/邮箱/时效均拒绝；配置缺失或公钥不可用返回 503。拒绝时没有读写 SQLite 或静态资源。');

async function intake(url, endpoint = '/api/intake') {
  const response = await call(endpoint, valid, { method: 'POST', body: { url } });
  return { status: response.status, ...await response.json() };
}
const before = sqlCalls;
for (const scheme of ['javascript:', 'data:', 'ftp:', 'file:', 'mailto:', '//example.invalid/test', 'relative/path']) {
  for (const endpoint of ['/api/intake', '/intake']) assert.equal((await intake(scheme, endpoint)).status, 400);
}
assert.equal(sqlCalls, before);
for (const proto of ['http', 'https']) assert.equal((await intake(proto + '://example.invalid/test')).status, 201);
console.log('PASS 两个录入入口：7 种非 HTTP(S) 或非绝对地址均在 SQL 前返回 400；HTTP、HTTPS 均可正常录入。');

const prefix = 'https://www.xiaohongshu.com/explore/abc123';
const a = await intake(prefix + '?xsec_token=<REDACTED>&xsec_source=share&xhsshare=copy&appuid=1&apptime=2');
const b = await intake(prefix + '?share_id=local-b&share_from_user_hidden=true&utm_medium=copy#note');
assert.equal(a.status, 201); assert.equal(b.status, 200); assert.equal(b.clue_id, a.clue_id); assert.equal(b.duplicate, true);
const stored = database.prepare('SELECT url,canonical_url FROM clues WHERE id=?').get(a.clue_id);
assert.equal(stored.canonical_url, prefix); assert.match(stored.url, /xsec_token=/);
const short = 'https://xhslink.com/a/localA';
const short1 = await intake(short + '?share_id=1');
const short2 = await intake(short + '?share_id=2');
assert.equal(short2.clue_id, short1.clue_id);
assert.equal((await intake(short + 'B?share_id=1')).status, 201);
const search = 'https://www.xiaohongshu.com/search_result?keyword=';
assert.equal((await intake(search + 'A&share_id=1')).status, 201);
assert.equal((await intake(search + 'B&share_id=1')).status, 201);
assert.equal((await intake('https://other.invalid/item?xsec_token=A')).status, 201);
assert.equal((await intake('https://other.invalid/item?xsec_token=B')).status, 201);
console.log('PASS 小红书：分享参数不同的同篇笔记及同码短链返回原 clue_id；原始 URL 保留。不同短码、搜索词和其他站点的业务参数保持可区分。');

const legacy = 'https://xhslink.com/a/old';
const oldRow = await intake(legacy);
database.prepare('UPDATE clues SET canonical_url=? WHERE id=?').run(legacy + '/?share_id=older', oldRow.clue_id);
assert.equal((await intake(legacy + '?share_id=newer')).clue_id, oldRow.clue_id);
assert.equal(database.prepare('SELECT canonical_url FROM clues WHERE id=?').get(oldRow.clue_id).canonical_url, legacy + '/?share_id=older');
const results = await Promise.all(['first', 'second'].map(x => intake('https://xhslink.com/a/concurrent?xsec_token=' + x)));
assert.deepEqual(results.map(x => x.status).sort(), [200, 201]);
assert.equal(results[0].clue_id, results[1].clue_id);
const aliases = await Promise.all([
  intake('https://www.xiaohongshu.com/explore/localNote?share_id=first'),
  intake('https://www.xiaohongshu.com/discovery/item/localNote?share_id=second'),
]);
assert.deepEqual(aliases.map(x => x.status).sort(), [200, 201]);
assert.equal(aliases[0].clue_id, aliases[1].clue_id);
const counts = ['clues','topics','topic_clues','observations'].map(t => database.prepare('SELECT COUNT(*) AS n FROM ' + t).get().n);
assert.ok(counts.every(x => x === counts[0]));
database.exec("CREATE TRIGGER fail_topic BEFORE INSERT ON topics BEGIN SELECT RAISE(ABORT,'local write failure'); END");
assert.equal((await intake('https://xhslink.com/a/retry')).status, 500);
assert.equal(database.prepare('SELECT COUNT(*) AS n FROM clues').get().n, counts[0]);
database.exec('DROP TRIGGER fail_topic');
assert.equal((await intake('https://xhslink.com/a/retry')).status, 201);
console.log('PASS 旧版带分享参数的链接被识别，旧行未改写。同一短码、同篇笔记两种长链分别并发录入，均只产生一组关联记录；模拟事务中断无孤立数据，重试成功。');
console.log('环境：Node 内存 SQLite、临时内存 RSA 密钥和本地公钥响应；没有发起网络请求、读取生产配置或保存凭据。');
