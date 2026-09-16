import assert from 'node:assert/strict';
import test from 'node:test';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { commentsForPrompt } from './prompt-comments.mjs';

const runtime = process.env.TASKBOARD_COMPAT_RUNTIME;
if (!runtime || !path.isAbsolute(runtime)) throw new Error('Set TASKBOARD_COMPAT_RUNTIME to an isolated compatibility package');
const load = file => import(pathToFileURL(path.join(runtime, 'server', file)));
const { TaskboardDatabase } = await load('database.mjs');
const { ProjectSerialDispatch } = await load('project-serial-dispatch.mjs');
const { Worker20x } = await load('worker-20x.mjs');
const binding = { threadId: 'fixture-thread', codexProjectId: 'fixture-project', codexProjectKind: 'local', codexHostId: 'local', workspacePath: '/fixture' };
const actor = { type: 'user', id: 'fixture-user', name: 'Fixture', avatarUrl: 'https://example.invalid/avatar.png' };
const bytes = value => Buffer.byteLength(JSON.stringify(value));

test('input projection preserves content, identity, attachments, time, unknown fields and non-null historical bindings without mutation', () => {
  const comments = [null, 'legacy-thread', binding.threadId].map((legacyLocalThreadId, i) => Object.freeze({
    id: `comment-${i}`, taskId: 'issue', body: 'TASKBOARD_MEMORY_CHECKPOINT_V1\n{"note":"keep this verbatim"}\n![input](api/attachments/image/content)',
    threadId: i === 2 ? binding.threadId : null, threadBinding: i === 2 ? binding : null, legacyLocalThreadId,
    authorType: i ? 'agent' : 'user', authorId: `author-${i}`, authorName: '作者',
    authorAvatarUrl: actor.avatarUrl, changeRevision: 40 + i, version: 2,
    createdAt: '2026-01-01T00:00:00Z', updatedAt: '2026-01-02T00:00:00Z',
    attachments: [{ id: 'image', filename: 'reference.png', custom: 'retained' }], futureField: { keep: true },
  }));
  const before = JSON.stringify(comments);
  const projected = commentsForPrompt(Object.freeze(comments), 'issue');
  assert.equal(JSON.stringify(comments), before);
  assert.equal(projected.length, comments.length);
  for (let i = 0; i < comments.length; i++) {
    for (const key of ['id','body','authorType','authorId','authorName','version','createdAt','updatedAt','attachments','futureField']) {
      assert.deepEqual(projected[i][key], comments[i][key]);
    }
    for (const key of ['taskId','authorAvatarUrl','changeRevision']) assert.equal(Object.hasOwn(projected[i], key), false);
  }
  assert.equal(projected[1].legacyLocalThreadId, 'legacy-thread');
  assert.deepEqual(projected[2].threadBinding, binding);
  assert.equal(projected[2].threadId, binding.threadId);
  assert.equal(Object.hasOwn(projected[2], 'legacyLocalThreadId'), false);
  assert.equal(commentsForPrompt([{taskId:'different-issue', extra:1}], 'issue')[0].taskId, 'different-issue');
  assert.deepEqual(commentsForPrompt([], 'issue'), []);
});

test('desktop dispatch projects only the prompt, keeping complete binding, source fingerprint and raw revision for steering', async () => {
  const db = new TaskboardDatabase(':memory:');
  const calls = [];
  const memory = { state: { source: { fingerprint: 'fixture-source' } } };
  const queue = new ProjectSerialDispatch({ database: db,
    issueMemory: { forDispatch: () => memory, instructions: () => 'fixture memory contract', recordDispatch() {} },
    clientForHost: () => ({ async close() {}, async request(method, params) {
      calls.push({method, params});
      return method === 'turn/start' ? {turn:{id:'fixture-turn'}} : {thread:{id:binding.threadId,cwd:binding.workspacePath,status:{type:'idle'}}};
    } }),
  });
  try {
    const task = db.createTask({ projectId:'local',title:'Fixture',description:'Full original requirement',status:'todo',priority:'medium',labels:[],actor,assignee:actor,startDate:null,dueDate:null,threadBinding:binding });
    db.createComment(task.id, {body:'All user requirements must survive',actor});
    db.createComment(task.id, {body:'Prior answer must survive',actor:{...actor,type:'agent'}});
    const original = db.listComments(task.id);
    await queue.tick();
    const prompt = calls.find(c => c.method === 'turn/start').params.input[0].text;
    const packet = JSON.parse(prompt.split('\n\n').at(-1));
    assert.deepEqual(packet.binding, binding);
    assert.equal(packet.sourceFingerprint, 'fixture-source');
    assert.equal(packet.issue.description, task.description);
    assert.deepEqual(packet.comments, commentsForPrompt(original, task.id));
    assert.deepEqual(db.listComments(task.id).slice(0,original.length), original);
    assert.equal(queue.sql.prepare('SELECT comment_revision FROM serial_dispatch_leases WHERE task_id=?').get(task.id).comment_revision, Math.max(...original.map(c => c.changeRevision)));
  } finally { await queue.close(); db.close(); }
});

test('worker packet uses the same projection without changing checkpoint identity, ownership, attachments or user digests', () => {
  const task = {id:'issue',projectId:'fixture',threadBinding:binding,title:'Fixture'};
  const raw = [{id:'user-c',taskId:'issue',body:'Original user requirement',authorType:'user',authorId:'user',version:3,threadBinding:null,authorAvatarUrl:actor.avatarUrl,attachments:[{id:'c-attachment'}],changeRevision:11}];
  const before = JSON.stringify(raw);
  const state = { version:6, source:{fingerprint:'source-fingerprint',comments:[{id:'user-c',version:3,digest:'digest'}]} };
  const context = { memory:{snapshot:() => ({status:'ready',state,memoryPath:'/fixture/memory.md',statePath:'/fixture/state.json'})},
    db:{listComments:() => raw,listAttachments:() => [{id:'task-attachment'}]} };
  const row = {workspace:'/fixture',accountHash:'fixture-account',threadId:'worker-thread',turnId:'worker-turn',leaseId:'lease',requirementRevision:2,policy:{id:'frozen-policy'}};
  const packet = Worker20x.prototype.packet.call(context,task,row);
  assert.deepEqual(packet.comments, commentsForPrompt(raw,task.id));
  assert.equal(JSON.stringify(raw), before);
  assert.deepEqual(packet.navigationBinding,binding);
  assert.deepEqual(packet.attachments,[{id:'task-attachment'}]);
  assert.deepEqual(packet.rules.frozenPolicy,row.policy);
  assert.deepEqual(packet.checkpoint, {marker:'TASKBOARD_WORKER_CHECKPOINT_V2',backend:'worker-20x',taskId:'issue',projectId:'fixture',accountHash:row.accountHash,threadId:row.threadId,turnId:row.turnId,leaseId:row.leaseId,requirementRevision:2,expectedVersion:6,sourceFingerprint:'source-fingerprint',memoryHash:'SHA-256 of updated memory.md',handledComments:state.source.comments});
});

test('reports a reproducible synthetic byte comparison, not measured model tokens or production savings', t => {
  const comments = Array.from({length:20}, (_,i) => ({id:`comment-${i}`,taskId:'00000000-0000-0000-0000-000000000001',body:'一条完整的需求或结果，不截断原文。'.repeat(10),threadId:i%2?binding.threadId:null,threadBinding:i%2?binding:null,legacyLocalThreadId:null,authorType:i%2?'agent':'user',authorId:`fixture-${i}`,authorName:'Fixture',authorAvatarUrl:actor.avatarUrl,attachments:[],version:1,createdAt:'2026-01-01T00:00:00Z',updatedAt:'2026-01-01T00:00:00Z',changeRevision:i+1}));
  // Database changeRevision is non-enumerable; it was already absent from JSON.
  for (const comment of comments) Object.defineProperty(comment, 'changeRevision', { enumerable:false });
  const before = bytes(comments), after = bytes(commentsForPrompt(comments,comments[0].taskId));
  assert.ok(after < before);
  t.diagnostic(JSON.stringify({measurement:'synthetic-comment-array-UTF8',comments:comments.length,beforeBytes:before,afterBytes:after,reductionBytes:before-after,reductionPercent:Number((100*(before-after)/before).toFixed(2)),actualTokens:'unknown',actualCost:'unknown'}));
});
