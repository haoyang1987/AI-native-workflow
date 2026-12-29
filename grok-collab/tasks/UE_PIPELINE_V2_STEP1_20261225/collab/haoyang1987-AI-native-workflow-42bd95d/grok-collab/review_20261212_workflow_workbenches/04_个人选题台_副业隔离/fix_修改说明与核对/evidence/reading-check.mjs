import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import { DatabaseSync } from 'node:sqlite';

const read = path => readFileSync(new URL(path, import.meta.url), 'utf8');
const db = new DatabaseSync(':memory:');
db.exec(read('../src_fixed/schema.sql'));
const worker = read('../src_fixed/src/worker.js');
function functionSource(name) {
  const source = worker.match(new RegExp('(?:async )?function '+name+'\\([^]*?\\n}'));
  assert.ok(source, 'Worker 函数存在 '+name);
  return source[0];
}
const handleFeed = vm.runInNewContext(
  ['json','safeParse','handleFeed'].map(functionSource).join('\n')+'\nhandleFeed',
  {Response,JSON_HEADERS:{}}
);
const env = {DB:{prepare(sql){
  return {bind(...values){return {all(){return {results:db.prepare(sql).all(...values)};}};}};
}}};

const elements = new Map();
const listeners = new Map();
const document = {
  getElementById(id){
    if(!elements.has(id)) elements.set(id,{addEventListener(type,fn){listeners.set(id+':'+type,fn);}});
    return elements.get(id);
  },
  body:{addEventListener(type,fn){listeners.set('body:'+type,fn);}},
  querySelectorAll(){return [];},
};
const calls = [];
async function fetchLocal(path){
  const url = new URL(path,'https://fixture.invalid');
  calls.push(url);
  if(url.pathname==='/api/feed') return handleFeed(url,env);
  throw new Error('未注册的离线请求 '+url.pathname);
}
const html = read('../src_fixed/public/index.html');
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1].split('(async function init()')[0];
const page = vm.createContext({URL,URLSearchParams,fetch:fetchLocal,document,window:{addEventListener(){}},location:{hash:''}});
vm.runInContext(script,page);
const evaluate = expr => vm.runInContext(expr,page);
const app = () => document.getElementById('app').innerHTML;
const cards = () => (app().match(/<article class="item"/g)||[]).length;
async function selectTrack(track){
  const button={dataset:{track}};
  await listeners.get('body:click')({target:{closest:selector=>selector==='[data-track]'?button:null}});
}
const message = line => console.log('PASS  '+line);

await evaluate('refresh()');
assert.match(app(),/还没有选题/);
assert.equal(cards(),0);
message('空库的默认精选显示真实空态。');

const insert = db.prepare('INSERT INTO topics (id,title,track,featured,gaps,created_at,updated_at) VALUES (?,?,?,0,?,?,?)');
const record = read('../src_fixed/FILL_RECORD_20261211.md');
const stamp = '2026-12-11T12:00:00.000Z';
let index=0;
for(const [heading,track,code] of [
  ['### 市场趋势（13 条）','市场趋势','trend_not_confirmed'],
  ['### 自身优势（15 条）','自身优势','advantage_not_confirmed'],
]){
  const table = record.split(heading)[1].split('\n##')[0];
  for(const row of table.matchAll(/^\| \d+ \| [^|]+ \| ([^|]+) \|/gm)){
    insert.run('row'+(++index),row[1],track,JSON.stringify(['single_clue','not_clustered',code]),stamp,stamp);
  }
}
assert.equal(index,28);
console.log('数据范围  从 FILL_RECORD_20261211.md 提取 28 个标题，按记录中的赛道分组、featured 全为 0 和市场趋势三项 gaps 构造内存行。ID、时间戳及自身优势的 gaps 数组是测试值；本地记录仅注明优势方向按已知背景推断、待本人确认，未列线上英文码。额外的边界行也只存在于内存。');
await evaluate('refresh()');
assert.equal(cards(),28);
assert.match(app(),/尚未标记精选/);
assert.match(app(),/单条线索 · 未归组 · 趋势未确认/);
assert.match(app(),/单条线索 · 未归组 · 优势方向待确认/);
assert.doesNotMatch(app(),/single_clue|not_clustered|trend_not_confirmed|advantage_not_confirmed/);
message('将填充记录的标题按原有两条赛道载入内存，全部 featured=0 时精选展示 28 张卡，提示回退；四个状态均以中文显示。');
for(const code of ['benefit_unsupported','confirmed','unsupported']){
  assert.equal(evaluate('gapLabel('+JSON.stringify(code)+',"自身优势")'),'状态待核对');
}
assert.equal(evaluate('gapLabel("按已知背景推断，待他确认","自身优势")'),'按已知背景推断，待他确认');
assert.equal(evaluate('gapLabel("inferred_from_known_background","自身优势")'),'优势方向待确认');
message('未知代码 benefit_unsupported、confirmed、unsupported 均显示「状态待核对」。中文推断原文完整保留，仅明确的优势推断代码显示「优势方向待确认」。');

await selectTrack('市场趋势');
assert.equal(calls.at(-1).searchParams.get('track'),'市场趋势');
assert.equal(cards(),13);
assert.doesNotMatch(app(),/<span class="tag">自身优势<\/span>/);
await selectTrack('自身优势');
assert.equal(cards(),15);
assert.doesNotMatch(app(),/<span class="tag">市场趋势<\/span>/);
listeners.get('q:input')({target:{value:'不存在的检索词-TestOnly'}});
assert.equal(cards(),0);
assert.match(app(),/没有匹配的选题/);
listeners.get('q:input')({target:{value:''}});
await selectTrack('');
assert.equal(cards(),28);
assert.equal(db.prepare('SELECT SUM(featured) AS n FROM topics').get().n,0);
message('点击市场趋势 / 自身优势 / 全部赛道分别得到 13 / 15 / 28 张卡，可叠加搜索；回退和筛选后数据库仍无精选标记。');

for(let i=0;i<32;i++) insert.run('extra'+i,'边界用例','市场趋势','[]',stamp,stamp);
db.prepare("UPDATE topics SET featured=1, updated_at='2026-01-01T00:00:00.000Z' WHERE id='row28'").run();
await evaluate('refresh()');
assert.equal(cards(),1);
assert.match(app(),/<article class="item" data-id="row28">/);
assert.doesNotMatch(app(),/尚未标记精选/);
await selectTrack('市场趋势');
assert.equal(cards(),0);
await evaluate("state.view='feed';refresh()");
assert.equal(cards(),30);
await selectTrack('自身优势');
assert.equal(cards(),15);
message('已有正式精选时只显示该项，包括在普通首屏 30 条之外的旧选题；无匹配精选的赛道保持空态，全部动态仍可按赛道查询。');

const href = value => evaluate('sourceLink('+JSON.stringify(value)+')');
assert.equal(href('data:text/plain,hello'),'');
assert.equal(href('mailto:example@fixture.invalid'),'');
assert.equal(href('javascript:void(0)'),'');
assert.equal(href('/relative'),'');
assert.match(href('https://fixture.invalid/'),/href="https:\/\/fixture.invalid\//);
message('旧库卡片仅为合法 HTTP(S) 原链生成可点击链接，其他协议和相对链接不显示。');
db.close();
