import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {readFileSync, writeFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import vm from 'node:vm';

// 从本目录运行 node evidence_FIX/verify_ui.mjs。代码只读本地工作副本。
const root = fileURLToPath(new URL('../', import.meta.url));
process.chdir(root);
const html = readFileSync('app/index.html', 'utf8');
const scripts = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)];
const embedded = scripts.find(([, attrs]) => attrs.includes('id="snapshot"'))[2];
const script = scripts.find(([, attrs]) => !attrs.trim())[2];
const sha256 = path => createHash('sha256').update(readFileSync(path)).digest('hex');
const sources = ['app/index.html', 'app/server.py', 'data/workbench.sqlite', 'evidence_FIX/verify_ui.mjs'];
const hashes = Object.fromEntries(sources.map(path => [path, sha256(path)]));

const inputScript = `
import json, sqlite3, sys
from datetime import datetime, timedelta
sys.path.insert(0, "app")
import server
db = sqlite3.connect("file:data/workbench.sqlite?mode=ro&immutable=1", uri=True)
db.row_factory = sqlite3.Row
snapshot = server.build_snapshot(db)
test_db = sqlite3.connect(":memory:")
test_db.row_factory = sqlite3.Row
db.backup(test_db)
db.close()
# 三种受控情形，仅存在于内存库：48 小时内下降、只有周数据、前期为零。
now = datetime.now(server.TZ_SH)
for item, samples in [
    ("ref-kingshot", [(36, 100), (2, 60)]),
    ("ref-lastwar", [(120, 100), (60, 190)]),
    ("ref-age", [(36, 0), (2, 200)]),
    ("ref-rebirth", [(36, 100), (2, 50)]),
    ("ref-whiteout", [(36, 100), (2, 40)]),
    ("daily-20261210-01", [(36, 100), (2, 30)]),
]:
    for hours, value in samples:
        test_db.execute(
            "INSERT INTO metric_points (id, subject_type, subject_key, metric, value, observed_at, item_id)"
            " VALUES (?, 'creative', ?, 'est_exposure', ?, ?, ?)",
            (f"ui-{item}-{hours}", item, value, (now-timedelta(hours=hours)).isoformat(), item),
        )
week_start = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
for product, metric, prior, current in [
    ("UI-ONLY-ZERO", "downloads", 0, 200),
    ("UI-PARTIAL", "downloads", 0, 100),
    ("UI-PARTIAL", "revenue", 200, 300),
]:
    for idx, (ts, value) in enumerate([(week_start - timedelta(days=1), prior), (now, current)]):
        test_db.execute(
            "INSERT INTO metric_points (id, subject_type, subject_key, metric, value, observed_at)"
            " VALUES (?, 'product', ?, ?, ?, ?)",
            (f"ui-{product}-{metric}-{idx}", product, metric, value, ts.isoformat()),
        )
fixture = server.build_snapshot(test_db)
print(json.dumps({"frozen": snapshot, "metrics": {k: fixture[k] for k in
    ("trends", "metric_point_count", "exposure_point_count", "product_rankings")}}, allow_nan=False))
test_db.close()
`;
const {frozen, metrics} = JSON.parse(execFileSync('python', ['-B', '-c', inputScript], {
  encoding: 'utf8', maxBuffer: 16 * 1024 * 1024,
}));

// 最小 DOM 适配层。按钮的 data-* 与 aria-pressed 来自页面实际渲染的 HTML。
function element() {
  return {
    innerHTML: '', textContent: '', value: '', open: false,
    classList: {add() {}, remove() {}, toggle() {}, contains() { return false; }},
    handlers: {}, addEventListener(name, cb) { this.handlers[name] = cb; },
    querySelector() { return element(); }, querySelectorAll() { return []; },
    setAttribute() {}, focus() {}, showModal() { this.open = true; }, close() { this.open = false; },
  };
}
function buttons(markup) {
  return [...markup.matchAll(/<button\b([^>]*)>/g)].map(([, raw]) => {
    const attrs = Object.fromEntries([...raw.matchAll(/([\w-]+)="([^"]*)"/g)].map(([, k, v]) => [k, v]));
    const dataset = Object.fromEntries(Object.entries(attrs).filter(([k]) => k.startsWith('data-')).map(([k, v]) => [k.slice(5), v]));
    const button = {...element(), dataset, attrs};
    button.closest = selector => selector === '[data-act]' ? button : null;
    return button;
  });
}
async function boot(snap, feedbackReply) {
  const elements = new Map();
  const byId = id => { if (!elements.has(id)) elements.set(id, element()); return elements.get(id); };
  byId('snapshot').textContent = embedded;
  const document = {...element(), getElementById: byId};
  const window = {...element(), scrollTo() {}};
  const location = {hash: ''};
  const storage = new Map();
  const fetches = [], warnings = [];
  const fetch = async (url, request) => {
    fetches.push({url, method: request?.method ?? 'GET'});
    if (url === '/api/snapshot') return {ok: true, json: async () => snap};
    if (url === '/api/feedback' && feedbackReply) return feedbackReply(request);
    throw Error('Unexpected request ' + url);
  };
  const context = vm.createContext({
    document, window, location, fetch, URL, console: {warn: (...args) => warnings.push(args.map(String))},
    localStorage: {getItem: k => storage.get(k) ?? null, setItem: (k, v) => storage.set(k, v)},
    setTimeout() { return 0; }, clearTimeout() {},
  });
  await vm.runInContext(script, context, {filename: 'app/index.html (page script)'});
  assert.deepEqual(warnings, [], '快照加载出错');
  const main = () => byId('main').innerHTML;
  function route(key) { location.hash = '#' + key; window.handlers.hashchange(); }
  function click(action, value, choice) {
    const button = buttons(main()).find(({dataset: data}) =>
      data.act === action && data.val === value && (choice === undefined || data.choice === choice));
    assert.ok(button, `缺少按钮 ${action}/${value}`);
    document.handlers.click({target: button});
  }
  return {main, route, click, byId, fetches, eval: source => vm.runInContext(source, context)};
}

const checks = [];
async function check(name, fn) {
  try { checks.push({check: name, result: 'PASS', details: await fn()}); }
  catch (err) {
    const message = err.message.replace(/data:image\/[^"]+/g, '[image]').split('\nInput:')[0].slice(0, 700);
    checks.push({check: name, result: 'FAIL', error: message});
  }
}
const testedRows = frozen.items.filter(row => row.date === frozen.date && row.time);
const trouble = /metric_points|first_seen|scale_flag/;
await check('冻结库零观测下，默认精选显示热点空态和全部当期归档', async () => {
  assert.equal(frozen.observation_count, 0);
  assert.equal(frozen.metric_point_count, 0);
  assert.equal(frozen.trends.length, 0);
  const page = await boot(frozen);
  const markup = page.main();
  assert.match(markup, /当前热点/); assert.match(markup, /没有.*(?:估算曝光|曝光观测)|(?:尚无|缺少).*曝光/);
  assert.match(markup, /精选时间线/);
  const ids = buttons(markup).filter(b => b.dataset.act === 'detail').map(b => b.dataset.val).sort();
  assert.ok(testedRows.length > 0);
  assert.deepEqual(ids, testedRows.map(x => x.id).sort());
  return {snapshot_date: frozen.date, total_items: frozen.items.length, observations: 0, metric_points: 0, featured_ids: ids};
});
await check('产品窗口按钮可往返切换，读取所选窗口的真实空榜', async () => {
  const reads = [];
  const observed = new Proxy(frozen.product_rankings, {get(target, key) {
    if (key === 'w1' || key === 'm1') reads.push(key);
    return target[key];
  }});
  const page = await boot({...frozen, product_rankings: observed});
  page.route('head-products');
  const result = [];
  for (const key of ['m1', 'w1']) {
    reads.length = 0;
    page.click('product-period', key);
    const active = buttons(page.main()).filter(b => b.dataset.act === 'product-period' && b.attrs['aria-pressed'] === 'true');
    assert.deepEqual(active.map(b => b.dataset.val), [key]);
    assert.deepEqual([...new Set(reads)], [key]);
    assert.doesNotMatch(page.main(), trouble);
    result.push({clicked: key, selected: key, observed_pack_reads: [...reads]});
  }
  page.route('new-products'); assert.doesNotMatch(page.main(), trouble);
  assert.ok(!html.includes('本地原型'));
  return result;
});
await check('零素材观测仍显示归档竞品和自身对照', async () => {
  const page = await boot(frozen);
  page.route('rivals');
  const ids = buttons(page.main()).filter(b => b.dataset.act === 'detail').map(b => b.dataset.val).sort();
  const expected = frozen.items.filter(i => i.id.startsWith('ref-')).map(i => i.id).sort();
  assert.ok(expected.length > 1); assert.deepEqual(ids, expected);
  page.click('company', '公司对照组');
  assert.deepEqual(buttons(page.main()).filter(b => b.dataset.act === 'detail').map(b => b.dataset.val), ['ref-tiles']);
  return {all: ids, control: 'ref-tiles'};
});
await check('快照日期与内嵌日期不同时，标题、星期和精选条目一起更新', async () => {
  const date = '2027-01-04';
  const [selected] = testedRows;
  const items = frozen.items.map(x => x.id === selected.id ? {...x, date} : x);
  const page = await boot({...frozen, date, dates: [date, ...frozen.dates], items});
  assert.match(page.main(), /2027\s*年\s*1\s*月\s*4\s*日/); assert.match(page.main(), /星期一/);
  assert.deepEqual(buttons(page.main()).filter(b => b.dataset.act === 'detail').map(b => b.dataset.val), [selected.id]);
  return {in_memory_snapshot_date: date, weekday: '星期一', visible_id: selected.id};
});
await check('内存观测下，素材榜按切换后的窗口排除缺测并正确标注曝光', async () => {
  const page = await boot({...frozen, ...metrics});
  page.route('trends');
  const rankIds = () => buttons(page.main()).filter(b => b.dataset.act === 'rank-detail').map(b => b.dataset.val);
  const shortIds = rankIds();
  assert.ok(shortIds.includes('ref-kingshot')); assert.ok(!shortIds.includes('ref-lastwar'));
  assert.match(page.main(), /-40(?:\.0)?%/);
  assert.match(page.main(), /无法.*(?:比较|计算)|不可比/);
  assert.doesNotMatch(page.main(), /独立频道/);
  page.click('rank-detail', 'ref-kingshot');
  assert.doesNotMatch(page.byId('detail-body').innerHTML, /按独立频道数排序/);
  page.route('trends');
  page.click('period', 'w1');
  const weekIds = rankIds(); assert.equal(weekIds[0], 'ref-lastwar');
  assert.match(page.main(), /90(?:\.0)?%/);
  return {short_rank_links: shortIds, week_rank_links: weekIds, short_decline_pct: -40, week_lead_pct: 90};
});
await check('产品零基数单独说明，其他指标可比时按其增幅显示评分', async () => {
  const page = await boot({...frozen, ...metrics});
  page.route('head-products');
  const markup = page.main();
  const rows = [...markup.matchAll(/<article\b[^>]*>([\s\S]*?)<\/article>/g)].map(m => m[1]);
  assert.equal(rows.length, 1, '仅仍有可比较收入的产品可入榜');
  assert.match(rows[0], /UI-PARTIAL/);
  assert.match(rows[0], /下载量上期为零，无法按增幅比较/);
  assert.match(rows[0], /收入\s*100%/);
  assert.match(rows[0], /class="heat">\+50(?:\.0)?%/);
  assert.doesNotMatch(rows[0], /UI-ONLY-ZERO/);
  const notes = [...markup.matchAll(/class="data-note[^"]*"[\s\S]*?<span>([^<]*)<\/span>/g)].map(m => m[1]);
  assert.ok(notes.some(note => note.includes('UI-ONLY-ZERO（下载量）') && note.includes('上期为零，无法按增幅比较')));
  return {nonranked: 'UI-ONLY-ZERO', noncomparable_metric: '下载量', ranked: 'UI-PARTIAL', scored_by: '收入', revenue_weight_pct: 100, score_pct: 50};
});
await check('素材卡将窗口末次估算曝光与增幅分别显示', async () => {
  const page = await boot({...frozen, ...metrics});
  page.route('trends');
  const cases = [
    {window: 'h48', id: 'ref-kingshot', exposure: 60, growth: '-40.0%'},
    {window: 'h48', id: 'ref-rebirth', exposure: 50, growth: '-50.0%'},
    {window: 'h48', id: 'daily-20261210-01', exposure: 30, growth: '-70.0%'},
    {window: 'w1', id: 'ref-lastwar', exposure: 190, growth: '+90.0%'},
  ];
  for (const item of cases) {
    page.click('period', item.window);
    const card = [...page.main().matchAll(/<button\b([^>]+)>([\s\S]*?)<\/button>/g)]
      .find(([, attrs]) => attrs.includes('data-act="rank-detail"') && attrs.includes('data-val="' + item.id + '"'));
    assert.ok(card, '预期素材卡片缺失');
    const text = card[2].replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
    assert.equal(text.split(item.growth).length - 1, 1, '同张卡片的增幅百分比应只出现一次');
    assert.ok(text.includes('期末估算曝光 ' + item.exposure + ' 次'), '期末曝光必须以次数呈现');
  }
  return cases;
});
await check('反馈成功后才保存，失败时保留原选择并提示未保存', async () => {
  const id = testedRows[0].id;
  let mode = 'ok';
  const page = await boot(frozen, request => {
    assert.equal(JSON.parse(request.body).item_id, id);
    if (mode === 'offline') throw Error('offline');
    return {ok: mode === 'ok', status: mode === 'ok' ? 200 : 500, json: async () => ({ok: mode === 'ok'})};
  });
  const outcomes = [];
  for (mode of ['ok', 'server_error', 'offline']) {
    page.click('feedback', id, mode === 'ok' ? '0' : '1');
    // 让本轮 fetch/JSON 的 Promise 完成。没有网络请求或定时轮询。
    await new Promise(resolve => setImmediate(resolve));
    const toast = page.byId('toast').textContent;
    if (mode === 'ok') assert.match(toast, /(?:已保存|保存成功)/);
    else { assert.doesNotMatch(toast, /已保存|保存成功/); assert.match(toast, /失败|未保存/); }
    assert.equal(page.eval(`state.feedback[${JSON.stringify(id)}]`), '理解一致');
    outcomes.push({mode, toast});
  }
  assert.equal(page.fetches.filter(x => x.url === '/api/feedback' && x.method === 'POST').length, 3);
  return outcomes;
});
await check('空序列、单点和常量序列的 spark 输出均可渲染', async () => {
  const page = await boot(frozen);
  const list = [];
  for (const values of [[], [7], [5, 5]]) {
    const markup = page.eval(`spark(${JSON.stringify(values)})`);
    assert.equal(typeof markup, 'string'); assert.doesNotMatch(markup, /NaN|Infinity|undefined/);
    if (values.length) assert.match(markup, /<svg\b/);
    list.push({values, svg: markup.includes('<svg'), finite: true});
  }
  return list;
});
assert.deepEqual(Object.fromEntries(sources.map(path => [path, sha256(path)])), hashes, '测试过程中输入文件发生改变，请重跑');
const result = checks.every(c => c.result === 'PASS') ? 'PASS' : 'FAIL';
const report = {result, method: 'Node.js VM 执行原页面脚本与点击事件。冻结库以只读 immutable 打开，分支样本仅放在内存，所有 fetch 均由测试适配。', inputs_sha256: hashes, checks};
writeFileSync('evidence_FIX/ui_results.json', JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify({result, checks: checks.map(({check, result, error}) => ({check, result, error}))}, null, 2));
process.exitCode = result === 'PASS' ? 0 : 1;
